"""Rounds 5 and 6 on 2022-2023 (``python -m veyra.research.intraday.r6_confirm [module ...]``).

The owner opened these years for the trades of ``PLAN`` on 2026-12-23. The rules are the ones that 2018-2021 judged:
nothing in them was changed for the check, and the plan was committed before the first of these runs. Two lines are
marked in the report: CR-06 had been given up by a rule written beforehand and is there at the owner's wish; EV122 without its
shorts in fund names is a change found on 2012-2021, and the unchanged EV122 was looked at in 2022-2023 on 2026-12-22.

``MORE`` holds the round's other passes that need no input of their own. The owner's word of the same day is to run more, not
less, so they are looked at together with the twelve; they count as looks, and the report keeps the two lists apart.

A plan line is the beginning of a variant's label. Controls are run with their trade; they are no trades themselves.
"""

from __future__ import annotations

import gc
import json
import logging
import sys
import time

import polars as pl

from veyra.research.intraday import r3, r3_run, r5_run

log = logging.getLogger(__name__)
OUT = r5_run.R.ROOT.parent / "r6" / "checked"
YEARS = (2022, 2023)

PLAN: dict[str, tuple[str, ...]] = {
    "f454_last_word": ("LW-01",),
    "f301_limit": ("L-04 main", "L-04 control"),
    "f458_who_trades": ("ST-02",),
    "f460_noon_and_analysts": ("CR-01", "CR-06"),
    "f403_who_sells": ("SH-02",),
    "f450_morning_after_jump": ("LD-12",),
    "f451_quiet_filings": ("FI-13",),
    "f307_pay_tent": ("E-01",),
    "f463_small_public": ("RT-02",),
    "f462_waited_for_the_bell": ("RT-05",),
    "f303_night_list_twice": ("P5-01",),
    "f464_ratings_by_owner": ("EV122",),
}
MORE: dict[str, tuple[str, ...]] = {
    "f429_form_in_session": ("NW-01",),
    "f430_second_audience": ("FI-02",),
    "f431_pinned_targets": ("UD-02",),
    "f426_fair_open": ("UD-03", "BG-02"),
    "f452_first_hour": ("BG-03",),
    "f405_reopenings": ("FA-03",),
    "f407_jumps_sold": ("SH-10",),
    "f304_noticed_yesterday": ("S-01",),
    "f303_night_list_twice": ("S-03",),
    "f451_quiet_filings": ("FI-07",),
    "f410_moved_days": ("RG-02",),
    "f402_empty_news": ("FA-04",),
    "f404_locked_bid": ("PX-06",),
    "f449_after_the_fall": ("PF45",),
    "f447_both_sides": ("RG-01", "AF-09"),
    "f445_night_doors": ("CO-01",),
    "f439_last_half_hour": ("AF-03",),
    "f453_deepest_gaps": ("DG",),
}


def confirm(name: str) -> None:
    """Price the plan's variants of a module on 2022-2023, print them and write the ledger."""
    mod = r5_run._module(name)
    want = PLAN.get(name, ()) + MORE.get(name, ())
    use = [v for v in mod.VARIANTS if r5_run.label(v).startswith(want)]
    if not want or not use:
        raise LookupError(f"{name} is not in the plan")
    tr, unfilled = r5_run.signals(use, YEARS)
    if bad := r5_run.uncommitted():
        raise PermissionError(f"commit these first: {bad}")
    fam, kept = "F" + name[1:].split("_")[0], {}
    planned = frozenset((v.thesis, v.name) for v in use)
    OUT.mkdir(parents=True, exist_ok=True)
    rows = []
    for v in use:
        k, lab = r3_run._key(v.fn), r5_run.label(v)
        r = r3.run(tr[k], v.spec, "cf", f"{fam} {lab}", allow_cf=True)
        if unfilled[k]:
            r.drops["limit not filled"] = r.drops.get("limit not filled", 0) + unfilled[k]
        lag, ses = 2 * v.spec.days, r.sessions.astype("datetime64[D]")
        row = {"module": name, "variant": lab, "main": lab.startswith(PLAN.get(name, ("~",))), "drops": r.drops}
        if r.trades.height:
            row |= {"2022-23": r5_run.describe(r.trades, ses, lag, YEARS)}
            f = r3.re.sub("[^A-Za-z0-9_.-]+", "_", f"{name}__{lab}")
            r.trades.write_parquet(OUT / f"{f}.parquet")
            kept[lab] = (r.trades.select("session", "gross", "weight", "frac"), ses, lag)
        print(json.dumps(row, default=str), flush=True)
        r3.log_result(r, fam, v.thesis, v.name, "check of rounds 5 and 6", planned)
        rows.append(row)
        del r
    for a, b in getattr(mod, "DIFFS", ()):
        if a in kept and b in kept:
            (ta, ses, la), (tb, _, lb) = kept[a], kept[b]
            row = {"module": name, "variant": f"{a} LESS {b}", "2022-23": r5_run.difference(ta, tb, ses, max(la, lb))}
            print(json.dumps(row), flush=True)
            rows.append(row)
    with (OUT.parent / "checked.jsonl").open("a", encoding="utf-8") as h:
        for row in rows:
            h.write(json.dumps(row | {"at": time.strftime("%Y-%m-%d %H:%M")}, default=str) + "\n")
    del tr
    gc.collect()


if __name__ == "__main__":
    logging.basicConfig(level=logging.WARNING, format="%(asctime)s %(levelname)s %(message)s")
    pl.Config.set_tbl_rows(50)
    for m in sys.argv[1:] or [*PLAN, *(m for m in MORE if m not in PLAN)]:
        confirm(m)
