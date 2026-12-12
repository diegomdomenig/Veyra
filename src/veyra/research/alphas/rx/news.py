"""News co-mention relationship alphas (family B: B8 news co-mention, B7 co-coverage proxy).

Graph: two firms are linked when Benzinga articles name both. The default graph counts
articles naming at most 3 mapped tickers (a short ticker list is a specific link, not a
market wrap-up), each weighted 1 / (n - 1), over the trailing 24 months; every name keeps its
10 heaviest member peers. It is rebuilt at each month end and used from the next session
(``_news_build.edges``). Articles count from their ``known`` session (the first session a
15:30 decision can use them). The Massive news archive is empty before 2020 and is not used.

Findings (reports/relations/news.md): the co-mention graph carries a one-day lead-lag (a
name catches up with its news peers' last-day move, so the 1-day peer spread reverts beyond
own reversal), but no 1-4 week momentum: peers' 21-day moves, if anything, revert weakly.
Peer attention adds nothing beyond the name's own news count.
"""

from __future__ import annotations

import numpy as np

from veyra.research import ops
from veyra.research import relations as R
from veyra.research.alphas.base import alpha
from veyra.research.alphas.rx import _news_build as B


def _graph(p, c, months: int = 24, max_tickers: int = 3, k: int = 10):
    def f():
        e = B.edges(months=months, measure="w", max_tickers=max_tickers, nodes=set(p.ids))
        return R.from_edges(p, e, f"news_m{months}_t{max_tickers}", k=k, max_age_days=45)

    return c.get(f"rx_news_graph_m{months}_t{max_tickers}_k{k}", f)


def _graph_xsic(p, c, k: int = 10):
    """The default graph without same-SIC2 peers (all co-mention peers, then the top k
    of other industries)."""

    def f():
        G = _graph(p, c, k=None)
        return B.topk_graph(B.drop_same_sic(G, c.sic), k, "news_m24_t3_xsic")

    return c.get(f"rx_news_graph_xsic_k{k}", f)


def _counts(p, c) -> np.ndarray:
    return c.get("rx_news_counts", lambda: B.news_counts(p).astype(np.float64))


@alpha("rx_news_rev1", "B", "B8",
       "News co-mention graph (24m, <=3 tickers, top 10): minus the 1-day own-minus-peer "
       "log-return spread", horizon="1d")  # fmt: skip
def rx_news_rev1(p, c):
    G = _graph(p, c)
    return -(c.lr - R.peer_mean(G, c.lr))


@alpha("rx_news_rev1_xsic", "B", "B8",
       "News co-mention graph without same-SIC2 peers (24m, <=3 tickers, top 10): minus the "
       "1-day own-minus-peer log-return spread", horizon="1d")  # fmt: skip
def rx_news_rev1_xsic(p, c):
    G = _graph_xsic(p, c)
    return -(c.lr - R.peer_mean(G, c.lr))


@alpha("rx_news_rev1_attn", "B", "B8",
       "News co-mention graph (24m, <=3 tickers, top 10): rank of minus the 1-day peer spread "
       "plus rank of the 21-day peer-minus-own attention gap (a slow leg to cut turnover)",
       horizon="1d-1w")  # fmt: skip
def rx_news_rev1_attn(p, c):
    a = rx_news_rev1(p, c)
    b = _attn_gap21(p, c)
    return ops.cs_rank(a, c.univ) + ops.cs_rank(b, c.univ)


@alpha("rx_news_peer1", "B", "B8",
       "News co-mention graph (24m, <=3 tickers, top 10): peers' mean 1-day log return "
       "(lead-lag propagation)", horizon="1d")  # fmt: skip
def rx_news_peer1(p, c):
    return R.peer_mean(_graph(p, c), c.lr)


def _attn_gap21(p, c):
    """Peers' mean log 21-day article count minus the name's own. Evaluated as
    rx_news_attn_gap21 (registry row kept); unregistered because its P&L is mostly the
    name's own attention (peer part adds nothing) and rx_news_rev1_attn carries it."""
    lc = np.log1p(ops.ts_sum(_counts(p, c), 21))
    return R.peer_mean(_graph(p, c), lc) - lc


@alpha("rx_news_peerrev21", "B", "B8",
       "News co-mention graph (24m, <=3 tickers, top 5): minus the peers' mean 21-day "
       "industry-relative log return (linked-firm reversal, not momentum)", horizon="1-4w")  # fmt: skip
def rx_news_peerrev21(p, c):
    return -R.peer_mean(_graph(p, c, k=5), ops.ts_sum(c.rel_lr, 21))


@alpha("rx_news_rev1_peerrev", "B", "B8",
       "News co-mention graph (24m, <=3 tickers): rank of minus the 1-day peer spread (top 10) "
       "plus rank of minus the peers' 21-day industry-relative return (top 5)",
       horizon="1d-1w")  # fmt: skip
def rx_news_rev1_peerrev(p, c):
    return ops.cs_rank(rx_news_rev1(p, c), c.univ) + ops.cs_rank(rx_news_peerrev21(p, c), c.univ)


# --------------------------------------------------------------------------- more variants


def _graph_pmi(p, c, k: int = 10):
    """12-month co-mention PMI (articles with <=5 tickers, pairs with >=2 articles)."""

    def f():
        e = B.edges(months=12, measure="pmi", max_tickers=5, min_n=2, nodes=set(p.ids))
        return R.from_edges(p, e, "news_m12_t5_pmi", k=k, max_age_days=45)

    return c.get(f"rx_news_graph_pmi_k{k}", f)


def _graph_tnic(p, c, k: int = 10):
    """Co-mention peers that are also TNIC-3 product-market peers."""

    def f():
        G = _graph(p, c, k=None)
        T3 = R.from_links(p, "tnic3", k=None)
        return B.topk_graph(B.intersect(G, T3), k, "news_m24_t3_tnic3")

    return c.get(f"rx_news_graph_tnic_k{k}", f)


@alpha("rx_news_rev1_pmi", "B", "B8",
       "News co-mention PMI graph (12m, <=5 tickers, >=2 articles, top 10): minus the 1-day "
       "own-minus-peer log-return spread", horizon="1d")  # fmt: skip
def rx_news_rev1_pmi(p, c):
    return -(c.lr - R.peer_mean(_graph_pmi(p, c), c.lr))


@alpha("rx_news_rev1_tnic", "B", "B8",
       "News co-mention peers that are also TNIC-3 peers (top 10): minus the 1-day "
       "own-minus-peer log-return spread", horizon="1d")  # fmt: skip
def rx_news_rev1_tnic(p, c):
    return -(c.lr - R.peer_mean(_graph_tnic(p, c), c.lr))


@alpha("rx_news_rev1_nonews", "B", "B8",
       "News co-mention graph (24m, <=3 tickers, top 10): minus the 1-day peer spread, only on "
       "sessions without an article naming the stock (moves without news revert)",
       horizon="1d")  # fmt: skip
def rx_news_rev1_nonews(p, c):
    return np.where(_counts(p, c) > 0, np.nan, rx_news_rev1(p, c))


@alpha("rx_news_rev1_ewm2", "B", "B8",
       "News co-mention graph (24m, <=3 tickers, top 10): minus the EWM (halflife 2) of the "
       "daily own-minus-peer log-return spread", horizon="1-3d")  # fmt: skip
def rx_news_rev1_ewm2(p, c):
    return ops.ewm(rx_news_rev1(p, c), 2)


@alpha("rx_news_peer1_big", "B", "B8",
       "News co-mention graph (24m, <=3 tickers, top 10): peers' mean 1-day return where it "
       "exceeds the name's 63-day volatility, zero otherwise (big peer moves propagate)",
       horizon="1d")  # fmt: skip
def rx_news_peer1_big(p, c):
    pm = rx_news_peer1(p, c)
    with np.errstate(invalid="ignore"):
        return np.where(np.abs(pm) > c.vol63, pm, np.where(np.isfinite(pm), 0.0, np.nan))


@alpha("rx_news_peerrev21_skip1", "B", "B8",
       "News co-mention graph (24m, <=3 tickers, top 3): minus the peers' mean log return over "
       "sessions t-20..t-1 (linked-firm reversal, skipping the last day)", horizon="1-4w")  # fmt: skip
def rx_news_peerrev21_skip1(p, c):
    return -R.peer_mean(_graph(p, c, k=3), ops.delay(ops.ts_sum(c.lr, 20), 1))
