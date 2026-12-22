"""F129: the 10-Q or 10-K is taken to hold nothing new. A text that changed a lot and turned more negative is
priced over days (EV74), and so are results that appear first in the report (EV75). Text features
cover the companies of the old top 1000 well and the others in part."""

import polars as pl

from . import Variant
from . import _more as M
from ._more import A, to

own, both, neg, form = pl.col("value"), pl.col("x"), pl.col("y"), pl.col("tag")
new = (own >= 0.9) & (neg > 0)
S = {"go": -1}
main = A("+periodic", q=new, **S)
N = "word counts and likeness to the last report; no language model"
R = "filed XBRL surprises, assumed parsed when the first reaction is measured"
VARIANTS = [
    Variant("EV74", "main: most changed tenth of its own past and more negative, 5 sessions", main, to(5), N),
    Variant("EV74", "3 sessions", main, to(3), N),
    Variant("EV74", "10 sessions", main, to(10), N),
    Variant("EV74", "filed in the session", A("+periodic", q=new, when="day", **S), to(5), N),
    Variant("EV74", "nobody noticed: under half a sigma an hour later", A("+periodic", q=new, when="day", wait=60, calm=0.5, **S), to(5), N),
    Variant("EV74", "against all reports of the year before", A("+periodic", q=(both >= 0.9) & (neg > 0), **S), to(5), N),
    Variant("EV74", "10-K only", A("+periodic", q=new & (form == "10-K"), **S), to(5), N),
    Variant("EV74", "least changed tenth (control)", A("+periodic", q=own <= 0.1, **S), to(5), N),
    Variant("EV75", "main: no release, both surprises in the outer third, 3 sessions", A("+norelease", wait=15), to(3), R),
    Variant("EV75", "10 sessions", A("+norelease", wait=15), to(10), R),
    Variant("EV75", "same close", A("+norelease", wait=15), M.DAY, R),
    Variant("EV75", "signed by the first hour, 1 sigma, 3 sessions", A("+norelease", go="move", when="day", wait=60, z=1.0), to(3), R),
]  # fmt: skip
