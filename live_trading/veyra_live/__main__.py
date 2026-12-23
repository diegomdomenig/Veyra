"""Run it: ``python -m veyra_live <command>`` from ``live_trading/``.

``start``     what Windows' task scheduler calls every few minutes: starts ``watch`` without a window if there is a
              session and it is not running. The commands to register it are in ``supervise.py``
``watch``     the whole day: builds the norms, runs ``run`` as a program of its own, and starts it again if it ends early
              or hangs
``run``       today's session, from any time before the close, until after it; ends by itself.
              Without ``--orders`` it is the shadow mode: everything but the orders is real
``prepare``   in the evening: the norms of the next session, used if the morning's cannot be built, and the links and
              tables that are made from them; ends at about 22:30
``status``    account, positions and open orders, ours and the broker's
``kill``      cancel every order and refuse new ones; ``--flatten`` also closes every position
``adopt``     make our book follow the broker where it holds less than we think (closed by hand, by a
              merger, by ``kill --flatten``); lists what it cannot explain
``release``   undo ``kill``; refuses while the positions and our book differ
``report``    write a session's page again
``weights``   take over research's weights of the trades, once a quarter
``freeze-research``  a new copy of research's code and tables for the norms, if it gives the same as the one in use or
              with ``--accept``
"""

from __future__ import annotations

import argparse
import logging
from datetime import date

# the rest is imported where it is needed: ``start`` and ``watch`` must run when the engine does not load
from . import alerts, supervise
from .settings import secret

COMMANDS = "start", "watch", "run", "prepare", "status", "kill", "adopt", "release", "report", "weights", "freeze-research"


def main() -> None:
    p = argparse.ArgumentParser(prog="veyra_live", description=__doc__,
                                formatter_class=argparse.RawDescriptionHelpFormatter)  # fmt: skip
    p.add_argument("command", choices=COMMANDS)
    p.add_argument("--orders", action="store_true", help="start, watch, run: send orders to the paper account")
    p.add_argument("--flatten", action="store_true", help="kill: close every position too")
    p.add_argument("--accept", action="store_true", help="freeze-research: switch although the norms differ")
    p.add_argument("--session", type=date.fromisoformat, help="report: of this day")
    p.add_argument("--shadow", action="store_true", help="report: of the shadow journal")
    a = p.parse_args()
    logging.basicConfig(level=logging.INFO, format="%(asctime)s %(levelname)s %(message)s")
    logging.getLogger("httpx").setLevel(logging.WARNING)
    if a.command in ("start", "watch", "run", "prepare"):
        alerts.start(lambda: secret("NTFY_TOPIC"))
    try:
        code = _do(a)
    except Exception as e:  # nobody sees the window of these programs, if they have one at all
        alerts.alert(f"the program stops ({a.command}): {type(e).__name__}: {e}", critical=a.command != "report")
        raise
    raise SystemExit(code)


def _do(a: argparse.Namespace) -> int | None:
    if a.command == "start":
        return supervise.start(not a.orders)
    if a.command == "watch":
        return supervise.watch(not a.orders)
    if a.command == "prepare":
        return supervise.prepare()
    if a.command == "weights":
        from . import weights

        return print(weights.copy())
    if a.command == "freeze-research":
        from . import freeze

        return freeze.run(a.accept)
    if a.command in ("run", "report"):
        from . import run

        return run.run(not a.orders) if a.command == "run" else print(run.again(a.session, a.shadow))
    from . import hands

    return hands.kill(a.flatten) if a.command == "kill" else getattr(hands, a.command)()


if __name__ == "__main__":
    main()
