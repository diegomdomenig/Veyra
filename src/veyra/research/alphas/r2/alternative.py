"""Round-2 alphas from the alternative catalogue (docs/alpha_research/ideas/alternative.md).

AL1 ``fda_decision_reaction_drift``: an FDA decision (a material approval or a complete
response letter) changes a drug company's value by an amount analysts take weeks to settle;
the catalogue reads the first two-day move as an under-reaction to the decision's sign and
trades its continuation. Report: docs/alpha_research/reports/alternative/AL1.md.

Data (``data/clean/alt/fda``, card ``docs/alpha_research/cards/alternative.md``):
- events: material approvals (``material`` and ``status = AP``: original NDA/BLA approvals and
  efficacy supplements) and complete response letters (``letter_type = COMPLETE RESPONSE``);
- the eligible set ``E_drug`` (catalogue D3): a company with a mapped approval row of any kind
  or a lead-sponsor interventional trial registration known in the trailing 1,008 sessions
  (the catalogue's 5 years, capped by decision 12);
- sponsor names the clean table left unmapped only because of FDA abbreviations ("SAREPTA
  THERAPS INC", "HERON THERAPS INC", "ACADIA PHARMS INC") are mapped again here with the
  project's own matcher (``veyra.alt.sponsors.Matcher``) after spelling the abbreviations
  out (``_EXPAND``); ``__nomap`` keeps the clean table's mapping only.
- Only rows known by 2023-12-31 are read.

Timing (decision 1, catalogue D2): an FDA row has no time of day; ``known`` is the session
after the action (or letter) date, row ``k``. The decision may have become public during
session k-1 or after its close, so the reaction is ``REACT = ar[k-1] + ar[k]`` (industry-
adjusted returns of full bars) and ``RZ = REACT / (sqrt 2 * sigma63[k-1])``, with ``sigma63``
the standard deviation of ``ar`` over k-64 .. k-2; both are usable from row k+1, where the
event's score starts. ``__early`` uses the 15:30 snapshot of k instead of its close
(``ar[k-1] + ar_1530[k]``) and starts at row k. Look-back: the event window (at most 63
sessions) plus the 64 sessions of ``sigma63``, the 1,008 sessions of ``E_drug`` and of the
prior-approval count.
"""

from __future__ import annotations

import re
from datetime import date
from functools import lru_cache

import numpy as np
import polars as pl

from veyra import config
from veyra.research import ops
from veyra.research.alphas.base import Ctx, alpha

FAMILY = "AL"
ALT = config.DATA_DIR / "clean" / "alt"
LAST_KNOWN = date(2023, 12, 31)  # never read rows known from 2024 on
CAP = 1008  # decision 12: sessions of look-back for E_drug and the approval history
MIN_LIVE = 3  # catalogue D4: fewer live events on a session -> score 0 for all
MIN_E = 30  # catalogue D4: fewer names in E -> score 0 for all
MIN_IND = 8  # catalogue D2: industry mean needs 8 members, else the market

# FDA sponsor-name abbreviations the clean table's matcher does not expand
_EXPAND = (
    (r"\bTHERAPS\b", "THERAPEUTICS"), (r"\bBIOPHARMS\b", "BIOPHARMACEUTICALS"),
    (r"\bPHARMS\b", "PHARMACEUTICALS"), (r"\bPHARMA\b", "PHARMACEUTICALS"),
    (r"\bHLTHCARE\b", "HEALTHCARE"), (r"\bLABS\b", "LABORATORIES"),
    (r"\bBIOSCIS?\b", "BIOSCIENCES"), (r"\bPRODS\b", "PRODUCTS"), (r"\bINTL\b", "INTERNATIONAL"),
)  # fmt: skip


def _expand(s: str) -> str:
    for a, b in _EXPAND:
        s = re.sub(a, b, s)
    return s


def _remap(df: pl.DataFrame, name_col: str, date_col: str) -> pl.DataFrame:
    """``df`` (with the clean table's ``security_id``) plus the rows its matcher left unmapped
    that map once the FDA abbreviations are spelled out (same matcher, same rules)."""
    from veyra.alt.sponsors import Matcher

    un = df.filter(pl.col("security_id").is_null()).with_columns(
        pl.col(name_col).fill_null("").map_elements(_expand, return_dtype=pl.String).alias("_n")
    )
    un = un.filter(pl.col("_n") != pl.col(name_col).fill_null(""))
    if un.height == 0:
        return df.filter(pl.col("security_id").is_not_null())
    m = Matcher.load().map_events(un.drop("security_id", "map_method", "n_lines"), "_n", date_col)
    m = (
        m.filter(pl.col("security_id").is_not_null())
        .with_columns(pl.concat_str(pl.lit("remap_"), pl.col("map_method")).alias("map_method"))
        .drop("_n")
    )
    return pl.concat([df.filter(pl.col("security_id").is_not_null()), m.select(df.columns)])


@lru_cache(maxsize=2)
def _fda_rows(remap: bool = True) -> pl.DataFrame:
    """Mapped FDA decisions known by 2023-12-31: ``security_id``, ``known``, ``kind`` ("AP"
    material approval, "CRL" complete response letter), ``orig`` (original application),
    ``app`` (application numbers, a list) and ``after_crl`` (an approval of an application
    with an earlier known CRL)."""
    a = pl.read_parquet(ALT / "fda" / "approvals.parquet").filter(
        pl.col("material"), pl.col("status") == "AP", pl.col("known") <= LAST_KNOWN
    )
    a = _remap(a, "sponsor_name", "action_date") if remap else a.drop_nulls("security_id")
    a = a.select(
        "security_id", "known", pl.lit("AP").alias("kind"),
        (pl.col("submission_type") == "ORIG").alias("orig"),
        pl.concat_list(pl.col("application_number")).alias("app"),
    )  # fmt: skip
    r = pl.read_parquet(ALT / "fda" / "crls.parquet").filter(
        pl.col("letter_type") == "COMPLETE RESPONSE", pl.col("known") <= LAST_KNOWN
    )
    r = _remap(r, "company_name", "letter_date") if remap else r.drop_nulls("security_id")
    r = r.select(
        "security_id", "known", pl.lit("CRL").alias("kind"), pl.lit(True).alias("orig"),
        pl.col("application_numbers").alias("app"),
    )  # fmt: skip
    # approvals of an application that had a CRL known before
    crl_app = r.explode("app").group_by("app").agg(pl.col("known").min().alias("crl_known"))
    a_ex = a.with_row_index("_i").explode("app").join(crl_app, on="app", how="left")
    clear = a_ex.group_by("_i").agg((pl.col("crl_known") < pl.col("known")).any().alias("ac"))
    a = a.with_row_index("_i").join(clear, on="_i", how="left").drop("_i")
    a = a.with_columns(pl.col("ac").fill_null(False).alias("after_crl")).drop("ac")
    r = r.with_columns(pl.lit(False).alias("after_crl"))
    return pl.concat([a, r]).unique(["security_id", "known", "kind", "orig", "after_crl"])


@lru_cache(maxsize=2)
def _presence_rows(remap: bool = True) -> pl.DataFrame:
    """(security_id, known) of every mapped approval row (any kind), complete response letter
    and lead-sponsor interventional trial registration known by 2023-12-31: membership of
    ``E_drug``."""
    a = pl.read_parquet(
        ALT / "fda" / "approvals.parquet",
        columns=["security_id", "known", "sponsor_name", "action_date", "map_method", "n_lines"],
    ).filter(pl.col("known") <= LAST_KNOWN)
    a = _remap(a, "sponsor_name", "action_date") if remap else a.drop_nulls("security_id")
    t = (
        pl.scan_parquet(ALT / "trials" / "events.parquet")
        .filter(
            pl.col("event") == "registered",
            pl.col("role") == "lead",
            pl.col("study_type").str.to_uppercase() == "INTERVENTIONAL",
            pl.col("known") <= LAST_KNOWN,
            pl.col("security_id").is_not_null(),
        )  # fmt: skip
        .select("security_id", "known")
        .collect()
    )
    f = _fda_rows(remap).select("security_id", "known")
    return pl.concat([a.select("security_id", "known"), t, f]).unique()


def _rows_cols(p, sec: list[str], known: np.ndarray) -> tuple[np.ndarray, np.ndarray]:
    """Panel column (-1 if absent) and row of the first session on or after ``known``."""
    pos = {s: i for i, s in enumerate(p.ids)}
    col = np.array([pos.get(s, -1) for s in sec], dtype=np.int64)
    dates = p.dates.astype("datetime64[D]")
    k = np.searchsorted(dates, np.asarray(known).astype("datetime64[D]"), "left")
    return col, k


# --------------------------------------------------------------------------- panels


def _ind_adj(p, c: Ctx, r: np.ndarray) -> np.ndarray:
    """``r`` minus the equal-weighted mean of ``r`` over the universe members of the same
    2-digit SIC (at least ``MIN_IND``; else all members), row by row (catalogue D2's ``ar``)."""
    out = np.full(r.shape, np.nan, dtype=np.float32)
    sic, mem = c.sic, p.member
    for t in range(r.shape[0]):
        ok = mem[t] & np.isfinite(r[t])
        if not ok.any():
            continue
        g = np.clip(sic[t].astype(np.int64), 0, None)
        x = r[t, ok].astype(np.float64)
        s = np.bincount(g[ok], weights=x, minlength=100)
        n = np.bincount(g[ok], minlength=100)
        m_all = x.mean()
        gm = np.where(n >= MIN_IND, s / np.maximum(n, 1), m_all)
        out[t] = r[t] - np.where(sic[t] >= 0, gm[g], m_all)
    return out


def _ar(p, c: Ctx) -> np.ndarray:
    """Industry-adjusted daily return (full bars; row t uses the close of t)."""
    return c.get("al_ar", lambda: _ind_adj(p, c, np.asarray(p.ret)))


def _sig(p, c: Ctx) -> np.ndarray:
    """Row t: standard deviation of ``ar`` over t-62 .. t (catalogue's sigma63[t+1])."""
    return c.get("al_sig63", lambda: ops.ts_std(_ar(p, c), 63, min_periods=40))


def _ar1530(p, c: Ctx) -> np.ndarray:
    """Industry-adjusted return from the close of t-1 to 15:30 of t."""
    return c.get("al_ar1530", lambda: _ind_adj(p, c, np.asarray(c.r_1530)))


def _elig(p, c: Ctx, remap: bool = True) -> np.ndarray:
    """``E_drug``: a presence row known within the last ``CAP`` sessions (rows t-1007 .. t)."""

    def f():
        e = _presence_rows(remap)
        col, k = _rows_cols(p, e["security_id"].to_list(), e["known"].to_numpy())
        ok = (col >= 0) & (k < p.T)
        last = np.full((p.T, p.N), -1, dtype=np.int32)
        last[k[ok], col[ok]] = k[ok]
        last = np.maximum.accumulate(last, axis=0)
        rows = np.arange(p.T, dtype=np.int32)[:, None]
        return (last >= 0) & (rows - last < CAP)

    return c.get(f"al_edrug{'' if remap else '_nomap'}", f)


# --------------------------------------------------------------------------- events


def _events(p, c: Ctx, early: bool = False, remap: bool = True) -> pl.DataFrame:
    """One row per company decision on panel ``p``: ``c`` (column), ``k`` (row of ``known``),
    ``s`` (start row: k+1, or k with ``early``), ``kind``, ``orig``, ``after_crl``, ``rz``
    (reaction in units of sqrt 2 * sigma63), ``react``, ``avol`` (log dollar volume of the
    reaction days over their 63-session mean, the larger of the two) and ``nprior`` (the company's earlier
    material approval days known in the last ``CAP`` sessions). Decisions of one company on
    the same row are one event (kind "AP" if any approval, ``orig`` if any original
    application); ``_dedupe`` then applies the 5-session rule."""
    ev = _fda_rows(remap)
    col, k = _rows_cols(p, ev["security_id"].to_list(), ev["known"].to_numpy())
    ok = (col >= 0) & (k >= 65) & (k < p.T)
    ev = ev.filter(pl.Series(ok)).with_columns(pl.Series("c", col[ok]), pl.Series("k", k[ok]))
    ev = ev.group_by("c", "k").agg(
        pl.col("kind").min(), pl.col("orig").any(), pl.col("after_crl").any()
    ).sort("c", "k")  # fmt: skip
    cc, kk = ev["c"].to_numpy(), ev["k"].to_numpy()
    ar, sig = _ar(p, c), _sig(p, c)
    last = (_ar1530(p, c) if early else ar)[kk, cc].astype(np.float64)
    react = ar[kk - 1, cc].astype(np.float64) + last
    with np.errstate(invalid="ignore", divide="ignore"):
        rz = react / (np.sqrt(2.0) * sig[kk - 2, cc].astype(np.float64))
    # prior material approval days of the company (same column) in rows k-CAP .. k-1
    ap = ev["kind"].to_numpy() == "AP"
    nprior = np.zeros(len(kk), dtype=np.int64)
    for j in np.unique(cc):
        idx = np.nonzero(cc == j)[0]
        ka = kk[idx][ap[idx]]
        nprior[idx] = np.searchsorted(ka, kk[idx], "left") - np.searchsorted(
            ka, kk[idx] - CAP, "left"
        )
    # abnormal dollar volume on the reaction days against the mean of k-64 .. k-2 (catalogue
    # D2's avol): k-1 and k, or k-1 only with ``early`` (k's full bar is not known yet)
    dv, dv63 = np.asarray(p.dv), c.dv_mean(63)
    with np.errstate(invalid="ignore", divide="ignore"):
        base = dv63[kk - 2, cc].astype(np.float64)
        av1 = np.log(dv[kk - 1, cc].astype(np.float64) / base)
        av0 = np.log(dv[kk, cc].astype(np.float64) / base)
    avol = av1 if early else np.fmax(av1, av0)
    ev = ev.with_columns(
        pl.Series("rz", rz), pl.Series("react", react), pl.Series("nprior", nprior),
        pl.Series("avol", avol), pl.Series("s", kk if early else kk + 1),
    ).filter(pl.col("rz").is_finite())  # fmt: skip
    return ev


def _dedupe(ev: pl.DataFrame) -> pl.DataFrame:
    """Catalogue AL1: two events of one company within 5 sessions keep the larger |rz|, decided
    when the second is known: a later event with a larger |rz| replaces the earlier one from
    its own start row (``life``: rows an event stays live, cut there), a smaller one is
    dropped. Nothing is removed retroactively."""
    ev = ev.sort("c", "k")
    n = ev.height
    keep = np.ones(n, dtype=bool)
    life = np.full(n, 1 << 30, dtype=np.int64)
    cc, kk, ss = ev["c"].to_numpy(), ev["k"].to_numpy(), ev["s"].to_numpy()
    a = np.abs(ev["rz"].to_numpy())
    last_i = -1
    for i in range(n):
        if last_i >= 0 and cc[i] == cc[last_i] and kk[i] - kk[last_i] < 5:
            if a[i] > a[last_i]:
                life[last_i] = ss[i] - ss[last_i]
                last_i = i
            else:
                keep[i] = False
        else:
            last_i = i
    return ev.with_columns(pl.Series("life", life)).filter(pl.Series(keep))


def _place(p, c: Ctx, ev: pl.DataFrame, x: np.ndarray, h: int, shape: str = "decay",
           elig: np.ndarray | None = None, min_live: int | None = None) -> np.ndarray:  # fmt: skip
    """Catalogue D4: event values ``x`` placed from their start row ``s`` for ``h`` rows,
    ``DECAY`` (x (1 - (t - s) / h)) or ``HOLD``, summed per name; 0 for names in ``elig``
    (default ``E_drug``) with no live event, NaN outside it and outside the universe; no
    score (NaN) for all on sessions with fewer than ``MIN_LIVE`` (or ``min_live``) live names
    or ``MIN_E`` eligible names."""
    s, cc, life = ev["s"].to_numpy(), ev["c"].to_numpy(), ev["life"].to_numpy()
    ok = np.isfinite(x) & (x != 0)
    s, cc, life, x = s[ok], cc[ok], life[ok], x[ok].astype(np.float64)
    out = np.zeros((p.T, p.N), dtype=np.float64)
    live = np.zeros((p.T, p.N), dtype=bool)
    for a in range(h):
        ra = s + a
        m = (ra < p.T) & (a < life)
        w = (1.0 - a / h) if shape == "decay" else 1.0
        np.add.at(out, (ra[m], cc[m]), x[m] * w)
        live[ra[m], cc[m]] = True
    e = (_elig(p, c) if elig is None else elig) & c.univ
    dead = ((live & e).sum(axis=1) < (MIN_LIVE if min_live is None else min_live)) | (
        e.sum(axis=1) < MIN_E
    )
    out = np.where(e, out, np.nan)
    # the catalogue's "0 for all" on such sessions is written as no score (NaN): an all-zero
    # row is still a score, and the evaluator's smoothing then carries the last live
    # session's book, rescaled to full size, through every dead session (a 2015 event held
    # into 2016); with NaN the smoothed book expires after two half-lives
    out[dead] = np.nan
    return out.astype(np.float32)


def _x(ev: pl.DataFrame, form: str = "thr") -> np.ndarray:
    """Event value: ``thr`` clip(rz, +-4) where |rz| >= 1 else 0 (the catalogue's); ``thr2``
    the same with |rz| >= 2; ``cont`` clip(rz, +-4); ``sign`` +1 for an approval, -1 for a
    letter; ``vol`` clip(rz, +-4) * clip(avol, 0, 2) (the reaction weighted by its abnormal
    volume, 0 without one)."""
    rz = ev["rz"].to_numpy()
    if form == "vol":
        av = np.clip(np.nan_to_num(ev["avol"].to_numpy(), nan=0.0), 0.0, 2.0)
        return np.clip(rz, -4.0, 4.0) * av
    if form in ("thr", "thr2"):
        t = 1.0 if form == "thr" else 2.0
        return np.where(np.abs(rz) >= t, np.clip(rz, -4.0, 4.0), 0.0)
    if form == "cont":
        return np.clip(rz, -4.0, 4.0)
    if form == "sign":
        return np.where(ev["kind"].to_numpy() == "AP", 1.0, -1.0)
    raise ValueError(form)


def _score(p, c: Ctx, form: str = "thr", h: int = 20, shape: str = "decay", where=None,
           early: bool = False, remap: bool = True, elig: str = "drug",
           delay: int = 0, min_live: int | None = None) -> np.ndarray:  # fmt: skip
    """``delay``: the event's window starts ``delay`` rows after its usual start; ``min_live``
    replaces the catalogue's ``MIN_LIVE``."""
    ev = _events(p, c, early=early, remap=remap)
    if where is not None:
        ev = ev.filter(where)
    ev = _dedupe(ev).with_columns(pl.col("s") + delay)
    e = {"drug": _elig(p, c, remap), "all": c.univ}[elig]
    return _place(p, c, ev, _x(ev, form), h, shape, e, min_live)


# --------------------------------------------------------------------------- AL1

_N = "r2_al1_fda_decision_reaction_drift"
_DESC = (
    "AL1: FDA material approvals and complete response letters, signed by the two-day "
    "industry-adjusted reaction RZ (ar[k-1] + ar[k] over sqrt 2 sigma63), from the session "
    "after; E_drug (approval or trial sponsor in the trailing 1,008 sessions) scores 0 "
    "without a live event"
)
_AP = pl.col("kind") == "AP"


@alpha(_N, FAMILY, "AL1", _DESC + "; x = clip(RZ, +-4) where |RZ| >= 1, decayed linearly over "
       "20 sessions (catalogue main, variant a)", horizon="weeks")  # fmt: skip
def al1_main(p, c):
    return _score(p, c)


@alpha(f"{_N}__hold10", FAMILY, "AL1", _DESC + "; x held 10 sessions (variant b)",
       horizon="weeks")  # fmt: skip
def al1_hold10(p, c):
    return _score(p, c, h=10, shape="hold")


@alpha(f"{_N}__d40", FAMILY, "AL1", _DESC + "; x decayed over 40 sessions (variant c)",
       horizon="1-3m")  # fmt: skip
def al1_d40(p, c):
    return _score(p, c, h=40)


@alpha(f"{_N}__ap", FAMILY, "AL1", _DESC + "; approvals only (variant d), decayed over 20",
       horizon="weeks")  # fmt: skip
def al1_ap(p, c):
    return _score(p, c, where=_AP)


@alpha(f"{_N}__crlclear", FAMILY, "AL1", _DESC + "; letters and the approvals of applications "
       "with an earlier letter only (variant e), decayed over 20", horizon="weeks")  # fmt: skip
def al1_crlclear(p, c):
    return _score(p, c, where=(pl.col("kind") == "CRL") | pl.col("after_crl"))


@alpha(f"{_N}__ap_cont", FAMILY, "AL1", _DESC + "; approvals only, x = clip(RZ, +-4) without "
       "the |RZ| >= 1 threshold, decayed over 20", horizon="weeks")  # fmt: skip
def al1_ap_cont(p, c):
    return _score(p, c, form="cont", where=_AP)


@alpha(f"{_N}__ap_early", FAMILY, "AL1", _DESC + "; approvals only, the reaction to 15:30 of "
       "the known session (ar[k-1] + ar_1530[k]) and the score from that session, decayed "
       "over 20", horizon="weeks")  # fmt: skip
def al1_ap_early(p, c):
    return _score(p, c, where=_AP, early=True)


@alpha(f"{_N}__ap_unsigned", FAMILY, "AL1", _DESC + "; control: approvals only, x = +1 "
       "whatever the reaction, decayed over 20", horizon="weeks")  # fmt: skip
def al1_ap_unsigned(p, c):
    return _score(p, c, form="sign", where=_AP)


@alpha(f"{_N}__ap_few", FAMILY, "AL1", _DESC + "; approvals only, companies with at most 3 "
       "earlier material approval days in the trailing 1,008 sessions, decayed over 20",
       horizon="weeks")  # fmt: skip
def al1_ap_few(p, c):
    return _score(p, c, where=_AP & (pl.col("nprior") <= 3))


@alpha(f"{_N}__ap_univ", FAMILY, "AL1", _DESC + "; approvals only, the whole universe as the "
       "zero-score control group instead of E_drug, decayed over 20", horizon="weeks")  # fmt: skip
def al1_ap_univ(p, c):
    return _score(p, c, where=_AP, elig="all")


@alpha(f"{_N}__ap_z", FAMILY, "AL1", _DESC + "; approvals only, decayed over 20, z-scored (the "
       "size of the reaction sets the weight)", horizon="weeks", transform="z")  # fmt: skip
def al1_ap_z(p, c):
    return _score(p, c, where=_AP)


@alpha(f"{_N}__nomap", FAMILY, "AL1", _DESC + "; catalogue main on the clean table's mapping "
       "only (no abbreviation re-mapping)", horizon="weeks")  # fmt: skip
def al1_nomap(p, c):
    return _score(p, c, remap=False)


# second batch (after the first 12): FDA decisions as a group move the stock no more than
# noise (32% of approvals have |RZ| >= 1, as a normal variable would), the event-level drift
# is about 0 at 1-5 and 6-20 sessions (slope on RZ t -0.3) and negative at 21-40 (t -2.2),
# and the book is thin (3-4 live names on 35-40% of sessions). The next ones look for the
# decisions that are news (volume, size of the move, original applications), for breadth
# (longer windows, no threshold) and test the later window.


@alpha(f"{_N}__ap_avol", FAMILY, "AL1", _DESC + "; approvals only, x = clip(RZ, +-4) for "
       "reactions with at least double the 63-session mean dollar volume on k-1 or k (the "
       "market noticed), decayed over 20", horizon="weeks")  # fmt: skip
def al1_ap_avol(p, c):
    return _score(p, c, form="cont", where=_AP & (pl.col("avol") >= np.log(2.0)))


@alpha(f"{_N}__ap_r2_d40", FAMILY, "AL1", _DESC + "; approvals only, x = clip(RZ, +-4) where "
       "|RZ| >= 2 (beyond noise), decayed over 40", horizon="1-3m")  # fmt: skip
def al1_ap_r2_d40(p, c):
    return _score(p, c, form="thr2", h=40, where=_AP)


@alpha(f"{_N}__ap_cont_d40", FAMILY, "AL1", _DESC + "; approvals only, x = clip(RZ, +-4) "
       "without threshold, decayed over 40 (breadth)", horizon="1-3m")  # fmt: skip
def al1_ap_cont_d40(p, c):
    return _score(p, c, form="cont", h=40, where=_AP)


@alpha(f"{_N}__ap_late", FAMILY, "AL1", _DESC + "; approvals only, the catalogue's x decayed "
       "over 20 from 21 sessions after the reaction (rows k+21 .. k+40: does the drift come "
       "late, or reverse?)", horizon="1-3m")  # fmt: skip
def al1_ap_late(p, c):
    return _score(p, c, where=_AP, delay=20)


@alpha(f"{_N}__ap_orig", FAMILY, "AL1", _DESC + "; original NDA/BLA approvals only (a new "
       "drug, not a supplement), decayed over 20", horizon="weeks")  # fmt: skip
def al1_ap_orig(p, c):
    return _score(p, c, where=_AP & pl.col("orig"))


@alpha(f"{_N}__ap_univ_d40", FAMILY, "AL1", _DESC + "; approvals only, the whole universe as "
       "the control group, decayed over 40", horizon="1-3m")  # fmt: skip
def al1_ap_univ_d40(p, c):
    return _score(p, c, h=40, where=_AP, elig="all")


@alpha(f"{_N}__ap_univ_cont", FAMILY, "AL1", _DESC + "; approvals only, the whole universe as "
       "the control group, x = clip(RZ, +-4) without threshold, decayed over 20",
       horizon="weeks")  # fmt: skip
def al1_ap_univ_cont(p, c):
    return _score(p, c, form="cont", where=_AP, elig="all")


@alpha(f"{_N}__ap_d63", FAMILY, "AL1", _DESC + "; approvals only, decayed over 63 sessions",
       horizon="1-3m")  # fmt: skip
def al1_ap_d63(p, c):
    return _score(p, c, h=63, where=_AP)


# third batch: the volume-confirmed reaction (``__ap_avol``) is the first expression with an
# edge (styled 0.46 at h2, IC positive at lags 1-7 and negative after); its plateau over the
# volume threshold, the window, the event set, the control group and the mapping, and the
# complement (reactions without volume).
_AVOL = pl.col("avol") >= np.log(2.0)


def _avol_desc(what: str) -> str:
    return _DESC + "; " + what


@alpha(f"{_N}__ap_avol15", FAMILY, "AL1", _avol_desc("approvals only, reactions with at least "
       "1.5 times the mean dollar volume, x = clip(RZ, +-4), decayed over 20"),
       horizon="weeks")  # fmt: skip
def al1_ap_avol15(p, c):
    return _score(p, c, form="cont", where=_AP & (pl.col("avol") >= np.log(1.5)))


@alpha(f"{_N}__ap_avol3", FAMILY, "AL1", _avol_desc("approvals only, reactions with at least 3 "
       "times the mean dollar volume, x = clip(RZ, +-4), decayed over 20"),
       horizon="weeks")  # fmt: skip
def al1_ap_avol3(p, c):
    return _score(p, c, form="cont", where=_AP & (pl.col("avol") >= np.log(3.0)))


@alpha(f"{_N}__ap_avol_d10", FAMILY, "AL1", _avol_desc("approvals only, volume-confirmed "
       "reactions (2x), x = clip(RZ, +-4), decayed over 10"), horizon="weeks")  # fmt: skip
def al1_ap_avol_d10(p, c):
    return _score(p, c, form="cont", h=10, where=_AP & _AVOL)


@alpha(f"{_N}__ap_avol_d40", FAMILY, "AL1", _avol_desc("approvals only, volume-confirmed "
       "reactions (2x), x = clip(RZ, +-4), decayed over 40"), horizon="1-3m")  # fmt: skip
def al1_ap_avol_d40(p, c):
    return _score(p, c, form="cont", h=40, where=_AP & _AVOL)


@alpha(f"{_N}__avol", FAMILY, "AL1", _avol_desc("approvals and letters, volume-confirmed "
       "reactions (2x), x = clip(RZ, +-4), decayed over 20"), horizon="weeks")  # fmt: skip
def al1_avol(p, c):
    return _score(p, c, form="cont", where=_AVOL)


@alpha(f"{_N}__ap_avol_univ", FAMILY, "AL1", _avol_desc("approvals only, volume-confirmed "
       "reactions (2x), x = clip(RZ, +-4), decayed over 20, the whole universe as the control "
       "group"), horizon="weeks")  # fmt: skip
def al1_ap_avol_univ(p, c):
    return _score(p, c, form="cont", where=_AP & _AVOL, elig="all")


@alpha(f"{_N}__ap_avol_thr", FAMILY, "AL1", _avol_desc("approvals only, volume-confirmed "
       "reactions (2x) with |RZ| >= 1, x = clip(RZ, +-4), decayed over 20"),
       horizon="weeks")  # fmt: skip
def al1_ap_avol_thr(p, c):
    return _score(p, c, where=_AP & _AVOL)


@alpha(f"{_N}__ap_novol", FAMILY, "AL1", _avol_desc("diagnostic: approvals only, reactions "
       "WITHOUT doubled dollar volume, x = clip(RZ, +-4), decayed over 20"),
       horizon="weeks")  # fmt: skip
def al1_ap_novol(p, c):
    return _score(p, c, form="cont", where=_AP & ~_AVOL)


@alpha(f"{_N}__ap_avol_z", FAMILY, "AL1", _avol_desc("approvals only, volume-confirmed "
       "reactions (2x), x = clip(RZ, +-4), decayed over 20, z-scored"), horizon="weeks",
       transform="z")  # fmt: skip
def al1_ap_avol_z(p, c):
    return _score(p, c, form="cont", where=_AP & _AVOL)


@alpha(f"{_N}__ap_avol_nomap", FAMILY, "AL1", _avol_desc("approvals only, volume-confirmed "
       "reactions (2x), x = clip(RZ, +-4), decayed over 20, on the clean table's mapping "
       "only"), horizon="weeks")  # fmt: skip
def al1_ap_avol_nomap(p, c):
    return _score(p, c, form="cont", where=_AP & _AVOL, remap=False)


# fourth batch: the volume threshold is no plateau (1.5x 0.08, 2x 0.46, 3x 0.11 styled) and
# adding |RZ| >= 1 to it loses (-0.23). The 2x book is live on 16% of sessions (4% at H = 10)
# with 3-4 names, so each threshold changes which sessions trade at all (the catalogue's
# 3-live-names rule). Event level, the volume-confirmed slope on RZ is +25 bp per unit over
# sessions 1-5 (t 1.1), the rest negative. Next: a continuous volume weight instead of a
# threshold, and the threshold versions without the 3-live-names rule.


@alpha(f"{_N}__ap_rzvol", FAMILY, "AL1", _DESC + "; approvals only, x = clip(RZ, +-4) * "
       "clip(avol, 0, 2) (the reaction weighted by the log abnormal dollar volume of k-1 or k), "
       "decayed over 20", horizon="weeks")  # fmt: skip
def al1_ap_rzvol(p, c):
    return _score(p, c, form="vol", where=_AP)


@alpha(f"{_N}__ap_rzvol_d10", FAMILY, "AL1", _DESC + "; approvals only, x = clip(RZ, +-4) * "
       "clip(avol, 0, 2), decayed over 10", horizon="weeks")  # fmt: skip
def al1_ap_rzvol_d10(p, c):
    return _score(p, c, form="vol", h=10, where=_AP)


@alpha(f"{_N}__ap_avol_live1", FAMILY, "AL1", _avol_desc("approvals only, volume-confirmed "
       "reactions (2x), x = clip(RZ, +-4), decayed over 20, scored on every session with a "
       "live event (no 3-live-names rule)"), horizon="weeks")  # fmt: skip
def al1_ap_avol_live1(p, c):
    return _score(p, c, form="cont", where=_AP & _AVOL, min_live=1)


@alpha(f"{_N}__ap_avol_d10_live1", FAMILY, "AL1", _avol_desc("approvals only, volume-confirmed "
       "reactions (2x), x = clip(RZ, +-4), decayed over 10, scored on every session with a "
       "live event"), horizon="weeks")  # fmt: skip
def al1_ap_avol_d10_live1(p, c):
    return _score(p, c, form="cont", h=10, where=_AP & _AVOL, min_live=1)


@alpha(f"{_N}__ap_avol15_live1", FAMILY, "AL1", _avol_desc("approvals only, reactions with "
       "at least 1.5 times the mean dollar volume, x = clip(RZ, +-4), decayed over 20, scored "
       "on every session with a live event"), horizon="weeks")  # fmt: skip
def al1_ap_avol15_live1(p, c):
    return _score(p, c, form="cont", where=_AP & (pl.col("avol") >= np.log(1.5)), min_live=1)


# =========================================================================== AL23
# AL23 ``rec_event_surge``: recall events against the company's own rate. Repeated recalls
# reveal a failing quality system; investors treat each recall as isolated, so the pattern is
# priced late (catalogue section C). Report: docs/alpha_research/reports/alternative/AL23.md.
#
# Data: ``fda/recalls.parquet`` (enforcement reports from 2012-06; mapped rows only, known by
# 2023-12-31). A recall event is one ``event_id`` of one company; its class is the most
# serious ``classification`` among its rows known so far (a row known later with a more
# serious class adds the difference of the weights on its own row: nothing is changed
# retroactively). ``known`` is the session after the weekly report and counts from that row
# (catalogue D0/D4: no reaction is used, so the event starts at k). Events are summed per
# company (columns sharing a CIK) and the score goes to the company's universe line.
#
# Construction (catalogue): ``c`` = weighted count (3 Class I, 1 Class II, 0.25 Class III) of
# events known in the trailing ``a`` sessions (rows t-a+1 .. t; 126 = 6 months); ``lam`` =
# the count in the ``b`` = 504 sessions (24 months) before, times a / b_eff, where b_eff is
# the number of those sessions with the recall table running (from 2012-06-21) and the
# company's line on the panel. With b_eff under 252 sessions (12 months) ``lam`` is the
# median own rate of the eligible companies with a recall in their (valid) base window, and
# before any company has 12 months of base (to 2013-12) the median ``c`` of the eligible
# companies with a recall. ``x`` = -SURGE(c, lam) = -(c - lam) / sqrt(lam + 1), 0 when c = 0.
# ``SLOW(x, E_fda, M)``: recomputed on the first session of each month, ranked within E_fda
# (pct rank - 0.5) and carried to the next recomputation. Sessions with fewer than 30
# eligible names or fewer than 3 with a recall in the window have no score (NaN, not 0; see
# AL1). Before the recent window is fully inside the table (2012-06 + a) there is no score.
#
# E_fda (catalogue D3, 5 years capped at 1,008 sessions by decision 12): E_drug of AL1, or a
# mapped 510(k) / PMA decision, or a mapped recall known in the trailing 1,008 sessions.
# Look-back: at most a + b = 756 sessions of recalls (a = 252), 1,008 of E_fda.

REC_START = date(2012, 6, 21)  # first ``known`` of the recall table
_CLS = {"Class I": 1, "Class II": 2, "Class III": 3}
_WCAT = (3.0, 1.0, 0.25)  # catalogue weights of Class I, II, III


@lru_cache(maxsize=1)
def _recall_rows() -> pl.DataFrame:
    """Mapped recall product rows known by 2023-12-31: ``security_id``, ``known``, ``event_id``,
    ``kind`` (drug, device, food), ``map_method`` and ``cls`` (1 Class I, the most serious, ..
    3; rows without a class count as 3)."""
    r = pl.read_parquet(
        ALT / "fda" / "recalls.parquet",
        columns=["security_id", "known", "event_id", "kind", "classification", "map_method"],
    ).filter(pl.col("known") <= LAST_KNOWN, pl.col("security_id").is_not_null())
    cls = pl.col("classification").replace_strict(_CLS, default=3, return_dtype=pl.Int8)
    return r.with_columns(cls.alias("cls")).drop("classification")


@lru_cache(maxsize=1)
def _device_rows() -> pl.DataFrame:
    """(security_id, known) of mapped 510(k) and PMA decisions known by 2023-12-31 (E_dev)."""
    out = []
    for f in ("device_510k", "device_pma"):
        d = pl.read_parquet(ALT / "fda" / f"{f}.parquet", columns=["security_id", "known"])
        out.append(d.filter(pl.col("known") <= LAST_KNOWN, pl.col("security_id").is_not_null()))
    return pl.concat(out).unique()


def _multi(p) -> list[np.ndarray]:
    """Column groups of panel ``p`` that are one company (two or more lines sharing a CIK)."""
    by: dict[str, list[int]] = {}
    for j, k in enumerate(p.cik):
        if k:
            by.setdefault(k, []).append(j)
    return [np.array(v) for v in by.values() if len(v) > 1]


def _co_sum(p, x: np.ndarray) -> np.ndarray:
    """``x`` (T, N) with each column replaced by the sum over its company's columns."""
    for g in _multi(p):
        x[:, g] = x[:, g].sum(axis=1, keepdims=True)
    return x


def _daily(p, df: pl.DataFrame, w: np.ndarray) -> np.ndarray:
    """(T, N) float64: the sum of ``w`` over the rows of ``df`` on the session of their
    ``known`` (first session on or after it), per company."""
    col, k = _rows_cols(p, df["security_id"].to_list(), df["known"].to_numpy())
    ok = (col >= 0) & (k < p.T)
    out = np.zeros((p.T, p.N), dtype=np.float64)
    np.add.at(out, (k[ok], col[ok]), np.asarray(w, dtype=np.float64)[ok])
    return _co_sum(p, out)


def _present(p, df: pl.DataFrame) -> np.ndarray:
    """(T, N) bool: the company has a row of ``df`` known in rows t-1007 .. t."""
    d = _daily(p, df, np.ones(df.height)) > 0
    rows = np.arange(p.T, dtype=np.int32)[:, None]
    last = np.maximum.accumulate(np.where(d, rows, np.int32(-1)), axis=0)
    return (last >= 0) & (rows - last < CAP)


def _efda(p, c: Ctx, which: str = "fda") -> np.ndarray:
    """Eligible set: ``fda`` E_fda (E_drug of AL1, a device decision or a recall in the
    trailing 1,008 sessions), ``rec`` recalls only, ``all`` the universe; universe lines only."""
    if which == "all":
        return c.univ

    def f():
        e = _present(p, _recall_rows().select("security_id", "known"))
        if which == "fda":
            ed = _elig(p, c).astype(np.float64)
            e = e | (_co_sum(p, ed) > 0) | _present(p, _device_rows())
        return e

    return c.get(f"al23_e_{which}", f) & c.univ


def _recall_daily(p, unit: str = "ev", w: tuple = _WCAT, kinds: tuple | None = None,
                  strict: bool = False) -> np.ndarray:  # fmt: skip
    """(T, N) recall weight known on each session per company. ``unit``: ``ev`` events, their
    class weight ``w`` (a later, more serious row of the event adds the difference on its own
    row); ``n`` events, 1 each (on the first row known); ``rows`` product rows, each its class
    weight. ``kinds`` keeps only those kinds (device, drug, food); ``strict`` only rows mapped
    by an exact name match (catalogue D7)."""
    r = _recall_rows()
    if strict:
        r = r.filter(pl.col("map_method") == "exact")
    if kinds is not None:
        r = r.filter(pl.col("kind").is_in(list(kinds)))
    wt = np.asarray(w, dtype=np.float64)
    if unit == "rows":
        return _daily(p, r, wt[r["cls"].to_numpy() - 1])
    e = (
        r.group_by("security_id", "event_id", "known")
        .agg(pl.col("cls").min())
        .sort("security_id", "event_id", "known")
        .with_columns(pl.col("cls").cum_min().over("security_id", "event_id").alias("cm"))
    )
    first = e.select(pl.struct("security_id", "event_id").is_first_distinct()).to_series()
    if unit == "n":
        return _daily(p, e.filter(first), np.ones(int(first.sum())))
    now = wt[e["cm"].to_numpy() - 1]
    prev = np.where(first.to_numpy(), 0.0, np.roll(now, 1))
    return _daily(p, e, now - prev)


def _months(p, freq: str) -> np.ndarray:
    """Recomputation rows: first session of each month (``M``) or week (``W``), or all (``D``)."""
    d = p.dates.astype("datetime64[D]")
    if freq == "D":
        return np.arange(p.T)
    key = d.astype("datetime64[M]") if freq == "M" else (d - ((d.astype(np.int64) - 4) % 7))
    return np.nonzero(np.r_[True, key[1:] != key[:-1]])[0]


def _surge(p, c: Ctx, a: int = 126, b: int = 504, unit: str = "ev", w: tuple = _WCAT,
           kinds: tuple | None = None, form: str = "surge", elig: str = "fda",
           freq: str = "M", minb: int = 252, thr: float | None = None, own_only: bool = False,
           raw: bool = False, strict: bool = False) -> np.ndarray:  # fmt: skip
    """AL23 score (see the block comment). ``form``: ``surge`` -SURGE, 0 when c = 0 (the
    catalogue); ``surge0`` -SURGE also when c = 0 (a quiet window against a high own rate
    scores positive); ``neg`` min(-SURGE, 0) (surges only); ``level`` -c (no own rate).
    ``thr``: x = -1 where SURGE >= thr (and c > 0), else 0. ``own_only``: names without 12
    months of own base score 0 (no fallback rate). ``raw``: x itself instead of its rank
    within E (for the z transform). A recomputation with fewer than 3 names with x != 0 has
    no score."""
    d = _recall_daily(p, unit, w, kinds, strict)
    C = np.zeros((p.T + 1, p.N), dtype=np.float64)
    np.cumsum(d, axis=0, out=C[1:])
    del d
    dates = p.dates.astype("datetime64[D]")
    r0 = int(np.searchsorted(dates, np.datetime64(REC_START, "D"), "left"))
    on = np.isfinite(np.asarray(p.logp)) & (np.arange(p.T)[:, None] >= r0)
    F = np.zeros((p.T + 1, p.N), dtype=np.int32)
    np.cumsum(on, axis=0, out=F[1:])
    E = _efda(p, c, elig)
    rows = _months(p, freq)
    rows = rows[rows + 1 - a >= r0]
    val = np.full((len(rows), p.N), np.nan, dtype=np.float32)
    for i, t in enumerate(rows):
        e = E[t]
        if e.sum() < MIN_E:
            continue
        t1, t0 = t + 1 - a, max(t + 1 - a - b, 0)
        cnt = C[t + 1, e] - C[t1, e]
        if (cnt > 0).sum() < MIN_LIVE:
            continue
        base, beff = C[t1, e] - C[t0, e], (F[t1, e] - F[t0, e]).astype(np.float64)
        valid = beff >= minb
        with np.errstate(invalid="ignore", divide="ignore"):
            own = base * a / beff
        pool = own[valid & (base > 0)]
        fb = np.median(pool) if len(pool) else np.median(cnt[cnt > 0])
        lam = np.where(valid, own, fb)
        sg = (cnt - lam) / np.sqrt(lam + 1.0)
        x = {"surge": np.where(cnt > 0, -sg, 0.0), "surge0": -sg,
             "neg": np.where(cnt > 0, np.minimum(-sg, 0.0), 0.0), "level": -cnt}[form]  # fmt: skip
        if thr is not None:
            x = np.where((cnt > 0) & (sg >= thr), -1.0, 0.0)
        if own_only:
            x = np.where(valid, x, 0.0)
        if (x != 0).sum() < MIN_LIVE:
            continue
        out = np.full(p.N, np.nan)
        out[e] = x
        val[i] = out if raw else ops.cs_rank(out[None, :])[0]
    if not len(rows):
        return np.full((p.T, p.N), np.nan, dtype=np.float32)
    pos = np.searchsorted(rows, np.arange(p.T), "right") - 1
    s = np.where(pos[:, None] >= 0, val[np.clip(pos, 0, None)], np.nan)
    return np.where(c.univ, s, np.nan).astype(np.float32)


_N23 = "r2_al23_rec_event_surge"
_D23 = (
    "AL23: FDA recall events per company against its own rate, x = -SURGE(c, lam) = -(c - lam)"
    " / sqrt(lam + 1), 0 when c = 0; lam from the 24 months before the window (median own rate"
    " where under 12 months of base); ranked within E_fda (approval, trial, device decision or "
    "recall in the trailing 1,008 sessions), recomputed monthly"
)
_W6 = "c = class-weighted events (3 I, 1 II, 0.25 III) known in the trailing 6 months"


@alpha(_N23, FAMILY, "AL23", _D23 + "; " + _W6 + " (catalogue main)", horizon="3-12m")
def al23_main(p, c):
    return _surge(p, c)


@alpha(f"{_N23}__m3", FAMILY, "AL23", _D23 + "; c over the trailing 3 months (63 sessions)",
       horizon="3-12m")  # fmt: skip
def al23_m3(p, c):
    return _surge(p, c, a=63)


@alpha(f"{_N23}__m12", FAMILY, "AL23", _D23 + "; c over the trailing 12 months (252 sessions)",
       horizon="3-12m")  # fmt: skip
def al23_m12(p, c):
    return _surge(p, c, a=252)


@alpha(f"{_N23}__unw", FAMILY, "AL23", _D23 + "; unweighted events in the trailing 6 months",
       horizon="3-12m")  # fmt: skip
def al23_unw(p, c):
    return _surge(p, c, unit="n")


@alpha(f"{_N23}__rows", FAMILY, "AL23", _D23 + "; class-weighted product rows instead of "
       "events in the trailing 6 months (catalogue size?)", horizon="3-12m")  # fmt: skip
def al23_rows(p, c):
    return _surge(p, c, unit="rows")


@alpha(f"{_N23}__dev", FAMILY, "AL23", _D23 + "; device recall events only, class-weighted, "
       "trailing 6 months", horizon="3-12m")  # fmt: skip
def al23_dev(p, c):
    return _surge(p, c, kinds=("device",))


@alpha(f"{_N23}__c0", FAMILY, "AL23", _D23 + "; " + _W6 + "; -SURGE also where c = 0 (a "
       "quiet half-year against a high own rate scores positive)", horizon="3-12m")  # fmt: skip
def al23_c0(p, c):
    return _surge(p, c, form="surge0")


@alpha(f"{_N23}__level", FAMILY, "AL23", _D23 + "; control: x = -c (the class-weighted count "
       "of the trailing 6 months, no own rate)", horizon="3-12m")  # fmt: skip
def al23_level(p, c):
    return _surge(p, c, form="level")


@alpha(f"{_N23}__neg", FAMILY, "AL23", _D23 + "; " + _W6 + "; surges only, x = min(-SURGE, "
       "0)", horizon="3-12m")  # fmt: skip
def al23_neg(p, c):
    return _surge(p, c, form="neg")


@alpha(f"{_N23}__rec", FAMILY, "AL23", _D23 + "; " + _W6 + "; eligible set: companies with a "
       "mapped recall in the trailing 1,008 sessions only", horizon="3-12m")  # fmt: skip
def al23_rec(p, c):
    return _surge(p, c, elig="rec")


@alpha(f"{_N23}__univ", FAMILY, "AL23", _D23 + "; " + _W6 + "; the whole universe as the "
       "eligible set (0 for names without a recall)", horizon="3-12m")  # fmt: skip
def al23_univ(p, c):
    return _surge(p, c, elig="all")


@alpha(f"{_N23}__wk", FAMILY, "AL23", _D23 + "; " + _W6 + "; recomputed weekly",
       horizon="3-12m")  # fmt: skip
def al23_wk(p, c):
    return _surge(p, c, freq="W")


@alpha(f"{_N23}__cls1", FAMILY, "AL23", _D23 + "; Class I events only (1 each), trailing 6 "
       "months", horizon="3-12m")  # fmt: skip
def al23_cls1(p, c):
    return _surge(p, c, w=(1.0, 0.0, 0.0))


# second batch (after the first 13): the edge sits in the surge tail. Monthly cross-sections
# of E_fda (2012-2021): names with SURGE >= 2 (about 8 a month) trail by 77 bp over the next
# 21 sessions, 92 bp over 22-63 and 148 bp over 64-126, in 7 of 9 years; SURGE 0-2 is mixed
# (positive in 2012-14), and names below their own rate do not outperform (big ones lag). The
# next ones keep the surges only, test the threshold, the window, the base, the control
# group, the recomputation and the weighting.
_S2 = "surges only, x = min(-SURGE, 0)"


@alpha(f"{_N23}__flag2", FAMILY, "AL23", _D23 + "; " + _W6 + "; x = -1 where SURGE >= 2, "
       "else 0", horizon="3-12m")  # fmt: skip
def al23_flag2(p, c):
    return _surge(p, c, thr=2.0)


@alpha(f"{_N23}__flag1", FAMILY, "AL23", _D23 + "; " + _W6 + "; x = -1 where SURGE >= 1, "
       "else 0", horizon="3-12m")  # fmt: skip
def al23_flag1(p, c):
    return _surge(p, c, thr=1.0)


@alpha(f"{_N23}__neg_unw", FAMILY, "AL23", _D23 + "; unweighted events in the trailing 6 "
       "months; " + _S2, horizon="3-12m")  # fmt: skip
def al23_neg_unw(p, c):
    return _surge(p, c, unit="n", form="neg")


@alpha(f"{_N23}__neg_m3", FAMILY, "AL23", _D23 + "; c over the trailing 3 months; " + _S2,
       horizon="3-12m")  # fmt: skip
def al23_neg_m3(p, c):
    return _surge(p, c, a=63, form="neg")


@alpha(f"{_N23}__neg_m9", FAMILY, "AL23", _D23 + "; c over the trailing 9 months (189 "
       "sessions); " + _S2, horizon="3-12m")  # fmt: skip
def al23_neg_m9(p, c):
    return _surge(p, c, a=189, form="neg")


@alpha(f"{_N23}__neg_rec", FAMILY, "AL23", _D23 + "; " + _W6 + "; " + _S2 + "; eligible set: "
       "companies with a mapped recall in the trailing 1,008 sessions only",
       horizon="3-12m")  # fmt: skip
def al23_neg_rec(p, c):
    return _surge(p, c, form="neg", elig="rec")


@alpha(f"{_N23}__neg_d", FAMILY, "AL23", _D23 + "; " + _W6 + "; " + _S2 + "; recomputed "
       "every session", horizon="3-12m")  # fmt: skip
def al23_neg_d(p, c):
    return _surge(p, c, form="neg", freq="D")


@alpha(f"{_N23}__neg_z", FAMILY, "AL23", _D23 + "; " + _W6 + "; " + _S2 + "; the value "
       "itself z-scored (the size of the surge sets the weight)", horizon="3-12m",
       transform="z")  # fmt: skip
def al23_neg_z(p, c):
    return _surge(p, c, form="neg", raw=True)


@alpha(f"{_N23}__neg_b12", FAMILY, "AL23", _D23 + "; " + _W6 + "; " + _S2 + "; own rate from "
       "the 12 months (252 sessions) before the window instead of 24", horizon="3-12m")  # fmt: skip
def al23_neg_b12(p, c):
    return _surge(p, c, b=252, form="neg", minb=189)


@alpha(f"{_N23}__neg_own", FAMILY, "AL23", _D23 + "; " + _W6 + "; " + _S2 + "; own rate only: "
       "names without 12 months of base score 0 (no median fallback)", horizon="3-12m")  # fmt: skip
def al23_neg_own(p, c):
    return _surge(p, c, form="neg", own_only=True)


# third batch: a flag on SURGE >= 1 (x = -1, else 0) is the best so far (styled 1.03 at h0,
# positive in 8 of 9 years, top 10 names 36% of P&L); the continuous forms trail it. Its
# plateau over the threshold, the window, the weighting, the control group, the kind of
# recall (generic-drug makers vs device makers), the mapping and the recomputation.
_F1 = "x = -1 where SURGE >= 1, else 0"


def _flag(desc: str) -> str:
    return _D23 + "; " + desc


@alpha(f"{_N23}__flag0", FAMILY, "AL23", _flag(_W6 + "; x = -1 where SURGE >= 0 (c above the "
       "own rate), else 0"), horizon="3-12m")  # fmt: skip
def al23_flag0(p, c):
    return _surge(p, c, thr=0.0)


@alpha(f"{_N23}__flag05", FAMILY, "AL23", _flag(_W6 + "; x = -1 where SURGE >= 0.5, else 0"),
       horizon="3-12m")  # fmt: skip
def al23_flag05(p, c):
    return _surge(p, c, thr=0.5)


@alpha(f"{_N23}__flag15", FAMILY, "AL23", _flag(_W6 + "; x = -1 where SURGE >= 1.5, else 0"),
       horizon="3-12m")  # fmt: skip
def al23_flag15(p, c):
    return _surge(p, c, thr=1.5)


@alpha(f"{_N23}__flag1_unw", FAMILY, "AL23", _flag("unweighted events in the trailing 6 "
       "months; " + _F1), horizon="3-12m")  # fmt: skip
def al23_flag1_unw(p, c):
    return _surge(p, c, unit="n", thr=1.0)


@alpha(f"{_N23}__flag1_m3", FAMILY, "AL23", _flag("c over the trailing 3 months; " + _F1),
       horizon="3-12m")  # fmt: skip
def al23_flag1_m3(p, c):
    return _surge(p, c, a=63, thr=1.0)


@alpha(f"{_N23}__flag1_m9", FAMILY, "AL23", _flag("c over the trailing 9 months; " + _F1),
       horizon="3-12m")  # fmt: skip
def al23_flag1_m9(p, c):
    return _surge(p, c, a=189, thr=1.0)


@alpha(f"{_N23}__flag1_rec", FAMILY, "AL23", _flag(_W6 + "; " + _F1 + "; eligible set: "
       "companies with a mapped recall in the trailing 1,008 sessions only"),
       horizon="3-12m")  # fmt: skip
def al23_flag1_rec(p, c):
    return _surge(p, c, thr=1.0, elig="rec")


@alpha(f"{_N23}__flag1_univ", FAMILY, "AL23", _flag(_W6 + "; " + _F1 + "; the whole universe "
       "as the eligible set"), horizon="3-12m")  # fmt: skip
def al23_flag1_univ(p, c):
    return _surge(p, c, thr=1.0, elig="all")


@alpha(f"{_N23}__flag1_drug", FAMILY, "AL23", _flag("drug recall events only, class-weighted, "
       "trailing 6 months; " + _F1), horizon="3-12m")  # fmt: skip
def al23_flag1_drug(p, c):
    return _surge(p, c, kinds=("drug",), thr=1.0)


@alpha(f"{_N23}__flag1_dev", FAMILY, "AL23", _flag("device recall events only, "
       "class-weighted, trailing 6 months; " + _F1), horizon="3-12m")  # fmt: skip
def al23_flag1_dev(p, c):
    return _surge(p, c, kinds=("device",), thr=1.0)


@alpha(f"{_N23}__flag1_strict", FAMILY, "AL23", _flag(_W6 + "; " + _F1 + "; recall rows "
       "mapped by exact name match only (catalogue D7)"), horizon="3-12m")  # fmt: skip
def al23_flag1_strict(p, c):
    return _surge(p, c, thr=1.0, strict=True)


@alpha(f"{_N23}__flag1_own", FAMILY, "AL23", _flag(_W6 + "; " + _F1 + "; own rate only: "
       "names without 12 months of base score 0"), horizon="3-12m")  # fmt: skip
def al23_flag1_own(p, c):
    return _surge(p, c, thr=1.0, own_only=True)


@alpha(f"{_N23}__flag1_d", FAMILY, "AL23", _flag(_W6 + "; " + _F1 + "; recomputed every "
       "session"), horizon="3-12m")  # fmt: skip
def al23_flag1_d(p, c):
    return _surge(p, c, thr=1.0, freq="D")


# fourth batch: the flag holds over the threshold (SURGE >= 1, 1.5, 2: 1.03, 1.01, 0.89), the
# weighting, the control group, the base and the recomputation, and comes from device recalls
# (1.02; drug 0.53); but the window peaks at 6 months (3 months 0.73 at h40 and 0.12 at h0,
# 9 months 0.40). The windows in between show whether 6 months is a plateau or a spike.


@alpha(f"{_N23}__flag1_m4", FAMILY, "AL23", _flag("c over the trailing 4 months (84 "
       "sessions); " + _F1), horizon="3-12m")  # fmt: skip
def al23_flag1_m4(p, c):
    return _surge(p, c, a=84, thr=1.0)


@alpha(f"{_N23}__flag1_m5", FAMILY, "AL23", _flag("c over the trailing 5 months (105 "
       "sessions); " + _F1), horizon="3-12m")  # fmt: skip
def al23_flag1_m5(p, c):
    return _surge(p, c, a=105, thr=1.0)


@alpha(f"{_N23}__flag1_m7", FAMILY, "AL23", _flag("c over the trailing 7 months (147 "
       "sessions); " + _F1), horizon="3-12m")  # fmt: skip
def al23_flag1_m7(p, c):
    return _surge(p, c, a=147, thr=1.0)


@alpha(f"{_N23}__flag1_m8", FAMILY, "AL23", _flag("c over the trailing 8 months (168 "
       "sessions); " + _F1), horizon="3-12m")  # fmt: skip
def al23_flag1_m8(p, c):
    return _surge(p, c, a=168, thr=1.0)


# =========================================================================== AL32
# AL32 ``trial_ph3_start``: a new Phase 3 programme. Registering a Phase 3 trial commits
# hundreds of millions on Phase 2 data the company has seen in full; registrations are not
# announced with the weight of results, so the confidence they reveal is under-weighted
# (catalogue section E). Report: docs/alpha_research/reports/alternative/AL32.md.
#
# Data: ``trials/events.parquet``, ``event = registered``, ``role = lead``, interventional,
# mapped, known by 2023-12-31 (one ClinicalTrials.gov snapshot of 2026-12-10). ``known`` is
# the session after the record's first posting (``study_first_post_date``), the only point-
# in-time date of a trial's start the snapshot holds. The trial's own start date
# (``start_date``) is today's value (the actual start replaces the planned one) and is not
# used (decision 4); the first posting is its proxy. Phase is today's value (rarely edited);
# PHASE3 includes Phase 2/3 trials (``studies.phases`` tells them apart, ``__pure3``).
# Condition keys (``__newcond``) are today's values. The sponsor is today's lead sponsor,
# mapped at the posting date with the alias windows.
#
# Construction (catalogue): per company (lines sharing a CIK), the trials known on one session
# are one registration day. A day starts a programme unless the company had a registration
# day of the same set in the previous 9 sessions (the catalogue's "several registrations
# within 10 sessions count once"; chain-free, so a start never depends on data older than 9
# sessions). x = 1 / (1 + the company's trials of the phase known in the 756 sessions (3
# years) before the start row k). HOLD(x, k, 63) (no reaction is used, so the score starts at
# k); live programmes of one company add up. E_drug of AL1 (company level) scores 0 without a
# live programme, NaN outside it; sessions with fewer than 3 live names or 30 eligible names
# have no score (NaN, see AL1). Histories (``__newcond``, ``__first``) read 1,008 - H - delay
# sessions before k, so no score reads past 1,008 sessions (decision 12).

_HEALTHY = ["healthy", "healthy volunteers"]
_PHASES = {"late": ["PHASE3"], "mid": ["PHASE2"], "early": ["EARLY_PHASE1", "PHASE1"]}


@lru_cache(maxsize=1)
def _trial_rows() -> pl.DataFrame:
    """Mapped lead-sponsor interventional trial registrations known by 2023-12-31:
    ``security_id``, ``known``, ``nct_id``, ``phase``, ``p23`` (a Phase 2/3 trial), ``ckeys``
    (condition keys: lower case, punctuation and extra spaces removed, healthy volunteers
    dropped) and ``map_method``."""
    e = (
        pl.scan_parquet(ALT / "trials" / "events.parquet")
        .filter(
            pl.col("event") == "registered",
            pl.col("role") == "lead",
            pl.col("study_type").str.to_uppercase() == "INTERVENTIONAL",
            pl.col("known") <= LAST_KNOWN,
            pl.col("security_id").is_not_null(),
        )
        .select("security_id", "known", "nct_id", "phase", "conditions", "map_method")
        .collect()
    )
    s = pl.read_parquet(ALT / "trials" / "studies.parquet", columns=["nct_id", "phases"])
    e = e.join(s.unique("nct_id"), on="nct_id", how="left")
    norm = (
        pl.element().str.to_lowercase().str.replace_all(r"[^\w\s]", " ")
        .str.replace_all(r"\s+", " ").str.strip_chars()
    )  # fmt: skip
    keep = pl.element().filter(~pl.element().is_in(_HEALTHY) & (pl.element() != ""))
    p23 = pl.col("phases").list.contains("PHASE2") & pl.col("phases").list.contains("PHASE3")
    return e.select(
        "security_id", "known", "nct_id", "phase", p23.fill_null(False).alias("p23"),
        pl.col("conditions").list.eval(norm).list.eval(keep).alias("ckeys"), "map_method",
    )  # fmt: skip


def _comp(p) -> np.ndarray:
    """Company index of each panel column: columns sharing a CIK are one company."""
    key: dict[str, int] = {}
    return np.array(
        [key.setdefault(k or f"_{j}", len(key)) for j, k in enumerate(p.cik)], dtype=np.int64
    )


def _regs(p, phase: str = "late", pure: bool = False, strict: bool | str = False) -> pl.DataFrame:
    """Trials of the phase bucket on panel ``p``, one row per company and trial: ``co``
    (company), ``k`` (row of ``known``), ``nct_id``, ``ckeys``. ``pure``: Phase 2/3 trials
    dropped; ``strict``: sponsors matched by exact name only (catalogue D7), or with
    ``"noalias"`` by any rule but the curated alias table."""
    r = _trial_rows().filter(pl.col("phase").is_in(_PHASES[phase]))
    if pure:
        r = r.filter(~pl.col("p23"))
    if strict == "noalias":
        r = r.filter(pl.col("map_method") != "alias")
    elif strict:
        r = r.filter(pl.col("map_method") == "exact")
    col, k = _rows_cols(p, r["security_id"].to_list(), r["known"].to_numpy())
    ok = (col >= 0) & (k < p.T)
    co = _comp(p)
    r = r.filter(pl.Series(ok)).with_columns(pl.Series("co", co[col[ok]]), pl.Series("k", k[ok]))
    return (
        r.sort("co", "k", "nct_id")
        .unique(["co", "nct_id"], keep="first", maintain_order=True)
        .select("co", "k", "nct_id", "ckeys")
    )


def _programmes(r: pl.DataFrame, gap: int = 10, nwin: int = 756, sel: str | None = None,
                hist: int = CAP) -> pl.DataFrame:  # fmt: skip
    """Programme starts from the trials ``r`` (``_regs``): per company and registration day
    (row ``k``), ``n`` = the company's trials known in rows k-nwin .. k-1, ``new`` = a trial
    of the day has a condition key absent from the company's trials known in rows k-hist ..
    k-1, ``first`` = no trial known in those rows, ``ntr`` = trials that day. ``sel`` keeps
    only ``new`` or ``first`` days. A kept day starts a programme unless the company had a
    kept day in rows k-gap+1 .. k-1."""
    co, k, keys = r["co"].to_numpy(), r["k"].to_numpy(), r["ckeys"].to_list()
    rec: list[tuple] = []
    cut = np.r_[0, np.nonzero(np.diff(co))[0] + 1, len(co)]
    for a, b in zip(cut[:-1], cut[1:], strict=False):
        kk = k[a:b]
        kept: list[int] = []
        for d in np.unique(kk):
            lo, hi = np.searchsorted(kk, [d - hist, d], "left")
            n = hi - np.searchsorted(kk, d - nwin, "left")
            prior = set().union(*keys[a + lo : a + hi]) if hi > lo else set()
            today = np.nonzero(kk == d)[0]
            new = any(set(keys[a + i]) - prior for i in today)
            first = hi == lo
            if (sel == "new" and not new) or (sel == "first" and not first):
                continue
            ok = not kept or d - kept[-1] >= gap
            kept.append(int(d))
            if ok:
                rec.append((int(co[a]), int(d), int(n), new, first, len(today)))
    sch = {"co": pl.Int64, "k": pl.Int64, "n": pl.Int64, "new": pl.Boolean,
           "first": pl.Boolean, "ntr": pl.Int64}  # fmt: skip
    return pl.DataFrame(rec, schema=sch, orient="row")


def _e32(p, c: Ctx, which: str = "drug") -> np.ndarray:
    """Eligible set: ``drug`` E_drug of AL1 at company level; ``all`` the universe; ``small``
    / ``big`` the E_drug names at or below / above the E_drug median of the 63-session mean
    dollar volume at t-1; ``late`` the E_drug names with a Phase 3 registration known in the
    trailing 1,008 sessions (``late<w>``: w sessions)."""
    import warnings

    if which == "all":
        return c.univ
    e = c.get("al32_edrug_co", lambda: _co_sum(p, _elig(p, c).astype(np.float64)) > 0) & c.univ
    if which == "drug":
        return e
    if which.startswith("late"):  # "late" (1,008 sessions) or "late<w>" (w sessions)
        w = int(which[4:] or CAP)

        def f():
            r = _trial_rows().filter(pl.col("phase").is_in(_PHASES["late"]))
            d = _daily(p, r.select("security_id", "known"), np.ones(r.height)) > 0
            rows = np.arange(p.T, dtype=np.int32)[:, None]
            last = np.maximum.accumulate(np.where(d, rows, np.int32(-1)), axis=0)
            return (last >= 0) & (rows - last < w)

        return e & c.get(f"al32_late_co{w}", f)
    dv = np.asarray(c.dv_mean(63), dtype=np.float64)
    dv = np.vstack([np.full((1, p.N), np.nan), dv[:-1]])
    m = np.where(e & np.isfinite(dv), dv, np.nan)
    with warnings.catch_warnings():
        warnings.simplefilter("ignore")  # all-NaN rows before the panel has E_drug names
        med = np.nanmedian(m, axis=1, keepdims=True)
    small = np.isfinite(dv) & (dv <= med)
    return e & (small if which == "small" else np.isfinite(dv) & ~small)


def _al32(p, c: Ctx, phase: str = "late", form: str = "w", h: int = 63, shape: str = "hold",
          sel: str | None = None, gap: int = 10, nwin: int = 756, elig: str = "drug",
          pure: bool = False, strict: bool | str = False, delay: int = 0,
          min_live: int | None = None, nmin: int = 0,
          nmax: int | None = None) -> np.ndarray:  # fmt: skip
    """AL32 score (see the block comment). ``form``: ``w`` x = 1 / (1 + n) (the catalogue),
    ``unw`` x = 1, ``sqrt`` x = 1 / sqrt(1 + n). ``delay``: the window starts ``delay`` rows
    after k. ``nmin`` / ``nmax``: only programmes with nmin <= n <= nmax."""
    ev = _programmes(_regs(p, phase, pure, strict), gap, nwin, sel, hist=CAP - h - delay)
    ev = ev.filter(pl.col("n") >= nmin)
    if nmax is not None:
        ev = ev.filter(pl.col("n") <= nmax)
    n = ev["n"].to_numpy().astype(np.float64)
    x = {"w": 1.0 / (1.0 + n), "unw": np.ones_like(n), "sqrt": 1.0 / np.sqrt(1.0 + n)}[form]
    co = _comp(p)
    cols = pl.DataFrame({"co": co, "c": np.arange(p.N, dtype=np.int64)})
    ev = (
        ev.with_columns(pl.Series("x", x), (pl.col("k") + delay).alias("s"),
                        pl.lit(1 << 30, dtype=pl.Int64).alias("life"))
        .join(cols, on="co")
    )  # fmt: skip
    return _place(p, c, ev, ev["x"].to_numpy(), h, shape, _e32(p, c, elig), min_live)


_N32 = "r2_al32_trial_ph3_start"
_D32 = (
    "AL32: new Phase 3 (incl. Phase 2/3) programmes from lead-sponsor interventional trial "
    "registrations (first posting, known the session after); registrations of one company "
    "within 10 sessions count once; E_drug (company level) scores 0 without a live programme"
)


@alpha(_N32, FAMILY, "AL32", _D32 + "; x = 1 / (1 + the company's Phase 3 trials known in the "
       "previous 756 sessions), held 63 sessions (catalogue main)", horizon="1-3m")  # fmt: skip
def al32_main(p, c):
    return _al32(p, c)


@alpha(f"{_N32}__unw", FAMILY, "AL32", _D32 + "; x = 1 (unweighted), held 63 sessions",
       horizon="1-3m")  # fmt: skip
def al32_unw(p, c):
    return _al32(p, c, form="unw")


@alpha(f"{_N32}__newcond", FAMILY, "AL32", _D32 + "; only registrations with a condition key "
       "new to the company's Phase 3 trials of the previous 945 sessions, x = 1 / (1 + n), "
       "held 63 sessions", horizon="1-3m")  # fmt: skip
def al32_newcond(p, c):
    return _al32(p, c, sel="new")


@alpha(f"{_N32}__h21", FAMILY, "AL32", _D32 + "; x = 1 / (1 + n), held 21 sessions",
       horizon="weeks")  # fmt: skip
def al32_h21(p, c):
    return _al32(p, c, h=21)


@alpha(f"{_N32}__h126", FAMILY, "AL32", _D32 + "; x = 1 / (1 + n), held 126 sessions",
       horizon="3-12m")  # fmt: skip
def al32_h126(p, c):
    return _al32(p, c, h=126)


@alpha(f"{_N32}__z", FAMILY, "AL32", _D32 + "; x = 1 / (1 + n), held 63 sessions, z-scored "
       "(the weight, not only the order, counts)", horizon="1-3m", transform="z")  # fmt: skip
def al32_z(p, c):
    return _al32(p, c)


@alpha(f"{_N32}__first", FAMILY, "AL32", _D32 + "; only a company's first Phase 3 registration "
       "in the previous 945 sessions, x = 1, held 63 sessions", horizon="1-3m")  # fmt: skip
def al32_first(p, c):
    return _al32(p, c, form="unw", sel="first")


@alpha(f"{_N32}__small", FAMILY, "AL32", _D32 + "; x = 1 / (1 + n), held 63 sessions; E_drug "
       "names at or below the E_drug median of 63-session dollar volume at t-1 only",
       horizon="1-3m")  # fmt: skip
def al32_small(p, c):
    return _al32(p, c, elig="small")


@alpha(f"{_N32}__univ", FAMILY, "AL32", _D32 + "; x = 1 / (1 + n), held 63 sessions; the whole "
       "universe as the zero-score control group", horizon="1-3m")  # fmt: skip
def al32_univ(p, c):
    return _al32(p, c, elig="all")


@alpha(f"{_N32}__ph2", FAMILY, "AL32", _D32 + "; control: Phase 2 registrations instead, x = 1 "
       "/ (1 + the company's Phase 2 trials of the previous 756 sessions), held 63 sessions",
       horizon="1-3m")  # fmt: skip
def al32_ph2(p, c):
    return _al32(p, c, phase="mid")


@alpha(f"{_N32}__pure3", FAMILY, "AL32", _D32 + "; pure Phase 3 trials only (Phase 2/3 "
       "dropped), x = 1 / (1 + n), held 63 sessions", horizon="1-3m")  # fmt: skip
def al32_pure3(p, c):
    return _al32(p, c, pure=True)


@alpha(f"{_N32}__days", FAMILY, "AL32", _D32.replace("registrations of one company within 10 "
       "sessions count once", "every registration day counts") + "; x = 1 / (1 + n), held 63 "
       "sessions", horizon="1-3m")  # fmt: skip
def al32_days(p, c):
    return _al32(p, c, gap=1)


# second batch (after the first 12): programme starts carry no clear event-level drift on ex
# (industry-adjusted, sessions 0-62: +32 bp, t 0.7; sessions 1-21 -25 bp, 22-63 +54 bp), and
# the main book (24 live names a session against about 160 zeros) is all long side, with
# GILD, LLY, AMGN and JAZZ live on every session: the serial registrants are a permanent long.
# Next: programmes of companies with few Phase 3 trials only (and the complement), a delayed
# window, a long hold (is it a pipeline state?), late-stage companies as the control group,
# pure Phase 3 z-scored, and the strict name match (D7).


@alpha(f"{_N32}__few5", FAMILY, "AL32", _D32 + "; only companies with at most 5 Phase 3 trials "
       "known in the previous 756 sessions, x = 1 / (1 + n), held 63 sessions",
       horizon="1-3m")  # fmt: skip
def al32_few5(p, c):
    return _al32(p, c, nmax=5)


@alpha(f"{_N32}__many", FAMILY, "AL32", _D32 + "; control: only companies with more than 5 "
       "Phase 3 trials known in the previous 756 sessions, x = 1 / (1 + n), held 63 sessions",
       horizon="1-3m")  # fmt: skip
def al32_many(p, c):
    return _al32(p, c, nmin=6)


@alpha(f"{_N32}__d21", FAMILY, "AL32", _D32 + "; x = 1 / (1 + n), held from 21 to 62 sessions "
       "after the registration (the event-level drift comes in sessions 22-63)",
       horizon="1-3m")  # fmt: skip
def al32_d21(p, c):
    return _al32(p, c, h=42, delay=21)


@alpha(f"{_N32}__h252", FAMILY, "AL32", _D32 + "; x = 1 / (1 + n), held 252 sessions (a "
       "pipeline state rather than an event?)", horizon="3-12m")  # fmt: skip
def al32_h252(p, c):
    return _al32(p, c, h=252)


@alpha(f"{_N32}__lsctrl", FAMILY, "AL32", _D32 + "; x = 1 / (1 + n), held 63 sessions; control "
       "group: E_drug names with a Phase 3 registration in the trailing 1,008 sessions only",
       horizon="1-3m")  # fmt: skip
def al32_lsctrl(p, c):
    return _al32(p, c, elig="late")


@alpha(f"{_N32}__pure3_z", FAMILY, "AL32", _D32 + "; pure Phase 3 trials only, x = 1 / (1 + n), "
       "held 63 sessions, z-scored", horizon="1-3m", transform="z")  # fmt: skip
def al32_pure3_z(p, c):
    return _al32(p, c, pure=True)


@alpha(f"{_N32}__strict", FAMILY, "AL32", _D32 + "; sponsors matched by exact name only "
       "(catalogue D7), x = 1 / (1 + n), held 63 sessions", horizon="1-3m")  # fmt: skip
def al32_strict(p, c):
    return _al32(p, c, strict=True)


# third batch: the serial registrants carry only the styled version (``__many`` 0.31 styled,
# -0.05 plain); few-trial companies hold in both (``__few5`` 0.49 / 0.52, but 0.18 at h0).
# Two changes help: starting the window 21 sessions after the registration (``__d21`` 0.67,
# 0.64 at h0) and late-stage companies as the control group (``__lsctrl`` 0.79, plain 0.49).
# The 252-session hold is weaker (0.32): an event, not a pipeline state. Next: the two
# together, the delay's plateau (10, 21, 42), the threshold's (2, 5, 10), and z / pure Phase 3
# / few-trial versions on the late-stage control group.


@alpha(f"{_N32}__ls_d21", FAMILY, "AL32", _D32 + "; x = 1 / (1 + n), held from 21 to 62 "
       "sessions after the registration; control group: E_drug names with a Phase 3 "
       "registration in the trailing 1,008 sessions only", horizon="1-3m")  # fmt: skip
def al32_ls_d21(p, c):
    return _al32(p, c, h=42, delay=21, elig="late")


@alpha(f"{_N32}__d10", FAMILY, "AL32", _D32 + "; x = 1 / (1 + n), held from 10 to 62 sessions "
       "after the registration", horizon="1-3m")  # fmt: skip
def al32_d10(p, c):
    return _al32(p, c, h=53, delay=10)


@alpha(f"{_N32}__d42", FAMILY, "AL32", _D32 + "; x = 1 / (1 + n), held from 42 to 104 sessions "
       "after the registration", horizon="1-3m")  # fmt: skip
def al32_d42(p, c):
    return _al32(p, c, h=63, delay=42)


@alpha(f"{_N32}__ls_z", FAMILY, "AL32", _D32 + "; x = 1 / (1 + n), held 63 sessions, z-scored; "
       "control group: E_drug names with a Phase 3 registration in the trailing 1,008 sessions "
       "only", horizon="1-3m", transform="z")  # fmt: skip
def al32_ls_z(p, c):
    return _al32(p, c, elig="late")


@alpha(f"{_N32}__ls_few5", FAMILY, "AL32", _D32 + "; only companies with at most 5 Phase 3 "
       "trials known in the previous 756 sessions, x = 1 / (1 + n), held 63 sessions; control "
       "group: E_drug names with a Phase 3 registration in the trailing 1,008 sessions only",
       horizon="1-3m")  # fmt: skip
def al32_ls_few5(p, c):
    return _al32(p, c, elig="late", nmax=5)


@alpha(f"{_N32}__few2", FAMILY, "AL32", _D32 + "; only companies with at most 2 Phase 3 trials "
       "known in the previous 756 sessions, x = 1 / (1 + n), held 63 sessions",
       horizon="1-3m")  # fmt: skip
def al32_few2(p, c):
    return _al32(p, c, nmax=2)


@alpha(f"{_N32}__few10", FAMILY, "AL32", _D32 + "; only companies with at most 10 Phase 3 "
       "trials known in the previous 756 sessions, x = 1 / (1 + n), held 63 sessions",
       horizon="1-3m")  # fmt: skip
def al32_few10(p, c):
    return _al32(p, c, nmax=10)


@alpha(f"{_N32}__ls_pure3", FAMILY, "AL32", _D32 + "; pure Phase 3 trials only, x = 1 / (1 + "
       "n), held 63 sessions; control group: E_drug names with a Phase 3 registration in the "
       "trailing 1,008 sessions only", horizon="1-3m")  # fmt: skip
def al32_ls_pure3(p, c):
    return _al32(p, c, elig="late", pure=True)


# fourth batch: late-stage companies as the control group is the main change (``__lsctrl``
# 0.79 styled at h40, 0.56 at h0, plain 0.49; top name 14% of P&L, top 10 names 58%). Its
# plateau: the weight, the hold, the delay and the control group's window, and D7.


@alpha(f"{_N32}__ls_unw", FAMILY, "AL32", _D32 + "; x = 1, held 63 sessions; control group: "
       "E_drug names with a Phase 3 registration in the trailing 1,008 sessions only",
       horizon="1-3m")  # fmt: skip
def al32_ls_unw(p, c):
    return _al32(p, c, form="unw", elig="late")


@alpha(f"{_N32}__ls_h21", FAMILY, "AL32", _D32 + "; x = 1 / (1 + n), held 21 sessions; control "
       "group: E_drug names with a Phase 3 registration in the trailing 1,008 sessions only",
       horizon="weeks")  # fmt: skip
def al32_ls_h21(p, c):
    return _al32(p, c, h=21, elig="late")


@alpha(f"{_N32}__ls_h126", FAMILY, "AL32", _D32 + "; x = 1 / (1 + n), held 126 sessions; "
       "control group: E_drug names with a Phase 3 registration in the trailing 1,008 sessions "
       "only", horizon="3-12m")  # fmt: skip
def al32_ls_h126(p, c):
    return _al32(p, c, h=126, elig="late")


@alpha(f"{_N32}__ls_d42", FAMILY, "AL32", _D32 + "; x = 1 / (1 + n), held from 42 to 104 "
       "sessions after the registration; control group: E_drug names with a Phase 3 "
       "registration in the trailing 1,008 sessions only", horizon="1-3m")  # fmt: skip
def al32_ls_d42(p, c):
    return _al32(p, c, h=63, delay=42, elig="late")


@alpha(f"{_N32}__ls_e504", FAMILY, "AL32", _D32 + "; x = 1 / (1 + n), held 63 sessions; "
       "control group: E_drug names with a Phase 3 registration in the trailing 504 sessions "
       "only", horizon="1-3m")  # fmt: skip
def al32_ls_e504(p, c):
    return _al32(p, c, elig="late504")


@alpha(f"{_N32}__ls_strict", FAMILY, "AL32", _D32 + "; sponsors matched by exact name only "
       "(catalogue D7), x = 1 / (1 + n), held 63 sessions; control group: E_drug names with a "
       "Phase 3 registration in the trailing 1,008 sessions only", horizon="1-3m")  # fmt: skip
def al32_ls_strict(p, c):
    return _al32(p, c, strict=True, elig="late")


# fifth: the exact-only run (``__ls_strict`` 0.29) keeps 380 of 2,953 Phase 3 trials of
# 2012-2021, all small companies; it also drops the near-exact "compact" matches (305 trials,
# 122 companies). Without the curated alias table only (the 2026 hindsight of D7), on the
# main expression:


@alpha(f"{_N32}__ls_h126_noalias", FAMILY, "AL32", _D32 + "; sponsors matched by any rule but "
       "the curated alias table (catalogue D7), x = 1 / (1 + n), held 126 sessions; control "
       "group: E_drug names with a Phase 3 registration in the trailing 1,008 sessions only",
       horizon="3-12m")  # fmt: skip
def al32_ls_h126_noalias(p, c):
    return _al32(p, c, h=126, strict="noalias", elig="late")
