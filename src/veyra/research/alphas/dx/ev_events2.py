"""EV group, remaining event ideas that the local data supports without new LLM calls
(docs/daily_ideas/fundamental_alt.md: EV2, EV9, IN11, IN12).

- EV2 uses the intraday round's typed 8-Ks (``data/research/r2_edgar/typed_events.parquet``:
  8-Ks that passed a regex prefilter, classified by Jev into CFO exit, auditor exit, ...),
  so the class is "CFO exit", not the catalogue's "abrupt CFO exit" (that needs a new LLM
  question); placed by the 15:30 rule on the EDGAR acceptance time.
- EV9 uses Benzinga's 'stock split' channel (channel lists only).

Every grid is fixed here before evaluation: one parameter x (rank, z); the base alpha
``dx_<idea>`` is the base value with rank.
"""

from __future__ import annotations

import numpy as np
import polars as pl

from veyra import config
from veyra.research.alphas.dx import _ev_common as E
from veyra.research.alphas.dx import _ev_insider as I
from veyra.research.alphas.dx import _ev_news as N

TYPED_PATH = config.DATA_DIR / "research" / "r2_edgar" / "typed_events.parquet"


def _typed(p, event: str, min_conf: float = 0.6) -> np.ndarray:
    d = E.require_through(pl.read_parquet(TYPED_PATH), "ts", p, "r2_edgar typed_events.parquet")
    d = d.filter((pl.col("event") == event) & (pl.col("event_conf") >= min_conf))
    d = d.unique(["accn", "security_id"])
    ny = d["ts"].dt.convert_time_zone("America/New_York").dt.replace_time_zone(None)
    r = E.ny_session(p, ny.to_numpy())
    return E.scatter(p, r, E.cols(p, d["security_id"].to_list()), 1.0)


# ---------------------------------------------------------------------------- EV2


def _ev2(p, c, h):
    ev = E.cached(p, "ev2_cfo_v1", lambda: _typed(p, "cfo_exit"))
    return E.bars(p, -E.box(ev, int(h)))


E.register(
    "EV2", "cfo_exit_abrupt",
    "Minus the number of 8-Ks typed as a CFO exit (Jev class, confidence >= 0.6, from the "
    "intraday round's regex-prefiltered 8-Ks) known in the last h sessions",
    "h", (30, 60, 120), 60, _ev2, horizon="2m",
)  # fmt: skip


# ---------------------------------------------------------------------------- EV9


def _ev9(p, c, h):
    ev = E.cached(p, "ev9_split_v1", lambda: N.channel_panel(p, "stock split"))
    return E.bars(p, E.decay((ev > 0).astype(np.float64), int(h)))


E.register(
    "EV9", "split_announce_drift",
    "Stock-split news: +1 at a Benzinga 'stock split' article tagged to the name (at most two "
    "tickers), linear decay over h sessions",
    "h", (10, 20, 40), 20, _ev9, horizon="1m",
)  # fmt: skip


# ---------------------------------------------------------------------------- IN11


def _in11(p, c, h):
    ev = E.cached(p, "in11_hedge_v1", lambda: I.event_panel(p, I.hedge_events()))
    return E.bars(p, -E.box(ev, int(h)))


E.register(
    "IN11", "insider_hedge",
    "Minus the number of insiders filing an equity-swap / hedge-flagged Form 4 line in the "
    "last h sessions",
    "h", (60, 120, 240), 120, _in11, horizon="4m",
)  # fmt: skip


# ---------------------------------------------------------------------------- IN12


def _in12(p, c, h):
    ev = E.cached(p, "in12_newchief_v1", lambda: I.event_panel(p, I.new_chief_buys()))
    return E.bars(p, E.box(ev, int(h)))


E.register(
    "IN12", "new_exec_first_buy",
    "A new chief's first purchase: +1 for h sessions after the first open-market purchase by "
    "a CEO/CFO-titled officer within 183 days of their Form 3",
    "h", (30, 60, 120), 60, _in12, horizon="2m",
)  # fmt: skip
