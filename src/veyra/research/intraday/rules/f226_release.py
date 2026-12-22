"""F226 (FT3, FT5, FT6, FT7, NE14, NE16, NE17): a results release read against the company's earlier ones: its own outlook,
the statements and rows it usually prints, last year's sentences, last year's receivables and stock.
Figures come from ``r4_ft_text.releases`` (patterns) and are compared in ``r4_release``. Decisions at 09:25 for
the opening auction, on releases filed since the previous close."""

import numpy as np
import polars as pl

from . import Spec, Variant, partial
from . import _events as E
from . import _r4f as R  # noqa: F401 - adds its events to each year
from ._more import A
from .f214_phrases import no_guidance

v, x, y, tag = (pl.col(c) for c in ("value", "x", "y", "tag"))
P = "patterns, not every range is found"


def night(kind, q, **kw):
    return A(kind, q=q, when="night", **kw)


def quarter(D, e, agree=False, flip=False):
    """The quarter's surprise (Benzinga's) and the event's side: opposite, or ``agree``."""
    f = E.once(D.events("release").filter(pl.col("side") != 0))
    s = np.zeros((D.D, D.N))
    ok = f["t"].to_numpy() <= -5
    s[f["d"].to_numpy()[ok], f["j"].to_numpy()[ok]] = f["side"].to_numpy()[ok]
    q = s[E.cols(e, "d", "j")] * e["side"].to_numpy()
    return q > 0 if agree else q < 0


def headline(D, e):
    return ~no_guidance(D, e)


def silent_other(D, e):
    return no_guidance(D, e) & quarter(D, e)


def unchanged(D, agree=False):
    """FT5's control: the year's range repeated unchanged: against the quarter's surprise."""
    e = E.once(D.events("~guide").filter((tag == "same") & (pl.col("t") <= -5)))
    f = E.once(D.events("release").filter((pl.col("side") != 0) & (pl.col("t") <= -5)))
    e = e.select("d", "j").join(f.select("d", "j", "side"), on=["d", "j"])
    d, j, s = E.cols(e, "d", "j", "side")
    k = E.member(D, d, j)
    return D.frame(d[k], j[k], -5, -s[k].astype(float))


def tones(D, col="x", lo=0.1, hi=0.9, z=0.25, middle=False, back=0):
    """FT7: outer tenths of the change of tone, the pre-market move agreeing. ``middle``: the move alone."""
    c = pl.col(col)
    q = c.is_between(0.4, 0.6) if middle else (c >= hi) | (c <= lo)
    e = D.events("~tone").filter(q & (pl.col("t") <= -5))
    e = E.once(e)
    d, j, p = E.cols(e, "d", "j", col)
    g = E.gap_seen(D)[1][d, j]
    with np.errstate(invalid="ignore"):
        s = np.nan_to_num(np.sign(g)) if middle else np.where(p > 0.5, 1.0, -1.0)
        k = E.member(D, d, j) & (g * s >= z)
    return D.frame(d[k], j[k], -5, s[k])


def sec(fn, **kw):
    from . import sector

    return sector(partial(fn, **kw))


MOO = Spec(entry="moo")


def S(n):
    return Spec(entry="moo", exit="close", days=n)


out, far, G = v.abs() > 1, x.abs() > 1, {"z": 0.25}
own = pl.col("flag") & v.is_not_null()
big = pl.coalesce(v, x).abs() >= 0.02
gone, added = (x >= 2) & v.is_between(0, 0.3) & (y <= 0.3), (x == 0) & y.is_between(0.05, 0.3)
mild = {"extra": lambda D, e: np.nan_to_num(e["z"].to_numpy(), nan=-9) >= -1}
up = {"extra": lambda D, e: np.nan_to_num(e["z"].to_numpy()) >= 1}
down = {"extra": lambda D, e: np.nan_to_num(e["z"].to_numpy()) <= -1}
three = tag.is_in(["cash_flow", "balance"])
VARIANTS = [
    Variant("FT3", "main: EPS outside the company's own range, gap agrees, open to close", night("~range", own & out, **G), MOO, P),
    Variant("FT3", "EPS inside the range (control), gap agrees, open to close", night("~range", own & ~out, **G), MOO, P),
    Variant("FT3", "sales outside the range, gap agrees, open to close", night("~range", far & (v.is_null() | (v * x > 0)), **G), MOO, P),
    Variant("FT3", "EPS and sales outside, same side, open to close", night("~range", own & out & far & (v * x > 0), **G), MOO, P),
    Variant("FT3", "EPS outside, next close", night("~range", own & out, **G), S(1), P),
    Variant("FT3", "EPS outside, ranks 501-2000, open to close", night("~range", own & out, lo=500, **G), MOO, P),
    Variant("FT3", "EPS outside, gap against it, open to close", night("~range", own & out, extra=lambda D, e: np.nan_to_num(e["z"].to_numpy()) * e["side"].to_numpy() <= -0.25), MOO, P),
    Variant("FT5", "main: year's range moved against the quarter's surprise, open to close", night("~guide", tag == "new", extra=quarter), MOO, P),
    Variant("FT5", "range repeated (control), against the quarter's surprise, open to close", sec(unchanged), MOO, P),
    Variant("FT5", "range moved with the quarter's surprise, open to close", night("~guide", tag == "new", extra=partial(quarter, agree=True)), MOO, P),
    Variant("FT5", "against the quarter, next close", night("~guide", tag == "new", extra=quarter), S(1), P),
    Variant("FT5", "against the quarter, sales outlook, open to close", night("~guide", (tag == "new") & v.is_null(), extra=quarter), MOO, P),
    Variant("NE14", "main: middle moved over 2%, no guidance story, 3 sessions", night("~guide", big, extra=no_guidance), S(3), P),
    Variant("NE14", "the same with a guidance story (control), 3 sessions", night("~guide", big, extra=headline), S(3), P),
    Variant("NE14", "no guidance story, open to close", night("~guide", big, extra=no_guidance), MOO, P),
    Variant("NE14", "with a guidance story (control), open to close", night("~guide", big, extra=headline), MOO, P),
    Variant("NE14", "no guidance story, ranks 1001-2000, 3 sessions", night("~guide", big, extra=no_guidance, lo=1000), S(3), P),
    Variant("NE14", "no guidance story, quarter points the other way, 3 sessions", night("~guide", big, extra=silent_other), S(3), P),
    Variant("FT6", "main: usual statement missing, short 3 sessions", night("~left", three), S(3)),
    Variant("FT6", "statement newly added (control), short 3 sessions", night("~left", tag.is_in(["+cash_flow", "+balance"])), S(3)),
    Variant("FT6", "cash flow missing, 3 sessions", night("~left", tag == "cash_flow"), S(3)),
    Variant("FT6", "statement missing, open to close", night("~left", three), MOO),
    Variant("FT6", "statement missing, gap up, 3 sessions", night("~left", three, extra=lambda D, e: np.nan_to_num(e["z"].to_numpy()) > 0), S(3)),
    Variant("FT7", "main: tone of new less dropped sentences, outer tenths, gap agrees, open to close", sec(tones), MOO),
    Variant("FT7", "gap alone, middling tone (control), open to close", sec(tones, middle=True), MOO),
    Variant("FT7", "outlook sentences, open to close", sec(tones, col="y"), MOO),
    Variant("FT7", "outer tenths, 3 sessions", sec(tones), S(3)),
    Variant("FT7", "outer tenths, gap against the tone, open to close", sec(tones, z=-99.0), MOO, "any gap"),
    Variant("NE16", "main: usual rows gone, gap not bad, short 3 sessions", night("~gone", gone, **mild), S(3)),
    Variant("NE16", "only new rows (control), gap not bad, short 3 sessions", night("~gone", added, **mild), S(3)),
    Variant("NE16", "usual rows gone, open to close", night("~gone", gone, **mild), MOO),
    Variant("NE16", "outlook no longer mentioned, gap not bad, short 3 sessions", night("~left", tag == "look", **mild), S(3)),
    Variant("NE16", "usual rows gone, ranks 1001-2000, 3 sessions", night("~gone", gone, lo=1000, **mild), S(3)),
    Variant("NE17", "main: receivables and stock outgrow sales, top tenth, gap up, short to the close", night("~stock", x >= 0.9, **up), MOO),
    Variant("NE17", "last quarter's top tenth, not this one's (control), short to the close", night("~stock", (y >= 0.9) & (x < 0.9), **up), MOO),
    Variant("NE17", "top tenth, gap up, 5 sessions", night("~stock", x >= 0.9, **up), S(5)),
    Variant("NE17", "top tenth, any gap, short to the close", night("~stock", x >= 0.9), MOO),
    Variant("NE17", "bottom tenth, gap down, long to the close", night("~stock", x <= 0.1, go=1, **down), MOO),
]  # fmt: skip
