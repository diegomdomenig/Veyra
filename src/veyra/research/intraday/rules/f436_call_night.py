"""F436 (round 6; EA-04, EA-05): what a results call leaves for the next morning, joined in the closing auction.

EA-04, story. A ten o'clock call leaves five hours to act on it, a two o'clock call one; what is not done today is finished at the next
opening. NE1 entered in the closing auction earned 9.1 at 4.3 to the next close (calls over two units; -3.6 where the call was over).
Rule: calls 10:00-15:00, first 45 minutes (30 for calls from 14:45) over one unit, and at 15:40 at least two thirds of that move
still there. Closing auction to the next opening auction. The dose (hours left after the call) is a column, reported in four bins.

EA-05, story. After the public call the company rings the analysts back, from an hour later until the evening; the note comes tomorrow, the best
clients hear the tone at three. So on this afternoon the signed flow knows something.
Rule: own call started 08:00-11:30, signed flow of 13:00-15:30 beyond one deviation of the name's own last 60 afternoons, not under Rule 201.
Join in the closing auction, out in the next opening auction.

Editor's choices. Next opening auction for both (practice critic: two auctions cost the same in all ranks, the 10:00 exit pays the
dearest spread); the next close is EA-04's variant, as the tested parent had it. All signed flow, not "without retail": the
fields that would take retail off correctly (``_flow_clean``) are not built, and the usual subtraction leans against retail by
arithmetic. Decision at 15:40: NYSE closing orders had to be in by 15:45.

Controls. EA-04: reporters whose call was over by the open, same rule. EA-05: reporters whose call was the evening before, same flow. For
both also matched on the day's move (columns ``k_m1``: last close to 13:00, ``k_m2``: 13:00-15:30, signed), or EV61 is found again.
Repair, after 2012-2017 had been seen (EA-04 main 2.0 at 4.3, control -3.9). The night didn't follow the call but the day: where the whole
day's move stood on the call's side it earned 14.7, where it stood against it -20.7, and nothing of the kind with calls that were over. That
is EA-01's finding (a call against the day leads nowhere), so the repair uses EA-01's test, and, as a second form, drops the call's own
sign and joins the day's move wherever the company spoke in the session.

Forecast EA-04 6 at 3, EA-05 5 at 3. Kills EA-04: under its cost or main less control under 5. Kills EA-05: morning less
evening callers under 3, matched.

Seen in 2012-2017 (nine variants priced, four of them the repair and its controls). EA-05 -0.9 at 4.2: dead. EA-04 as written 2.0 at 4.3: dead.
Repaired: the call confirms the day 14.5 at 4.7 (t 4.8; control -2.8); the day's move after a call in the session 13.2 at 4.1
(t 10.7, 6 of 6 years; control -0.9). A warning on the reason (column ``k_seen``, when the results came): the control is mostly
evening reporters (-5.9), but its morning reporters, whose call was over by the open too, earn 13.1 and 8.1. So it isn't the call
as such; the night goes on when the company's last word, release or call, came *today*. Only for results of the evening
before does the call decide: 11.6 with a call in the session, -5.9 without. This is a cut of EV61 (next open: 5.1).

Bar for 2018-2021, set after 2012-2017 had been seen. "The day's move after a call in the session" carries the decision: at least 7 gross,
at least 6 more than its control, ranks 1-1000 over their cost. "The call confirms the day": over 7 as well, reported beside it."""

import numpy as np

from . import Spec, Variant, partial, sector
from . import _calls6 as K
from . import _events as E

T = 370  # 15:40


def _day(D, d, j, s):
    """Columns: the day's move in two parts, in daily deviations, times ``s``."""
    a = E.move(D, d, j, np.full(d.size, -1), np.full(d.size, 210), unit="day")[1]
    b = E.move(D, d, j, np.full(d.size, 210), np.full(d.size, 360), unit="day")[1]
    return {"k_m1": s * a, "k_m2": s * b}


def late(D, who="call", z=1.0, held=2 / 3, day=""):
    """``day``: ``with`` only where the move from the last close to the call was one unit the same way (EA-01's test);
    ``follow`` drops the call's own move and follows that from the last close to 15:40, once over one daily deviation."""
    d, j, c = K.callers(D, who, 30, 330)
    t1 = np.where(c >= 315, c + 30, c + 45)
    r, u, _ = E.move(D, d, j, c, t1)
    now = E.move(D, d, j, c, np.full(d.size, T))[0]
    s = np.sign(r)
    with np.errstate(invalid="ignore"):
        k = E.member(D, d, j) & (np.abs(u) >= z) & (s * now >= held * np.abs(r))
    if day == "with":
        b = E.move(D, d, j, np.full(d.size, -1), c)[1]
        with np.errstate(invalid="ignore"):
            k &= s * b >= 1
    elif day == "follow":
        b = E.move(D, d, j, np.full(d.size, -1), np.full(d.size, T), unit="day")[1]
        s = np.sign(b)
        with np.errstate(invalid="ignore"):
            k = E.member(D, d, j) & (np.abs(b) >= 1)
    d, j, c, s = d[k], j[k], c[k], s[k]
    seen = K.first_seen(D, d, j)
    return D.frame(d, j, T, s, k_c=c, k_z=np.abs(u[k]), k_seen=seen, **_day(D, d, j, s))


def afternoon(D, who="morning", z=1.0):
    lo, hi = (-90, 120) if who == "morning" else (-7_000, -630)
    d, j, _ = K.held(D, lo, hi)
    f = D.ofi_z(210, 360)[1][d, j]
    with np.errstate(invalid="ignore"):
        k = E.member(D, d, j) & (np.abs(f) >= z) & ~D.locked(360)[d, j]
    d, j, f = d[k], j[k], f[k]
    s = np.sign(f)
    return D.frame(d, j, T, s, k_f=np.abs(f), k_retail=D.retail_ok[d, j], **_day(D, d, j, s))


def A(**kw):
    return sector(partial(late, **kw))


def B(**kw):
    return sector(partial(afternoon, **kw))


OPEN, NEXT = Spec(entry="moc", exit="open", days=1), Spec(entry="moc", exit="close", days=1)
VARIANTS = [
    Variant("EA-04", "main: the call's move joined in the closing auction, out at the next open", A(), OPEN),
    Variant("EA-04", "control: call already over, same rule", A(who="early"), OPEN),
    Variant("EA-04", "out at the next close", A(), NEXT),
    Variant("EA-04", "repair: the call confirms the day", A(day="with"), OPEN),
    Variant("EA-04", "repair, control: call already over", A(day="with", who="early"), OPEN),
    Variant("EA-04", "repair: the day's move after a call in the session", A(day="follow"), OPEN),
    Variant("EA-04", "repair, control: the day's move, call already over", A(day="follow", who="early"), OPEN),
    Variant("EA-05", "main: afternoon flow after a morning call, to the next open", B(), OPEN),
    Variant("EA-05", "control: afternoon flow after a call the evening before", B(who="evening"), OPEN),
]  # fmt: skip
DIFFS = [
    ("EA-04 repair: the call confirms the day", "EA-04 repair, control: call already over"),
    ("EA-04 repair: the day's move after a call in the session",
     "EA-04 repair, control: the day's move, call already over"),
    ("EA-04 main: the call's move joined in the closing auction, out at the next open",
     "EA-04 control: call already over, same rule"),
    ("EA-05 main: afternoon flow after a morning call, to the next open",
     "EA-05 control: afternoon flow after a call the evening before"),
]  # fmt: skip
