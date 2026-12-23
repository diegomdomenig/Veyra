"""Round 6, F463: which way the public leans, by three meters side by side, and what the pay-date auction remembers.

*Meters* (``METERS``): ``o`` odd-lot retail tickets (on the tape since 9 December 2013), ``n`` the number of all retail tickets, ``s`` retail shares.
*Surprise* of a meter from the open to minute t: buys less sells over their sum, less the same ratio over the 60 sessions before in the *same* window
(at least 20 of them), times c / (c + 50), c = the meter's tickets (for shares: all retail tickets), so that thin days count little. NaN with under 30
tickets, without trusted marks (``retail_ok``) and on programme days: one side over 4 times its mean of those sessions, the other under 1.5 times, dollar volume so
far under 1.5 times normal. The bucket 14:00-14:05 is left out of every meter and session (a savings broker's daily batch, 2014 to early 2016).
*Lean* = -sign(move) x surprise: positive, the public stands against the move.

Two tables of our own, flows only, no return in either. ``check`` can't see when a row of a table is known, so each was read twice for it:
- ``lean_odd/<year>`` (``build_odd``): odd-lot tickets by side in every five minutes, laid out like ``D.flow`` and put into it as ``l6_ob`` / ``l6_os``. A bucket holds its
  own prints only and is known at its end, and because it lies in ``D.flow`` the look-ahead test does scramble it.
- ``lean_pay.parquet`` (``build_pay``): per regular dividend the volume of the opening auction on its pay session over its median of the 20 sessions before, divided by the
  same day's median of members that aren't paid. Known once that auction has printed; ``memory`` reads rows of sessions *before the eve* only.

``python -m veyra.research.intraday.rules._lean6 2017`` builds both up to that year (2023 at the most)."""

import sys

import numpy as np
import polars as pl

from veyra import config
from veyra.ingest.storage import write_parquet_atomic
from veyra.intraday import retail_prints as RP
from veyra.intraday import trades as TR
from veyra.research.intraday import bars as B
from veyra.research.intraday import minute_panel as MP
from veyra.research.intraday import r3_data as RD
from veyra.research.intraday import r3_flow
from veyra.research.intraday import r3_ref as R

from . import _calx as X
from . import _open6_retail as O  # number of retail tickets by side, in D.flow
from . import _r4dated as R4
from . import ratio
from .f177_pay_date import _paid

TABLES = R.ROOT.parent / "r6" / "tables"
ODD, PAY = TABLES / "lean_odd", TABLES / "lean_pay.parquet"
FIELDS = {"l6_ob": "odd_buy_n", "l6_os": "odd_sell_n"}
FIRST, LAST = 2012, config.RESEARCH_END.year
ON_TAPE = np.datetime64("2013-12-09")
METERS = {"o": tuple(FIELDS), "n": tuple(O.FIELDS), "s": ("rbuy", "rsell")}
W, BATCH, SHRINK, LEAST = 60, 54, 50, 30


def _years(last):
    if last > LAST:
        raise PermissionError("2012-2023 only")
    return range(FIRST, last + 1)


def build_odd(last: int) -> None:
    for year in _years(last):
        out = ODD / str(year)
        if (out / "done").exists():
            continue
        out.mkdir(parents=True, exist_ok=True)
        m = MP.load_year(year, ())
        days, N = np.asarray(m.dates).astype("datetime64[D]"), len(m.ids)
        traded = np.isfinite(np.asarray(r3_flow.load(year)["buy"][:, 0]))  # names with trade data
        a = {f: np.zeros((days.size, B.NB, N), np.float32) for f in FIELDS}
        ids = pl.LazyFrame({"security_id": list(m.ids), "j": np.arange(N)})
        ses = pl.LazyFrame({"session_date": m.dates, "d": np.arange(days.size)})
        for part in sorted(TR.parts_dir(year, RP.OUT_DIR).glob("*.parquet")):
            x = (
                pl.scan_parquet(part)
                .filter(pl.col("bucket").is_between(0, B.NB - 1) & (pl.col("odd_buy_n") + pl.col("odd_sell_n") > 0))
                .select("security_id", "session_date", "bucket", *FIELDS.values())
                .join(ids, on="security_id").join(ses, on="session_date").drop("security_id", "session_date").collect()
            )  # fmt: skip
            d, k, j = (x[c].to_numpy().astype(np.int64) for c in ("d", "bucket", "j"))
            for f, c in FIELDS.items():
                a[f][d, k, j] = x[c].to_numpy()
        gone = ~traded | (days < ON_TAPE)[:, None]
        for f, x in a.items():
            x.transpose(0, 2, 1)[gone] = np.nan
            np.save(out / f"{f}.npy", x)
        (out / "done").write_text("l1", encoding="utf-8")


def load(year: int) -> dict:
    p = ODD / str(year)
    return {f: np.load(p / f"{f}.npy", mmap_mode="r") for f in FIELDS} if (p / "done").exists() else {}  # fmt: skip


r3_flow.MORE.append(load)


# ---------------------------------------------------------------------------- the lean


def _sums(D, field, k, w):
    """(w + D, N) the field from the open to bucket ``k``, without the batch."""
    if field not in D.flow:
        raise FileNotFoundError(f"no {field} for {D.year}: run {__name__}")
    x = np.asarray(D.flow[field])
    now, old = x[:, :k].sum(axis=1, dtype=np.float64), RD._flow_tail(D.year, field, 0, k, w)
    if k > BATCH:
        now = now - x[:, BATCH]
        old = old - RD._flow_tail(D.year, field, BATCH, BATCH + 1, w)
    return np.concatenate([old, now])


def _before(x, w):
    """Sum and number of the finite values of the ``w`` rows before each of the last ones."""
    ok = np.isfinite(x)
    c, n = (np.concatenate([np.zeros((1, x.shape[1])), np.cumsum(q, axis=0)]) for q in (np.where(ok, x, 0.0), ok))  # fmt: skip
    i = np.arange(w, x.shape[0])
    return c[i] - c[i - w], n[i] - n[i - w]


def surprise(D, t, meter):
    """(D, N) the surprise of a meter from the open to minute ``t``; positive: the public buys more than is its habit."""
    key = f"_l6_{meter}_{t}"
    if key in D.__dict__:
        return D.__dict__[key]
    k = t // 5
    b, s = (_sums(D, f, k, W) for f in METERS[meter])
    count = b + s if meter != "s" else sum(_sums(D, f, k, W) for f in METERS["n"])
    (net, _), (both, seen) = _before(b - s, W), _before(b + s, W)
    c = count[W:]
    with np.errstate(invalid="ignore", divide="ignore"):
        u = (b - s)[W:] / (b + s)[W:] - np.where(seen >= 20, net / both, np.nan)
        u = np.where((c >= LEAST) & D.retail_ok, u * c / (c + SHRINK), np.nan)
        nb, ns = (b[W:] / (_before(b, W)[0] / seen), s[W:] / (_before(s, W)[0] / seen))
        calm = D.rvol(0, t) < 1.5
        prog = calm & (((nb > 4) & (ns < 1.5)) | ((ns > 4) & (nb < 1.5)))
    D.__dict__[key] = np.where(prog, np.nan, u)
    return D.__dict__[key]


def leans(D, t, d, j, move):
    """Columns ``k_o``, ``k_n``, ``k_s``: the leans of rows (d, j) against the sign ``move``."""
    return {f"k_{m}": -np.asarray(move) * surprise(D, t, m)[d, j] for m in METERS}


def habitual(D, meter, w=250, fall=-1.5, least=100):
    """(D, N) past lean: net side on the name's own falls (daily residual under ``fall`` deviations) of the ``w`` sessions
    before, less its net side on all of them."""
    b, s = (_sums(D, f, 78, w) for f in METERS[meter])
    n = b + s if meter != "s" else sum(_sums(D, f, 78, w) for f in METERS["n"])
    H = RD._history(D.year)
    a = int(np.searchsorted(H["dates"], np.datetime64(f"{D.year}-01-01")))
    front = np.full((w, D.N), np.nan)
    old = H["z"][max(a - w, 0) : a]
    if old.shape[0]:
        front[-old.shape[0] :] = old
    z = np.concatenate(
        [front, H["z"][np.searchsorted(H["dates"], D.dates.astype("datetime64[D]"))]]
    )
    with np.errstate(invalid="ignore"):
        down = z < fall
    on = lambda x: _before(np.where(down, x, np.nan), w)[0]  # noqa: E731
    return np.where(on(n) >= least, ratio(on(b - s), on(b + s)) - ratio(_before(b - s, w)[0], _before(b + s, w)[0]), np.nan)  # fmt: skip


# ---------------------------------------------------------------------------- pay dates


def _odd_days() -> np.ndarray:
    """Sessions whose opening auction swells or whose close is rebalanced for everybody: expiries and index changes."""
    return np.unique(np.concatenate([X.flagged(f) for f in ("opex", "quad", "msci", "russell")]))


def build_pay(last: int) -> None:
    """Volumes of opening auctions only; no price or return is read."""
    _years(last)
    p = _paid().filter(~pl.col("special"))
    s = R4.nth(p["pay_date"])
    p = p.with_columns(s=pl.Series(s.astype(np.int64))).filter(pl.col("s") < X.sessions().size)
    p = p.group_by("security_id", "s").agg(pl.col("y").max())
    every = _paid()
    every = every.select("security_id", s=pl.Series(R4.nth(every["pay_date"]).astype(np.int64)), paid=pl.lit(True)).unique()  # fmt: skip
    out = []
    for y in range(2011, last + 1):
        x = pl.scan_parquet(R.days_path(y)).filter(pl.col("etf").is_null()).select(
            "security_id", "member", "open_vol", "open_vol20", s=pl.col("s").cast(pl.Int64), cal="date").collect()  # fmt: skip
        n = pl.Series(np.searchsorted(X.sessions(), x["cal"].to_numpy().astype("datetime64[D]")))
        x = x.with_columns(s=n.cast(pl.Int64)).filter(
            (pl.col("open_vol") > 0) & (pl.col("open_vol20") > 0)
        )
        x = x.with_columns(v=pl.col("open_vol") / pl.col("open_vol20")).join(every, on=["security_id", "s"], how="left")  # fmt: skip
        m = x.filter(pl.col("member") & pl.col("paid").is_null()).group_by("s").agg(m=pl.col("v").median(), n=pl.len())  # fmt: skip
        x = p.join(x.select("security_id", "s", "v"), on=["security_id", "s"]).join(m.filter(pl.col("n") >= 200), on="s")  # fmt: skip
        out.append(x.select("security_id", "s", "y", surge=pl.col("v") / pl.col("m")))
    write_parquet_atomic(pl.concat(out).sort("security_id", "s"), PAY)


def memory(D, last=4, least=3, back=400, shift=0):
    """d (the eve), j, yield, memory: names of a regular dividend whose pay session is the next one; the mean surge on the
    last ``last`` pay sessions before the eve, special days left out on both sides. ``shift``: d is so many sessions earlier (a control;
    pay dates are announced weeks ahead) and the memory ends there."""
    a = int(X.where(D)[0])
    odd, pos = _odd_days(), X.ids(D)
    p = _paid().filter(~pl.col("special")).with_columns(s=pl.Series(R4.nth(_paid().filter(~pl.col("special"))["pay_date"]).astype(np.int64)))  # fmt: skip
    p = (
        p.group_by("security_id", "s")
        .agg(pl.col("y").max())
        .filter(pl.col("s").is_between(a + 1 + shift, a + D.D + shift))
    )
    old = pl.read_parquet(PAY).filter(
        ~pl.col("s").is_in(odd.tolist()) & (pl.col("s") < a + D.D - 1)
    )
    by = {k[0]: (g["s"].to_numpy(), g["surge"].to_numpy()) for k, g in old.group_by("security_id")}
    out = []
    for i, s, y in p.sort("s", "security_id").iter_rows():
        if i not in pos or i not in by or s in odd or s - 1 in odd:
            continue
        k, v = by[i]
        v = v[(k < s - 1 - shift) & (k >= s - back)][-last:]
        if v.size >= least:
            out.append((s - 1 - shift - a, pos[i], y, float(np.minimum(v, 10).mean())))
    x = np.array(out, np.float64).reshape(-1, 4)
    return x[:, 0].astype(np.int64), x[:, 1].astype(np.int64), x[:, 2], x[:, 3]


if __name__ == "__main__":
    build_odd(int(sys.argv[1]))
    build_pay(int(sys.argv[1]))
