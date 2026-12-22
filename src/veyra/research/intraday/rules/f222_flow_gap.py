"""F222 (PF48): one-sided flow in the first half hour that has not moved the price met a patient seller; when
he is done the rest of the day belongs to the buyer. That small moves and news each helped was
seen in the round-3 table; the two together were not."""

import numpy as np

from . import Spec, Variant, partial, ratio, sector, sides
from . import _r4f as R


def patient(D, w=30, z=2.0, rvol=1.5, moved=False, news=True, who="cheap"):
    """After ``w`` minutes: signed flow beyond ``z`` of the name's history on ``rvol`` times normal volume, the
    residual since the open under half its normal size (``moved``: over half, with the flow)."""
    s = D.ofi_z(0, w)[1]
    m = ratio(D.resid(D.ret(0, w)), D.vol(0, w, resid=True))
    ok = R.cheap(D) if who == "cheap" else D.top(who)
    with np.errstate(invalid="ignore"):
        ok = ok & (np.abs(s) > z) & (D.rvol(0, w) > rvol)
        ok &= (m * np.sign(s) >= 0.5) if moved else (np.abs(m) < 0.5)
    x = np.where(ok, np.sign(s), 0)
    d, j = np.nonzero(np.nan_to_num(x))
    if news is not None:
        no = (D.news_count(d, j, None, w) > 0) != news
        x[d[no], j[no]] = 0
    return sides(D, x, w)


def P(**kw):
    return sector(partial(patient, **kw))


VARIANTS = [
    Variant("PF48", "main: flow, no move, news, close", P(), Spec()),
    Variant("PF48", "flow and a matching move, news (control)", P(moved=True), Spec()),
    Variant("PF48", "flow, no move, without news", P(news=False), Spec()),
    Variant("PF48", "flow of the first hour, at 10:30", P(w=60), Spec()),
    Variant("PF48", "ranks 1-300", P(who=300), Spec()),
    Variant("PF48", "ranks 1-2000", P(who=2000), Spec()),
]
