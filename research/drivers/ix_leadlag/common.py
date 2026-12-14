import numpy as np
from veyra.research.intraday import bars as B
from veyra.research.intraday.alphas import leadlag as L

def next_day(c):
    """(D, N) ETF-hedged log return over session d+1 (close d -> close d+1); NaN on the last session."""
    p, b = c.p, c.b
    rows = c.rows
    nr = np.minimum(rows + 1, p.T - 1)
    with np.errstate(invalid="ignore"):
        s = np.log1p(p.ret[nr][:, np.where(b.col >= 0, b.col, 0)])
    lc = L._logc(b)[np.arange(b.D), L._last_bucket(b)]
    e = np.full(lc.shape, np.nan); e[:-1] = lc[1:] - lc[:-1]
    lrs = np.where(c.etf_col >= 0, c.etf_col, 0)
    out = s - c.beta * e[:, lrs]
    out[-1] = np.nan
    out[:, c.etf_col < 0] = np.nan
    return out

def liq_rank(p):
    _, adv = L.C.daily_risk(p)
    return np.argsort(np.argsort(-np.where(p.member, np.nan_to_num(adv, nan=-1), -2), axis=1), axis=1)
