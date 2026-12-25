"""Daily ideas from LLM reads of filing text (``veyra.llm``, ``veyra.sec.text_llm``): TX7, TX11,
TX9 and CA2 of docs/daily_ideas/fundamental_alt.md. Replies are read from the cache only (no
LLM call here); a unit without a cached reply is simply absent. Each event is placed on the
first session on or after its ``known`` (the filing's first usable session for a 15:30
decision). Grids are fixed here before evaluation.

Look-ahead: the model may recognise the company even in masked text (the 2026-12-14 pilot named
39 of 40 masked earnings releases, 21 of 40 risk-factor batches, 25 of 40 MD&A excerpts), so
these results may be helped by what the model remembers; the tasks ask only for what the text
states, which limits that.
"""

from __future__ import annotations

import numpy as np
import polars as pl

from veyra import llm
from veyra.research.alphas.dx import _ev_common as E
from veyra.sec import text_llm as T

GRID = {
    # TX7: sessions the share of last year's highlighted metrics a release drops is held
    "llm_moving_targets": {"param": "h", "values": (32, 63, 126), "base": 63},
    # TX11: sessions the count of new firm-specific, already-happened risk factors is held
    "llm_rf_specific": {"param": "h", "values": (63, 126, 252), "base": 126},
    # TX9: sessions a stated capital-spending plan is held (short planned increases)
    "llm_capex_plan": {"param": "h", "values": (63, 126, 252), "base": 126},
    # CA2: sessions a stated buyback plan is held (long new or larger programmes)
    "llm_buyback_plan": {"param": "h", "values": (63, 126, 252), "base": 126},
}
VERSION = "v1"


def events(task: llm.Task, value) -> pl.DataFrame:
    """security_id, known, x: ``value(reply, unit row)`` for every cached reply of ``task``
    (None skips the unit). Risk-factor batches of one filing are merged first."""
    # in a fixed order: two filings of a security on one day (LILAK, 15 February 2018)
    u = pl.read_parquet(T.units_path(task.name)).drop("text").sort("known", "uid")
    rep = {k: r["parsed"] for k, r in llm.done(task).items() if r["parsed"] is not None}
    rows = []
    if task.name == "risk_new":
        u = u.with_columns(
            pl.col("uid").str.split(":").list.slice(0, 2).list.join(":").alias("fid")
        )
        for (_fid,), g in u.group_by("fid", maintain_order=True):
            items = [it for uid in g["uid"] for it in (rep.get(uid) or {}).get("items", [])]
            if not any(uid in rep for uid in g["uid"]):
                continue
            r0 = g.row(0, named=True)
            x = value({"items": items}, r0)
            if x is not None:
                rows.append({"security_id": r0["security_id"], "known": r0["known"], "x": x})
    else:
        for r in u.iter_rows(named=True):
            rp = rep.get(r["uid"])
            if rp is None:
                continue
            x = value(rp, r)
            if x is not None:
                rows.append({"security_id": r["security_id"], "known": r["known"], "x": x})
    return pl.DataFrame(rows, schema={"security_id": pl.String, "known": pl.Date, "x": pl.Float64})


UNITS_SLACK_DAYS = 31  # the units' last filing may precede the panel's end by this much


def require_units(p, task: llm.Task, done: dict | None = None) -> None:
    """Raise unless the task's units (``data/research/llm/units/<task>.parquet``) and the
    units with a cached reply (``done``, default ``llm.done(task)``) both reach the panel's
    last session within ``UNITS_SLACK_DAYS``: units built (or answered) for an earlier window
    would leave the alpha silently empty from their end on."""
    done = llm.done(task) if done is None else done
    u = pl.read_parquet(T.units_path(task.name), columns=["uid", "known"])
    E.require_through(u, "known", p, f"LLM units {task.name}.parquet",
                      slack_days=UNITS_SLACK_DAYS)  # fmt: skip
    rep = u.filter(pl.col("uid").is_in(list(done)))
    E.require_through(rep, "known", p, f"LLM replies to {task.name} (run the task on the "
                      "new units)", slack_days=UNITS_SLACK_DAYS)  # fmt: skip


def _panel(p, task: llm.Task, value, tag: str) -> np.ndarray:
    """(T, N) NaN with each event's value on its first usable session. Raises when the task's
    units or replies stop before the panel's end (``require_units``)."""
    done = llm.done(task)
    require_units(p, task, done)

    def f():
        ev = events(task, value).sort("known", maintain_order=True)
        return E.scatter_nan(p, E.rows(p, ev["known"].to_numpy()),
                             E.cols(p, ev["security_id"].to_list()), ev["x"].to_numpy())  # fmt: skip

    return E.cached(p, f"llm_{tag}_{VERSION}_{len(done)}", f)


# --------------------------------------------------------------------------- TX7


def _dropped_share(rp: dict, r: dict) -> float | None:
    if not r.get("prior_accn") or not rp["prior_metrics"]:
        return None
    return -len(rp["dropped"]) / len(rp["prior_metrics"])


def moving_targets(p, c, h: int) -> np.ndarray:
    return E.hold(_panel(p, T.RELEASE, _dropped_share, "dropped_share"), h)


E.register("TX7", "llm_moving_targets",
           "Moving targets: minus the share of the metrics last year's same-quarter release "
           "highlighted that this release's opening drops (LLM read), held h sessions",
           "h", GRID["llm_moving_targets"]["values"], GRID["llm_moving_targets"]["base"],
           moving_targets, horizon="1-3m")  # fmt: skip


# --------------------------------------------------------------------------- TX11


def _specific_happened(rp: dict, r: dict) -> float:
    n = sum(1 for it in rp["items"] if it["specific"] and it["happened"])
    return -float(np.log1p(n))


def rf_specific(p, c, h: int) -> np.ndarray:
    return E.hold(_panel(p, T.RISK_NEW, _specific_happened, "rf_spec_hap"), h)


E.register("TX11", "llm_rf_specific",
           "New firm-specific risk factors: minus log(1 + number of new Item 1A paragraphs "
           "the LLM reads as specific to the firm and already happened), held h sessions",
           "h", GRID["llm_rf_specific"]["values"], GRID["llm_rf_specific"]["base"],
           rf_specific, horizon="1-6m")  # fmt: skip


# --------------------------------------------------------------------------- TX9, CA2


def _level(key: str, sign: float):
    def f(rp: dict, r: dict) -> float | None:
        v = T.LEVEL_VALUE.get(rp[key])
        return None if v is None else sign * v

    return f


def capex_plan(p, c, h: int) -> np.ndarray:
    return E.hold(_panel(p, T.PLANS, _level("capex", -1.0), "capex_plan"), h)


def buyback_plan(p, c, h: int) -> np.ndarray:
    return E.hold(_panel(p, T.PLANS, _level("buyback", 1.0), "buyback_plan"), h)


E.register("TX9", "llm_capex_plan",
           "Stated capital-spending plans (MD&A, LLM read -2..2): short planned increases, held h "
           "sessions or until the next filing states a plan",
           "h", GRID["llm_capex_plan"]["values"], GRID["llm_capex_plan"]["base"],
           capex_plan, horizon="3-12m")  # fmt: skip
E.register("CA2", "llm_buyback_plan",
           "Stated buyback plans (MD&A, LLM read -2..2): long new or larger programmes, short "
           "suspensions, held h sessions or until the next filing states a plan",
           "h", GRID["llm_buyback_plan"]["values"], GRID["llm_buyback_plan"]["base"],
           buyback_plan, horizon="3-12m")  # fmt: skip
