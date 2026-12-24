"""``veyra lab ...``: the commands of the alpha lab. They read and write the lab's database
only, so they start in a fraction of a second; ``serve`` alone loads the research code (in its
workers)."""

from __future__ import annotations

import argparse
import json
import sys
import time
from pathlib import Path

POLL = 0.25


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
            c.add_argument("--limit", type=int, default=20)
        return c

    c = cmd("serve", "run the service (one per PC) until 'veyra lab stop'")
    c.add_argument("--workers", type=int, default=3)
    cmd("stop", "stop the service: running tests finish first")
    cmd("status", "the service, its workers and the queue")
    for name, what, text in (
        ("test", "file", "test an idea file (docs/lab/README.md)"),
        ("test-name", "alpha", "test an alpha of the library by name"),
    ):
        c = cmd(name, text, "author", "json")
        c.add_argument(what)
        c.add_argument("--wait", action="store_true", help="wait for the answer and print it")
        c.add_argument("--leak", action="store_true", help="run the look-ahead checks in any case")
        c.add_argument("--again", action="store_true", help="test again even if tested before")
    c = cmd("search", "find earlier ideas by words of thesis, name, data, notes, verdict", "json",
            "limit")  # fmt: skip
    c.add_argument("words", nargs="+")
    c = cmd("show", "the answer of a test (12) or of everything in a job (j12)", "json")
    c.add_argument("id")
    c.add_argument("--code", action="store_true", help="print the idea file too")
    c = cmd("top", "the best tests by gross Sharpe", "json", "limit")
    c.add_argument("--family", default="")
    c.add_argument("--data", default="", help="only ideas whose data contain this text")
    c = cmd("note", "add a note to a test", "author")
    c.add_argument("id", type=int)
    c.add_argument("text", nargs="+")
    cmd("count", "how many tests so far, and the luck bar", "json")


def run(args: argparse.Namespace) -> None:
    if args.action == "serve":
        return _serve(args.workers)
    from veyra.lab.store import Store

    st = Store()
    if args.action == "stop":
        _stop(st)
    elif args.action == "status":
        print(status(st))
    elif args.action in ("test", "test-name"):
        _send(st, args)
    elif args.action == "search":
        _list(st.search(" ".join(args.words), args.limit), args.json)
    elif args.action == "top":
        _list(st.top(args.family, args.data, args.limit), args.json)
    elif args.action == "show":
        _show(st, args)
    elif args.action == "note":
        try:
            st.note(args.id, " ".join(args.text), args.author)
        except KeyError as e:
            sys.exit(e.args[0])
        print("noted")
    elif args.action == "count":
        _count(st, args.json)


def _serve(workers: int) -> None:
    import logging

    from veyra.lab import service, store

    folder = store.lab_dir()
    folder.mkdir(parents=True, exist_ok=True)
    logging.basicConfig(
        level=logging.INFO, format="%(asctime)s %(message)s", force=True,
        handlers=[logging.StreamHandler(), logging.FileHandler(folder / "service.log")],
    )  # fmt: skip
    try:
        service.Service(workers).run()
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
    s, c = st.service(), st.count()
    if not s or not s["alive"]:
        head = "service: not running (start it with: veyra lab serve)"
    else:
        head = f"service: {s['state']}, process {s['pid']}, {_ago(s['started'])}"
    done = st.db.execute("SELECT COUNT(*) FROM jobs WHERE finished > ?", (time.time() - 600,))
    out = [head, f"queue: {c['queued']} waiting, {c['running']} running, "
                 f"{done.fetchone()[0]} finished in the last 10 minutes"]  # fmt: skip
    for w in st.rows("SELECT * FROM workers ORDER BY started") if s and s["alive"] else ():
        on = f" job {w['job']} {w['alpha'] or ''}" if w["job"] else ""
        out.append(f"worker {w['pid']}: {w['stage']} for {_ago(w['since'])}{on}; "
                   f"{w['done']} jobs done, {w['private_gb'] or 0:.1f} GB")  # fmt: skip
    return "\n".join(out)


def _ago(t: float) -> str:
    s = int(time.time() - t)
    return f"{s} s" if s < 120 else f"{s // 60} min" if s < 7200 else f"{s / 3600:.1f} h"


def _send(st, args) -> None:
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
        sys.exit(f"job j{job} is queued, but the service is not running (veyra lab serve)")
    if not args.wait:
        print(json.dumps({"job": job}) if args.json else f"queued: veyra lab show j{job}")
        return
    while (j := st.job(job))["state"] in ("queued", "running"):
        if not st.service()["alive"]:
            sys.exit(f"the service stopped; the answer will be at: veyra lab show j{job}")
        time.sleep(POLL)
    _print_job(st, j, args.json)
    if j["state"] == "failed":
        sys.exit(1)


def _show(st, args) -> None:
    if args.id.lower().startswith("j") and args.id[1:].isdigit():
        j = st.job(int(args.id[1:]))
        if j is None:
            sys.exit(f"no job {args.id}")
        if j["state"] in ("queued", "running"):
            print(f"job {args.id} is {j['state']}")
            return
        _print_job(st, j, args.json)
        return
    t = st.test(int(args.id.lstrip("#"))) if args.id.lstrip("#").isdigit() else None
    if t is None:
        sys.exit(f"no test {args.id}")
    _print([t], args.json)
    if args.code and not args.json:
        print(f"\n{t['code'] or 'an alpha of the library'}")


def _print_job(st, j: dict, as_json: bool) -> None:
    tests = [st.test(i) for i in j["tests"]]
    if not as_json:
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
        num = "" if r["sharpe"] is None else f"  Sharpe {r['sharpe']:.2f} (t {r['t'] or 0:.1f})"
        print(f"#{r['id']} {r['name']}{num}  {r['verdict']}  [{r['author']}, {r['created'][:10]}]")
        about = r["error"] or r["thesis"]
        print(f"    {' '.join(about.split())[:150]}")


def _count(st, as_json: bool) -> None:
    from veyra.lab.answer import luck_bar

    c = st.count()
    n = c["ideas"] + c["library"]
    c["bar"] = luck_bar(n, c["sessions"])
    c["bar_lab"] = luck_bar(c["ideas"], c["sessions"])
    if as_json:
        print(json.dumps(c))
        return
    print(
        f"{c['tests']:,} tests stored, {c['failed']:,} of them failed; {c['queued']} jobs waiting"
    )
    print(
        f"{c['ideas']:,} distinct ideas of the lab and {c['library']:,} of the library gave a result"
    )
    print(f"luck bar: gross Sharpe {c['bar']:.2f} is what the best of {n:,} worthless ideas would show "
          f"({c['bar_lab']:.2f} for the lab's own)")  # fmt: skip
