"""F48: one of an industry's largest firms makes a sharp move of its own; smaller members that
have not moved follow."""

import numpy as np

from . import Spec, Variant, hold, partial, ratio, sector


def leaders(D, z, w, times, n=5, least=15, rest=120):
    """Moves of the ``n`` largest firms of an industry beyond ``z`` over ``w`` minutes (less beta x
    SPY), one per industry in ``rest`` minutes: d, j, t, move."""
    sic, cap = D.pre["sic2"], np.where(D.pre["member"], D.pre["mcap"], np.nan)
    big = np.zeros(sic.shape, bool)
    for d in range(D.D):
        o = np.lexsort((-np.nan_to_num(cap[d], nan=-1.0), sic[d]))
        o = o[(sic[d][o] >= 0) & np.isfinite(cap[d][o])]
        g = sic[d][o]
        first = np.searchsorted(g, g)
        size = np.searchsorted(g, g, side="right") - first
        big[d, o[(np.arange(o.size) - first < n) & (size >= least)]] = True
    free = np.zeros((D.D, int(sic.max()) + 1), np.int64)
    out = []
    for t in times:
        e = D.resid(D.ret(t - w, t), "SPY")
        s = ratio(e, D.vol(t - w, t, resid=True))
        with np.errstate(invalid="ignore"):
            d, j = np.nonzero(big & (np.abs(s) >= z))
        o = np.argsort(-np.abs(s[d, j]), kind="stable")
        for a, b in zip(d[o], j[o], strict=True):
            if free[a, sic[a, b]] <= t:
                free[a, sic[a, b]] = t + rest
                out.append((a, b, t, e[a, b]))
    x = np.array(out, float).reshape(-1, 4)
    return x[:, 0].astype(int), x[:, 1].astype(int), x[:, 2].astype(int), x[:, 3]


def followers(D, z=4.0, w=15, times=range(30, 331, 5), share=0.25, peers="sic", moved=False,
              lo=0, hi=2000):  # fmt: skip
    """The leader's industry (names under its median market value), or its text ``peers``, whose own
    residual move is under ``share`` of beta x the leader's. ``moved``: those that have moved
    more instead (the control)."""
    d, j, t, mv = leaders(D, z, w, times)
    if not d.size:
        return D.frame([], [], 0, [])
    if peers == "sic":
        sic, cap, mem = D.pre["sic2"], D.pre["mcap"], D.top(hi, lo)
        rows, cols = [], []
        for i in range(d.size):
            c = np.flatnonzero(mem[d[i]] & (sic[d[i]] == sic[d[i], j[i]]))
            c = c[cap[d[i], c] < np.nanmedian(cap[d[i], c])] if c.size else c
            rows.append(np.full(c.size, i))
            cols.append(c)
        r, o = np.concatenate(rows), np.concatenate(cols)
    else:
        r, o, _ = D.linked(d, j, peers, 10)
    b = D.pair_beta(d[r], o, j[r])
    own = np.empty(r.size)
    for q in np.unique(t):
        i = np.flatnonzero(t[r] == q)
        own[i] = D.resid(D.ret(q - w, q), "SPY")[d[r[i]], o[i]]
    want = b * mv[r]
    with np.errstate(invalid="ignore"):
        k = (b > 0) & np.isfinite(own)
        k &= (own * np.sign(want) >= share * np.abs(want)) if moved else (
            own * np.sign(want) < share * np.abs(want))  # fmt: skip
    r, o, want = r[k], o[k], want[k]
    return D.frame(d[r], o, t[r], np.sign(want), want=want * 1e4).unique(
        ["session", "security_id", "t"], keep="first", maintain_order=True)  # fmt: skip


main = sector(followers)
late = partial(followers, w=30, times=(370,))
NO = Spec(entry="moc", exit="open", days=1)
VARIANTS = [
    Variant("LL1", "main: z4, followers behind, 60 minutes", main, hold(60)),
    Variant("LL1", "15 minutes", main, hold(15)),
    Variant("LL1", "30 minutes", main, hold(30)),
    Variant("LL1", "120 minutes", main, hold(120)),
    Variant("LL1", "to the close", main, Spec()),
    Variant("LL1", "z3", sector(partial(followers, z=3.0)), hold(60)),
    Variant("LL1", "z6", sector(partial(followers, z=6.0)), hold(60)),
    Variant("LL1", "text peers", sector(partial(followers, peers="tnic3")), hold(60)),
    Variant("LL1", "followers that already moved", sector(partial(followers, moved=True)), hold(60),
            "the control: the same drift here means sector momentum, not catch-up"),
    Variant("LL20", "main: 15:10-15:40 shock, close to open", sector(late), NO),
    Variant("LL20", "to the next 10:00", sector(late), Spec(entry="moc", exit="minute", at=30, days=1)),
    Variant("LL20", "to the next close", sector(late), Spec(entry="moc", exit="close", days=1)),
    Variant("LL20", "z3", sector(partial(late, z=3.0)), NO),
    Variant("LL20", "text peers", sector(partial(late, peers="tnic3")), NO),
]  # fmt: skip
