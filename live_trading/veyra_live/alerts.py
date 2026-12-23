"""Messages to the owner: always to the log, and to a phone by ntfy.sh once a command has called :func:`start`.

ntfy.sh is somebody else's computer, so what goes there holds no dollars, no quantities of what we hold and nothing the
broker wrote about the account (:func:`public`). A bad opening makes a hundred messages of one kind: what comes within
a minute becomes one. Messages that need the owner's hand are ``critical``: they go out at once and always; all others
share a small number a day, whichever of our programs sends them."""

from __future__ import annotations

import atexit
import json
import logging
import math
import re
import threading
import time
from collections import OrderedDict
from collections.abc import Callable
from dataclasses import dataclass, field
from pathlib import Path

import httpx

from .model import now
from .settings import LIVE, NY

log = logging.getLogger("veyra_live")

GATHER = 60.0  # seconds in which messages of one kind become one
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
    r"no norms|no new norms|kill switch|did not leave|no session|closes at|account is blocked|disk", re.I)  # fmt: skip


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
    due: float  # not sent before this
    sent: int = 0
    texts: list[str] = field(default_factory=list)
    last: float = 0.0  # when one came in


class Phone:
    """Gathers, counts and sends, in a thread. ``topic`` is asked for at each message, so that it may be missing."""

    def __init__(self, topic: Callable[[], str], folder: Path | None = None, post: Callable = httpx.post,
                 clock: Callable[[], float] = time.monotonic, thread: bool = True) -> None:  # fmt: skip
        self._topic, self._folder, self._post, self._clock = topic, folder or LIVE / "alerts", post, clock
        self._kinds: OrderedDict[tuple[str, bool], _Kind] = OrderedDict()
        self._out: list[tuple[str, bool, int, float]] = []  # text, critical, tries, not before
        self._lock, self._wake, self._busy = threading.Lock(), threading.Event(), threading.Lock()
        if thread:
            threading.Thread(target=self._run, name="phone", daemon=True).start()

    def tell(self, text: str, critical: bool) -> None:
        t = self._clock()
        with self._lock:
            k = self._kinds.get(key := (kind(text), critical))
            soonest = t if critical else t + GATHER
            if k is None or t - k.last > QUIET:
                k = self._kinds[key] = _Kind(critical, soonest, texts=k.texts if k else [])
            elif not k.texts:
                k.due = max(k.due, soonest)
            k.texts.append(text)
            k.last = t
        self._wake.set()

    def pump(self, all_: bool = False, end: float = math.inf) -> None:
        """Send what is due (``all_``: everything), until ``end`` by the clock."""
        with self._busy:
            t = self._clock()
            try:
                self._topic()
            except RuntimeError:  # no phone
                self._kinds.clear()
                return self._out.clear()
            with self._lock:
                for k in self._kinds.values():
                    if k.texts and (all_ or k.due <= t):
                        self._out.append((_joined(k.texts), k.critical, 0, t))
                        k.due = t + min(GATHER * 2**k.sent, REPEAT[k.critical])
                        k.texts, k.sent = [], k.sent + 1
                self._kinds = OrderedDict((n, k) for n, k in self._kinds.items() if k.texts or t - k.last <= QUIET)
                todo = [m for m in self._out if all_ or m[3] <= t]
                self._out = [m for m in self._out if m not in todo]
            for i, (text, critical, tries, _) in enumerate(todo):
                if i and self._clock() >= end:
                    with self._lock:
                        self._out += todo[i:]
                    return
                if not tries and not critical:
                    n = self._count()
                    if n > MOST:
                        continue
                    if n == MOST:
                        text = f"{public(text)}\nThis was the last ordinary message today: only urgent ones follow, the rest is in the log."
                if not self._send(text) and (critical or tries < len(PAUSES)):
                    with self._lock:
                        self._out.append((text, critical, tries + 1, t + PAUSES[min(tries, len(PAUSES) - 1)]))

    def _send(self, text: str) -> bool:
        try:
            self._post(f"https://ntfy.sh/{self._topic()}", content=public(text).encode(), timeout=10).raise_for_status()
            return True
        except Exception as e:  # noqa: BLE001 - whatever it is, never its text: the topic is a secret
            log.warning("not told: %s", type(e).__name__)
            return False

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
            if not self._out or self._clock() >= end:
                return
            time.sleep(2)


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
    log.info("TELL %s", text)
    if _phone:
        _phone.tell(text, critical)


def alert(text: str, critical: bool | None = None) -> None:
    """Something is wrong. ``critical``: it needs a hand; by default the wording decides."""
    log.warning("ALERT %s", text)
    if _phone:
        _phone.tell(text, bool(CRITICAL.search(text)) if critical is None else critical)
