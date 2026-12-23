"""Is the PC's clock right? Asked of public time servers, because Windows may not have synchronised."""

from __future__ import annotations

import logging
import socket
import statistics
import struct
import time

log = logging.getLogger(__name__)

SERVERS = ("time.cloudflare.com", "time.google.com", "time.windows.com", "pool.ntp.org")
EPOCH = 2_208_988_800  # seconds from 1900 (network time) to 1970


def _ask(server: str, timeout: float = 2.0) -> float:
    """Seconds to add to our clock to get the server's."""
    with socket.socket(socket.AF_INET, socket.SOCK_DGRAM) as s:
        s.settimeout(timeout)
        t0 = time.time()
        s.sendto(b"\x23" + 47 * b"\0", (server, 123))
        x, _ = s.recvfrom(512)
        t3 = time.time()
    if len(x) < 48 or not 1 <= x[1] <= 15:
        raise OSError("not synchronised itself")
    a, b, c, d = struct.unpack("!4I", x[32:48])
    t1, t2 = a - EPOCH + b / 2**32, c - EPOCH + d / 2**32
    return ((t1 - t0) + (t2 - t3)) / 2


def offset() -> float:
    """How far our clock is behind (+) or ahead (-) of the right time, in seconds: the median of
    the servers that answer (at least two)."""
    got = []
    for s in SERVERS:
        try:
            got.append(_ask(s))
        except OSError as e:
            log.info("time server %s: %s", s, e)
    if len(got) < 2:
        raise RuntimeError("fewer than two time servers answered")
    return statistics.median(got)
