"""Daily ideas, group FN: buyback announcements and biopharma registry events
(fundamental_alt.md CA2, HC2; EV1 of the FN shortlist is built by the EV group in
``ev_events``, so it is not duplicated here). Grids fixed in ``GRID`` before evaluation (see
``fn_fund``). No LLM calls: the Jev scores used by HC2's no-news filter are the cached v1
answers; trial stop reasons are classified by a keyword rule (``STOP_EFFICACY``).

Timing: every event enters on the first session on or after its ``known`` date (EDGAR 15:30
rule for filings; Benzinga's ``known`` for news; for trials, the session after the registry
update that showed the termination, which bounds the true date from above).
"""

from __future__ import annotations

import re

import numpy as np
import polars as pl

from veyra import config
from veyra.qa.nyse_calendar import before_cutoff_expr
from veyra.research import ops
from veyra.research.alphas.dx import _ev_common as E
from veyra.research.alphas.dx import _fn_data as D

NEWS = config.DATA_DIR / "clean" / "benzinga" / "news.parquet"
NEWS_TICKERS = config.DATA_DIR / "clean" / "benzinga" / "news_tickers.parquet"
TRIALS = config.DATA_DIR / "clean" / "alt" / "trials"

GRID: dict[str, dict] = {
    # CA2: sessions a conditioned buyback announcement is held
    "buyback_announce_cond": {"param": "h", "values": (60, 120, 240), "base": 120},
    # HC2: sessions a quiet Phase 2/3 termination is held (short)
    "trial_quiet_termination": {"param": "h", "values": (20, 40, 80), "base": 40},
}


# --------------------------------------------------------------------------- CA2

BUYBACK_TITLE = re.compile(r"buyback|repurchase|buy back|buy-back", re.I)
NEW_PROGRAM = re.compile(
    r"authori[sz]|approv|announc|new|increase|boost|expand|adds?\b|launch", re.I
)
NOT_NEW = re.compile(r"complet|accelerated|ASR|tender|dutch|prices|suspend|halt|pause", re.I)
AMOUNT = re.compile(r"\$\s?(\d+(?:[.,]\d+)?)\s?(billion|bln|bn|b\b|million|mln|mn|m\b|mil\b)", re.I)
DEFAULT_SIZE = 0.03  # share of market cap assumed when the headline gives no amount


def parse_amount(text: str | None) -> float | None:
    """Dollar amount in a headline ("$1.5 billion", "$500M"), or None."""
    if not text:
        return None
    m = AMOUNT.search(text)
    if not m:
        return None
    v = float(m.group(1).replace(",", ""))
    return v * (1e9 if m.group(2).lower().startswith("b") else 1e6)


def buyback_events() -> pl.DataFrame:
    """(security_id, known, amount): single-company Benzinga ``buybacks``-channel headlines
    announcing a new or larger programme; the first per security in any 30 days."""
    n = (
        pl.scan_parquet(NEWS)
        .filter(pl.col("channels").list.contains("buybacks"))
        .select("id", "title", "known", "published")
        .collect()
    )
    n = n.filter(
        pl.col("title").str.contains("(?i)" + BUYBACK_TITLE.pattern)
        & pl.col("title").map_elements(lambda s: bool(NEW_PROGRAM.search(s)) and not NOT_NEW.search(s),
                                       return_dtype=pl.Boolean)
    ).with_columns(pl.col("title").map_elements(parse_amount, return_dtype=pl.Float64).alias("amount"))  # fmt: skip
    t = (
        pl.scan_parquet(NEWS_TICKERS)
        .filter(pl.col("n_tickers") == 1)
        .select("id", "security_id")
        .collect()
    )
    # two headlines of a day: the earlier one, whatever else the table holds
    e = n.join(t, on="id").drop_nulls(["security_id", "known"])
    e = e.sort("security_id", "known", "published", "id")
    # first per security within 30 days
    keep, last = [], {}
    for sid, k in zip(e["security_id"].to_list(), e["known"].to_list(), strict=True):
        prev = last.get(sid)
        keep.append(prev is None or (k - prev).days > 30)
        if keep[-1]:
            last[sid] = k
    return e.filter(pl.Series(keep)).select("security_id", "known", "amount")


def _insider_net(p, c) -> np.ndarray:
    """(T, N) net open-market insider purchases minus sales (dollars) over the trailing 63
    sessions, from Form 4 codes P and S (non-derivative, originals), by ``known``."""

    def f():
        from veyra.sec import insider

        x = (
            pl.scan_parquet(insider.TRADES_PATH)
            .filter(
                pl.col("code").is_in(["P", "S"])
                & ~pl.col("derivative")
                & ~pl.col("amendment")
                & pl.col("known").is_not_null()
            )  # fmt: skip
            .select("issuer_cik", "known", "code", (pl.col("shares") * pl.col("price")).alias("v"))
            .drop_nulls()
            .collect()
        )
        x = insider.with_security(x)
        sgn = np.where(x["code"].to_numpy() == "P", 1.0, -1.0)
        flow = D.event_counts(
            p, x["security_id"].to_list(), x["known"].to_numpy(), sgn * x["v"].to_numpy()
        )
        return ops.ts_sum(flow, 63, min_periods=1)

    return c.get("dx_fn_insider_net63", lambda: D.cached(p, "insider_net63", f))


def _ivol(c) -> np.ndarray:
    return c.get("dx_fn_ivol63", lambda: ops.ts_std(c.lr - c.beta * np.log1p(c.mkt)[:, None], 63))


def buyback_announce_cond(p, c, h: int) -> np.ndarray:
    def base():
        e = buyback_events()
        ev = D.event_counts(p, e["security_id"].to_list(), e["known"].to_numpy())
        amt = D.event_counts(p, e["security_id"].to_list(), e["known"].to_numpy(),
                             e["amount"].fill_null(np.nan).to_numpy())  # fmt: skip
        return np.stack([ev, amt])

    ev, amt = c.get("dx_fn_bb_base", lambda: D.cached(p, "buyback_events", base))
    mc = c.fund("mcap")
    with np.errstate(divide="ignore", invalid="ignore"):
        size = np.where(np.isfinite(amt) & (amt > 0), np.clip(amt / mc, 0, 0.25), DEFAULT_SIZE)
    m = c.univ
    down = ops.cs_rank(-ops.ts_sum(c.lr, 126), m) + 0.5
    vol = ops.cs_rank(_ivol(c), m) + 0.5
    insiders_ok = _insider_net(p, c) >= 0
    score = np.where(insiders_ok, size * np.nan_to_num(down) * np.nan_to_num(vol), 0.0)
    return np.where(m, E.hold(np.where(ev > 0, score, np.nan), h), np.nan)


D.register(
    GRID, "CA2", "buyback_announce_cond",
    "Conditioned buyback announcement (Benzinga buybacks channel, single-company headlines of a "
    "new/larger programme): headline amount / market cap (3% if none) x rank of minus the "
    "126-session return x rank of 63-session residual volatility, zero when insiders were net "
    "open-market sellers over the last 63 sessions; held h sessions",
    "1-12m", buyback_announce_cond,
)  # fmt: skip


# --------------------------------------------------------------------------- HC2

# why_stopped keyword rule (no LLM): efficacy, futility or safety, unless negated
STOP_EFFICACY = re.compile(
    r"efficac|futil|safety|adverse|toxicit|tolerab|lack of (benefit|response|activity|effect)|"
    r"did not meet|failed to (meet|show|demonstrate)|not meet|primary (end ?point|outcome)|"
    r"interim analys|risk.?benefit|\bdsmb\b|data (safety )?monitoring|side effect|death|"
    r"insufficient (response|activity|efficacy)|no (clinical )?benefit|unfavorable",
    re.I,
)
STOP_NEGATED = re.compile(
    r"(not|unrelated to|no|without|nor) (due to |related to |because of |for |based on |any |a )*"
    r"(safety|efficacy|futility)",
    re.I,
)
PHASES = ("PHASE2", "PHASE3", "PHASE2/PHASE3", "PHASE2|PHASE3")
NEWS_DAYS = 7  # calendar days before the known session checked for material news


def stop_for_efficacy(text: str | None) -> bool:
    """True when the stop reason names efficacy, futility or safety and does not negate it."""
    if not text:
        return False
    return bool(STOP_EFFICACY.search(text)) and not STOP_NEGATED.search(text)


def quiet_terminations() -> pl.DataFrame:
    """(security_id, known, weight): Phase 2/3 trials (lead sponsor) terminated for efficacy or
    safety, with no Jev-scored article of materiality >= 2 about the sponsor in the
    ``NEWS_DAYS`` before the known session (published before its cutoff, 15:30 ET or 12:30 on
    an early close, and usable by the termination's session: a backdated article whose
    ``news.parquet`` known comes later does not count); weight = 1 / the sponsor's Phase 2/3
    trials registered and not yet ended by then."""
    ev = pl.read_parquet(TRIALS / "events.parquet")
    st = pl.read_parquet(TRIALS / "studies.parquet", columns=["nct_id", "why_stopped", "phase"])
    term = ev.filter(
        (pl.col("event") == "terminated")
        & (pl.col("role") == "lead")
        & pl.col("security_id").is_not_null()
        & pl.col("phase").is_in(PHASES)
    ).join(st.select("nct_id", "why_stopped"), on="nct_id", how="left")  # fmt: skip
    term = term.filter(
        pl.col("why_stopped").map_elements(stop_for_efficacy, return_dtype=pl.Boolean)
    )
    # active Phase 2/3 trials of the sponsor at the event: registered before it, not yet ended
    reg = ev.filter(
        (pl.col("event") == "registered")
        & (pl.col("role") == "lead")
        & pl.col("phase").is_in(PHASES)
    )
    end = ev.filter(
        pl.col("event").is_in(["terminated", "completed", "withdrawn"]) & (pl.col("role") == "lead")
    )
    reg = reg.select("nct_id", "security_id", pl.col("known").alias("k_reg")).join(
        end.select("nct_id", pl.col("known").alias("k_end")).unique("nct_id"),
        on="nct_id",
        how="left",
    )
    act = (
        term.select("nct_id", "security_id", "known")
        .join(reg.select("security_id", "k_reg", "k_end"), on="security_id", how="left")
        .filter((pl.col("k_reg") <= pl.col("known")) & (pl.col("k_end").is_null() | (pl.col("k_end") >= pl.col("known"))))
        .group_by("nct_id", "security_id").agg(pl.len().alias("n_active"))
    )  # fmt: skip
    term = term.join(act, on=["nct_id", "security_id"], how="left").with_columns(
        (1.0 / pl.col("n_active").fill_null(1).clip(1, None)).alias("weight")
    )
    # no-news filter (cached Jev v1 anonymised answers, floored at news.parquet's known):
    # an article counts when published in the NEWS_DAYS before and usable by the session
    # the termination is placed on
    from veyra.qa.nyse_calendar import is_session, next_session
    from veyra.research.alphas.dx.fn_misc import jev_articles

    jev = jev_articles(min_mat=2).select("security_id", "ts", pl.col("known").alias("k_art"))
    kd = term["known"].unique().drop_nulls().to_list()
    ses = {d: d if is_session(d) else next_session(d) for d in kd}
    t2 = (term.select("nct_id", "security_id", "known")
          .with_columns(pl.col("known").replace_strict(ses, default=None, return_dtype=pl.Date)
                        .alias("k_ses"))
          .join(jev, on="security_id", how="inner")
          .filter((pl.col("ts").dt.date() >= pl.col("known") - pl.duration(days=NEWS_DAYS))
                  & ((pl.col("ts").dt.date() < pl.col("known"))
                     | ((pl.col("ts").dt.date() == pl.col("known"))
                        & before_cutoff_expr(pl.col("ts"))))
                  & (pl.col("k_art") <= pl.col("k_ses"))))  # fmt: skip
    noisy = t2.select("nct_id", "security_id").unique()
    term = term.join(noisy, on=["nct_id", "security_id"], how="anti")
    return term.select("security_id", "known", "weight").drop_nulls()


def trial_quiet_termination(p, c, h: int) -> np.ndarray:
    def f():
        q = quiet_terminations()
        return D.event_counts(
            p, q["security_id"].to_list(), q["known"].to_numpy(), q["weight"].to_numpy()
        )

    w = c.get("dx_fn_hc2", lambda: D.cached(p, "trial_quiet_term", f))
    s = ops.ts_sum(w, h, min_periods=1)  # overlapping terminations add up
    return np.where(c.univ, -s, np.nan)


D.register(
    GRID, "HC2", "trial_quiet_termination",
    "Quiet trial termination: minus the summed weight (1 / sponsor's active Phase 2/3 trials) "
    "of lead-sponsor Phase 2/3 terminations whose stop reason names efficacy, futility or "
    "safety (keyword rule) and that had no material (Jev >= 2) article in the 7 days before; "
    "held h sessions",
    "5-40d", trial_quiet_termination,
)  # fmt: skip
