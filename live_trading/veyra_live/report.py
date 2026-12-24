"""What the owner reads: before the open whether all is there (``ready``), after the close a page about the session, from
the journal. Neither holds headlines, keys or account numbers."""

from __future__ import annotations

import json
from collections import Counter
from datetime import date, datetime
from pathlib import Path

from .broker import Account
from .journal import CROSS, STOCK, Journal
from .settings import NY

TODAY = {  # what the norms' notes say about today's names
    "splits_today": "split today", "unclear_splits_today": "unclear split today, not traded",
    "spinoffs_today": "spinoff today, not traded", "large_dividends_today": "large dividend today",
}  # fmt: skip
LISTS = {"spinoff_list": "the list of spinoffs", "sec_list": "the SEC's list of companies"}
MOST = 12  # names in one line
STALE = 120  # days after which the frozen research is called old: its share counts end with it


def _some(names: list[str]) -> str:
    return ", ".join(names[:MOST]) + (f" and {len(names) - MOST} more" if len(names) > MOST else "")


def changes(notes: dict, before: dict) -> list[str]:
    """What the build of the norms noted and a person should know: today's events, what is missing, and which names
    cannot be traded any more, or again, since the session ``before``."""
    out = [f"{what}: {_some(sorted(notes[k]))}" for k, what in TODAY.items() if notes.get(k)]
    out += [f"{what}: {notes[k]}" for k, what in LISTS.items() if k in notes]
    if x := notes.get("etfs_missing"):
        out.append(f"ETFs missing, no trade needs them: {_some(x)}")
    if x := notes.get("closed_unplanned"):
        out.append(f"the exchange was closed on {_some([d for d in x if d not in before.get('closed_unplanned', [])] or x)}")
    now_, then = notes.get("unusable", {}), before.get("unusable", {})
    if before:
        new = [f"{s} ({why})" for s, why in sorted(now_.items()) if s not in then]
        if new:
            out.append(f"not tradable since today: {_some(new)}")
        if back := sorted(s for s in then if s not in now_):
            out.append(f"tradable again, or no member any more: {_some(back)}")
        if x := sorted(set(notes.get("renamed", {})) - set(before.get("renamed", {}))):
            out.append(f"new ticker: {_some([f'{s} is {notes["renamed"][s]}' for s in x])}")
    elif now_:
        out.append(f"{len(now_)} names are not tradable (nothing to compare with)")
    return out


def norms_line(notes: dict, names: int, fresh: bool, session: date) -> str:
    at = datetime.fromisoformat(notes["built_at"]).astimezone(NY) if notes.get("built_at") else None
    when = "this morning" if fresh else "ON AN EARLIER DAY: overnight splits are not in them"
    out = f"{names} names, norms built {when}" + (f" at {at:%H:%M}" if at and fresh else f" ({at:%Y-%m-%d %H:%M})" if at else "")
    try:
        frozen = datetime.strptime(Path(notes["research"]).name, "%Y%m%d-%H%M%S").date()
    except (KeyError, ValueError):
        return f"{out}, with research as it is now, not frozen"
    old = (session - frozen).days
    return out + (f"; research was frozen {old} days ago: freeze-research" if old > STALE else "")


def ready(session: date, shadow: bool, missing: list[str], remarks: list[str]) -> str:
    head = f"{session} {'shadow' if shadow else 'paper'}: "
    head += "NOT READY\n" + "\n".join(f"MISSING {x}" for x in missing) if missing else "ready"
    return "\n".join([head, *(f"- {x}" for x in remarks)])


def _ny(s: str | None) -> str:
    return f"{datetime.fromisoformat(s).astimezone(NY):%H:%M:%S}" if s else ""


def _table(head: list[str], rows: list[list]) -> list[str]:
    if not rows:
        return ["None.", ""]
    out = ["| " + " | ".join(head) + " |", "|" + "---|" * len(head)]
    return [*out, *("| " + " | ".join("" if c is None else str(c) for c in r) + " |" for r in rows), ""]


def text(j: Journal, session: date, held: dict[str, int] | None, account: Account | None) -> str:
    day = session.isoformat()
    ds = j._all("select * from decisions where session=? order by made_at, id", day)
    os = j.orders(session)
    got = {r["decision"] for r in j._all(
        "select distinct l.decision from orders o join parts p on p.order_id=o.id join lots l on l.id=p.lot"
        " where o.session=? and o.purpose in (?, ?) and o.side=l.side and o.filled>0",
        day, STOCK, CROSS)}  # fmt: skip
    since = datetime(session.year, session.month, session.day, tzinfo=NY)
    logs = [r for r in j._all("select * from log where level='alert' order by at")
            if datetime.fromisoformat(r["at"]) >= since]  # fmt: skip
    book, real = j.book(), held or {}
    diff = {s: (book.get(s, 0), real.get(s, 0)) for s in {*book, *real} if book.get(s, 0) != real.get(s, 0)}
    agree = "unknown, the broker did not answer" if held is None else f"no: {diff}" if diff else "yes"
    due = [x for x in j.lots() if x.left and x.exit_session <= session]
    out = [f"# {day}", ""]
    out += [f"- Positions agree with our book: **{agree}**"]
    out += [f"- Positions that should be closed and are not: **{len(due) or 'none'}**"]
    out += [f"- Decisions: {dict(Counter(d['status'] for d in ds))}; orders: "
            f"{dict(Counter(o['status'] for o in os))}; alerts: {len(logs)}"]  # fmt: skip
    if why := Counter(d["why"] for d in ds if d["status"] != "traded"):
        out += ["- Not traded: " + "; ".join(f"{n} × {x}" for x, n in why.most_common())]
    if account:
        out += [f"- Account: ${account.equity:,.2f}, ${account.equity - account.last_equity:+,.2f} today"]
    if (x := _result(os)) is not None:
        out += [f"- Result of today's fills, without costs: ${x:+,.2f}"]
    out += ["", "## Decisions", ""]
    out += _table(["time", "trade", "stock", "side", "minute", "status", "why", "source", "seen after"], [
        [_ny(d["made_at"]), d["trade"], d["symbol"], d["side"], d["t"], d["status"],
         d["why"] or ("" if d["id"] in got or d["status"] != "traded" else "nothing filled"),
         (i := json.loads(d["inputs"])).get("accn") or i.get("ref"), _delay(i)] for d in ds])  # fmt: skip
    out += ["## Orders", ""]
    out += _table(["made", "for", "stock", "side", "shares", "kind", "status", "filled", "price",
                   "against expected, bp", "filled at", "problem"], [
        [_ny(o["made_at"]), o["purpose"], o["symbol"], o["side"], o["qty"], o["kind"], o["status"], o["filled"],
         o["price"], round(o["side"] * (o["price"] / o["ref_price"] - 1) * 1e4, 1) if o["price"] else None,
         _ny(o["filled_at"]), o["error"]] for o in os])  # fmt: skip
    out += ["## Still held", ""]
    out += _table(["lot", "shares", "entry", "leaves"],
                  [[x.id, x.side * x.left, x.price and round(x.price, 4), x.exit_session] for x in j.lots()])  # fmt: skip
    out += ["## Alerts", ""] + [f"- {_ny(r['at'])} {r['what']}" for r in logs] + ([] if logs else ["None."])
    return "\n".join(out) + "\n"


def _result(orders: list[dict]) -> float | None:
    """What the session's fills made, if everything that was bought was sold again and the other way round."""
    left, cash = Counter(), 0.0
    for o in orders:
        if o["filled"] and o["price"]:
            left[o["symbol"]] += o["side"] * o["filled"]
            cash -= o["side"] * o["filled"] * o["price"]
    return cash if left and not any(left.values()) else None


def _delay(i: dict) -> str:
    if not i.get("seen"):
        return ""
    if not (known := i.get("accepted") or i.get("published")):
        return ""
    s = (datetime.fromisoformat(i["seen"]) - datetime.fromisoformat(known)).total_seconds()
    return f"{s / 60:.1f} min"


def write(folder: Path, j: Journal, session: date, held: dict[str, int] | None, account: Account | None) -> Path:
    folder.mkdir(parents=True, exist_ok=True)
    p = folder / f"{session}.md"
    p.write_text(text(j, session, held, account), encoding="utf8")
    return p
