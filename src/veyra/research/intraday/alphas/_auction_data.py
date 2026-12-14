"""Compact daily dataset for the auction family (``auction.py``): one (T, N) float32 array per
field over sessions 2010-01-04 .. 2019-12-31 and the securities that were universe members in
2011-2019. Built once (``build()``, about 10 minutes, needs an evaluation slot because it loads
the daily panel), then memory-mapped by ``load()``. No session after 2019 is read.

Fields (row d = session d; "known" says when a decision may use the value):

- from the daily panel: ``ret``, ``r_on``, ``r_id`` (daily open), ``open``, ``close`` (raw),
  ``dv``, ``member``, ``primary``, ``suspect``, ``sic2``, ``split`` (new shares per old share
  taking effect that session) and ``div`` (cash dividend going ex that session);
- company market cap ``mcap`` (the ``veyra.research.fund`` cache laid on the panel: point-in-time
  share counts of every class x price) and ``shares_out`` (the latest cover-page share count
  available on the session, ``fundamentals.asof``) with ``shares_since`` (the row from which
  that count was available; -1 none), both usable that session;
- from the tick-trade summary (``veyra.intraday.trades``): ``oa`` (opening auction price, known
  at 09:30), ``oa_vol``, ``ca`` (closing auction price), ``ca_vol``, ``ca_share`` (closing
  auction share of volume), ``vol`` (session volume), ``last_reg`` (last continuous trade),
  ``vwap_l30`` (15:30-16:00 VWAP), ``ofi`` / ``rofi`` (session tick-rule and BJZZ retail
  imbalance, known the next session), and the same-day 15:30 fields ``last_1530``,
  ``vol_1530``, ``ofi_1530``, ``ofi_1500_1530``, ``rofi_1530``, ``ofi_first30``; the session's
  BJZZ retail share of volume ``retail_share`` (known the next session); ``lx`` (listing
  exchange code: 1 NYSE American, 10 NYSE, 11 NYSE Arca, 12 Nasdaq, 0 unknown; known before
  the session), ``otime`` / ``ctime`` (opening / closing auction print time, minutes after
  midnight New York) and ``csrc`` (closing price source: 1 auction-coded print, 2 official
  close, 3 last print, 0 none);
- ``r_on_a`` / ``r_id_a``: previous close -> opening auction print -> close (the auction
  returns; the daily open where no print exists or the print is more than 10% off it);
- pre-market (flat minute bars that *start* before 09:25, so known by 09:25, before the 09:28
  MOO cut-off): ``pm_last`` (last price), ``pm_vol`` (shares 04:00-09:25), ``pm_gap``
  (previous close -> ``pm_last``, with splits and dividends); the pre-open tape 08:55-09:25 of
  d (minute bars *starting* in [08:55, 09:25), REST files first, flat files for the
  security-sessions REST lacks, priced with ``bars.minute_price``): ``po_n`` (trade count),
  ``po_vol`` (shares) and ``po_vwap`` (NaN without volume; ``r2_earnings`` requires at least
  3 trades for a price and 30 for an "active" tape);
- 5-minute bars at 15:45: ``c1500``, ``c1530``, ``c1545`` (last prices), ``vol1545``
  (regular-session shares to 15:45), ``vol_l15`` (shares 15:30-15:45), ``bvc_l15``
  (bulk-volume-classified signed shares 15:30-15:45), ``c0935`` (09:35 price) and ``vw0940``
  (09:35-09:40 VWAP). 15:45 is strictly before the MOC cut-off except for NYSE listings before
  2019-04-01, whose cut-off *was* 15:45 (``calendar.CUTOFFS``): for those, decisions use the
  same fields five minutes earlier, ``c1525``, ``c1540``, ``vol1540``, ``vol_l15_1540`` and
  ``bvc_l15_1540`` (15:25-15:40);
- Benzinga articles naming at most two tickers: ``nw_on`` (previous session's close - 20
  minutes .. 09:25), ``nw_day`` (09:25 .. close - 20 minutes); ``earn`` (a release whose
  ``known_best`` session is d and whose time is not inside d's regular session).

``spy`` holds SPY's opening auction, closing price and 15:40 and 15:45 prices per session.

``VERSION`` 2 (2026-12-13) added the 15:40 fields, the pre-open tape, the listing exchange and
print times, the retail share, splits, dividends, market cap and share counts; every version-1
field is unchanged. Each version is built in its own directory.

**Pseudo-holdout dataset.** ``build_ph()`` builds the same fields over sessions 2018-01-02 ..
2021-12-31 (two years of look-back history before the 2020-21 pseudo-holdout, as 2010-2011
precede the 2012 in-sample start) and the securities that were universe members in 2019-2021,
into ``root_for("ph")`` (``data/research/intraday/ph/auction/v2``). ``load_window("ph",
allow_ph=True)`` maps it. The in-sample root only ever holds the in-sample build, a PH root only
a build whose last session is 2021-12-31 at the latest, and ``load(build_missing=True)`` builds
nothing but the in-sample dataset into the in-sample root.
"""

from __future__ import annotations

import json
import logging
import warnings
from dataclasses import dataclass
from datetime import date, time, timedelta
from pathlib import Path

import numpy as np
import polars as pl

from veyra import config
from veyra.research import ph

log = logging.getLogger(__name__)

VERSION = 2  # 2: 15:40 fields, pre-open tape, listing exchange, print times, corporate actions
ROOT = config.DATA_DIR / "research" / "intraday" / "auction" / f"v{VERSION}"
FIRST, LAST = date(2010, 1, 4), date(2019, 12, 31)  # never read 2020+ here
PH_FIRST, PH_LAST = date(2018, 1, 2), ph.PH_END  # the pseudo-holdout build (2022+ sealed)


def root_for(window: str = "is") -> Path:
    """The dataset directory of a window: ``ROOT`` for ``"is"``, its PH twin
    (``data/research/intraday/ph/auction/v2``) for ``"ph"``."""
    return ph.cache_root(ROOT, window)


def _same(a: Path, b: Path) -> bool:
    return Path(a).resolve() == Path(b).resolve()


def _members_default(first: date, last: date) -> tuple[date, date]:
    """Member columns: securities in the universe at any session from Jan 1 of the year after
    ``first`` to ``last`` (in-sample: 2011-2019)."""
    return date(first.year + 1, 1, 1), last


NEWS_TICKERS = config.DATA_DIR / "clean" / "benzinga" / "news_tickers.parquet"
EARNINGS = config.DATA_DIR / "clean" / "benzinga" / "earnings.parquet"
RAW_MIN = config.DATA_DIR / "raw" / "minute"
FLAT = RAW_MIN / "flat"
PO0, PO1 = 8 * 60 + 55, 9 * 60 + 25  # pre-open tape: bars starting in [08:55, 09:25)

TRADE_COLS = {
    "open_auction_price": "oa", "open_auction_volume": "oa_vol", "close_auction_price": "ca",
    "close_auction_volume": "ca_vol", "close_auction_share": "ca_share", "volume": "vol",
    "last_regular": "last_reg", "vwap_last30": "vwap_l30", "ofi_tick": "ofi",
    "retail_oib": "rofi", "last_1530": "last_1530", "volume_1530": "vol_1530",
    "ofi_tick_1530": "ofi_1530", "ofi_tick_1500_1530": "ofi_1500_1530",
    "retail_oib_1530": "rofi_1530", "ofi_tick_first30": "ofi_first30",
    "retail_volume_share": "retail_share",
}  # fmt: skip
CSRC = {"print": 1, "official": 2, "last_print": 3}


@dataclass
class AData:
    dates: np.ndarray  # (T,) datetime64[D]
    ids: list[str]  # (N,)
    pcol: np.ndarray  # (N,) column in the daily panel
    a: dict[str, np.ndarray]  # field -> (T, N)
    spy: dict[str, np.ndarray]  # field -> (T,)
    early: np.ndarray  # (T,) bool

    def __getattr__(self, name: str) -> np.ndarray:
        d = self.__dict__.get("a", {})
        if name in d:
            return d[name]
        raise AttributeError(name)

    @property
    def T(self) -> int:  # noqa: N802
        return len(self.dates)

    @property
    def N(self) -> int:  # noqa: N802
        return len(self.ids)


def load(root: Path = ROOT, build_missing: bool = True) -> AData:
    """Memory-map the dataset; build it first (``build_missing``) when it is missing or from
    another ``VERSION``. Only the in-sample dataset is ever built here, and only into ``ROOT``:
    a missing dataset at any other root (the PH root included) raises ``FileNotFoundError``
    (build that with ``build_ph()``). A dataset whose last session is 2022 or later is refused,
    and so is anything but the in-sample build at ``ROOT``."""
    meta_path = root / "meta.json"
    meta = json.loads(meta_path.read_text()) if meta_path.exists() else {}
    if meta.get("version") != VERSION:
        if not build_missing:
            raise FileNotFoundError(f"auction dataset v{VERSION} not built at {root}")
        if not _same(root, ROOT):
            raise FileNotFoundError(
                f"auction dataset v{VERSION} not built at {root}; only the in-sample root "
                f"{ROOT} is built automatically (the PH dataset: build_ph())"
            )
        log.warning("auction dataset v%s missing at %s: building it", VERSION, root)
        build(root)
        meta = json.loads(meta_path.read_text())
    ph.guard(meta.get("last"), f"auction dataset at {root}")
    if _same(root, ROOT) and meta.get("last") not in (None, LAST.isoformat()):
        raise PermissionError(f"{root} holds a dataset to {meta['last']}, not the in-sample one")
    a = {f: np.load(root / f"{f}.npy", mmap_mode="r") for f in meta["fields"]}
    spy = {f: np.load(root / f"spy_{f}.npy") for f in meta["spy"]}
    dates = ph.guard(np.load(root / "dates.npy"), f"auction dataset at {root}")
    return AData(dates, meta["ids"], np.array(meta["pcol"]), a, spy,
                 np.load(root / "early.npy"))  # fmt: skip


def load_window(window: str = "is", allow_ph: bool = False) -> AData:
    """The dataset of a window: ``load()`` for ``"is"``; for ``"ph"`` (needs ``allow_ph``) the
    PH build, which must exist (never built here), end on 2021-12-31 and start at least 253
    sessions before 2020-01-02 (look-back history for 252-session signals)."""
    ph.require(window, allow_ph)
    if window == "is":
        return load()
    root = root_for("ph")
    meta_path = root / "meta.json"
    if not meta_path.exists():
        raise FileNotFoundError(f"PH auction dataset not built at {root}: run build_ph()")
    meta = json.loads(meta_path.read_text())
    if meta.get("last") != PH_LAST.isoformat():
        raise ValueError(f"PH auction dataset ends {meta.get('last')}, not {PH_LAST}")
    ad = load(root, build_missing=False)
    if int(np.sum(ad.dates < np.datetime64(ph.PH_START))) < 253:
        raise ValueError("PH auction dataset has fewer than 253 sessions before 2020-01-02")
    return ad


def _fill(rows: np.ndarray, cols: np.ndarray, vals: np.ndarray, shape) -> np.ndarray:
    out = np.full(shape, np.nan, np.float32)
    ok = (rows >= 0) & (cols >= 0)
    out[rows[ok], cols[ok]] = vals[ok]
    return out


def _index(df: pl.DataFrame, dates: np.ndarray, pos: dict[str, int], dcol: str = "session_date"):
    d = df[dcol].to_numpy().astype("datetime64[D]")
    r = np.searchsorted(dates, d)
    r = np.where((r < len(dates)) & (dates[np.minimum(r, len(dates) - 1)] == d), r, -1)
    c = np.array([pos.get(s, -1) for s in df["security_id"].to_list()], dtype=np.int64)
    return r, c


def _premarket(year: int, ids: list[str]) -> pl.DataFrame:
    files = sorted((FLAT / str(year)).glob("*.parquet"))
    cut = 9 * 60 + 25
    mod = pl.col("ts").dt.hour().cast(pl.Int32) * 60 + pl.col("ts").dt.minute().cast(pl.Int32)
    return (
        pl.scan_parquet(files)
        .filter(~pl.col("regular"), pl.col("security_id").is_in(ids))
        .filter(pl.col("ts").dt.date() == pl.col("session_date"), mod >= 240, mod < cut)
        .select("security_id", "session_date", "ts", "close", "volume")
        .sort("security_id", "session_date", "ts")
        .group_by("security_id", "session_date")
        .agg(pl.col("close").last().alias("pm_last"), pl.col("volume").sum().alias("pm_vol"))
        .collect()
    )


def _preopen(year: int, ids: list[str]) -> pl.DataFrame:
    """Per security-session of ``year``: trade count, shares and VWAP of the extended-hours
    minute bars starting in [08:55, 09:25) of the session date (REST files, which carry
    Massive's VWAP, first; flat files for the security-sessions REST lacks; the same rule as
    ``r2_earnings.ext_bars``)."""
    from veyra.research.intraday import bars as B

    mod = pl.col("ts").dt.hour().cast(pl.Int32) * 60 + pl.col("ts").dt.minute().cast(pl.Int32)
    cols = ["security_id", "ts", "session_date", "high", "low", "close", "volume", "vwap",
            "trades"]  # fmt: skip

    def scan(files: list[Path]) -> pl.DataFrame:
        if not files:
            return pl.DataFrame()
        return (
            pl.scan_parquet(files)
            .filter(~pl.col("regular"), pl.col("security_id").is_in(ids))
            .filter(pl.col("ts").dt.date() == pl.col("session_date"), mod >= PO0, mod < PO1)
            .select(cols)
            .collect()
            .with_columns(pl.col("vwap").cast(pl.Float32))
        )

    flat = scan(sorted((FLAT / str(year)).glob("*.parquet")))
    rest = scan(sorted((RAW_MIN / str(year)).glob("*.parquet")))
    if rest.height:
        keys = rest.select("security_id", "session_date").unique()
        flat = flat.join(keys, on=["security_id", "session_date"], how="anti") if flat.height \
            else flat  # fmt: skip
        df = pl.concat([rest, flat], how="diagonal_relaxed") if flat.height else rest
    else:
        df = flat
    if df.is_empty():
        return pl.DataFrame(schema={"security_id": pl.String, "session_date": pl.Date,
                                    "po_n": pl.Float64, "po_vol": pl.Float64,
                                    "po_vwap": pl.Float64})  # fmt: skip
    px = B.minute_price().cast(pl.Float64)
    return (
        df.group_by("security_id", "session_date")
        .agg(pl.col("trades").cast(pl.Float64).sum().alias("po_n"),
             pl.col("volume").cast(pl.Float64).sum().alias("po_vol"),
             (px * pl.col("volume")).sum().alias("_pv"))
        .with_columns(pl.when(pl.col("po_vol") > 0).then(pl.col("_pv") / pl.col("po_vol"))
                      .alias("po_vwap"))
        .drop("_pv")
    )  # fmt: skip


def _bvc(cl: np.ndarray, vo: np.ndarray, k_end: int) -> np.ndarray:
    """(D, N) bulk-volume-classified signed shares over the three buckets ending with
    ``k_end``: each bucket's volume x (2 Phi(r / sd) - 1), r its log return, sd the std of the
    session's 5-minute log returns before the window."""
    from scipy.special import ndtr

    k0 = k_end - 3
    with warnings.catch_warnings():
        warnings.simplefilter("ignore", RuntimeWarning)
        lr = np.log(cl[:, k0 + 1 : k_end + 1] / cl[:, k0:k_end])
        sd = np.nanstd(np.log(cl[:, 1 : k0 + 1] / cl[:, :k0]), axis=1, keepdims=True)
        bvc = vo[:, k0 + 1 : k_end + 1] * (2 * ndtr(np.nan_to_num(lr / sd)) - 1)
    return bvc.sum(1)


def _minutes(t: pl.Series) -> np.ndarray:
    """Minutes after midnight (New York) of a datetime column, with seconds as a fraction."""
    return (t.dt.hour().cast(pl.Float64) * 60 + t.dt.minute() + t.dt.second() / 60).to_numpy()


def _news(
    dates: np.ndarray,
    early: np.ndarray,
    pos: dict[str, int],
    T: int,
    N: int,
    first: date = FIRST,
    last: date = LAST,
):
    """(T, N) article counts: overnight (prev close - 20 min .. 09:25) and day (09:25 ..
    close - 20 min), from articles dated ``first`` - 15 days .. ``last``."""
    ph.guard(last, "news cut")
    nt = (
        pl.scan_parquet(NEWS_TICKERS)
        .filter(pl.col("n_tickers") <= 2)
        .with_columns(pl.col("published").dt.convert_time_zone("America/New_York").alias("ny"))
        .filter(pl.col("ny").dt.date().is_between(first - timedelta(days=15), last))
        .select("security_id", "ny")
        .collect()
    )
    c = np.array([pos.get(s, -1) for s in nt["security_id"].to_list()], dtype=np.int64)
    ny = nt["ny"]
    mod = (ny.dt.hour().cast(pl.Int32) * 60 + ny.dt.minute().cast(pl.Int32)).to_numpy()
    day = ny.dt.date().to_numpy().astype("datetime64[D]")
    di = np.searchsorted(dates, day, side="left")  # first session on/after the article's date
    same = (di < T) & (dates[np.minimum(di, T - 1)] == day)
    close_min = np.where(early[np.minimum(di, T - 1)], 13 * 60, 16 * 60)
    open_cut, day_cut = 9 * 60 + 25, close_min - 20
    is_day = same & (mod >= open_cut) & (mod < day_cut)
    late = same & (mod >= day_cut)  # counts for the next session's open
    sess_on = np.where(late, di + 1, di)  # pre-open same day, or the next session
    on = ~is_day & (sess_on < T) & (c >= 0)
    nw_on = np.zeros((T, N), np.float32)
    np.add.at(nw_on, (sess_on[on], c[on]), 1)
    nw_day = np.zeros((T, N), np.float32)
    k = is_day & (c >= 0)
    np.add.at(nw_day, (di[k], c[k]), 1)
    return nw_on, nw_day


def _earnings(
    dates: np.ndarray, pos: dict[str, int], T: int, N: int, first: date = FIRST, last: date = LAST
) -> np.ndarray:
    ph.guard(last, "earnings cut")
    e = (
        pl.scan_parquet(EARNINGS)
        .filter(pl.col("known_best").is_between(first, last), pl.col("security_id").is_not_null())
        .select("security_id", "date", "time", "known_best")
        .collect()
    )
    # a release inside d's own regular session is not known at d's open
    inside = (e["date"] == e["known_best"]) & (e["time"] >= time(9, 30)) & (e["time"] < time(16))
    e = e.filter(~inside.fill_null(False))
    r, c = _index(e, dates, pos, "known_best")
    out = np.zeros((T, N), np.float32)
    ok = (r >= 0) & (c >= 0)
    np.add.at(out, (r[ok], c[ok]), 1)
    return out


def _fund_slice(p, item: str, ridx: np.ndarray, pcol: np.ndarray) -> np.ndarray:
    """(T, N) float32 slice of a cached ``veyra.research.fund`` array (laid on panel ``p``):
    rows ``ridx`` (sessions to 2019), columns ``pcol``. The cache is read as it is (the same
    file ``r2_flows.fund_slice`` reads), never rebuilt here."""
    from veyra.research import fund

    path = fund._dir(p) / f"{item}.npy"
    if not path.exists():
        raise FileNotFoundError(f"{path}: run `veyra sec build` first")
    x = np.load(path, mmap_mode="r")
    return np.asarray(x[ridx][:, pcol], dtype=np.float32)


def _shares(dates: np.ndarray, ids: list[str]) -> tuple[np.ndarray, np.ndarray]:
    """(T, N) latest cover-page share count available on each session (``avail`` on or
    before it) and the row from which it was available (-1: none)."""
    from veyra.sec import ciks as CK
    from veyra.sec import fundamentals as FU

    fund = pl.read_parquet(FU.FUND_PATH).filter(pl.col("item") == "shares_out")
    vals, since = FU.asof(fund, "shares_out", dates, CK.for_ids(list(ids)),
                          stale=FU.SHARES_STALE_DAYS)  # fmt: skip
    return vals.astype(np.float32), since.astype(np.float32)


def build(
    root: Path = ROOT,
    first: date = FIRST,
    last: date = LAST,
    members: tuple[date, date] | None = None,
) -> Path:
    """Build the dataset over sessions ``first`` .. ``last`` with the securities that were
    universe members at any session in ``members`` (default: Jan 1 of the year after ``first``
    .. ``last``) into ``root``. The in-sample root takes only the in-sample build (the
    defaults); a build reaching past 2019 must go under the PH root (``data/research/intraday/
    ph``), and nothing may reach 2022."""
    ph.guard(last, "auction dataset last session")
    members = members or _members_default(first, last)
    ph.guard(members[1], "auction dataset member range")
    if _same(root, ROOT) and (first, last, members) != (FIRST, LAST, _members_default(FIRST, LAST)):
        raise PermissionError(f"{ROOT} holds only the in-sample build ({FIRST} .. {LAST})")
    if last > LAST and not _under_ph(root):
        raise PermissionError(
            f"a dataset reaching {last} must be built under the PH root {ph.root()}"
        )
    if _under_ph(root) and last < ph.PH_START:
        raise PermissionError(f"the PH root {ph.root()} takes only builds reaching 2020-21")
    return _build(root, first, last, members)


def _under_ph(root: Path) -> bool:
    try:
        Path(root).resolve().relative_to(ph.root().resolve())
    except ValueError:
        return False
    return True


def build_ph() -> Path:
    """The pseudo-holdout dataset: sessions 2018-01-02 .. 2021-12-31, securities that were
    members in 2019-2021, at ``root_for("ph")``."""
    return build(root_for("ph"), PH_FIRST, PH_LAST)


def _build(root: Path, first: date, last: date, members: tuple[date, date]) -> Path:
    from veyra.intraday import minute as M
    from veyra.intraday import trades as TR
    from veyra.research import panel as P
    from veyra.research import slots
    from veyra.research.intraday import bars as B

    slots.acquire_slot()
    p = P.cached()
    rows = (p.dates >= np.datetime64(first)) & (p.dates <= np.datetime64(last))
    ridx = np.flatnonzero(rows)
    yr = (p.dates >= np.datetime64(members[0])) & (p.dates <= np.datetime64(members[1])) & rows
    pcol = np.flatnonzero(p.member[yr].any(axis=0))
    dates = p.dates[ridx]
    ids = [p.ids[c] for c in pcol]
    pos = {s: i for i, s in enumerate(ids)}
    T, N = len(dates), len(ids)
    ec = M.early_closes(first.year, last.year)
    early = np.array([d in ec for d in dates.astype(object)])
    a: dict[str, np.ndarray] = {}

    def sl(x):
        return np.asarray(x[np.ix_(ridx, pcol)])

    for f in ("ret", "r_on", "r_id", "open", "close", "dv"):
        a[f] = sl(getattr(p, f)).astype(np.float32)
    for f in ("member", "primary", "suspect"):
        a[f] = sl(getattr(p, f)).astype(np.float32)
    a["sic2"] = sl(p.sic2).astype(np.float32)
    for f in ("split", "div"):
        a[f] = sl(getattr(p, f)).astype(np.float32)
    a["mcap"] = _fund_slice(p, "mcap", ridx, pcol)
    del p
    log.info("panel sliced: %d sessions x %d securities", T, N)

    # tick-trade summary
    tr = (
        TR.scan(range(first.year, last.year + 1))
        .filter(pl.col("session_date").is_between(first, last))
        .select("security_id", "ticker", "session_date", *TRADE_COLS, "listing_exchange",
                "open_auction_time", "close_auction_time", "close_auction_source")
        .collect()
    )  # fmt: skip
    spy_t = tr.filter(pl.col("ticker") == "SPY").sort("session_date")
    r, c = _index(tr, dates, pos)
    for src, f in TRADE_COLS.items():
        a[f] = _fill(r, c, tr[src].cast(pl.Float64).to_numpy(), (T, N))
    a["lx"] = np.nan_to_num(_fill(r, c, tr["listing_exchange"].fill_null(0).cast(pl.Float64)
                                  .to_numpy(), (T, N)))  # fmt: skip
    a["otime"] = _fill(r, c, _minutes(tr["open_auction_time"]), (T, N))
    a["ctime"] = _fill(r, c, _minutes(tr["close_auction_time"]), (T, N))
    src = tr["close_auction_source"].replace_strict(CSRC, default=0, return_dtype=pl.Float64)
    a["csrc"] = np.nan_to_num(_fill(r, c, src.to_numpy(), (T, N)))
    del tr
    spy = {f: np.full(T, np.nan) for f in ("oa", "close", "c1545")}
    rs, _ = _index(spy_t.with_columns(pl.lit("x").alias("security_id")), dates, {})
    ok = rs >= 0
    spy["oa"][rs[ok]] = spy_t["open_auction_price"].to_numpy()[ok]
    spy["close"][rs[ok]] = spy_t["close_auction_price"].fill_null(
        spy_t["last_regular"]).to_numpy()[ok]  # fmt: skip

    with warnings.catch_warnings():
        warnings.simplefilter("ignore", RuntimeWarning)
        oa = a["oa"].astype(np.float64)
        op = a["open"].astype(np.float64)
        bad = ~np.isfinite(oa) | (oa <= 0) | (np.abs(oa / op - 1) > 0.10)
        oa = np.where(bad, op, oa)
        a["oa_ok"] = (~bad).astype(np.float32)
        a["r_on_a"] = ((1 + a["r_on"]) * oa / op - 1).astype(np.float32)
        a["r_id_a"] = (a["close"] / oa - 1).astype(np.float32)
        a["oa"] = oa.astype(np.float32)
    log.info("trades done")

    # pre-market
    pm_last = np.full((T, N), np.nan, np.float32)
    pm_vol = np.zeros((T, N), np.float32)
    for y in range(first.year, last.year + 1):
        df = _premarket(y, ids)
        r, c = _index(df, dates, pos)
        pm_last = np.where(np.isnan(pm_last), _fill(r, c, df["pm_last"].to_numpy(), (T, N)),
                           pm_last)  # fmt: skip
        v = _fill(r, c, df["pm_vol"].to_numpy(), (T, N))
        pm_vol = np.where(np.isfinite(v), v, pm_vol)
        log.info("pre-market %d: %d rows", y, df.height)
    a["pm_last"], a["pm_vol"] = pm_last, pm_vol
    for f in ("po_n", "po_vol"):
        a[f] = np.zeros((T, N), np.float32)
    a["po_vwap"] = np.full((T, N), np.nan, np.float32)
    for y in range(first.year, last.year + 1):
        df = _preopen(y, ids)
        r, c = _index(df, dates, pos)
        ok = (r >= 0) & (c >= 0)
        for f in ("po_n", "po_vol", "po_vwap"):
            a[f][r[ok], c[ok]] = df[f].to_numpy()[ok]
        log.info("pre-open %d: %d rows", y, df.height)
    with warnings.catch_warnings():
        warnings.simplefilter("ignore", RuntimeWarning)
        # (1 + r_on) / open = split-and-dividend factor / previous close (the open cancels)
        a["pm_gap"] = ((1 + a["r_on"]) * pm_last / a["open"] - 1).astype(np.float32)

    # 5-minute bars at 15:45 and just after the open
    names = ("c1500", "c1530", "c1545", "vol1545", "vol_l15", "bvc_l15", "c0935", "vw0940",
             "c1525", "c1540", "vol1540", "vol_l15_1540", "bvc_l15_1540")  # fmt: skip
    for f in names:
        a[f] = np.full((T, N), np.nan, np.float32)
    k1500, k1530, k1545 = B.bucket_of("15:00"), B.bucket_of("15:30"), B.bucket_of("15:45")
    k1525, k1540 = B.bucket_of("15:25"), B.bucket_of("15:40")
    spy["c1540"] = np.full(T, np.nan)
    for y in range(max(first.year, B.years_built()[0]), last.year + 1):
        b = B.load_year(y)
        rr = np.searchsorted(dates, b.dates)
        cc = np.array([pos.get(s, -1) for s in b.ids])
        m = cc >= 0
        cl = np.asarray(b.close, dtype=np.float32)
        vo = np.asarray(b.volume, dtype=np.float32)
        ln = b.early  # early closes: no 15:xx buckets
        vals = {
            "c1500": cl[:, k1500], "c1530": cl[:, k1530], "c1545": cl[:, k1545],
            "vol1545": vo[:, : k1545 + 1].sum(1), "vol_l15": vo[:, k1530 + 1 : k1545 + 1].sum(1),
            "c0935": cl[:, 0], "vw0940": np.asarray(b.vwap[:, 1], dtype=np.float32),
            "c1525": cl[:, k1525], "c1540": cl[:, k1540], "vol1540": vo[:, : k1540 + 1].sum(1),
            "vol_l15_1540": vo[:, k1525 + 1 : k1540 + 1].sum(1),
        }  # fmt: skip
        vals["bvc_l15"] = _bvc(cl, vo, k1545)
        vals["bvc_l15_1540"] = _bvc(cl, vo, k1540)
        for f, v in vals.items():
            v = np.where(ln[:, None], np.nan, v) if f not in ("c0935", "vw0940") else v
            a[f][np.ix_(rr, cc[m])] = v[:, m]
        h = b.etf["SPY"]
        spy["c1545"][rr] = np.where(ln, np.nan, cl[:, k1545, h])
        spy["c1540"][rr] = np.where(ln, np.nan, cl[:, k1540, h])
        log.info("bars %d done", y)

    a["nw_on"], a["nw_day"] = _news(dates, early, pos, T, N, first, last)
    a["earn"] = _earnings(dates, pos, T, N, first, last)
    a["shares_out"], a["shares_since"] = _shares(dates, ids)

    root.mkdir(parents=True, exist_ok=True)
    np.save(root / "dates.npy", dates)
    np.save(root / "early.npy", early)
    for f, v in a.items():
        np.save(root / f"{f}.npy", np.ascontiguousarray(v, dtype=np.float32))
    for f, v in spy.items():
        np.save(root / f"spy_{f}.npy", v)
    meta = {"version": VERSION, "ids": ids, "pcol": [int(x) for x in pcol], "fields": sorted(a),
            "spy": sorted(spy), "first": first.isoformat(), "last": last.isoformat()}  # fmt: skip
    if (first, last, members) != (FIRST, LAST, _members_default(FIRST, LAST)):
        meta["members"] = [members[0].isoformat(), members[1].isoformat()]
    (root / "meta.json").write_text(json.dumps(meta))
    log.info("auction dataset: %s", root)
    return root


if __name__ == "__main__":
    logging.basicConfig(level=logging.INFO, format="%(asctime)s %(message)s")
    build()
