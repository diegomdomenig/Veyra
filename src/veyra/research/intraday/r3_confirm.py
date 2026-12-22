"""The one-time check of round 3 on 2022-2023 (``python -m veyra.research.intraday.r3_confirm``).

``PLAN`` was fixed on 2012-2021 results and approved by the owner on 2026-12-22, before any
2022-2023 result of round 3 existed: nothing is added, changed or re-run with other settings after
the look. EV110 is there with two holding periods, both chosen beforehand, so it uses two looks;
neither replaces the other.
"""

from __future__ import annotations

import argparse
import importlib
import logging

from veyra.research.intraday import r3, r3_run

log = logging.getLogger(__name__)

# (rule module, thesis, variant)
PLAN = (
    ("f67_earnings_peers", "LL25", "evening reports, larger reporter"),
    ("f67_earnings_peers", "LL21", "opening auction, blind"),
    ("f138_insider_buys", "EV111", "open to close"),
    ("f138_insider_buys", "EV110", "same close"),
    ("f138_insider_buys", "EV110", "filed in the session, 3 sessions"),
    ("f142_rating_changes", "EV122", "ranks 1001-2000"),
    ("f05_loo", "TS27", "all 2000"),
    ("f04_attention", "FL26", "many retail prints"),
    ("f04_attention", "EV21", "gap over 1 unit, no fresh event, close"),
    ("f103_premarket_news", "EV12", "to the close"),
    ("f02_gap", "LL58", "daily z2.5 heavy auction, 10:30"),
    ("f124_guidance", "EV39", "overnight, open to next close"),
    ("f98_resting_bands", "LL77", "ranks 1-200"),
)

# The second batch: fixed on 2012-2021 results and approved by the owner on 2026-12-22, before any
# 2022-2023 result of these families existed. The same terms; ``PLAN`` is not run again.
PLAN_2 = (
    ("f159_hidden_index_trades", "FL95", "8 times normal, faded, 3 sessions"),
    ("f114_dividends", "EV34", "raises of 10%, first dividends, cuts; 3 sessions"),
    ("f144_which_calls", "EV129", "at hold or sell, short, 3 sessions"),
    ("f146_rating_peers", "EV130", "peers the same broker covers, 3 sessions"),
    ("f118_resting_after_event", "EV60", "any volume, followed to 10:00"),
)


def variant(module: str, thesis: str, name: str):
    """The one variant of a plan line (a main one is stored as "main: <name>")."""
    mod = importlib.import_module(f"veyra.research.intraday.rules.{module}")
    v = [v for v in mod.VARIANTS if v.thesis == thesis and v.name.removeprefix("main: ") == name]
    if len(v) != 1:
        raise LookupError(f"{module}: {len(v)} variants called {thesis} {name!r}")
    return v[0]


def confirm(modules: list[str]) -> None:
    """Run the second plan's variants of ``modules`` on 2022-2023 and log them."""
    for m in modules:
        use = [variant(*x) for x in PLAN_2 if x[0] == m]
        if not use:
            raise LookupError(f"{m} is not in the plan")
        fam = "F" + str(int(m[1:].split("_")[0]))
        unfilled: dict[str, int] = {}
        tr = r3_run.trades(m, "cf", variants=use, unfilled=unfilled)
        planned = frozenset((v.thesis, v.name) for v in use)
        for v in use:
            k = r3_run._key(v.fn)
            r = r3.run(tr[k], v.spec, "cf", f"{fam} {v.thesis} {v.name}", allow_cf=True)
            if k in unfilled:
                r.drops["limit not filled"] = r.drops.get("limit not filled", 0) + unfilled[k]
            log.info("%r", r)
            r3.log_result(r, fam, v.thesis, v.name, "one-time check", planned)


if __name__ == "__main__":
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("modules", nargs="*")
    a = p.parse_args()
    logging.basicConfig(level=logging.INFO, format="%(asctime)s %(levelname)s %(message)s")
    confirm(a.modules or list(dict.fromkeys(x[0] for x in PLAN_2)))
