"""F5: limit-on-open orders away from a fair opening price, in names without news."""

import numpy as np

from . import MAD, Spec, Variant, partial


def _last_pre(D, start):
    """(D, N) last pre-market price by 09:25, from bucket ``start`` on."""
    x = D.m.ext_close
    out = np.full((D.D, D.N), np.nan)
    for k in range(start, 65):
        a = np.asarray(x[:, :, k], dtype=np.float64)
        out = np.where(np.isfinite(a), a, out)
    return out


def loo(D, k=2.0, fair="beta", bps=None, top=1000, sides=(1, -1), quiet=False):
    """At 09:25 rest a buy ``k`` overnight volatilities (or ``bps``) below, and a sell above, the
    fair opening price: the previous close moved by beta x SPY's pre-market change (``beta``),
    or the name's own last pre-market price from 09:00 on (``last``)."""
    last = _last_pre(D, 60)
    pc = D.pre["pc"]
    if fair == "beta":
        spy = D.etf["SPY"]
        with np.errstate(invalid="ignore"):
            mk = last[:, [spy]] / pc[:, [spy]] - 1
            f = pc * (1 + np.nan_to_num(D.pre["beta"], nan=1.0) * mk)
    else:
        f = last
    w = np.full(f.shape, bps / 1e4) if bps else k * D.pre["sig_on"]
    ok = D.pre["member"] & (D.pre["rank"] < top) & (D.pre["rank"] >= 0)
    ok &= np.isfinite(f) & np.isfinite(w) & (w > 0)
    if quiet:  # own pre-market volume under 1% of an average day
        v = np.nansum(np.asarray(D.m.ext_volume[:, :, :65]), axis=2) * pc
        with np.errstate(invalid="ignore", divide="ignore"):
            ok &= v / D.pre["adv"] < 0.01
    d, j = np.nonzero(ok)
    no = D.news_count(d, j, None, -5) == 0
    d, j = d[no], j[no]
    dd, jj = np.concatenate([d] * len(sides)), np.concatenate([j] * len(sides))
    sd = np.repeat(np.array(sides), d.size)
    lim = f[dd, jj] * (1 - sd * w[dd, jj])
    return D.frame(dd, jj, -5, sd, limit=lim, fair=f[dd, jj])


def sp(**kw):
    return Spec(**{"entry": "loo", "exit": "minute", "at": 60, **kw})


main = partial(loo, k=2 * MAD)
near = partial(loo, fair="last", bps=50)
VARIANTS = [
    Variant("TS27", "main: 2 units, 10:30", main, sp()),
    Variant("TS27", "exit 10:00", main, sp(at=30)),
    Variant("TS27", "exit close", main, Spec(entry="loo")),
    Variant("TS27", "1.5 units", partial(loo, k=1.5 * MAD), sp()),
    Variant("TS27", "3 units", partial(loo, k=3 * MAD), sp()),
    Variant("TS27", "quiet pre-market", partial(loo, k=2 * MAD, quiet=True), sp()),
    Variant("TS27", "all 2000", partial(loo, k=2 * MAD, top=2000), sp()),
    Variant("FL28", "main: 50 bp from the last price, 10:00", near, sp(at=30)),
    Variant("FL28", "exit 10:30", near, sp()),
    Variant("FL28", "exit close", near, Spec(entry="loo")),
    Variant("FL28", "30 bp", partial(loo, fair="last", bps=30), sp(at=30)),
    Variant("FL28", "80 bp", partial(loo, fair="last", bps=80), sp(at=30)),
    Variant("FL28", "all 2000", partial(loo, fair="last", bps=50, top=2000), sp(at=30)),
]
