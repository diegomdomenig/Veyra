"""F57: a sector ETF and a basket of its members pull each other back.

No holdings are stored: a basket is the sector's names among the 500 largest companies, by market
value (XLB ... XLY, SMH), or an equal weight of the names of its SIC codes (KRE, XBI, XOP, XRT, ITB)."""

import numpy as np

from . import Spec, Variant, hold, partial, ratio
from . import _cross as X

SPDR = ("XLB", "XLE", "XLF", "XLI", "XLK", "XLP", "XLU", "XLV", "XLY")
CODES = {"KRE": (6021, 6022, 6029, 6035, 6036), "XBI": (2836, 8731), "XOP": (1311, 1382, 2911),
         "XRT": ((5200, 5799), (5900, 5999)), "ITB": (1531, 2430, 5211)}  # fmt: skip
EQUAL = tuple(CODES)


def baskets(D):
    """ETF -> (weights (D, N), the basket's 5-minute returns (D, 78))."""
    if "_baskets" in D.__dict__:
        return D.__dict__["_baskets"]
    ok, cap = D.pre["member"], np.nan_to_num(D.pre["mcap"])
    cap = np.where(ok, cap, 0)
    big = cap >= np.maximum(-np.partition(-cap, 499, axis=1)[:, [499]], 1)
    w = {}
    for q in SPDR:
        w[q] = np.where(big & (D.sector == D.etf.get(q, -2)), cap, 0)
    w["SMH"] = np.where(X.sic_in(D, 3674) & ok, np.where(big, cap, 0), 0)
    for q, codes in CODES.items():
        w[q] = np.where(X.sic_in(D, *codes) & D.top(1500), 1.0, 0)
    w = {q: v for q, v in w.items() if q in D.etf}
    any_ = np.flatnonzero(sum((v > 0).any(axis=0) for v in w.values()))
    p = D.px[:, :, any_].astype(np.float64)
    first = np.concatenate([D.b.open[:, :1, any_].astype(np.float64), p[:, :-1]], axis=1)
    r = np.nan_to_num(np.clip(ratio(p, first) - 1, -0.1, 0.1))
    out = {}
    for q, v in w.items():
        v = v / np.maximum(v.sum(axis=1, keepdims=True), 1e-9)
        out[q] = v, np.einsum("dkn,dn->dk", r, v[:, any_])
    D.__dict__["_baskets"] = out
    return out


def window(D, h=3):
    """ETF -> returns over ``h`` buckets of the ETF, the basket and SPY, the slope on the basket,
    the gap and its usual size (from earlier sessions of the year)."""
    key = f"_basket_gap_{h}"
    if key in D.__dict__:
        return D.__dict__[key]
    spy, out = D.etf["SPY"], {}

    def back(col):
        p = X.fwd(D.px[:, :, [col]])[:, :, 0]
        r = np.full(p.shape, np.nan)
        r[:, h:] = p[:, h:] / p[:, :-h] - 1
        return r

    m = back(spy)
    for q, (_, r5) in baskets(D).items():
        c = np.cumsum(r5, axis=1)
        b = np.full(c.shape, np.nan)
        b[:, h:] = c[:, h:] - c[:, :-h]
        y = back(D.etf[q])
        beta, sd = X.roll_fit(y, b[:, :, None])
        out[q] = y, b, m, beta[:, 0], y - beta * b, sd[:, None]
    D.__dict__[key] = out
    return out


def pull(D, names=SPDR + EQUAL + ("SMH",), z=3.0, h=3, mover="basket", rest=30):
    """The gap over ``h`` buckets beyond ``z``: the ETF towards the basket, against SPY. ``mover``: only
    when the ``basket`` or the ``etf`` moved most (less beta x SPY); None: either."""
    out = []
    for q, (y, b, m, _, e, sd) in window(D, h).items():
        if q not in names:
            continue
        bs = np.nan_to_num(D.pre["beta"][:, [D.etf[q]]], nan=1.0)
        with np.errstate(invalid="ignore"):
            on = np.abs(e) >= z * sd
            from_basket = np.abs(b - bs * m) > np.abs(y - bs * m)
        if mover:
            on &= from_basket == (mover == "basket")
        d, k = np.nonzero(X.spaced(on, rest))
        out.append(X.etf(D, q, d, 5 * (k + 1), -np.sign(e[d, k]), beta=bs[d, 0]))
    return X.join(D, out)


def members(D, names=SPDR + EQUAL + ("SMH",), z=3.0, h=3, most=10):
    """The ETF moved, the basket did not: its ``most`` heaviest members that are behind it, the ETF's
    way, against the ETF."""
    out = []
    for q, (y, b, m, _, e, sd) in window(D, h).items():
        if q not in names:
            continue
        w = baskets(D)[q][0]
        bs = np.nan_to_num(D.pre["beta"][:, [D.etf[q]]], nan=1.0)
        with np.errstate(invalid="ignore"):
            on = (np.abs(e) >= z * sd) & (np.abs(b - bs * m) <= np.abs(y - bs * m))
        d, k = np.nonzero(X.spaced(on, 30))
        adv = np.where((w > 0) & D.pre["member"], np.nan_to_num(D.pre["adv"]), -1)
        for a, i in zip(d, k, strict=True):
            c = np.argsort(-adv[a], kind="stable")[:most]
            c = c[adv[a, c] > 0]
            r = ratio(D.px[a, i, c], D.px[a, i - h, c]) - 1
            s = np.sign(e[a, i])
            c = c[s * (y[a, i] - r) > 0]
            out.append(
                D.frame(
                    np.full(c.size, a), c, 5 * (i + 1), np.full(c.size, s), hedge=X.tag(c.size, q)
                )
            )
    return X.join(D, out)


def day_gap(D, t=270, z=2.5, legs="both", names=SPDR + EQUAL + ("SMH",), most=10):
    """The gap since the open at ``t`` beyond ``z`` of its last 60 sessions: the ETF towards the basket
    (weight 1) and its ``most`` most traded members (weight 1 together) the other way. ``legs``: ``both``, ``etf``
    (against SPY) or ``members`` (against SPY)."""
    d_, j_, w_ = [], [], []
    for q, (w, r5) in baskets(D).items():
        if q not in names:
            continue
        beta = window(D)[q][3]
        e = D.ret(0, t)[:, D.etf[q]] - beta * r5[:, : t // 5].sum(axis=1)
        s = X.zpast(e)
        with np.errstate(invalid="ignore"):
            d = np.flatnonzero(np.abs(s) >= z)
        if legs != "members":
            d_, j_, w_ = d_ + [d], j_ + [np.full(d.size, D.etf[q])], w_ + [-np.sign(s[d])]
        if legs != "etf":
            adv = np.where((w > 0) & D.pre["member"], np.nan_to_num(D.pre["adv"]), -1)
            for a in d:
                c = np.argsort(-adv[a], kind="stable")[:most]
                c = c[adv[a, c] > 0]
                d_, j_ = d_ + [np.full(c.size, a)], j_ + [c]
                w_.append(np.full(c.size, np.sign(s[a]) / max(c.size, 1)))
    if not d_:
        return X.none(D)
    return X.net(D, np.concatenate(d_), np.concatenate(j_), t, np.concatenate(w_))


N = {"hedge": None}
NOTE = "members and weights are estimated: no ETF holdings are stored"
VARIANTS = [
    Variant("LL65", "main: basket moved, ETF follows, 30 minutes", pull, hold(30), NOTE),
    Variant("LL65", "either side moved, ETF towards the basket", partial(pull, mover=None), hold(30)),
    Variant("LL65", "ETF moved, faded", partial(pull, mover="etf"), hold(30)),
    Variant("LL65", "equal-weighted ETFs", partial(pull, names=EQUAL, mover=None), hold(30)),
    Variant("LL65", "5-minute window, 15 minutes", partial(pull, h=1, mover=None), hold(15)),
    Variant("LL65", "ETF moved, members follow, 30 minutes", members, hold(30)),
    Variant("FL51", "main: 14:30, both legs, close", day_gap, Spec(**N), NOTE),
    Variant("FL51", "ETF only", partial(day_gap, legs="etf"), Spec()),
    Variant("FL51", "members only", partial(day_gap, legs="members"), Spec()),
    Variant("FL51", "11:00, both legs, close", partial(day_gap, t=90), Spec(**N)),
    Variant("FL51", "industry ETFs only", partial(day_gap, names=EQUAL + ("SMH",)), Spec(**N)),
    Variant("FL51", "14:30, both legs, next open", day_gap, Spec(exit="open", days=1, **N)),
]  # fmt: skip
