"""Messages to the owner: always to the log, and to a phone by ntfy.sh once a command has called :func:`start`.

ntfy.sh is somebody else's computer, so what goes there holds no dollars, no quantities of what we hold and nothing the
broker wrote about the account (:func:`public`). A bad opening makes a hundred messages of one kind: what comes within
a minute becomes one. Messages that need the owner's hand are ``critical``: they go out at once and always; all others
share a small number a day, whichever of our programs sends them. A program that ends and starts again all day must not send the
same every time, for ntfy.sh takes 250 messages a day and no more: what critical ones went out, and when, stands in a file.
Every message is also in ``alerts/alerts.log``, for some of our programs have no log of their own."""

from __future__ import annotations

import atexit
import json
import logging
import math
import os
import re
import threading
import time
from collections import OrderedDict
from collections.abc import Callable
from dataclasses import dataclass, field
from datetime import datetime
from pathlib import Path

import httpx

from .model import now
from .settings import LIVE, NY

log = logging.getLogger("veyra_live")

GATHER = 60.0  # seconds in which messages of one kind become one
LATE = 120.0  # seconds after which a message says from when it is
REPEAT = {True: 480.0, False: 1800.0}  # one that keeps coming is repeated after 1, 2, 4 ... minutes, and in the end
# this often (critical or not), each time with how many there were
QUIET = 3600.0  # after this long without it a kind is new again
FIRST = 5  # examples named in a message about many
MOST = 25  # messages a day that are not critical
PAUSES = 5, 15, 60, 180, 600  # seconds before each new try to send
LAST = 20.0  # seconds a program that ends waits for its last messages
CRITICAL = re.compile(
    r"positions? differ|belongs? to no trade|STILL HELD|should have (been closed|left)|not (get|got) out|cannot get out|"
    r"nothing left to close|program (ended|hangs|does not)|did not start|journal|clock is off|clock could not|"
    r"no norms|no new norms|kill switch|did not leave|no session|closes at|account is blocked|disk|"
    r"\b(orders|hedges|exits by event|reconcile|answers|the round) failed|failed: .*HTTP 401|no order in|no trade of ours|"
    r"not what it should be|is not hedged", re.I)  # fmt: skip


def public(text: str) -> str:
    """The text as it may leave this computer."""
    def names(m: re.Match) -> str:
        s = list(dict.fromkeys(re.findall(r"['\"]([A-Z][A-Z.]{0,6})['\"]", m[0])))
        return ", ".join(s[:FIRST]) + (f" and {len(s) - FIRST} more" if len(s) > FIRST else "") if s else "(see the log)"

    text = re.sub(r"\{.*\}", names, text, flags=re.S)  # a book with quantities, or an answer of the broker
    text = re.sub(r"[-+]?\$\s?[-+]?[\d,.]*\d", "$...", text)
    text = re.sub(r"\b\d+ of \d+ shares", "part of the shares", text)
    text = re.sub(r"\b[\d,]*\d shares", "shares", text)
    return re.sub(r"\bPA[0-9A-Z]{8,}\b", "(account)", text)[:900]


def kind(text: str) -> str:
    """What two messages about different stocks have in common."""
    text = re.sub(r"\{.*\}|\[.*\]", "#", text, flags=re.S)
    return re.sub(r"\S*\d\S*|\b[A-Z]{1,5}(\.[A-Z])?\b", "#", text)[:80]


@dataclass
class _Kind:
    critical: bool
    loud: bool
    due: float  # not sent before this
    sent: int = 0
    texts: list[str] = field(default_factory=list)
    last: float = 0.0  # when one came in


@dataclass
class _Message:
    text: str
    kind: str
    critical: bool
    loud: bool
    at: datetime
    tries: int = 0
    due: float = 0.0  # not sent before this


class Phone:
    """Gathers, counts and sends, in a thread. ``topic`` is asked for at each message, so that it may be missing."""

    def __init__(self, topic: Callable[[], str], folder: Path | None = None, post: Callable = httpx.post,
                 clock: Callable[[], float] = time.monotonic, thread: bool = True) -> None:  # fmt: skip
        self._topic, self._folder, self._post, self._clock = topic, folder or LIVE / "alerts", post, clock
        self._kinds: OrderedDict[tuple[str, bool], _Kind] = OrderedDict()
        self._out: list[_Message] = []
        self._lock, self._wake, self._busy = threading.Lock(), threading.Event(), threading.Lock()
        if thread:
            threading.Thread(target=self._run, name="phone", daemon=True).start()

    def tell(self, text: str, critical: bool, loud: bool = False) -> None:
        """``loud``: with the phone's sound for urgent ones."""
        t = self._clock()
        self._write(f"{now().astimezone(NY):%Y-%m-%d %H:%M:%S} {'!' if critical else ' '} {text}")
        with self._lock:
            k = self._kinds.get(key := (kind(text), critical))
            soonest = t if critical else t + GATHER
            if k is None or t - k.last > QUIET:
                k = self._kinds[key] = _Kind(critical, loud, soonest, texts=k.texts if k else [])
                if critical and (went := self._went().get(key[0])):  # by an earlier program, or this one long ago
                    k.sent = went[1]
                    k.due = t + went[0] + _pause(k) - now().timestamp()
            elif not k.texts:
                k.due = max(k.due, soonest)
            k.texts.append(text)
            k.last = t
        self._wake.set()

    def pump(self, all_: bool = False, end: float = math.inf) -> None:
        """Send what is due (``all_``: everything), until ``end`` by the clock."""
        with self._busy:
            t = self._clock()
            with self._lock:
                for (name, _), k in self._kinds.items():
                    # at the end of a program all goes out but what the owner was told a moment ago by the one before it
                    if k.texts and (k.due <= t or all_ and not (k.critical and k.sent)):
                        self._out.append(_Message(_joined(k.texts), name, k.critical, k.loud, now()))
                        k.due = t + _pause(k, 1)
                        k.texts, k.sent = [], k.sent + 1
                self._kinds = OrderedDict((n, k) for n, k in self._kinds.items() if k.texts or t - k.last <= QUIET)
                todo = [m for m in self._out if all_ or m.due <= t]
                self._out = [m for m in self._out if m not in todo]
            for i, m in enumerate(todo):
                if i and self._clock() >= end:
                    with self._lock:
                        self._out += todo[i:]
                    return
                if not m.tries and not m.critical:
                    n = self._count()
                    if n > MOST:
                        continue
                    if n == MOST:
                        m.text = f"{public(m.text)}\nThis was the last ordinary message today: only urgent ones follow, the rest is in the log."
                if self._send(m):
                    if m.critical:
                        self._note(m.kind)
                elif m.critical or m.tries < len(PAUSES):
                    m.due, m.tries = t + PAUSES[min(m.tries, len(PAUSES) - 1)], m.tries + 1
                    with self._lock:
                        self._out.append(m)

    def _send(self, m: _Message) -> bool:
        text = public(m.text)
        if (now() - m.at).total_seconds() > LATE:  # the network was gone: it may be over long since
            text += f"\n(from {m.at.astimezone(NY):%H:%M})"
        try:
            self._post(f"https://ntfy.sh/{self._topic()}", content=text.encode(), timeout=10,
                       headers={"Priority": "high"} if m.loud else {}).raise_for_status()  # fmt: skip
            return True
        except Exception as e:  # noqa: BLE001 - whatever it is, never its text: the topic is a secret
            log.warning("not told: %s", type(e).__name__)
            return False

    def _write(self, line: str) -> None:
        try:
            self._folder.mkdir(parents=True, exist_ok=True)
            with (self._folder / "alerts.log").open("a", encoding="utf8") as f:
                f.write(line + "\n")
        except OSError as e:
            log.warning("message not written down: %s", type(e).__name__)

    def _went(self) -> dict[str, tuple[float, int]]:
        """The critical messages of the last hour by kind: when the last one went out, and how many there were."""
        try:
            d = json.loads((self._folder / "critical.json").read_text(encoding="utf8"))
            return {k: (at, n) for k, (at, n) in d.items() if 0 <= now().timestamp() - at <= QUIET}
        except (OSError, ValueError, TypeError, AttributeError):
            return {}

    def _note(self, kind: str) -> None:
        d = self._went()
        d[kind] = now().timestamp(), d.get(kind, (0, 0))[1] + 1
        try:
            tmp = self._folder / f"critical.{os.getpid()}.tmp"
            tmp.write_text(json.dumps(d), encoding="utf8")
            tmp.replace(self._folder / "critical.json")
        except OSError as e:  # rather too many than none
            log.warning("message not noted: %s", type(e).__name__)

    def _count(self) -> int:
        """Ordinary messages today, this one included, over all our programs: a file, for each restart begins anew."""
        path = self._folder / "count.json"
        day, n = f"{now().astimezone(NY).date()}", 0
        try:
            d = json.loads(path.read_text(encoding="utf8"))
            n = int(d["n"]) if d["day"] == day else 0
        except (OSError, ValueError, KeyError, TypeError):
            pass
        try:
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_text(json.dumps({"day": day, "n": n + 1}), encoding="utf8")
        except OSError as e:  # a full disk: rather too many than none
            log.warning("messages not counted: %s", type(e).__name__)
        return n + 1

    def _run(self) -> None:
        while True:
            self._wake.wait(1.0)
            self._wake.clear()
            try:
                self.pump()
            except Exception:  # noqa: BLE001 - the next message needs this thread
                log.exception("phone")

    def finish(self, most: float = LAST) -> None:
        """Before a program ends: everything out, tried again while there is time."""
        end = self._clock() + most
        while True:
            self.pump(all_=True, end=end)
            if not self._out or self._clock() >= end or not self._there():
                return
            time.sleep(2)


    def _there(self) -> bool:
        try:
            return bool(self._topic())
        except RuntimeError:
            return False


def _pause(k: _Kind, more: int = 0) -> float:
    """Seconds from the last message of a kind to the next, ``more``: with one that goes out now."""
    return min(GATHER * 2 ** (k.sent + more - 1), REPEAT[k.critical])


def _joined(texts: list[str]) -> str:
    if len(texts) == 1:
        return texts[0]
    different = list(dict.fromkeys(texts))
    if len(different) == 1:
        return f"{len(texts)} times: {texts[0]}"
    return f"{len(texts)} messages like these:\n" + "\n".join(public(x)[:160] for x in different[:FIRST])


_phone: Phone | None = None


def start(topic: Callable[[], str]) -> None:
    """From now on messages go to the phone too. Called by the commands only, so that no test and no import sends."""
    global _phone
    if _phone is None:
        try:
            topic()
        except RuntimeError:
            log.warning("no phone is set (NTFY_TOPIC in .env): messages are only in the log")
        _phone = Phone(topic)
        atexit.register(_phone.finish)


def tell(text: str, critical: bool = False) -> None:
    """Nothing is wrong. ``critical``: it has to arrive all the same."""
    log.info("TELL %s", text)
    if _phone:
        _phone.tell(text, critical)


def alert(text: str, critical: bool | None = None) -> None:
    """Something is wrong. ``critical``: it needs a hand; by default the wording decides."""
    log.warning("ALERT %s", text)
    if _phone:
        critical = bool(CRITICAL.search(text)) if critical is None else critical
        _phone.tell(text, critical, loud=critical)
