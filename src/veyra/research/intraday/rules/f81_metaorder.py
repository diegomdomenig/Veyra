"""F81: signed flow of one sign in most five-minute buckets of an hour is a large order being
worked; join it until the flow turns."""

import numpy as np
import polars as pl

from . import Spec, Variant, hold, partial


def worked(D, share=10, rvol=1.3, tail=1.645, small=False, lit=False, news=None, top=1000,
           times=range(60, 301, 15), stay=True):  # fmt: skip
    """Every quarter hour: at least ``share`` of the last 12 buckets signed one way, the hour's
    imbalance beyond ``tail`` deviations of its own 60 sessions (1.645: the 95th percentile),
    volume above normal and the price moving the same way. First signal per name and session,
    out when 30 minutes of flow turn (``exit_t``). ``small``: trade size not above its normal.
    ``lit``: flow without retail prints (the bucket signs only)."""
    f = {k: np.asarray(v) for k, v in D.flow.items()}
    e = f["buy"] - f["sell"]
    if lit:
        e = e - (f["rbuy"] - f["rsell"])
    e = np.nan_to_num(e)
    c = np.concatenate([np.zeros((D.D, 1, D.N)), np.cumsum(e, axis=1, dtype=np.float64)], axis=1)
    out, seen = [], np.zeros((D.D, D.N), bool)
    for t in times:
        k = t // 5
        up, dn = (e[:, k - 12 : k] > 0).sum(axis=1), (e[:, k - 12 : k] < 0).sum(axis=1)
        s = np.where(up >= share, 1, np.where(dn >= share, -1, 0))
        ok = (s != 0) & D.top(top) & ~seen & ~D.early[:, None]
        _, z = D.ofi_z(t - 60, t)
        with np.errstate(invalid="ignore"):
            ok &= (z * s > tail) & (D.rvol(t - 60, t) > rvol) & (D.ret(t - 60, t) * s > 0)
            if small:
                ok &= D.rvol(t - 60, t) <= 1.2 * D.rtrades(t - 60, t)
        d, j = np.nonzero(ok)
        if news is not None:
            has = D.news_count(d, j, None, t) > 0
            d, j = d[has == news], j[has == news]
        seen[d, j] = True
        if not d.size:
            continue
        sd, x = s[d, j], np.full(d.size, 390)
        for q in range(k + 1, 78):  # out at the first bucket end where 30 minutes of flow turned
            turn = (x == 390) & ((c[d, q, j] - c[d, max(q - 6, 0), j]) * sd < 0)
            x[turn] = 5 * q
        out.append(D.frame(d, j, t, sd, **({"exit_t": x} if stay else {}), z=z[d, j]))
    return pl.concat(out) if out else D.frame([], [], 0, [])


FLOW = Spec(exit="minute", at=390)
plain = partial(worked, stay=False)
VARIANTS = [
    Variant("TS67", "main: 10 of 12, out when the flow turns", worked, FLOW),
    Variant("TS67", "without retail prints", partial(worked, lit=True), FLOW),
    Variant("TS67", "8 of 12", partial(worked, share=8), FLOW),
    Variant("TS67", "trades not larger than normal", partial(worked, small=True), FLOW),
    Variant("TS67", "no news", partial(worked, news=False), FLOW),
    Variant("TS67", "90 minutes", plain, hold(90)),
    Variant("TS67", "to the close", plain, Spec()),
]
