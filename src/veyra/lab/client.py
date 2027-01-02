"""``veyra lab ...``: the commands of the alpha lab. They read and write the lab's database
only, so they start in a fraction of a second; ``serve`` alone loads the research code (in its
workers)."""

from __future__ import annotations

import argparse
import json
import re
import sys
import time
from pathlib import Path

POLL = 0.25
RESTS = "paused until"  # how the state of a service begins that gives way to live trading


def add_parser(sub) -> None:
    p = sub.add_parser("lab", help="alpha lab: send ideas, read answers, search what was tested")
    s = p.add_subparsers(dest="action", required=True)

    def cmd(name, text, *flags):
        c = s.add_parser(name, help=text)
        if "author" in flags:
            c.add_argument("--author", default="unknown", help="who sends it")
        if "json" in flags:
            c.add_argument("--json", action="store_true", help="the answer as JSON")
        if "limit" in flags:
            c.add_argument("--limit", type=number, default=20)
        if "at" in flags:
            c.add_argument("--at", default="", choices=("close", "open"),
                           help="only those traded at this auction")  # fmt: skip
        return c

    c = cmd("serve", "run the service (one per PC) until 'veyra lab stop'")
    c.add_argument("--workers", type=int, default=3)
    c.add_argument("--always", action="store_true",
                   help="work on while live trading needs the PC (without it the lab rests then)")  # fmt: skip
    cmd("stop", "stop the service: running tests finish first")
    cmd("status", "the service, its workers and the queue")
    for name, what, text in (
        ("test", "file", "test an idea file (docs/lab/README.md)"),
        ("test-name", "alpha", "test an alpha of the library by name"),
    ):
        c = cmd(name, text, "author", "json")
        c.add_argument(what)
        c.add_argument("--wait", action="store_true", help="wait for the numbers and print them")
        c.add_argument("--wait-check", action="store_true",
                       help="wait for the look-ahead checks too")  # fmt: skip
        c.add_argument("--leak", action="store_true", help="run the look-ahead checks in any case")
        c.add_argument("--again", action="store_true", help="test again even if tested before")
    c = cmd("search", "find earlier ideas, of the lab and the library, by words", "json",
            "limit", "at")  # fmt: skip
    c.add_argument("words", nargs="+")
    c = cmd("show", "the answer of a test (12) or of everything in a job (j12)", "json")
    c.add_argument("id")
    c.add_argument("--code", action="store_true", help="print the idea file too")
    c = cmd("top", "the best tests by gross Sharpe", "json", "limit", "at")
    c.add_argument("--family", default="")
    c.add_argument("--data", default="", help="only ideas whose data contain this text")
    c = cmd("note", "add a note to a test", "author")
    c.add_argument("id", type=number)
    c.add_argument("text", nargs="+")
    cmd("count", "how many tests so far, and the luck bar", "json")
    cmd("pages", "the good tests day by day, for the Daily tab of the dashboard")
    c = cmd("holdout", "chosen tests on the sealed years 2024-2026: one look, which is logged")
    c.add_argument("tests", type=number, nargs="+")
    c.add_argument("--yes", action="store_true", help="the holdout is to be opened for this")
    c.add_argument("--approved", default="", metavar="TEXT",
                   help="by whom, and when or in which words (required, it goes into the log)")  # fmt: skip


def number(text: str) -> int:
    """A number of a test or job as typed; the database holds none of more digits."""
    if not re.fullmatch(r"[0-9]{1,18}", text):
        raise argparse.ArgumentTypeError(f"not a number: {text!r}")
    return int(text)


def run(args: argparse.Namespace) -> None:
    if args.action == "serve":
        return _serve(args.workers, args.always)
    from veyra.lab.store import Store

    st = Store()
    if args.action == "stop":
        _stop(st)
    elif args.action == "status":
        print(status(st))
    elif args.action in ("test", "test-name"):
        _send(st, args)
    elif args.action == "search":
        text = " ".join(args.words)
        found = st.search(text, args.limit, args.at)
        _list(found + st.search_library(text, args.limit, args.at), args.json)
    elif args.action == "top":
        _list(st.top(args.family, args.data, args.limit, args.at), args.json)
    elif args.action == "show":
        _show(st, args)
    elif args.action == "note":
        try:
            st.note(args.id, " ".join(args.text), args.author)
        except KeyError as e:
            sys.exit(e.args[0])
        print("noted")
    elif args.action == "holdout":
        _holdout(st, args)
    elif args.action == "pages":
        from veyra.lab import pages

        pages.main()
    elif args.action == "count":
        _count(st, args.json)


def _serve(workers: int, always: bool) -> None:
    import logging

    from veyra.lab import memory, service, store

    folder = store.lab_dir()
    folder.mkdir(parents=True, exist_ok=True)
    logging.basicConfig(
        level=logging.INFO, format="%(asctime)s %(message)s", force=True,
        handlers=[logging.StreamHandler(), service.Log(folder / "service.log")],
    )  # fmt: skip
    memory.give_way()
    try:
        service.Service(workers, always=always).run()
    except service.Busy as e:
        sys.exit(str(e))


def _stop(st) -> None:
    s = st.service()
    if not s or not s["alive"]:
        sys.exit("the service is not running")
    with st.write():
        st.db.execute("UPDATE service SET stop = 1")
    while (s := st.service())["alive"]:
        time.sleep(POLL)
    print("stopped")


def status(st) -> str:
    from veyra.lab.store import now

    s, c = st.service(), st.count()
    if not s or not s["alive"]:
        head = "service: not running (start it with: veyra lab serve)"
    else:
        head = f"service: {s['state']}, process {s['pid']}, {_ago(s['started'])}"
    done = st.db.execute("SELECT COUNT(*) FROM tests WHERE status = 'ok' AND created > ?", (now(600),))
    out = [head, f"queue: {c['queued']} jobs waiting, {c['running']} running, then the look-ahead checks of "
                 f"{c['checks']} alphas; {done.fetchone()[0]} alphas got their numbers in the last 10 minutes"]  # fmt: skip
    for w in st.rows("SELECT * FROM workers ORDER BY started") if s and s["alive"] else ():
        on = f" job {w['job']} {w['alpha'] or ''}" if w["job"] else ""
        out.append(f"worker {w['pid']}: {w['stage']} for {_ago(w['since'])}{on}; "
                   f"{w['done']} jobs done, {w['private_gb'] or 0:.1f} GB")  # fmt: skip
    return "\n".join(out)


def _ago(t: float) -> str:
    s = int(time.time() - t)
    return f"{s} s" if s < 120 else f"{s // 60} min" if s < 7200 else f"{s / 3600:.1f} h"


def _send(st, args) -> None:
    from veyra.lab.store import AHEAD

    kw = {"author": args.author, "leak": args.leak, "again": args.again}
    if args.action == "test":
        path = Path(args.file)
        try:
            code = path.read_text(encoding="utf-8-sig")
        except (OSError, UnicodeDecodeError) as e:
            sys.exit(f"cannot read {path}: {e}")
        job = st.submit(code, file=path.name, **kw)
    else:
        job = st.submit_name(args.alpha, **kw)
    s = st.service()
    if not s or not s["alive"]:
        _unanswered(f"job j{job} is queued, but the service is not running (veyra lab serve)")
    if not (args.wait or args.wait_check):
        rests = f" (the lab is {s['state']})" if s["state"].startswith(RESTS) else ""
        print(json.dumps({"job": job}) if args.json else f"queued: veyra lab show j{job}{rests}")
        return
    told = ""
    ahead = (*AHEAD, "to check", "checking") if args.wait_check else AHEAD
    while (j := st.job(job))["state"] in ahead:
        s = st.service()
        if not s["alive"]:
            _unanswered(f"the service stopped; the answer will be at: veyra lab show j{job}")
        if s["state"] != told and s["state"].startswith(RESTS):
            told = s["state"]
            print(f"the lab is {told}; the job waits (later: veyra lab show j{job})",
                  file=sys.stderr, flush=True)  # fmt: skip
        time.sleep(POLL)
    _print_job(st, j, args.json)
    if j["state"] in ("to check", "checking"):
        print(f"the look-ahead check follows: veyra lab show j{job}", file=sys.stderr)
    if j["state"] == "failed":
        sys.exit(1)


def _unanswered(text: str) -> None:
    """The job waits, no service runs: 2, where 1 says that the idea itself gave no result."""
    print(text, file=sys.stderr)
    sys.exit(2)


def _show(st, args) -> None:
    from veyra.lab.store import AHEAD

    kind, digits = re.fullmatch(r"([jJ#]?)([0-9]{0,18}).*", args.id, re.S).groups()
    if kind + digits != args.id or not digits:
        sys.exit(f"no test or job {args.id!r}: give a number (12) or a job (j12)")
    if kind in ("j", "J"):
        j = st.job(int(digits))
        if j is None:
            sys.exit(f"no job {args.id}")
        if j["state"] in AHEAD:
            waits = {"job": j["id"], "state": j["state"]}
            print(json.dumps(waits) if args.json else f"job {args.id} is {j['state']}")
            return
        _print_job(st, j, args.json)
        return
    t = st.test(int(digits))
    if t is None:
        sys.exit(f"no test {args.id}")
    _print([t], args.json)
    if args.code and not args.json:
        print(f"\n{t['code'] or 'an alpha of the library'}")


def _print_job(st, j: dict, as_json: bool) -> None:
    tests = [st.test(i) for i in j["tests"]]
    if not as_json:
        if not tests:
            print(f"FAILED: {j['error']}")
        for t in tests:
            if t["job"] != j["id"]:
                print(f"tested before: job j{t['job']}; not counted again")
    _print(tests, as_json)


def _print(tests: list[dict], as_json: bool) -> None:
    if as_json:
        print(json.dumps(tests))
        return
    from veyra.lab import answer

    print("\n\n".join(answer.text(t) for t in tests))


def _list(rows: list[dict], as_json: bool) -> None:
    if as_json:
        print(json.dumps(rows))
        return
    if not rows:
        print("nothing found")
    for r in rows:
        at = f" [{r['at']}]" if r["at"] else ""  # (none: the file could not be read)
        num = "" if r["sharpe"] is None else f"  Sharpe {r['sharpe']:.2f}"
        num += "" if r["t"] is None else f" (t {r['t']:.1f})"
        num += f", 2020-23 {late:.2f}" if (late := r.get("periods", {}).get("2020-23")) is not None else ""
        if r["id"]:
            who = f"  {r['verdict']}  [{r['author']}, {r['created'][:10]}]"
            print(f"#{r['id']} {r['name']}{at}{num}{who}")
        else:
            print(f"library: {r['name']}{at}{num}")
        about = r["error"] or r["thesis"]
        print(f"    {' '.join(about.split())[:150]}")


def _holdout(st, args) -> None:
    from veyra import config
    from veyra.lab import holdout

    tests = list(dict.fromkeys(args.tests))
    if bad := holdout.problems(st, tests):
        sys.exit("\n".join(bad))
    if not (args.yes and args.approved.strip()):
        names = ", ".join(f"#{i} {st.test(i)['name']}" for i in tests)
        sys.exit(f"this opens the sealed years 2024-2026 for {names}. Each look makes the next one "
                 f"worth less, and is written in {holdout.LOG.name}. Add --yes and --approved TEXT (by "
                 "whom, when) to go on.")  # fmt: skip
    if code := holdout.start(st, tests, args.approved, config.DATA_DIR / holdout.ROOT):
        sys.exit(code)


def _count(st, as_json: bool) -> None:
    from veyra.lab.answer import AT_LEAST

    c = st.count() | st.luck()
    n = max(c["ideas"] + c["library"], AT_LEAST)
    if as_json:
        print(json.dumps(c))
        return
    print(
        f"{c['tests']:,} tests stored, {c['failed']:,} of them failed; {c['queued']} jobs waiting"
    )
    print(f"{c['ideas']:,} distinct ideas gave a result: {c['close']:,} at the close and {c['open']:,} "
          f"at the open" + (f"; {c['library']:,} more of the library" if c["library"] else ""))  # fmt: skip
    print(f"luck bar: gross Sharpe {c['bar']:.2f} is what the best of {n:,} worthless ideas would show")
