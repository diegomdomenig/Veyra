from datetime import date, timedelta

import numpy as np
import polars as pl

from veyra.research import relations as R
from veyra.research.panel import Panel


def _panel(T=60, N=6) -> Panel:
    d0 = np.datetime64("2015-01-02")
    dates = d0 + np.arange(T)
    member = np.ones((T, N), dtype=bool)
    member[:, 5] = False  # never a member: edges to it must be dropped
    formation = np.zeros(T, dtype=bool)
    formation[[0, 30]] = True
    z = np.zeros((T, N))
    return Panel(
        dates=dates, ids=[f"S{i}" for i in range(N)], ret=z.copy(), logp=z.copy(), dv=z + 1,
        suspect=np.zeros((T, N), bool), member=member, primary=member.copy(),
        sic2=np.full((T, N), 10, np.int16), cik=[None] * N, formation=formation,
    )  # fmt: skip


def test_from_edges_point_in_time_and_members():
    p = _panel()
    d = lambda i: date(2015, 1, 2) + timedelta(days=i)  # noqa: E731
    e = pl.DataFrame({
        "src_id": ["S0", "S0", "S0", "S1", "S0"],
        "dst_id": ["S1", "S2", "S5", "S0", "S3"],
        "weight": [1.0, 2.0, 5.0, 1.0, 1.0],
        "period": [d(0), d(0), d(0), d(0), d(20)],
        "known": [d(10), d(10), d(10), d(10), d(40)],
    })  # fmt: skip
    g = R.from_edges(p, e, "t", k=None, max_age_days=1000)
    deg = g.degree(p.T)
    assert deg[:10].sum() == 0  # nothing known before session 10
    assert deg[10, 0] == 2 and deg[10, 1] == 1  # S5 is not a member
    assert deg[40, 0] == 1 and deg[40, 1] == 0  # the newer period replaces the old one
    stale = R.from_edges(p, e, "t", k=None, max_age_days=5)
    assert stale.degree(p.T)[20].sum() == 0  # period known at 10 is stale by 20 (> 5 days)
    top1 = R.from_edges(p, e, "t", k=1, max_age_days=1000)
    assert top1.degree(p.T)[10, 0] == 1


def test_peer_mean_skips_missing_peers():
    seg = R.Segment(0, 3, np.array([0, 0, 1]), np.array([1, 2, 0]), np.array([1.0, 3.0, 1.0]))
    g = R.Graph("t", 4, [seg])
    X = np.array([[1.0, 2.0, 4.0, 0.0], [1.0, np.nan, 4.0, 0.0], [np.nan, np.nan, np.nan, 0.0]])
    m = R.peer_mean(g, X)
    assert m[0, 0] == (2 * 1 + 4 * 3) / 4 and m[0, 1] == 1.0
    assert m[1, 0] == 4.0  # the NaN peer is skipped and the weights re-normalised
    assert np.isnan(m[2, 0]) and np.isnan(m[0, 2])  # no data / no peers


def test_symmetric_and_transpose():
    seg = R.Segment(0, 2, np.array([0]), np.array([1]), np.array([2.0]))
    g = R.Graph("t", 3, [seg])
    gt = g.transpose()
    assert gt.segments[0].src.tolist() == [1] and gt.segments[0].dst.tolist() == [0]
    gs = g.symmetric()
    assert sorted(zip(gs.segments[0].src.tolist(), gs.segments[0].dst.tolist(), strict=True)) == [
        (0, 1),
        (1, 0),
    ]


def test_ou_sscore_on_mean_reverting_series():
    rng = np.random.default_rng(0)
    T = 400
    x = np.zeros(T)
    for t in range(1, T):
        x[t] = 0.8 * x[t - 1] + rng.normal()
    resid = np.diff(x, prepend=0.0)[:, None]
    s, hl = R.ou_sscore(resid, window=120)
    ok = np.isfinite(s[150:, 0])
    assert ok.mean() > 0.9
    assert 1 < np.nanmedian(hl[150:, 0]) < 10  # true half-life ln2 / -ln 0.8 = 3.1


def test_topk_from_matrix():
    S = np.array([[1, 0.9, 0.1], [0.9, 1, 0.5], [0.1, 0.5, 1.0]])
    src, dst, w = R.topk_from_matrix(S, np.array([10, 11, 12]), k=1)
    assert dict(zip(src.tolist(), dst.tolist(), strict=True)) == {10: 11, 11: 10, 12: 11}


def test_from_edges_per_source_keeps_each_filers_latest():
    """Per-filing edges: S1's later filing must not wipe out S0's edges (full-snapshot mode
    would), and each source's edges age out on their own."""
    p = _panel()
    d = lambda i: date(2015, 1, 2) + timedelta(days=i)  # noqa: E731
    e = pl.DataFrame({
        "src_id": ["S0", "S0", "S1", "S0"],
        "dst_id": ["S1", "S2", "S0", "S3"],
        "weight": [1.0, 1.0, 1.0, 1.0],
        "period": [d(3), d(3), d(10), d(40)],
        "known": [d(3), d(3), d(10), d(40)],
    })  # fmt: skip
    full = R.from_edges(p, e, "f", k=None, max_age_days=1000).degree(p.T)
    assert full[20, 0] == 0  # the snapshot of day 10 holds S1 only
    g = R.from_edges(p, e, "s", k=None, max_age_days=1000, per_source=True, every_days=1)
    deg = g.degree(p.T)
    assert deg[2].sum() == 0 and deg[3, 0] == 2  # known from its filing day
    assert deg[20, 0] == 2 and deg[20, 1] == 1  # both filers' latest filings
    assert deg[45, 0] == 1  # S0's newer filing replaces its older one
    aged = R.from_edges(p, e, "a", k=None, max_age_days=20, per_source=True, every_days=1)
    assert aged.degree(p.T)[35, 1] == 0 and aged.degree(p.T)[25, 1] == 1  # S1 filed on day 10


def _g(row0, row1, edges, N=4, name="g"):
    src, dst, w = (np.array(c) for c in zip(*edges, strict=True))
    return R.Graph(name, N, [R.Segment(row0, row1, src, dst, w.astype(float))])


def _edges(G, row):
    for s in G.segments:
        if s.row0 <= row < s.row1:
            return {(a, b): w for a, b, w in zip(s.src.tolist(), s.dst.tolist(), s.w.tolist(),
                                                strict=True)}  # fmt: skip
    return {}


def test_graph_algebra():
    G = _g(0, 10, [(0, 1, 1.0), (0, 2, 3.0), (1, 2, 1.0)])
    H = _g(5, 15, [(0, 1, 2.0), (2, 3, 1.0)])
    U = R.union([G, H], "u")
    assert _edges(U, 2) == {(0, 1): 1.0, (0, 2): 3.0, (1, 2): 1.0}
    assert _edges(U, 7) == {(0, 1): 3.0, (0, 2): 3.0, (1, 2): 1.0, (2, 3): 1.0}
    assert _edges(U, 12) == {(0, 1): 2.0, (2, 3): 1.0}
    inter = R.intersect(G, H)
    assert _edges(inter, 2) == {} and _edges(inter, 7) == {(0, 1): 1.0}
    assert _edges(R.topk_graph(G, 1), 0) == {(0, 2): 3.0, (1, 2): 1.0}
    groups = np.array([[1, 1, 2, 2]] * 15)
    assert _edges(R.same_group(G, groups), 0) == {(0, 1): 1.0}
    assert _edges(R.same_group(G, groups, same=False), 0) == {(0, 2): 3.0, (1, 2): 1.0}


def test_knn_edges_and_scope():
    F = np.array([[0.0], [0.1], [1.0], [1.1], [5.0]])
    cols = np.array([10, 11, 12, 13, 14])
    src, dst, w = R.knn_edges(F, cols, k=1)
    nn = dict(zip(src.tolist(), dst.tolist(), strict=True))
    assert nn[10] == 11 and nn[12] == 13 and nn[14] == 13
    groups = np.array([1, 2, 1, 2, 1])
    src, dst, _ = R.knn_edges(F, cols, k=1, groups=groups, scope="in")
    assert dict(zip(src.tolist(), dst.tolist(), strict=True))[10] == 12
    valid = np.array([True, False, True, True, True])
    src, dst, _ = R.knn_edges(F, cols, k=1, valid=valid)
    assert 11 not in src.tolist() and dict(zip(src.tolist(), dst.tolist(), strict=True))[10] == 12
    assert (w > 0).all() and (w <= 1).all()


def test_event_window():
    ev = np.array([[0, 1, 0, 0, 1, 0]], float).T
    val = np.array([[5, 2, 7, 1, 3, 9]], float).T
    s, n = R.event_window(ev, val, 2)
    assert np.isnan(s[0, 0]) and s[1, 0] == 2 and s[2, 0] == 2 and np.isnan(s[3, 0])
    assert s[4, 0] == 3 and n[4, 0] == 1


def test_industry_share():
    rng = np.random.default_rng(1)
    g = np.repeat(np.arange(10), 20)[None, :].repeat(3, axis=0)
    m = np.ones_like(g, bool)
    ind = rng.normal(size=10)[g]  # constant within each industry
    assert R.industry_share(ind, g, m, range(3)) > 0.99
    assert R.industry_share(rng.normal(size=g.shape), g, m, range(3)) < 0.2


def test_the_largest_mover_of_an_article_is_not_drawn_by_lot():
    """LC11: moves are clipped at 5, so big movers tie; the unclipped move decides, then the
    lowest column, whatever the order of the article's rows."""
    from veyra.research.alphas.base import Ctx
    from veyra.research.alphas.r2 import links_comovement as L

    p = _panel()
    z = np.full(p.ret.shape, 1.0, dtype=np.float32)
    z[30, 1:5] = [6.0, -9.0, 9.0, -7.0]
    links = pl.DataFrame({"id": 1, "row": 30, "col": np.arange(5), "n": 5})
    for seed in range(5):
        c = Ctx(p)
        c._cache.update({"lc11_zD_raw": z, "lc11_nc1": np.zeros_like(z), "sic": z.astype(np.int64),
                         "lc11_links": links.sample(fraction=1.0, shuffle=True, seed=seed)})  # fmt: skip
        ev = L._passengers(c, "D")
        assert ev.select("row", "col", "zi", "zj").rows() == [(30, 0, 1.0, -5.0)]


def test_word_sample_of_the_competitor_graph_is_the_same_every_time(tmp_path, monkeypatch):
    from veyra.research.alphas.rx import _comp_build as B

    n = 4000
    (tmp_path / "year=2006").mkdir()
    pl.DataFrame({
        "accn": [f"a{i}" for i in range(n)] * 2, "section": ["1"] * n + ["1A"] * n,
        "text": ["the " + chr(97 + i % 26) * 5 + " and" for i in range(2 * n)],
    }).write_parquet(tmp_path / "year=2006" / "10-K.parquet")  # fmt: skip
    monkeypatch.setattr(B, "SECTIONS", tmp_path)
    got = [B.word_stats(years=(2006,), sample=50).sort("word") for _ in range(4)]
    assert all(g.equals(got[0]) for g in got)
