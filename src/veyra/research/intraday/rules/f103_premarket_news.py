"""F103: pre-open news the pre-market did not trade is still being priced after the open."""

import numpy as np
import polars as pl

from . import Spec, Variant, at, partial
from . import _events as E

QUIET = 0.002  # pre-market dollars after the news over a normal day's


def drift(D, z=1.5, since=E.NIGHT, quiet=True, auction=False, top=2000, lo=0):
    """Names with a first story or an 8-K since 20:00 (minute ``since``), little pre-market volume
    after it and a residual gap beyond ``z``: with the gap at 09:45 if the first quarter hour
    agrees. ``auction``: at 09:25, from the last pre-market price."""
    e = D.events("story", "8-K").filter(pl.col("flag") | (pl.col("kind") == "8-K"))
    e = E.once(e.filter(pl.col("t").is_between(since, -5)))
    d, j, t = E.cols(e, "d", "j", "t")
    px, vol = (np.asarray(D.m.data[f][:, :, :65]) for f in ("ext_px", "ext_volume"))
    dv = np.nan_to_num(px[d, j] * vol[d, j])
    first = np.clip((t + 330) // 5, 0, 65)
    part = (
        np.where(np.arange(65)[None, :] >= first[:, None], dv, 0).sum(axis=1) / D.pre["adv"][d, j]
    )
    with np.errstate(invalid="ignore"):
        k = E.member(D, d, j, top, lo) & ((part < QUIET) == quiet)
        if auction:
            g = E.gap_seen(D, "SPY")[1][d, j]
            k &= np.abs(g) >= z
        else:
            g = (D.resid(D.opening("r_on", 15), "SPY") / D.pre["sig_on"])[d, j]
            k &= (np.abs(g) >= z) & (D.resid(D.ret(0, 15), "SPY")[d, j] * g > 0)
    return D.frame(d[k], j[k], -5 if auction else 15, np.sign(g[k]), z=g[k], part=part[k])


VARIANTS = [
    Variant("EV12", "main: confirmed at 09:45, to 10:30", drift, at(60)),
    Variant("EV12", "to 11:30", drift, at(120)),
    Variant("EV12", "to the close", drift, Spec()),
    Variant("EV12", "news after 08:30, to 10:30", partial(drift, since=-60), at(60)),
    Variant("EV12", "heavy pre-market (control), to 10:30", partial(drift, quiet=False), at(60)),
    Variant("EV12", "opening auction, to 10:30", partial(drift, auction=True),
            Spec(entry="moo", exit="minute", at=60)),
    Variant("EV12", "opening auction, to the close", partial(drift, auction=True), Spec(entry="moo")),
    Variant("EV12", "ranks 1-1000, to 10:30", partial(drift, top=1000), at(60)),
]  # fmt: skip
