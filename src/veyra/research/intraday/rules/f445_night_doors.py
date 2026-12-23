"""F445 (round 6; RG-03, CO-01, CO-05): the night list through earlier doors.

RG-03, the door at one o'clock. Story: whoever is impatient at 13:00 sells us what the night book would buy at 16:00 anyway; a
  reversal of 2-4 bp is bought at the difference between half a spread and an auction. Rule: at 13:00, ranks 1-500, no story or
  8-K since the previous close. Night side: with net retail buying since the open (over the volume) in the session's top or bottom
  tenth (marks that hold, no Rule 201), else with the 63-session overnight mean in its top or bottom 5%; none where the two
  disagree. Entry at the market 13:01-13:03 if PF23's score, in deviations of the session's names, is over 1.5 against that side.
  SPY at the overnight beta. Everybody is priced from 13:00 to the closing auction: that *is* the difference to the same name
  bought in the auction. It includes the names that leave the night list by 15:40, as both critics asked.
  Control: the same night side with the score within 0.5; the same stretch without a night side. The whole ticket to the next open
  is reported. Marginal cost: 1.3 for names that stay on the list, a full round trip (about 3) for those that leave; the share
  that leaves is counted at 15:40 outside this module.
  Forecast 2.5-3 for the main rule, 0 for the control within 0.5, 2 for the stretch alone. Dead if the difference is under its marginal cost
  (about 1.6), or not above both controls.

CO-01, the door before the lift. Story: some names are lifted (pressed) into every close by the same clients; the list should buy
  them before the lift. Rule: the seven-part score of 15:40, 5% tails of ranks 1-500. If side x L > 0.5 (L: mean return from 15:40
  to 16:00 over 20 sessions, sector-relative, in deviations) in at the market 15:41-15:43 instead of the closing auction; out in the
  opening auction. The late exit is dropped (both critics: night positions lose 2-6 bp by 10:00), and so is 15:30 (two thirds of
  the habit come after 15:45). Judged on the names that use the door only: early less auction, same names.
  Control: doors chosen by the L of another name of the sector; names with side x L < -0.5 (the early door should lose there).
  Forecast +1.1 gross at +0.3 of cost. Dead under 0.7, or if the random door does as well.

CO-05, one ticket for the lift and the night. Rule: ranks 1-500, 1.2 L + 1.65 N (N: 63-session overnight mean in deviations), both of
  one sign, the 15 largest sums a day; in at the market 15:41-15:43, out in the opening auction. Control: the same names from the
  closing auction (N alone); L of another name of the sector. Forecast 4.3 at 3.2. Dead under 0.8 over the same names from the auction.
  It is CO-01 on a subset of names, not a second discovery.

Written before any result of this module was seen (2026-12-23). Below: after the first pricing of 2012-2017.

First pricing (16 variants). RG-03 is dead as a door: 3.5 to the close, but the stretch without a night side makes 3.1, and only 36% of the
  names are still in the 10% tails at 15:40, so the extra cost is above 4, not 1.3-1.6. CO-05 is dead: another name's lift does as well.
  CO-01's door gains 2.0 (random door 0.3) and costs 2.2 more than the auction.
Repairs, one round, written before they were priced:
  CO-01: the door only where it is nearly free. Its price is half the quoted spread x 0.75 (effective in the last half hour) + the
    model's impact + fee - the auction's 1.2; at most 0.5 bp, all known the evening before. The cut follows from the cost, but was
    chosen after a table of the gain by *charged* extra cost had been seen (gain 1.6 up to 0.5 bp, random door 0.0). Forecast +1.4 at +0.1.
  RG-03 as a trade of its own: one entry cost for the return from 13:00 and for the night. The whole ticket was seen first
    (9.7 at 5.7). New are its two controls over the same hours. Alive if at least 3 above both.
Results of the repairs. RG-03's ticket 9.7 at 5.7 (t 7.7, every year 5.5 or more); stretch without a night side 5.6, night side without a
  stretch 1.4: 4.1 (t 3.1) and 8.3 above. Alive, as a trade of its own and not as a door. CO-01 where the door is nearly free: 0.7 above
  the auction (t 2.5) and 0.3 cheaper, half of the forecast; random door -0.3. Undecided.
Bar for 2018-2021, set after 2012-2017 had been seen. RG-03, the whole ticket: at least 7.5, and 3 above both of its controls over
  the same hours. CO-01: the door at least 1.2 above the auction with the random door under half of that; nearly free: at least 0.7 above, the
  random door under 0.3. NYSE moved its cut-off to 15:50 in April 2019, so the lift may start later there. CO-05: none, dead."""

import numpy as np

from . import Spec, Variant, extremes, partial, ratio
from . import _close6 as C
from . import _r4book as B
from . import _r4night as N
from . import _r4score as S
from ._r4night import NO

T = N.T  # 15:40
MO = Spec(exit="open", days=1)


def side13(D, t=210, what="both", top=500):
    """(D, N) the night side as far as it is known at ``t``: retail's tenth, the habit's 5%."""
    b, s = (
        np.asarray(D.flow[k][:, : t // 5]).sum(axis=1, dtype=np.float64) for k in ("rbuy", "rsell")
    )
    ok = D.top(top) & ~D.early[:, None]
    v = np.nansum(np.asarray(D.b.volume[:, : t // 5]), axis=1, dtype=np.float64)
    r = extremes(np.where(ok & D.retail_ok & ~D.locked(t), ratio(b - s, v), np.nan), 0.1).astype(
        int
    )
    h = extremes(np.where(ok, D.trailing("r_on", 63), np.nan), 0.05).astype(int)
    if what != "both":
        return r if what == "retail" else h
    return np.sign(r + h)


def early(D, t=210, what="both", how="against", z=1.5, top=500):
    """RG-03. ``how``: stretched ``against`` the night side, within 0.5 (``even``), or against the stretch in names
    without a night side (``alone``)."""
    s = S.score(D, t)
    use = D.top(top) & ~N.news(D, t) & ~D.early[:, None]
    with np.errstate(invalid="ignore"):
        s = s / np.nanstd(np.where(use, s, np.nan), axis=1, keepdims=True)
        x = side13(D, t, what, top)
        if how == "against":
            x = np.where(use & (s * x < -z), x, 0)
        elif how == "even":
            x = np.where(use & (np.abs(s) < 0.5), x, 0)
        else:
            x = np.where(use & (x == 0) & (np.abs(s) > z), -np.sign(s), 0)
    return N.put(D, x, t + 1, True)


def price(D):
    """(D, N) what the market at 15:41 costs more than the closing auction, as known the evening before."""
    impact = 0.5 * D.pre["sigma"] * np.sqrt(ratio(25_000.0, D.pre["adv"]))
    return 0.75 * C.spread(D) / 2 + impact + (0.2 - 1.2) / 1e4


def door(D, mode="lift", z=0.5, top=500, q=0.05, most=None):
    """CO-01: the list's names whose habit from 15:40 on goes with us (``lift``), against us (``press``), or with us
    by the habit of another name of the sector (``random``). ``most``: only where the door costs up to this more."""
    x = extremes(np.where(D.top(top), C.night_score(D), np.nan), q).astype(float)
    h = C.late(D)
    if mode == "random":
        h = B.shuffled(D, np.where(D.top(top), h, np.nan))
    with np.errstate(invalid="ignore"):
        use = (x * h < -z) if mode == "press" else (x * h > z)
        if most is not None:
            use &= price(D) <= most
    return N.put(D, np.where(use, x, 0), C.LAST, True)


def ticket(D, random=False, n=15, top=500):
    """CO-05: the ``n`` largest sums of the two habits, both of one sign."""
    a, b = (np.where(D.top(top), v, np.nan) for v in (C.late(D), C.night_habit(D)))
    if random:
        a = B.shuffled(D, a)
    with np.errstate(invalid="ignore"):
        s = np.where(a * b > 0, 1.2 * a + 1.65 * b, np.nan)
    v = np.where(np.isfinite(s), np.abs(s), -np.inf)
    o = np.argsort(-v, axis=1, kind="stable")[:, :n]
    k = np.zeros(s.shape, bool)
    np.put_along_axis(k, o, np.isfinite(np.take_along_axis(v, o, axis=1)), axis=1)
    return N.put(D, np.where(k, np.sign(s), 0), C.LAST, True)


DAY = Spec()
FREE = 0.5e-4
VARIANTS = [
    Variant("RG-03", "main: night side and stretched against it, 13:00 to the close", early, DAY),
    Variant("RG-03", "control: same night side, not stretched", partial(early, how="even"), DAY),
    Variant("RG-03", "control: same stretch, no night side", partial(early, how="alone"), DAY),
    Variant("RG-03", "the whole ticket, 13:00 to the next open", early, MO),
    Variant("RG-03", "at 14:30", partial(early, t=300), DAY),
    Variant("RG-03", "retail's side only", partial(early, what="retail"), DAY),
    Variant("RG-03", "the habit's side only", partial(early, what="habit"), DAY),
    Variant("CO-01", "main: the lift is with us, 15:41 to the open", door, MO),
    Variant("CO-01", "control: the same names from the closing auction", door, NO),
    Variant("CO-01", "control: door by another name's habit, 15:41", partial(door, mode="random"), MO),
    Variant("CO-01", "control: those names from the closing auction", partial(door, mode="random"), NO),
    Variant("CO-01", "the habit is against us, 15:41", partial(door, mode="press"), MO),
    Variant("CO-01", "the habit is against us, closing auction", partial(door, mode="press"), NO),
    Variant("CO-01", "repair: the lift is with us, door nearly free, 15:41", partial(door, most=FREE), MO),
    Variant("CO-01", "control: door nearly free, closing auction", partial(door, most=FREE), NO),
    Variant("CO-01", "control: another name's habit, door nearly free, 15:41", partial(door, mode="random", most=FREE), MO),
    Variant("CO-01", "control: another name's habit, door nearly free, closing auction", partial(door, mode="random", most=FREE), NO),
    Variant("RG-03", "control: whole ticket, not stretched", partial(early, how="even"), MO),
    Variant("RG-03", "control: whole ticket, no night side", partial(early, how="alone"), MO),
    Variant("CO-05", "main: lift and night habit, 15 a day, 15:41 to the open", ticket, MO),
    Variant("CO-05", "control: the same names from the closing auction", ticket, NO),
    Variant("CO-05", "control: another name's lift, 15:41 to the open", partial(ticket, random=True), MO),
]  # fmt: skip

DIFFS = [
    ("CO-01 repair: the lift is with us, door nearly free, 15:41", "CO-01 control: door nearly free, closing auction"),
    ("CO-01 control: another name's habit, door nearly free, 15:41", "CO-01 control: another name's habit, door nearly free, closing auction"),
    ("RG-03 the whole ticket, 13:00 to the next open", "RG-03 control: whole ticket, not stretched"),
    ("RG-03 the whole ticket, 13:00 to the next open", "RG-03 control: whole ticket, no night side"),
    ("RG-03 main: night side and stretched against it, 13:00 to the close", "RG-03 control: same night side, not stretched"),
    ("RG-03 main: night side and stretched against it, 13:00 to the close", "RG-03 control: same stretch, no night side"),
    ("CO-01 main: the lift is with us, 15:41 to the open", "CO-01 control: the same names from the closing auction"),
    ("CO-01 control: door by another name's habit, 15:41", "CO-01 control: those names from the closing auction"),
    ("CO-01 the habit is against us, 15:41", "CO-01 the habit is against us, closing auction"),
    ("CO-05 main: lift and night habit, 15 a day, 15:41 to the open", "CO-05 control: the same names from the closing auction"),
    ("CO-05 main: lift and night habit, 15 a day, 15:41 to the open", "CO-05 control: another name's lift, 15:41 to the open"),
]  # fmt: skip
