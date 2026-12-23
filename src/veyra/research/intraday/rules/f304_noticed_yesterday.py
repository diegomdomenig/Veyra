"""F304 (round 5; S-01, S-02): short in the opening auction what was noticed, or lifted by retail buyers, yesterday;
out in the closing auction; hedged with the name's sector ETF at its beta. Decided at 09:25.

Written before any result of this module was seen (2026-12-22). Seen by the pair on 2012-2017 only; the figures are gross bp.

S-01: the top 5% by articles, move and volume of yesterday, in the top third by share of retail prints (F4), whose whole
  tape was net bought yesterday, that rose against SPY, and whose short share of off-exchange volume, less what retail
  explains, was in the top third. Seen 22.8 (t 6.0), cost 4.8, with the hedge at beta 1. Forecast 12-20. Judged on
  2018-2021: at least 12, and at least 6 more than each of the two controls that decide: not up, and not net bought.
  If retail net bought and retail net sold earn the same, retail only marks the names and anybody's hurry will do.
S-02: ranks 1-1000, no news yesterday or since, a marked retail print in two thirds of yesterday's 78 bars. The residual
  return of the bars in which retail bought more than it sold is the bought part, that of the other bars the other part.
  The top 5% by bought part inside ranks 1-500 and 501-1000, over 140 bp, sold. No return was ever seen. Forecast 8-15
  against 0-3 in the control. Judged: at least 8, and at least 5 more than partners whose other part is as large, on the same
  total rise and the same volatility. If only the balance of the *following* bar carries it, retail chased the price and
  this is a plain reversal; if all signed flow does as well as retail's, retail is not the cause.

Retail marks and yesterday's trade signs are used only where they hold (``clean``)."""

import numpy as np

from . import Spec, Variant, extremes, partial, ratio
from . import _night5 as N5
from . import _r4night as N
from .f04_attention import attention, ranks

MOO = Spec(entry="moo")
FLOOR = 0.0140


def noticed(D, up=True, net=True, share=1, retail=0, top=2000, clean=True, wall=False, beta=True):
    """S-01. ``up`` / ``net`` False: the opposite of that condition, all else equal; ``share``: third of the short
    share (0: any); ``retail``: retail's own balance above (1) or below (-1) zero; ``wall``: in the top third
    of net buying and not up."""
    ok = D.top(2000)
    good, signed = (N5.trusted(D), N5.free(D)) if clean else (True, True)
    buy, sell, rb, rs = N5.total(D, "buy", "sell", "rbuy", "rsell")
    vol = N5.back(np.nansum(np.asarray(D.b.volume), axis=1))
    r = N5.back(D.after["ret"])
    r = r - r[:, [D.etf["SPY"]]]
    with np.errstate(invalid="ignore"):
        x = (extremes(attention(D), 0.05) == 1) & D.top(top) & signed
        x &= ranks(np.where(good, ratio(rb + rs, vol), np.nan), ok) > 2 / 3
        x &= (r > 0) if up else (r <= 0)
        if wall:
            x &= extremes(np.where(ok & signed, ratio(buy - sell, vol), np.nan), 1 / 3) == 1
        else:
            x &= (buy > sell) if net else (buy <= sell)
        if retail:
            x &= retail * (rb - rs) > 0
    if share:
        x &= N5.receipt(D, clean) == share
    return N5.sector_hedged(D, np.where(x, -1, 0), beta=beta)


def split(D, by="retail", shift=0, sold=False):
    """(D, N) yesterday's residual return from the open to the close made in the bars in which ``by`` (retail, or
    all signed flow) bought more than it sold (``sold``: sold more), and in the others. ``shift``: the
    balance of the bar before (-1) or after (1) instead of the bar's own."""
    key = f"_n5_split_{by}_{shift}_{sold}"
    if key not in D.__dict__:
        b, s = (
            np.asarray(D.flow[k], np.float32)
            for k in (("rbuy", "rsell") if by == "retail" else ("buy", "sell"))
        )
        mine, rest = np.zeros((D.D, D.N)), np.zeros((D.D, D.N))
        for k in range(78):
            r = np.nan_to_num(D.resid(D.ret(5 * k, 5 * k + 5)))
            i = k + shift
            with np.errstate(invalid="ignore"):
                m = (s[:, i] > b[:, i] if sold else b[:, i] > s[:, i]) if 0 <= i < 78 else False
            mine, rest = mine + np.where(m, r, 0), rest + np.where(m, 0, r)
        D.__dict__[key] = N5.back(mine), N5.back(rest)
    return D.__dict__[key]


def eligible(D, clean=True):
    """(D, N) S-02's names."""
    key = f"_n5_s02_{clean}"
    if key not in D.__dict__:
        n = sum(np.asarray(D.flow[k], np.float32) for k in ("rbuy", "rsell"))
        with np.errstate(invalid="ignore"):
            ok = N5.back((n > 0).mean(axis=1)) > 2 / 3
        ok &= D.top(1000) & ~N5.was(N.news(D, 390)) & ~N.news(D, -5)
        ok &= ~np.concatenate([[True], D.early[:-1]])[:, None]
        D.__dict__[key] = ok & N5.trusted(D) & N5.free(D) if clean else ok
    return D.__dict__[key]


def strongest(D, x, ok):
    """(D, N) the top 5% of ``x`` inside ranks 1-500 and 501-1000."""
    return sum(
        extremes(np.where(ok & D.top(hi, lo), x, np.nan), 0.05) == 1
        for lo, hi in ((0, 500), (500, 1000))
    ).astype(bool)


def lifted(D, by="retail", shift=0, clean=True, sold=False, other=False, pair=None):
    """S-02. ``other``: the top 5% by the other part instead. ``sold``: the mirror, falls made while retail sold,
    bought. ``pair``: the list's names with a partner (``list``) or the partners (``outside``): other part over the
    floor and larger than the bought part, log of the own part within 0.35, total rise within 150 bp, log
    volatility within 0.35, same half by size, each partner used once (gaps chosen on counts alone)."""
    ok, (mine, rest) = eligible(D, clean), split(D, by, shift, sold)
    y = -mine if sold else rest if other else mine
    with np.errstate(invalid="ignore"):
        a = strongest(D, y, ok) & (y > FLOOR)
        if pair:
            pool = ok & (rest > FLOOR) & (rest > mine) & ~a
            size = np.where(D.top(500), 0, 1)
            s, up = np.log(D.pre["sigma"]), mine + rest
            a, b = N5.match(
                a, pool,
                [(s, s, 0.35), (np.log(np.where(mine > 0, mine, np.nan)), np.log(np.where(rest > 0, rest, np.nan)), 0.35),
                 (up, up, 0.015)], size)  # fmt: skip
            a = a if pair == "list" else b
    return N5.sector_hedged(D, np.where(a, 1 if sold else -1, 0))


VARIANTS = [
    Variant("S-01", "main: noticed, net bought and up, short share high", noticed, MOO),
    Variant("S-01", "control: not up", partial(noticed, up=False), MOO),
    Variant("S-01", "control: not net bought", partial(noticed, net=False), MOO),
    Variant("S-01", "control: short share low", partial(noticed, share=-1), MOO),
    Variant("S-01", "retail itself net bought", partial(noticed, retail=1), MOO),
    Variant("S-01", "control: retail itself net sold", partial(noticed, retail=-1), MOO),
    Variant("S-01", "control: the wall, bought hard and not up", partial(noticed, wall=True, up=False, share=0), MOO),
    Variant("S-01", "ranks 1-1000", partial(noticed, top=1000), MOO),
    Variant("S-01", "all marks and signs used", partial(noticed, clean=False), MOO),
    Variant("S-01", "all marks and signs used, hedge at beta 1", partial(noticed, clean=False, beta=False), MOO),
    Variant("S-02", "main: rise made while retail bought", lifted, MOO),
    Variant("S-02", "with a partner", partial(lifted, pair="list"), MOO),
    Variant("S-02", "control: partners, as large a rise while retail did not buy", partial(lifted, pair="outside"), MOO),
    Variant("S-02", "control: top 5% by the other part, unmatched", partial(lifted, other=True), MOO),
    Variant("S-02", "control: retail's balance of the bar before", partial(lifted, shift=-1), MOO),
    Variant("S-02", "control: retail's balance of the bar after", partial(lifted, shift=1), MOO),
    Variant("S-02", "control: all signed flow", partial(lifted, by="all"), MOO),
    Variant("S-02", "mirror: fall made while retail sold, bought", partial(lifted, sold=True), MOO),
    Variant("S-02", "all marks and signs used", partial(lifted, clean=False), MOO),
]  # fmt: skip

DIFFS = [
    ("S-01 main: noticed, net bought and up, short share high", "S-01 control: not up"),
    ("S-01 main: noticed, net bought and up, short share high", "S-01 control: not net bought"),
    ("S-01 main: noticed, net bought and up, short share high", "S-01 control: short share low"),
    ("S-01 retail itself net bought", "S-01 control: retail itself net sold"),
    ("S-02 with a partner", "S-02 control: partners, as large a rise while retail did not buy"),
    ("S-02 main: rise made while retail bought", "S-02 control: top 5% by the other part, unmatched"),
    ("S-02 main: rise made while retail bought", "S-02 control: retail's balance of the bar after"),
    ("S-02 main: rise made while retail bought", "S-02 control: all signed flow"),
]  # fmt: skip
