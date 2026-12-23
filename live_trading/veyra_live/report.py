"""What happened in a session, from the journal: a page to read after the close. It holds no headlines, keys
or account numbers."""

from __future__ import annotations

import json
from collections import Counter
from datetime import date, datetime
from pathlib import Path

from .broker import Account
from .journal import Journal
from .settings import NY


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
        " where o.session=? and o.purpose='in' and o.filled>0", session.isoformat())}  # fmt: skip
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
    out += ["", "## Decisions", ""]
    out += _table(["time", "trade", "stock", "side", "minute", "status", "why", "source", "seen after"], [
        [_ny(d["made_at"]), d["trade"], d["symbol"], d["side"], d["t"], d["status"],
         d["why"] or ("" if d["id"] in got else "nothing filled"),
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
