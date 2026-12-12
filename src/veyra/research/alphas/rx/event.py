"""Event spillovers along firm relationships (family B: B13 earnings spillovers, B14 shock
propagation, and other peer events). Builders live in ``rx/_event_build.py``; findings in
``reports/relations/event.md``.

Point in time: earnings announcements count from the session they are known (8-K item 2.02
accepted before 15:30 ET, else the next session; Benzinga ``known_best``); a firm is
"expected to announce" when it announced in the same window a year earlier (252 sessions)
and has not announced in the last 40 sessions; EPS surprises are Benzinga actual minus the
consensus at the release, over the previous close; headline events (guidance changes) count
from the session the article is known. Graphs are the stored firm-graph kinds
(``relations.from_links``), each period used from its ``known`` session.
"""

from __future__ import annotations

import numpy as np

from veyra.research import ops
from veyra.research import relations as R
from veyra.research.alphas.base import alpha
from veyra.research.alphas.rx import _event_build as B


def _graph(c, kind: str, k: int | None = 10) -> R.Graph:
    return c.get(f"rx_event_graph_{kind}_{k}", lambda: R.from_links(c.p, kind, k=k))


def _fill0(c, x: np.ndarray) -> np.ndarray:
    """0 where a name has no peer event (it then sits mid-book), NaN without a bar."""
    return np.where(np.isfinite(c.p.ret), np.nan_to_num(x), np.nan)


def _peer_ann(c, kind: str, w: int, k: int | None = 10) -> np.ndarray:
    """Mean over a name's peers that announced earnings in the last ``w`` sessions of their
    market-adjusted announcement-session return."""

    def f():
        ea = B.ea_any(c)
        s, n = B.event_window(ea, B.abnormal(c), w)
        with np.errstate(invalid="ignore"):
            return R.peer_mean(_graph(c, kind, k), s / n)

    return c.get(f"rx_event_peer_ann_{kind}_{k}_{w}", f)


def _peer_season(c, kind: str, w: int, what: str, k: int | None = 10) -> np.ndarray:
    """Peer mean (over all of a name's peers) of each peer's own earnings news summed over
    the last ``w`` sessions: ``ar`` the announcement-session market-adjusted return, ``arz``
    the same over the peer's 60-session volatility (clipped at 6), ``eps`` the EPS surprise
    over price. A peer without an announcement in the window contributes 0."""

    def f():
        fin = np.isfinite(c.p.ret)
        if what == "eps":
            x = np.nan_to_num(B.bz(c)["eps_s"])
        else:
            e = np.nan_to_num(B.ea_any(c)) > 0
            ar = B.abnormal(c)
            if what == "arz":
                sd = ops.delay(ops.ts_std(ar, 60), 1)
                with np.errstate(invalid="ignore", divide="ignore"):
                    ar = np.clip(ar / sd, -6, 6)
            x = np.where(e, np.nan_to_num(ar), 0.0)
        own = np.where(fin, ops.ts_sum(x, w, 1), np.nan)
        return R.peer_mean(_graph(c, kind, k), own)

    return c.get(f"rx_event_season_{kind}_{k}_{w}_{what}", f)


def _peer_guidance(c, kind: str, w: int) -> np.ndarray:
    """Peer mean of (guidance raises - guidance cuts) headlines over the last ``w`` sessions."""

    def f():
        h = B.headlines(c)
        g = np.nan_to_num(h["guide_up"]) - np.nan_to_num(h["guide_down"])
        own = np.where(np.isfinite(c.p.ret), ops.ts_sum(g, w, 1), np.nan)
        return R.peer_mean(_graph(c, kind), own)

    return c.get(f"rx_event_guide_{kind}_{w}", f)


# --------------------------------------------------------------------------- B13 season news


@alpha(
    "rx_event_eanewsz_newsbz_63", "B", "B13",
    "News co-mention peers: mean of peers' vol-scaled earnings-day abnormal returns summed "
    "over 63 sessions (propagate peers' earnings news)",
    horizon="1-3m",
)  # fmt: skip
def rx_event_eanewsz_newsbz_63(p, c):
    return _fill0(c, _peer_season(c, "news_bz", 63, "arz"))


@alpha(
    "rx_event_eanews_tnic3_42", "B", "B13",
    "TNIC-3 peers: mean of peers' earnings-announcement-day abnormal returns summed over 42 "
    "sessions (propagate peers' earnings news)",
    horizon="1-4w",
)  # fmt: skip
def rx_event_eanews_tnic3_42(p, c):
    return _fill0(c, _peer_season(c, "tnic3", 42, "ar"))


# --------------------------------------------------------------------------- B13 surprises, pre-release


@alpha(
    "rx_event_eps_tnic3k25_42", "B", "B13",
    "TNIC-3 peers (top 25): mean of peers' EPS surprises over price in the last 42 sessions "
    "(propagate peers' earnings surprises)",
    horizon="1-4w",
)  # fmt: skip
def rx_event_eps_tnic3k25_42(p, c):
    return _fill0(c, _peer_season(c, "tnic3", 42, "eps", k=25))


@alpha(
    "rx_event_ea_own13f_pre", "B", "B13",
    "13F common-ownership peers' earnings-announcement returns (last 10 sessions) for names "
    "expected to announce within ~10 sessions (propagate before own release)",
    horizon="1-10d",
)  # fmt: skip
def rx_event_ea_own13f_pre(p, c):
    x = _peer_ann(c, "own13f", 10)
    return np.where(B.expected(B.ea_any(c), 10) > 0, x, np.nan)


# --------------------------------------------------------------------------- B14 shocks


def _peer_shock(c, kind: str) -> np.ndarray:
    """Mean over a name's peers of their shock residual (0 for peers without a shock)."""
    return c.get(f"rx_event_pshock_{kind}", lambda: R.peer_mean(_graph(c, kind), B.shocks(c)))


def _shock_sum(c, kind: str, d: int) -> np.ndarray:
    """Peer shocks summed over the last ``d`` sessions, NaN for names without one."""
    x = ops.ts_sum(_peer_shock(c, kind), d, 1)
    return np.where(np.abs(np.nan_to_num(x)) > 0, x, np.nan)


@alpha(
    "rx_event_shock_tnic3_gap1", "B", "B14",
    "TNIC-3 peers: today's mean peer shock minus own residual return, names with a shocked "
    "peer (propagate the gap, 1 day)",
    horizon="1d",
)  # fmt: skip
def rx_event_shock_tnic3_gap1(p, c):
    return _shock_sum(c, "tnic3", 1) - B.resid(c)


@alpha(
    "rx_event_shock_newsbz_1", "B", "B14",
    "News co-mention peers: today's mean peer shock, names with a shocked peer, market "
    "neutral (propagate, 1 day)",
    neutral="market+style", horizon="1d",
)  # fmt: skip
def rx_event_shock_newsbz_1(p, c):
    return _shock_sum(c, "news_bz", 1)


@alpha(
    "rx_event_shock_own13f_5", "B", "B14",
    "13F common-ownership peers: mean peer shocks summed over 5 sessions, names with a "
    "shocked peer (propagate)",
    horizon="1-5d",
)  # fmt: skip
def rx_event_shock_own13f_5(p, c):
    return _shock_sum(c, "own13f", 5)


# --------------------------------------------------------------------------- other events


def _peer_sum(c, key: str, kind: str, x: np.ndarray, w: int) -> np.ndarray:
    def f():
        own = np.where(np.isfinite(c.p.ret), ops.ts_sum(np.nan_to_num(x), w, 1), np.nan)
        return R.peer_mean(_graph(c, kind), own)

    return c.get(f"rx_event_psum_{key}_{kind}_{w}", f)


@alpha(
    "rx_event_pt_sic_21", "B", "B*",
    "SIC peers (top 10): mean net analyst price-target raises (Benzinga headlines) over 21 "
    "sessions (propagate analysts' sector read-through)",
    horizon="1-4w",
)  # fmt: skip
def rx_event_pt_sic_21(p, c):
    h = B.headlines(c)
    x = np.nan_to_num(h["pt_up"]) - np.nan_to_num(h["pt_down"])
    return _fill0(c, _peer_sum(c, "pt", "sic", x, 21))


@alpha(
    "rx_event_rating_own13f_63", "B", "B*",
    "13F common-ownership peers: mean net analyst upgrades (Benzinga headlines) over 63 "
    "sessions (propagate)",
    horizon="1-3m",
)  # fmt: skip
def rx_event_rating_own13f_63(p, c):
    h = B.headlines(c)
    x = np.nan_to_num(h["upgrade"]) - np.nan_to_num(h["downgrade"])
    return _fill0(c, _peer_sum(c, "rating", "own13f", x, 63))


@alpha(
    "rx_event_eanews_newsbz25_252", "B", "B13",
    "News co-mention peers (top 25): mean of peers' earnings-announcement-day abnormal "
    "returns summed over 252 sessions (propagate a year of peers' earnings news)",
    horizon="1-3m",
)  # fmt: skip
def rx_event_eanews_newsbz25_252(p, c):
    return _fill0(c, _peer_season(c, "news_bz", 252, "ar", k=25))


def _eps_combo2_42(c) -> np.ndarray:
    """Average of TNIC-3 and SIC (top 10) peers' mean EPS surprise over the last 42 sessions
    (evaluated as an alpha in the first round; kept as a composite leg)."""
    a = _fill0(c, _peer_season(c, "tnic3", 42, "eps"))
    b = _fill0(c, _peer_season(c, "sic", 42, "eps"))
    return (a + b) / 2


@alpha(
    "rx_event_guide_combo3_63", "B", "B*",
    "TNIC-3, news co-mention and 13F common-ownership peers: average of the three graphs' "
    "mean net guidance raises (Benzinga headlines) over 63 sessions (propagate)",
    horizon="1-3m",
)  # fmt: skip
def rx_event_guide_combo3_63(p, c):
    return sum(_fill0(c, _peer_guidance(c, k, 63)) for k in ("tnic3", "news_bz", "own13f")) / 3


@alpha(
    "rx_event_comp_news", "B", "B13",
    "Peer earnings-and-outlook news composite: rank mean of news-peer earnings-day returns "
    "(252d), TNIC-3/SIC peer EPS surprises (42d) and 3-graph peer guidance changes (63d)",
    horizon="1-3m",
)  # fmt: skip
def rx_event_comp_news(p, c):
    parts = [rx_event_eanews_newsbz25_252(p, c), _eps_combo2_42(c),
             rx_event_guide_combo3_63(p, c)]  # fmt: skip
    r = np.stack([ops.cs_rank(x, c.univ) for x in parts])
    with np.errstate(invalid="ignore"):
        return np.nanmean(r, axis=0)


@alpha(
    "rx_event_comp_news_noeps", "B", "B13",
    "rx_event_comp_news without the EPS-surprise leg (Benzinga actual/estimate come from a "
    "latest snapshot, so may carry revisions): news-peer earnings-day returns and peer guidance",
    horizon="1-3m",
)  # fmt: skip
def rx_event_comp_news_noeps(p, c):
    parts = [rx_event_eanews_newsbz25_252(p, c), rx_event_guide_combo3_63(p, c)]
    r = np.stack([ops.cs_rank(x, c.univ) for x in parts])
    with np.errstate(invalid="ignore"):
        return np.nanmean(r, axis=0)
