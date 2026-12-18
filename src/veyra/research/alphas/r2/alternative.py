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


# =========================================================================== AL48
# AL48 ``pat_grant_window_return``: the market's verdict on grant days. A patent grant is public
# at 00:01 ET on its grant Tuesday; the idiosyncratic return of that day and the next two is the
# market's reading of what was granted, small, drowned by other news and followed up slowly.
# Summed over half a year of grant weeks it measures how the company's new rights were received
# (catalogue section F; it rebuilds the information in the KPSS value from our own returns, for
# every company). Report: docs/alpha_research/reports/alternative/AL48.md.
#
# Data: ``patents/weekly.parquet`` (security x grant week, ``patents`` > 0, known by 2023-12-31;
# ``known`` is the grant-date session, the next session when the Tuesday is a holiday). Per
# company (lines sharing a CIK) the batch size of a week is the largest count over its lines (a
# patent mapped to two lines of one company counts once). ``__strict`` rebuilds the weeks from
# ``patent_firms`` with exact name matches only (catalogue D7: no alias, no KPSS permno bridge).
#
# Construction (catalogue): grant row g; ``r_g`` = (ar[g] + ar[g+1] + ar[g+2]) / (sqrt 3 *
# sigma63[g]), clipped to +-4, with AL1's industry-adjusted ``ar`` and sigma63[g] the standard
# deviation of ar over g-63 .. g-1; usable from row g+3 (full bars through t-1, decision 1).
# ``G`` = sum of r_g over the grant weeks with g+3 <= t in the trailing 26 weeks (g+3 in rows
# t-125 .. t, so g in t-128 .. t-3), over sqrt(number of such weeks). Recomputed every session
# (the catalogue's SLOW(G, E, W) weekly carry is smoothing, ``__slow``; decision 14). E =
# ``E_pat``: at least 5 patents known in the trailing 756 sessions (3 years), company level;
# names in E without a grant week in the window score 0, names outside E are NaN; sessions with
# fewer than 30 names in E have no score (NaN).
# Placebo (``__placebo*``): the same sum over the company's non-grant Tuesdays (grant sessions,
# i.e. sessions on which some company on the panel has a grant, without a grant of the company).
# Controls: ``__ctrl_mom6`` (6-month momentum, 12-1 style: log return over rows t-126 .. t-22)
# and ``__ctrl_mom6z`` (sum of ar over the rows G's windows span, t-128 .. t-1, over sqrt 128 *
# sigma63: the dense, every-day version of G), both on E_pat.
# Look-back: grant weeks to t-128, sigma63 63 more (t-191), E_pat 756 sessions, the batch-size
# median of ``__big`` 756 sessions before g (t-884), ``__w52`` grant rows to t-254 (sigma to
# t-317): no score reads past 1,008 sessions.

PAT_L = 126  # the catalogue's 26 weeks, in sessions of g + 3
PAT_E = 756  # E_pat: patents known in the trailing 3 years
PAT_MED = 756  # __big: the company's grant weeks of the previous 3 years set its median batch


@lru_cache(maxsize=2)
def _pat_rows(strict: bool = False) -> pl.DataFrame:
    """Mapped grant weeks known by 2023-12-31: ``security_id``, ``known``, ``patents`` (distinct
    patents granted that week). ``strict``: from ``patent_firms`` with exact name matches only
    (catalogue D7: the KPSS permno bridge and the alias table dropped)."""
    if strict:
        return (
            pl.scan_parquet(ALT / "patents" / "patent_firms.parquet")
            .filter(
                pl.col("map_method") == "exact",
                pl.col("known") <= LAST_KNOWN,
                pl.col("security_id").is_not_null(),
            )
            .group_by("security_id", "known")
            .agg(pl.col("patent_id").n_unique().cast(pl.Float64).alias("patents"))
            .collect()
        )
    w = pl.read_parquet(
        ALT / "patents" / "weekly.parquet", columns=["security_id", "known", "patents"]
    )
    return w.filter(
        pl.col("known") <= LAST_KNOWN, pl.col("patents") > 0, pl.col("security_id").is_not_null()
    ).with_columns(pl.col("patents").cast(pl.Float64))


def _co_max(p, x: np.ndarray) -> np.ndarray:
    """``x`` (T, N) with each column replaced by the maximum over its company's columns."""
    for g in _multi(p):
        x[:, g] = x[:, g].max(axis=1, keepdims=True)
    return x


def _grants(p, c: Ctx, strict: bool = False) -> np.ndarray:
    """(T, N) float32: the company's patents granted on the session (row of ``known``), the
    largest count over its lines; 0 without a grant."""

    def f():
        r = _pat_rows(strict)
        col, k = _rows_cols(p, r["security_id"].to_list(), r["known"].to_numpy())
        ok = (col >= 0) & (k < p.T)
        out = np.zeros((p.T, p.N), dtype=np.float64)
        np.add.at(out, (k[ok], col[ok]), r["patents"].to_numpy()[ok])
        return _co_max(p, out).astype(np.float32)

    return c.get(f"al48_gr{'_strict' if strict else ''}", f)


def _tues(p, c: Ctx) -> np.ndarray:
    """(T,) bool: grant sessions (some company on the panel has a grant that session)."""
    return c.get("al48_tues", lambda: (_grants(p, c) > 0).any(axis=1))


def _wsum(x: np.ndarray, lo: int, hi: int) -> np.ndarray:
    """(T, N) float64: row t holds the sum of ``x`` (NaN as 0) over rows t-hi .. t-lo."""
    T = x.shape[0]
    cs = np.zeros((T + 1,) + x.shape[1:], dtype=np.float64)
    np.cumsum(np.nan_to_num(x, nan=0.0), axis=0, dtype=np.float64, out=cs[1:])
    t = np.arange(T)
    return cs[np.clip(t - lo + 1, 0, T)] - cs[np.clip(t - hi, 0, T)]


def _react3(p, c: Ctx) -> np.ndarray:
    """Row t: r_g of the window that ended at the close of t-1, g = t-3: (ar[g] + ar[g+1] +
    ar[g+2]) / (sqrt 3 * sigma63[g]) clipped to +-4, sigma63[g] = std of ar over g-63 .. g-1
    (AL1's ``_sig`` at g-1). NaN where a return or sigma is missing."""

    def f():
        ar = np.asarray(_ar(p, c), dtype=np.float64)
        sig = np.asarray(_sig(p, c), dtype=np.float64)
        out = np.full((p.T, p.N), np.nan, dtype=np.float64)
        g = np.arange(1, p.T - 3)
        with np.errstate(invalid="ignore", divide="ignore"):
            s3 = ar[g] + ar[g + 1] + ar[g + 2]
            out[g + 3] = np.clip(s3 / (np.sqrt(3.0) * sig[g - 1]), -4.0, 4.0)
        return out.astype(np.float32)

    return c.get("al48_r3", f)


def _quiet(p, c: Ctx, thr: float = 1.0) -> np.ndarray:
    """Row t: the window g .. g+2 (g = t-3) was quiet, mean dollar volume at or below ``thr``
    times the mean of g-63 .. g-1 (``thr`` 1: the catalogue's mean avol <= 0, on the window's
    mean)."""

    def f():
        dv = np.asarray(p.dv, dtype=np.float64)
        m3 = ops.delay(ops.ts_mean(dv, 3, min_periods=3), 1)
        base = ops.delay(np.asarray(c.dv_mean(63), dtype=np.float64), 4)
        with np.errstate(invalid="ignore"):
            return (m3 <= thr * base).astype(np.float32)

    return c.get("al48_quiet" if thr == 1.0 else f"al48_quiet{thr:g}", f) > 0


def _bigweek(p, c: Ctx) -> np.ndarray:
    """(T, N) bool on grant rows: the week's batch is at least the median batch of the
    company's grant weeks in the previous ``PAT_MED`` sessions (kept when it has fewer than 3)."""

    def f():
        gr = _grants(p, c)
        out = np.zeros(gr.shape, dtype=np.float32)
        for j in np.nonzero((gr > 0).any(axis=0))[0]:
            k = np.nonzero(gr[:, j] > 0)[0]
            v = gr[k, j]
            lo = np.searchsorted(k, k - PAT_MED, "left")
            for i in range(len(k)):
                prior = v[lo[i] : i]
                out[k[i], j] = 1.0 if len(prior) < 3 or v[i] >= np.median(prior) else 0.0
        return out

    return c.get("al48_big", f) > 0


def _epat(p, c: Ctx, which: str = "pat", strict: bool = False) -> np.ndarray:
    """Eligible set: ``pat`` E_pat (at least 5 patents known in the trailing 756 sessions,
    company level); ``univ`` the universe; ``small`` / ``large`` E_pat names in the lower / upper
    half of the universe by 63-session dollar volume at t-1; ``rare`` / ``often`` E_pat names
    with at most / more than 26 grant weeks known in the trailing 252 sessions."""
    if which == "univ":
        return c.univ
    key = f"al48_epat{'_strict' if strict else ''}"
    e = c.get(key, lambda: (_wsum(_grants(p, c, strict), 0, PAT_E - 1) >= 5).astype(np.float32))
    e = (e > 0) & c.univ
    if which == "pat":
        return e
    if which.startswith("rare") or which == "often":  # "rare<k>": at most k grant weeks
        nw = c.get(
            f"al48_nw252{'_strict' if strict else ''}",
            lambda: _wsum(_grants(p, c, strict) > 0, 0, 251).astype(np.float32),
        )
        k = int(which[4:] or 26) if which.startswith("rare") else 26
        return e & ((nw <= k) if which.startswith("rare") else (nw > k))
    lq = ops.delay(c.liq_rank(63), 1)
    with np.errstate(invalid="ignore"):
        return e & ((lq < 0) if which == "small" else (lq >= 0))


def _al48(p, c: Ctx, L: int = PAT_L, skip: int = 0, form: str = "sum", sel: str | None = None,
          plac: bool = False, zero: bool = True, elig: str = "pat", freq: str = "D",
          strict: bool = False, qthr: float = 1.0) -> np.ndarray:  # fmt: skip
    """AL48 score (see the block comment). Grant weeks with g+3 in rows t-L+1 .. t-skip.
    ``qthr``: a window is quiet at or below ``qthr`` times its 63-session mean dollar volume.
    ``form``: ``sum`` G = sum r_g / sqrt(n) (the catalogue); ``pos`` sum max(r_g, 0) / sqrt(n);
    ``mean`` sum r_g / n; ``diff`` the two-sample statistic of grant weeks against the company's
    non-grant Tuesdays, (mean_g - mean_p) / sqrt(1/n_g + 1/n_p); ``count`` n (how many grant
    weeks, no return); ``posmean`` sum max(r_g, 0) / n; ``posdm`` sum (max(r_g, 0) - 1 /
    sqrt(2 pi)) / sqrt(n) (the positive part less its no-news mean). ``sel``: ``big`` weeks with
    at least the company's median batch; ``quiet`` quiet grant windows only (and quiet non-grant
    Tuesdays for the placebo); ``quiet2`` quiet windows on both sides of ``diff``; ``loud2``
    the other windows (above the threshold) on both sides. ``plac``: the
    placebo, the company's non-grant Tuesdays in place of its grant weeks. ``zero``: names in E
    without a week in the window score 0 (else NaN). ``freq`` ``W``: recomputed on the first
    session of each week and carried (the catalogue's SLOW)."""
    gd = ops.delay(_grants(p, c, strict), 3)  # batch of row t-3
    k3 = _react3(p, c)
    ok = np.isfinite(k3)
    tue = ops.delay(_tues(p, c).astype(np.float32)[:, None], 3) > 0
    with np.errstate(invalid="ignore"):
        grant = gd > 0
    if sel == "big":
        grant &= ops.delay(_bigweek(p, c).astype(np.float32), 3) > 0
    elif sel in ("quiet", "quiet2"):
        grant &= _quiet(p, c, qthr)
    elif sel == "loud2":
        grant &= ~_quiet(p, c, qthr)
    nong = ok & tue & ~(gd > 0)
    if sel == "quiet2" or (plac and sel == "quiet"):  # quiet non-grant Tuesdays too
        nong &= _quiet(p, c, qthr)
    elif sel == "loud2":
        nong &= ~_quiet(p, c, qthr)
    ev = nong if plac else ok & grant
    v = np.where(ev, k3, 0.0)
    if form in ("pos", "posmean"):
        v = np.maximum(v, 0.0)
    elif form == "posdm":  # centred: E max(Z, 0) = 1 / sqrt(2 pi) for a standard normal r_g
        v = np.where(ev, np.maximum(k3, 0.0) - 1.0 / np.sqrt(2.0 * np.pi), 0.0)
    s, n = _wsum(v, skip, L - 1), _wsum(ev, skip, L - 1)
    with np.errstate(invalid="ignore", divide="ignore"):
        if form == "count":
            x, have = n, n > 0
        elif form == "diff":
            sp, n_p = _wsum(np.where(nong, k3, 0.0), skip, L - 1), _wsum(nong, skip, L - 1)
            x = (s / n - sp / n_p) / np.sqrt(1.0 / n + 1.0 / n_p)
            have = (n > 0) & (n_p > 0)
        else:
            x = s / n if form in ("mean", "posmean") else s / np.sqrt(n)
            have = n > 0
    x = np.where(have, x, 0.0 if zero else np.nan)
    e = _epat(p, c, elig, strict)
    x = np.where(e, x, np.nan)
    x[e.sum(axis=1) < MIN_E] = np.nan
    if freq == "W":
        rows = _months(p, "W")
        pos = np.searchsorted(rows, np.arange(p.T), "right") - 1
        x = np.where(c.univ & (pos[:, None] >= 0), x[rows[np.clip(pos, 0, None)]], np.nan)
    return x.astype(np.float32)


def _al48_ctrl(p, c: Ctx, which: str = "mom6") -> np.ndarray:
    """Controls on E_pat: ``mom6`` log return over rows t-126 .. t-22 (6-month momentum, 12-1
    style); ``mom6z`` sum of ar over rows t-128 .. t-1 / (sqrt 128 * sigma63 of t-1)."""
    if which == "mom6":
        x = ops.delay(ops.ts_sum(c.lr, 105, min_periods=80), 22).astype(np.float64)
    else:
        sig = ops.delay(np.asarray(_sig(p, c), dtype=np.float64), 1)
        with np.errstate(invalid="ignore", divide="ignore"):
            x = _wsum(_ar(p, c), 1, 128) / (np.sqrt(128.0) * sig)
    e = _epat(p, c)
    x = np.where(e & np.isfinite(x), x, np.nan)
    x[e.sum(axis=1) < MIN_E] = np.nan
    return x.astype(np.float32)


_N48 = "r2_al48_pat_grant_window_return"
_D48 = (
    "AL48: market verdict on grant days, r_g = 3-day industry-adjusted return from the grant "
    "Tuesday / (sqrt 3 * sigma63), clipped +-4, usable from g+3; E_pat (5+ patents in 3 years); "
    "names in E without a grant week score 0"
)
_P48 = "; PLACEBO: the company's non-grant Tuesdays in place of its grant weeks"


@alpha(_N48, FAMILY, "AL48", _D48 + "; G = sum r_g over the trailing 26 weeks / sqrt(weeks), "
       "recomputed daily (catalogue main, unsmoothed)", horizon="1-3m")  # fmt: skip
def al48_main(p, c):
    return _al48(p, c)


@alpha(f"{_N48}__placebo", FAMILY, "AL48", _D48 + "; G over 26 weeks" + _P48, horizon="1-3m")
def al48_placebo(p, c):
    return _al48(p, c, plac=True)


@alpha(f"{_N48}__slow", FAMILY, "AL48", _D48 + "; G over 26 weeks recomputed on the first "
       "session of each week and carried (the catalogue's SLOW(G, E, W))", horizon="1-3m")  # fmt: skip
def al48_slow(p, c):
    return _al48(p, c, freq="W")


@alpha(f"{_N48}__ctrl_mom6", FAMILY, "AL48", "AL48 control: 6-month momentum, 12-1 style (log "
       "return over rows t-126 .. t-22), on E_pat", horizon="1-3m")  # fmt: skip
def al48_ctrl_mom6(p, c):
    return _al48_ctrl(p, c, "mom6")


@alpha(f"{_N48}__ctrl_mom6z", FAMILY, "AL48", "AL48 control: the dense version of G, sum of "
       "industry-adjusted returns over rows t-128 .. t-1 / (sqrt 128 * sigma63), on E_pat",
       horizon="1-3m")  # fmt: skip
def al48_ctrl_mom6z(p, c):
    return _al48_ctrl(p, c, "mom6z")


@alpha(f"{_N48}__pos", FAMILY, "AL48", _D48 + "; positive parts only, sum max(r_g, 0) / "
       "sqrt(weeks) over 26 weeks (the KPSS shape, variant b)", horizon="1-3m")  # fmt: skip
def al48_pos(p, c):
    return _al48(p, c, form="pos")


@alpha(f"{_N48}__placebo_pos", FAMILY, "AL48", _D48 + "; positive parts only over 26 weeks" + _P48,
       horizon="1-3m")  # fmt: skip
def al48_placebo_pos(p, c):
    return _al48(p, c, form="pos", plac=True)


@alpha(f"{_N48}__big", FAMILY, "AL48", _D48 + "; G over 26 weeks, weeks with at least the "
       "company's median batch of the previous 756 sessions only (variant c)", horizon="1-3m")  # fmt: skip
def al48_big(p, c):
    return _al48(p, c, sel="big")


@alpha(f"{_N48}__skip2", FAMILY, "AL48", _D48 + "; G over 26 weeks without the latest 2 weeks "
       "(g+3 in rows t-125 .. t-10, variant d)", horizon="1-3m")  # fmt: skip
def al48_skip2(p, c):
    return _al48(p, c, skip=10)


@alpha(f"{_N48}__placebo_skip2", FAMILY, "AL48", _D48 + "; G over 26 weeks without the latest 2 "
       "weeks" + _P48, horizon="1-3m")  # fmt: skip
def al48_placebo_skip2(p, c):
    return _al48(p, c, skip=10, plac=True)


@alpha(f"{_N48}__w13", FAMILY, "AL48", _D48 + "; G over 13 weeks (variant e)", horizon="1-3m")
def al48_w13(p, c):
    return _al48(p, c, L=63)


@alpha(f"{_N48}__placebo_w13", FAMILY, "AL48", _D48 + "; G over 13 weeks" + _P48, horizon="1-3m")
def al48_placebo_w13(p, c):
    return _al48(p, c, L=63, plac=True)


@alpha(f"{_N48}__w52", FAMILY, "AL48", _D48 + "; G over 52 weeks (variant e)", horizon="3-12m")
def al48_w52(p, c):
    return _al48(p, c, L=252)


@alpha(f"{_N48}__placebo_w52", FAMILY, "AL48", _D48 + "; G over 52 weeks" + _P48, horizon="3-12m")
def al48_placebo_w52(p, c):
    return _al48(p, c, L=252, plac=True)


@alpha(f"{_N48}__nz", FAMILY, "AL48", _D48.replace("score 0", "have no score") + "; G over 26 "
       "weeks", horizon="1-3m")  # fmt: skip
def al48_nz(p, c):
    return _al48(p, c, zero=False)


@alpha(f"{_N48}__mean", FAMILY, "AL48", _D48 + "; mean r_g over 26 weeks (not over sqrt(weeks): "
       "frequent patentees not favoured)", horizon="1-3m")  # fmt: skip
def al48_mean(p, c):
    return _al48(p, c, form="mean")


@alpha(f"{_N48}__diff", FAMILY, "AL48", _D48 + "; grant weeks against the company's own non-"
       "grant Tuesdays over 26 weeks, (mean_g - mean_p) / sqrt(1/n_g + 1/n_p); 0 without both",
       horizon="1-3m")  # fmt: skip
def al48_diff(p, c):
    return _al48(p, c, form="diff")


@alpha(f"{_N48}__quiet", FAMILY, "AL48", _D48 + "; G over 26 weeks, quiet grant windows only "
       "(mean dollar volume of g .. g+2 at or below the 63-session mean)", horizon="1-3m")  # fmt: skip
def al48_quiet(p, c):
    return _al48(p, c, sel="quiet")


@alpha(f"{_N48}__small", FAMILY, "AL48", _D48 + "; G over 26 weeks; E_pat names in the lower "
       "half of the universe by dollar volume only", horizon="1-3m")  # fmt: skip
def al48_small(p, c):
    return _al48(p, c, elig="small")


@alpha(f"{_N48}__large", FAMILY, "AL48", _D48 + "; G over 26 weeks; E_pat names in the upper "
       "half of the universe by dollar volume only", horizon="1-3m")  # fmt: skip
def al48_large(p, c):
    return _al48(p, c, elig="large")


@alpha(f"{_N48}__univ", FAMILY, "AL48", _D48 + "; G over 26 weeks; the whole universe as the "
       "zero-score control group", horizon="1-3m")  # fmt: skip
def al48_univ(p, c):
    return _al48(p, c, elig="univ")


@alpha(f"{_N48}__strict", FAMILY, "AL48", _D48 + "; G over 26 weeks; grants matched by exact "
       "name only (catalogue D7), E_pat from them", horizon="1-3m")  # fmt: skip
def al48_strict(p, c):
    return _al48(p, c, strict=True)


# second batch (after the catalogue's variants and an event study on ex, diag.py): the 3-day
# grant-window return is not followed up. Like any 3-day return it reverses over the next 1-3
# months (pooled slope of the industry-adjusted return over the next 21 sessions on r_g: -8.8 bp
# per unit), but half as much as on the company's non-grant Tuesdays (-16.1 bp); after the first
# month neither drifts (sessions 21-126: +3.9 and +3.3 bp). G mixes this reversal into a 26-week
# sum. Next: skip the reversal month (12-1 style), the short window where the grant part should
# beat the non-grant part, and the grant window as a filter on 1-month reversal.


def _gwin(p, c: Ctx) -> np.ndarray:
    """(T, N) bool: the session is in a grant window of the company (a grant on it or on one of
    the 2 sessions before)."""

    def f():
        g = (_grants(p, c) > 0).astype(np.float32)
        return ((g + ops.delay(g, 1) + ops.delay(g, 2)) > 0).astype(np.float32)

    return c.get("al48_gwin", f) > 0


def _al48_rev(p, c: Ctx, which: str = "xg", w: int = 21) -> np.ndarray:
    """1-month reversal on E_pat, -sum of ar over rows t-w .. t-1 / (sigma63 of t-1 * sqrt(days)):
    ``all`` every session (the control); ``xg`` sessions outside the company's grant windows
    only (grant-window moves are information, not noise); ``g`` grant-window sessions only,
    with the catalogue's positive sign."""
    ar = _ar(p, c)
    fin = np.isfinite(ar)
    if which == "all":
        m = fin
    else:
        gw = _gwin(p, c)
        m = fin & (gw if which == "g" else ~gw)
    s = _wsum(np.where(m, ar, 0.0), 1, w)
    n = _wsum(m, 1, w)
    sig = ops.delay(np.asarray(_sig(p, c), dtype=np.float64), 1)
    with np.errstate(invalid="ignore", divide="ignore"):
        x = s / (sig * np.sqrt(n))
    x = np.where(n > 0, x, 0.0) * (1.0 if which == "g" else -1.0)
    e = _epat(p, c)
    x = np.where(e & np.isfinite(sig), x, np.nan)
    x[e.sum(axis=1) < MIN_E] = np.nan
    return x.astype(np.float32)


@alpha(f"{_N48}__skip21", FAMILY, "AL48", _D48 + "; G over 26 weeks without the latest month "
       "(g+3 in rows t-125 .. t-21, 12-1 style)", horizon="1-3m")  # fmt: skip
def al48_skip21(p, c):
    return _al48(p, c, skip=21)


@alpha(f"{_N48}__placebo_skip21", FAMILY, "AL48", _D48 + "; G over 26 weeks without the latest "
       "month" + _P48, horizon="1-3m")  # fmt: skip
def al48_placebo_skip21(p, c):
    return _al48(p, c, skip=21, plac=True)


@alpha(f"{_N48}__w4", FAMILY, "AL48", _D48 + "; G over the latest 4 weeks (g+3 in rows t-20 .. "
       "t), the catalogue's sign", horizon="weeks")  # fmt: skip
def al48_w4(p, c):
    return _al48(p, c, L=21)


@alpha(f"{_N48}__placebo_w4", FAMILY, "AL48", _D48 + "; G over the latest 4 weeks" + _P48,
       horizon="weeks")  # fmt: skip
def al48_placebo_w4(p, c):
    return _al48(p, c, L=21, plac=True)


@alpha(f"{_N48}__diff_w4", FAMILY, "AL48", _D48 + "; grant weeks against the company's own "
       "non-grant Tuesdays over the latest 4 weeks, (mean_g - mean_p) / sqrt(1/n_g + 1/n_p)",
       horizon="weeks")  # fmt: skip
def al48_diff_w4(p, c):
    return _al48(p, c, L=21, form="diff")


@alpha(f"{_N48}__diff_w13", FAMILY, "AL48", _D48 + "; grant weeks against the company's own "
       "non-grant Tuesdays over 13 weeks, (mean_g - mean_p) / sqrt(1/n_g + 1/n_p)",
       horizon="1-3m")  # fmt: skip
def al48_diff_w13(p, c):
    return _al48(p, c, L=63, form="diff")


@alpha(f"{_N48}__rev_xg", FAMILY, "AL48", "AL48 as a reversal filter: -sum of industry-adjusted "
       "returns over the last 21 sessions outside the company's grant windows / (sigma63 * "
       "sqrt(days)), on E_pat", horizon="weeks")  # fmt: skip
def al48_rev_xg(p, c):
    return _al48_rev(p, c, "xg")


@alpha(f"{_N48}__rev_g", FAMILY, "AL48", "AL48: sum of industry-adjusted returns over the "
       "last 21 sessions inside the company's grant windows / (sigma63 * sqrt(days)), positive "
       "sign; 0 without one; on E_pat", horizon="weeks")  # fmt: skip
def al48_rev_g(p, c):
    return _al48_rev(p, c, "g")


@alpha(f"{_N48}__ctrl_rev21", FAMILY, "AL48", "AL48 control: 1-month reversal, -sum of industry-"
       "adjusted returns over the last 21 sessions / (sigma63 * sqrt(days)), on E_pat",
       horizon="weeks")  # fmt: skip
def al48_ctrl_rev21(p, c):
    return _al48_rev(p, c, "all")


# third batch: the positive-part form (b, the KPSS shape) is the only strong one (0.55 styled
# at h0) and its placebo is as strongly negative (-0.36). sum max(r_g, 0) / sqrt(n) grows with
# sqrt(n), so both may be the number of grant weeks, not the verdict: names with many grant
# weeks score high on (b) and low on its placebo (few non-grant Tuesdays). Split the two.


@alpha(f"{_N48}__ctrl_nweeks", FAMILY, "AL48", "AL48 control: the number of grant weeks in the "
       "trailing 26 weeks (no return), on E_pat; 0 without one", horizon="1-3m")  # fmt: skip
def al48_ctrl_nweeks(p, c):
    return _al48(p, c, form="count")


@alpha(f"{_N48}__posmean", FAMILY, "AL48", _D48 + "; mean of max(r_g, 0) over the grant weeks of "
       "26 weeks (the positive part without the count)", horizon="1-3m")  # fmt: skip
def al48_posmean(p, c):
    return _al48(p, c, form="posmean")


@alpha(f"{_N48}__placebo_posmean", FAMILY, "AL48", _D48 + "; mean of max(r_g, 0) over 26 weeks"
       + _P48, horizon="1-3m")  # fmt: skip
def al48_placebo_posmean(p, c):
    return _al48(p, c, form="posmean", plac=True)


@alpha(f"{_N48}__posdm", FAMILY, "AL48", _D48 + "; sum (max(r_g, 0) - 1 / sqrt(2 pi)) / "
       "sqrt(weeks) over 26 weeks (the positive part less its no-news mean)", horizon="1-3m")  # fmt: skip
def al48_posdm(p, c):
    return _al48(p, c, form="posdm")


@alpha(f"{_N48}__placebo_posdm", FAMILY, "AL48", _D48 + "; sum (max(r_g, 0) - 1 / sqrt(2 pi)) "
       "/ sqrt(weeks) over 26 weeks" + _P48, horizon="1-3m")  # fmt: skip
def al48_placebo_posdm(p, c):
    return _al48(p, c, form="posdm", plac=True)


@alpha(f"{_N48}__pos_nz", FAMILY, "AL48", _D48.replace("score 0", "have no score") + "; sum "
       "max(r_g, 0) / sqrt(weeks) over 26 weeks", horizon="1-3m")  # fmt: skip
def al48_pos_nz(p, c):
    return _al48(p, c, form="pos", zero=False)


# fourth batch: the count of grant weeks alone (``__ctrl_nweeks``, 0.96 styled at h0) carries
# the positive-part form; the verdict without the count is weak (``__posmean`` 0.14, placebo
# -0.14; ``__posdm`` -0.05). The grant-week return against the company's own non-grant
# Tuesdays (``__diff``) is small but steady in both neutralisations (0.19 styled, 0.24 plain at
# h0) and loads on neither momentum nor reversal. Its plateau and the catalogue's conditioners.


@alpha(f"{_N48}__diff_w52", FAMILY, "AL48", _D48 + "; grant weeks against the company's own "
       "non-grant Tuesdays over 52 weeks, (mean_g - mean_p) / sqrt(1/n_g + 1/n_p)",
       horizon="3-12m")  # fmt: skip
def al48_diff_w52(p, c):
    return _al48(p, c, L=252, form="diff")


@alpha(f"{_N48}__diff_skip21", FAMILY, "AL48", _D48 + "; grant weeks against the company's own "
       "non-grant Tuesdays over 26 weeks without the latest month", horizon="1-3m")  # fmt: skip
def al48_diff_skip21(p, c):
    return _al48(p, c, skip=21, form="diff")


@alpha(f"{_N48}__diff_small", FAMILY, "AL48", _D48 + "; grant weeks against non-grant Tuesdays "
       "over 26 weeks; E_pat names in the lower half of the universe by dollar volume only",
       horizon="1-3m")  # fmt: skip
def al48_diff_small(p, c):
    return _al48(p, c, form="diff", elig="small")


@alpha(f"{_N48}__diff_large", FAMILY, "AL48", _D48 + "; grant weeks against non-grant Tuesdays "
       "over 26 weeks; E_pat names in the upper half of the universe by dollar volume only",
       horizon="1-3m")  # fmt: skip
def al48_diff_large(p, c):
    return _al48(p, c, form="diff", elig="large")


@alpha(f"{_N48}__diff_quiet", FAMILY, "AL48", _D48 + "; quiet grant weeks (mean dollar volume of "
       "g .. g+2 at or below the 63-session mean) against non-grant Tuesdays over 26 weeks",
       horizon="1-3m")  # fmt: skip
def al48_diff_quiet(p, c):
    return _al48(p, c, form="diff", sel="quiet")


@alpha(f"{_N48}__diff_univ", FAMILY, "AL48", _D48 + "; grant weeks against non-grant Tuesdays "
       "over 26 weeks; the whole universe as the zero-score control group", horizon="1-3m")  # fmt: skip
def al48_diff_univ(p, c):
    return _al48(p, c, form="diff", elig="univ")


@alpha(f"{_N48}__diff_z", FAMILY, "AL48", _D48 + "; grant weeks against non-grant Tuesdays over "
       "26 weeks, z-scored (the statistic's size, not only its order)", horizon="1-3m",
       transform="z")  # fmt: skip
def al48_diff_z(p, c):
    return _al48(p, c, form="diff")


@alpha(f"{_N48}__diff_nz", FAMILY, "AL48", _D48.replace("score 0", "have no score") + "; grant "
       "weeks against non-grant Tuesdays over 26 weeks, names with both only", horizon="1-3m")  # fmt: skip
def al48_diff_nz(p, c):
    return _al48(p, c, form="diff", zero=False)


# fifth batch: the grant-week statistic holds from 4 to 26 weeks (0.15-0.19 styled at h0) and
# turns at 52 (-0.12); with the whole universe as the zero group it doubles (``__diff_univ``
# 0.36 styled, 0.40 plain). A grant is news only where grants are rare (a company granted
# every Tuesday has no non-grant days to compare): split E_pat by grant weeks a year.


@alpha(f"{_N48}__rare", FAMILY, "AL48", _D48 + "; G over 26 weeks; E_pat names with at most 26 "
       "grant weeks in the trailing 252 sessions only", horizon="1-3m")  # fmt: skip
def al48_rare(p, c):
    return _al48(p, c, elig="rare")


@alpha(f"{_N48}__placebo_rare", FAMILY, "AL48", _D48 + "; G over 26 weeks; E_pat names with at "
       "most 26 grant weeks in the trailing 252 sessions only" + _P48, horizon="1-3m")  # fmt: skip
def al48_placebo_rare(p, c):
    return _al48(p, c, elig="rare", plac=True)


@alpha(f"{_N48}__diff_rare", FAMILY, "AL48", _D48 + "; grant weeks against non-grant Tuesdays "
       "over 26 weeks; E_pat names with at most 26 grant weeks in the trailing 252 sessions only",
       horizon="1-3m")  # fmt: skip
def al48_diff_rare(p, c):
    return _al48(p, c, form="diff", elig="rare")


@alpha(f"{_N48}__diff_often", FAMILY, "AL48", _D48 + "; grant weeks against non-grant Tuesdays "
       "over 26 weeks; E_pat names with more than 26 grant weeks in the trailing 252 sessions "
       "only", horizon="1-3m")  # fmt: skip
def al48_diff_often(p, c):
    return _al48(p, c, form="diff", elig="often")


@alpha(f"{_N48}__diff_univ_w13", FAMILY, "AL48", _D48 + "; grant weeks against non-grant "
       "Tuesdays over 13 weeks; the whole universe as the zero-score control group",
       horizon="1-3m")  # fmt: skip
def al48_diff_univ_w13(p, c):
    return _al48(p, c, L=63, form="diff", elig="univ")


@alpha(f"{_N48}__diff_univ_w4", FAMILY, "AL48", _D48 + "; grant weeks against non-grant "
       "Tuesdays over the latest 4 weeks; the whole universe as the zero-score control group",
       horizon="weeks")  # fmt: skip
def al48_diff_univ_w4(p, c):
    return _al48(p, c, L=21, form="diff", elig="univ")


@alpha(f"{_N48}__univ_w13", FAMILY, "AL48", _D48 + "; G over 13 weeks; the whole universe as "
       "the zero-score control group", horizon="1-3m")  # fmt: skip
def al48_univ_w13(p, c):
    return _al48(p, c, L=63, elig="univ")


@alpha(f"{_N48}__placebo_univ", FAMILY, "AL48", _D48 + "; G over 26 weeks; the whole universe "
       "as the zero-score control group" + _P48, horizon="1-3m")  # fmt: skip
def al48_placebo_univ(p, c):
    return _al48(p, c, elig="univ", plac=True)


# sixth batch: quiet grant windows (the catalogue's low-avol prediction) lift both readings
# (``__quiet`` 0.23 styled at h0, ``__diff_quiet`` 0.23 / 0.32 plain). Quiet windows may
# simply continue more than loud ones on any day, so the placebo is quiet non-grant Tuesdays,
# and the fair statistic compares quiet with quiet.


@alpha(f"{_N48}__placebo_quiet", FAMILY, "AL48", _D48 + "; G over 26 weeks, quiet windows only"
       + _P48 + " (quiet ones)", horizon="1-3m")  # fmt: skip
def al48_placebo_quiet(p, c):
    return _al48(p, c, sel="quiet", plac=True)


@alpha(f"{_N48}__diff_quiet2", FAMILY, "AL48", _D48 + "; quiet grant weeks against the "
       "company's quiet non-grant Tuesdays over 26 weeks, (mean_g - mean_p) / sqrt(1/n_g + "
       "1/n_p)", horizon="1-3m")  # fmt: skip
def al48_diff_quiet2(p, c):
    return _al48(p, c, form="diff", sel="quiet2")


@alpha(f"{_N48}__diff_univ_quiet2", FAMILY, "AL48", _D48 + "; quiet grant weeks against the "
       "company's quiet non-grant Tuesdays over 26 weeks; the whole universe as the zero-score "
       "control group", horizon="1-3m")  # fmt: skip
def al48_diff_univ_quiet2(p, c):
    return _al48(p, c, form="diff", sel="quiet2", elig="univ")


@alpha(f"{_N48}__quiet_w13", FAMILY, "AL48", _D48 + "; G over 13 weeks, quiet grant windows "
       "only", horizon="1-3m")  # fmt: skip
def al48_quiet_w13(p, c):
    return _al48(p, c, L=63, sel="quiet")


@alpha(f"{_N48}__placebo_quiet_w13", FAMILY, "AL48", _D48 + "; G over 13 weeks, quiet windows "
       "only" + _P48 + " (quiet ones)", horizon="1-3m")  # fmt: skip
def al48_placebo_quiet_w13(p, c):
    return _al48(p, c, L=63, sel="quiet", plac=True)


# seventh batch: the statistic lives where grants are rare (``__diff_rare`` 0.27 styled, 0.30
# plain at h0; ``__diff_often`` -0.35): a company granted most Tuesdays has few non-grant
# Tuesdays to compare with, and its grant days are not news. Plateau of the rare split: the
# threshold (13 / 39 grant weeks a year) and the window (13 weeks).


@alpha(f"{_N48}__diff_rare13", FAMILY, "AL48", _D48 + "; grant weeks against non-grant Tuesdays "
       "over 26 weeks; E_pat names with at most 13 grant weeks in the trailing 252 sessions only",
       horizon="1-3m")  # fmt: skip
def al48_diff_rare13(p, c):
    return _al48(p, c, form="diff", elig="rare13")


@alpha(f"{_N48}__diff_rare39", FAMILY, "AL48", _D48 + "; grant weeks against non-grant Tuesdays "
       "over 26 weeks; E_pat names with at most 39 grant weeks in the trailing 252 sessions only",
       horizon="1-3m")  # fmt: skip
def al48_diff_rare39(p, c):
    return _al48(p, c, form="diff", elig="rare39")


@alpha(f"{_N48}__diff_rare_w13", FAMILY, "AL48", _D48 + "; grant weeks against non-grant "
       "Tuesdays over 13 weeks; E_pat names with at most 26 grant weeks in the trailing 252 "
       "sessions only", horizon="1-3m")  # fmt: skip
def al48_diff_rare_w13(p, c):
    return _al48(p, c, L=63, form="diff", elig="rare")


@alpha(f"{_N48}__diff_rare_w4", FAMILY, "AL48", _D48 + "; grant weeks against non-grant "
       "Tuesdays over the latest 4 weeks; E_pat names with at most 26 grant weeks in the trailing "
       "252 sessions only", horizon="weeks")  # fmt: skip
def al48_diff_rare_w4(p, c):
    return _al48(p, c, L=21, form="diff", elig="rare")


@alpha(f"{_N48}__rare_w13", FAMILY, "AL48", _D48 + "; G over 13 weeks; E_pat names with at most "
       "26 grant weeks in the trailing 252 sessions only", horizon="1-3m")  # fmt: skip
def al48_rare_w13(p, c):
    return _al48(p, c, L=63, elig="rare")


@alpha(f"{_N48}__placebo_rare_w13", FAMILY, "AL48", _D48 + "; G over 13 weeks; E_pat names with "
       "at most 26 grant weeks in the trailing 252 sessions only" + _P48, horizon="1-3m")  # fmt: skip
def al48_placebo_rare_w13(p, c):
    return _al48(p, c, L=63, elig="rare", plac=True)


# eighth batch: comparing quiet with quiet is the change that matters (``__diff_quiet2`` 0.48
# styled, 0.55 plain at h0, best at h0; residual 0.44): on a quiet window (no abnormal volume,
# so little other news) the grant-week return holds while the company's quiet non-grant
# Tuesdays revert (``__placebo_quiet`` -0.11, ``__quiet`` 0.23). Plateau: the window, the
# quiet threshold, the rare-patentee split, the loud complement, and D7.


@alpha(f"{_N48}__diff_quiet2_w13", FAMILY, "AL48", _D48 + "; quiet grant weeks against quiet "
       "non-grant Tuesdays over 13 weeks", horizon="1-3m")  # fmt: skip
def al48_diff_quiet2_w13(p, c):
    return _al48(p, c, L=63, form="diff", sel="quiet2")


@alpha(f"{_N48}__diff_quiet2_w4", FAMILY, "AL48", _D48 + "; quiet grant weeks against quiet "
       "non-grant Tuesdays over the latest 4 weeks", horizon="weeks")  # fmt: skip
def al48_diff_quiet2_w4(p, c):
    return _al48(p, c, L=21, form="diff", sel="quiet2")


@alpha(f"{_N48}__diff_quiet2_w52", FAMILY, "AL48", _D48 + "; quiet grant weeks against quiet "
       "non-grant Tuesdays over 52 weeks", horizon="3-12m")  # fmt: skip
def al48_diff_quiet2_w52(p, c):
    return _al48(p, c, L=252, form="diff", sel="quiet2")


@alpha(f"{_N48}__diff_quiet2_vol08", FAMILY, "AL48", _D48 + "; quiet (at most 0.8 times the mean "
       "dollar volume) grant weeks against such non-grant Tuesdays over 26 weeks",
       horizon="1-3m")  # fmt: skip
def al48_diff_quiet2_vol08(p, c):
    return _al48(p, c, form="diff", sel="quiet2", qthr=0.8)


@alpha(f"{_N48}__diff_quiet2_vol125", FAMILY, "AL48", _D48 + "; quiet (at most 1.25 times the mean "
       "dollar volume) grant weeks against such non-grant Tuesdays over 26 weeks",
       horizon="1-3m")  # fmt: skip
def al48_diff_quiet2_vol125(p, c):
    return _al48(p, c, form="diff", sel="quiet2", qthr=1.25)


@alpha(f"{_N48}__diff_loud2", FAMILY, "AL48", _D48 + "; complement: loud grant weeks (mean "
       "dollar volume above the 63-session mean) against loud non-grant Tuesdays over 26 weeks",
       horizon="1-3m")  # fmt: skip
def al48_diff_loud2(p, c):
    return _al48(p, c, form="diff", sel="loud2")


@alpha(f"{_N48}__diff_quiet2_rare", FAMILY, "AL48", _D48 + "; quiet grant weeks against quiet "
       "non-grant Tuesdays over 26 weeks; E_pat names with at most 26 grant weeks in the "
       "trailing 252 sessions only", horizon="1-3m")  # fmt: skip
def al48_diff_quiet2_rare(p, c):
    return _al48(p, c, form="diff", sel="quiet2", elig="rare")


@alpha(f"{_N48}__diff_quiet2_strict", FAMILY, "AL48", _D48 + "; quiet grant weeks against quiet "
       "non-grant Tuesdays over 26 weeks; grants matched by exact name only (catalogue D7)",
       horizon="1-3m")  # fmt: skip
def al48_diff_quiet2_strict(p, c):
    return _al48(p, c, form="diff", sel="quiet2", strict=True)


# ninth batch: the quiet-with-quiet statistic peaks at the catalogue's 26 weeks (4 weeks 0.04,
# 13 weeks 0.27, 26 weeks 0.48, 52 weeks 0.10 styled at h0), holds for a looser threshold
# (1.25 times the mean volume: 0.45; 0.8: 0.13), is absent on loud windows (0.06), survives
# exact name matches (D7: 0.48) and is strongest for companies with few grant weeks
# (``__diff_quiet2_rare`` 0.61, 0.67 plain). Plateau of that combination.


@alpha(f"{_N48}__diff_quiet2_rare13", FAMILY, "AL48", _D48 + "; quiet grant weeks against quiet "
       "non-grant Tuesdays over 26 weeks; E_pat names with at most 13 grant weeks in the "
       "trailing 252 sessions only", horizon="1-3m")  # fmt: skip
def al48_diff_quiet2_rare13(p, c):
    return _al48(p, c, form="diff", sel="quiet2", elig="rare13")


@alpha(f"{_N48}__diff_quiet2_rare39", FAMILY, "AL48", _D48 + "; quiet grant weeks against quiet "
       "non-grant Tuesdays over 26 weeks; E_pat names with at most 39 grant weeks in the "
       "trailing 252 sessions only", horizon="1-3m")  # fmt: skip
def al48_diff_quiet2_rare39(p, c):
    return _al48(p, c, form="diff", sel="quiet2", elig="rare39")


@alpha(f"{_N48}__diff_quiet2_rare_w13", FAMILY, "AL48", _D48 + "; quiet grant weeks against "
       "quiet non-grant Tuesdays over 13 weeks; E_pat names with at most 26 grant weeks in the "
       "trailing 252 sessions only", horizon="1-3m")  # fmt: skip
def al48_diff_quiet2_rare_w13(p, c):
    return _al48(p, c, L=63, form="diff", sel="quiet2", elig="rare")


@alpha(f"{_N48}__diff_quiet2_rare_vol125", FAMILY, "AL48", _D48 + "; quiet (at most 1.25 times "
       "the mean dollar volume) grant weeks against such non-grant Tuesdays over 26 weeks; E_pat "
       "names with at most 26 grant weeks in the trailing 252 sessions only", horizon="1-3m")  # fmt: skip
def al48_diff_quiet2_rare_vol125(p, c):
    return _al48(p, c, form="diff", sel="quiet2", elig="rare", qthr=1.25)


# tenth: the combination holds across the rarity threshold (13 / 26 / 39 grant weeks: 0.54 /
# 0.61 / 0.51 styled at h0, all names 0.48) and the quiet threshold (1.25: 0.54); 13 weeks is
# weaker (0.23). Main: ``__diff_quiet2_rare``. D7 on it before cf:


@alpha(f"{_N48}__diff_quiet2_rare_strict", FAMILY, "AL48", _D48 + "; quiet grant weeks against "
       "quiet non-grant Tuesdays over 26 weeks; E_pat names with at most 26 grant weeks in the "
       "trailing 252 sessions only; grants matched by exact name only (catalogue D7)",
       horizon="1-3m")  # fmt: skip
def al48_diff_quiet2_rare_strict(p, c):
    return _al48(p, c, form="diff", sel="quiet2", elig="rare", strict=True)


# =========================================================================== AL62
# AL62 ``tech_peer_momentum``: returns of technology peers lead. Companies that patent in the
# same classes are exposed to the same technical news, often across industry lines; investors
# who follow an industry miss the link, so a company's price follows its technology peers with
# a lag (Lee, Sun, Wang & Zhang 2019, monthly; here daily, point in time). Catalogue section G;
# report: docs/alpha_research/reports/alternative/AL62.md.
#
# Data: ``patents/firm_cpc.parquet`` (CPC classes of every mapped firm patent; known by
# 2023-12-31). A patent's classes are those printed at issue (``source = at_issue``) when it has
# them (grants from 2013-05), else the current ones (mild taxonomy hindsight before 2013,
# catalogue D8). Each patent contributes its assignee ``share`` split equally over its distinct
# classes (``cpc_subclass``; ``__grp`` ``cpc_group``). Company level: lines sharing a CIK are
# one company, a patent mapped to two of its lines counts once. ``__strict``: only patents
# matched to the security by exact name (catalogue D7; ``patent_firms.map_method``).
#
# Peer graph (catalogue D8), rebuilt on the first session m of every month from rows known by
# m: technology vector TV = class weights of the patents known in rows m-984 .. m (985 sessions,
# in place of the catalogue's 5 years: a month's graph serves up to 23 rows, so no score row
# reads past 1,008 sessions, decision 12), normalised; TECHSIM = cosine of TV
# between companies of E_pat at m (AL48's: at least 5 patents known in the trailing 756
# sessions, on the company's universe line). Peers of i: the 30 companies with the highest
# TECHSIM, at least 0.15, weights proportional to TECHSIM; ``xind`` the same among companies
# of another 2-digit SIC (at m). E = E_pat names with at least 5 peers. The graph of month m
# serves rows m .. (next month's first session) - 1.
#
# Score of row t: x = TECHPEER(S), S_j = sum of AL1's industry-adjusted return ``ar`` of peer j
# over rows t-L .. t-1 (bars through t-1, decision 1), the weighted mean over the peers with a
# finite S (at least 3). ``__1530``: S_j over rows t-L+1 .. t-1 plus the industry-adjusted
# return from the close of t-1 to 15:30 of t. Names outside E (or not on the universe) NaN;
# sessions with fewer than 30 scored names NaN. Rank transform (the catalogue's pct_E).
# No smoothing (decision 14): the window L is the signal's formation period, not a hold.
# Look-back: classes 985 sessions before the month's first session (at most 1,007 before a
# score row), E_pat 756, returns at most 63: within the cap.

TP_CAP = 985  # class profile: patents known in rows m-984 .. m; m + 22 - 1007 < m - 984
TP_K = 30  # peers per company (catalogue D8)
TP_MIN = 0.15  # minimum TECHSIM of a peer
TP_NPEER = 5  # E: at least 5 peers
TP_LIVE = 3  # a score needs at least 3 peers with a finite return sum


@lru_cache(maxsize=4)
def _cpc_rows(level: str = "sub", strict: bool = False) -> pl.DataFrame:
    """Firm patent classes known by 2023-12-31: ``security_id``, ``known``, ``pid`` (patent
    code), ``cls`` (class code), ``w`` (assignee share / distinct classes of the patent). At
    issue where the patent has classes at issue, else current."""
    col = "cpc_subclass" if level == "sub" else "cpc_group"
    f = pl.scan_parquet(ALT / "patents" / "firm_cpc.parquet").filter(
        pl.col("known") <= LAST_KNOWN,
        pl.col("security_id").is_not_null(),
        pl.col(col).is_not_null(),
    )
    ai = f.filter(pl.col("source") == "at_issue").select("patent_id").unique()
    f = f.join(ai.with_columns(pl.lit(True).alias("ai")), on="patent_id", how="left")
    f = f.filter((pl.col("source") == "at_issue") == pl.col("ai").fill_null(False))
    if strict:
        ex = (
            pl.scan_parquet(ALT / "patents" / "patent_firms.parquet")
            .filter(pl.col("map_method") == "exact", pl.col("security_id").is_not_null())
            .select("patent_id", "security_id")
            .unique()
        )
        f = f.join(ex, on=["patent_id", "security_id"], how="semi")
    f = f.select("patent_id", "security_id", "known", "share", pl.col(col).alias("cls")).unique(
        ["patent_id", "security_id", "cls"]
    )
    f = f.with_columns(
        (pl.col("share") / pl.col("cls").n_unique().over("patent_id", "security_id")).alias("w"),
        pl.col("patent_id").rank("dense").cast(pl.UInt32).alias("pid"),
        pl.col("cls").rank("dense").cast(pl.UInt32).alias("cls"),
    )
    return f.select("security_id", "known", "pid", "cls", "w").collect()


def _rep(p) -> np.ndarray:
    """(N,) the company's representative panel column (lowest column sharing the CIK)."""
    rep = np.arange(p.N)
    for g in _multi(p):
        rep[g] = g.min()
    return rep


def _tp_table(p, level: str, strict: bool) -> tuple[np.ndarray, ...]:
    """Company-level class rows sorted by known row: (k, co, cls, w); a patent counts once per
    company (largest share over its lines, first known row)."""
    r = _cpc_rows(level, strict)
    ids = pl.DataFrame({"security_id": list(p.ids), "col": np.arange(p.N, dtype=np.int64)})
    r = r.join(ids, on="security_id", how="inner")
    dates = p.dates.astype("datetime64[D]")
    kn = r["known"].to_numpy().astype("datetime64[D]")
    k = np.searchsorted(dates, kn, "left")
    ok = (kn >= dates[0]) & (k < p.T)  # nothing known before the panel's first session
    t = pl.DataFrame(
        {"k": k[ok], "co": _rep(p)[r["col"].to_numpy()[ok]], "pid": r["pid"].to_numpy()[ok],
         "cls": r["cls"].to_numpy()[ok], "w": r["w"].to_numpy()[ok]}
    )  # fmt: skip
    t = (
        t.group_by("co", "pid", "cls")
        .agg(pl.col("w").max(), pl.col("k").min())
        .group_by("k", "co", "cls")
        .agg(pl.col("w").sum())
        .sort("k", "co", "cls")  # a fixed order: float sums must not depend on group order
    )
    return tuple(t[x].to_numpy() for x in ("k", "co", "cls", "w"))


def _tp_graph(p, c: Ctx, level: str = "sub", strict: bool = False) -> dict:
    """{m: (cols, sims, peers, xpeers, focus)} for the first session m of every month the
    score rows need: ``cols`` (n,) the E_pat universe lines at m; ``peers`` / ``xpeers`` (n, 30)
    column indices of the top peers (all / other sic2; -1 padding) with ``sims`` / ``xsims``;
    ``focus`` (n,) 1 - (classes holding half the weight) / 20, clipped to [0, 1]."""
    key = f"al62_graph_{level}{'_strict' if strict else ''}"
    if key in c._cache:
        return c._cache[key]
    from scipy import sparse

    k, co, cls, w = _tp_table(p, level, strict)
    ncls = int(cls.max()) + 1 if len(cls) else 1
    e = _epat(p, c, "pat", strict)
    rep = _rep(p)
    sic = c.sic
    rows = _months(p, "M")
    rows = rows[rows >= max(c.start_row - 70, 0)]
    out = {}
    for m in rows:
        lo, hi = np.searchsorted(k, [m - TP_CAP + 1, m + 1], "left")
        cols = np.flatnonzero(e[m])
        if hi <= lo or len(cols) < TP_NPEER + 1:
            continue
        M = sparse.csr_matrix((w[lo:hi], (co[lo:hi], cls[lo:hi])), shape=(p.N, ncls))
        V = M[rep[cols]]
        nrm = np.sqrt(np.asarray(V.multiply(V).sum(axis=1)).ravel())
        have = nrm > 0
        cols, V, nrm = cols[have], V[have], nrm[have]
        Vr = V.tocsr()  # raw class weights: the focus counts classes by patent weight
        V = sparse.diags(1.0 / nrm) @ V
        S = np.asarray((V @ V.T).todense(), dtype=np.float64)
        np.fill_diagonal(S, -1.0)
        sc = sic[m, cols].astype(np.int64)
        res = []
        for X in (S, np.where(sc[:, None] != sc[None, :], S, -1.0)):
            kk = min(TP_K, X.shape[1] - 1)
            idx = np.argpartition(-X, kk - 1, axis=1)[:, :kk]
            sv = np.take_along_axis(X, idx, axis=1)
            o = np.argsort(-sv, axis=1)
            idx, sv = np.take_along_axis(idx, o, axis=1), np.take_along_axis(sv, o, axis=1)
            res.append((np.where(sv >= TP_MIN, cols[idx], -1), np.where(sv >= TP_MIN, sv, 0.0)))
        focus = np.ones(len(cols))
        for i in range(len(cols)):
            d = np.sort(Vr.data[Vr.indptr[i] : Vr.indptr[i + 1]])[::-1]
            if len(d):
                half = 0.5 * d.sum() * (1.0 - 1e-9)  # exact halves count as reached
                focus[i] = 1.0 - (np.searchsorted(np.cumsum(d), half) + 1) / 20.0
        out[int(m)] = (cols, res[0][1], res[0][0], res[1][0], res[1][1], np.clip(focus, 0, 1))
    c._cache[key] = out
    return out


def _tp_sum(p, c: Ctx, L: int, ret: str = "ar", skip: int = 0, snap: bool = False) -> np.ndarray:
    """(T, N) float64 row t: sum of the return ``ret`` over rows t-L .. t-1-skip (``snap``: rows
    t-L+1 .. t-1 plus the partial day to 15:30 of t). ``ret``: ``ar`` industry-adjusted,
    ``mkt`` minus the equal-weighted member mean, ``ind`` the sic2 mean (ret - ar)."""
    ar = np.asarray(_ar(p, c), dtype=np.float64)
    if ret == "ar":
        x = ar
    else:
        r = np.asarray(p.ret, dtype=np.float64)
        x = r - np.asarray(c.mkt, dtype=np.float64)[:, None] if ret == "mkt" else r - ar
    if not snap:
        s = _wsum(x, 1 + skip, L)
        n = _wsum(np.isfinite(x), 1 + skip, L)
    else:
        a15 = np.asarray(_ar1530(p, c), dtype=np.float64)
        if ret != "ar":  # the partial day on the same basis: minus the member mean, or sic2
            r15 = np.asarray(c.r_1530, dtype=np.float64)
            if ret == "ind":
                a15 = r15 - a15
            else:
                ok = p.member & np.isfinite(r15)
                m15 = np.where(ok, r15, 0.0).sum(axis=1) / np.maximum(ok.sum(axis=1), 1)
                a15 = r15 - m15[:, None]
        s = _wsum(x, 1, L - 1) + np.where(np.isfinite(a15), a15, 0.0)
        n = _wsum(np.isfinite(x), 1, L - 1) + np.isfinite(a15)
    need = max((L - skip) * 2 // 3, 1)
    return np.where(n >= need, s, np.nan)


def _xs_resid(x: np.ndarray, regs: list) -> np.ndarray:
    """Row by row: residual of ``x`` on a constant and the ``regs`` panels (names where all are
    finite; NaN elsewhere and on rows with fewer than ``MIN_E`` such names)."""
    out = np.full(x.shape, np.nan, dtype=np.float64)
    for t in range(x.shape[0]):
        ok = np.isfinite(x[t])
        for o in regs:
            ok &= np.isfinite(o[t])
        if ok.sum() < MIN_E:
            continue
        A = np.column_stack([np.ones(ok.sum())] + [np.asarray(o[t][ok], np.float64) for o in regs])
        b, *_ = np.linalg.lstsq(A, x[t][ok], rcond=None)
        out[t, ok] = x[t][ok] - A @ b
    return out


_OWNB = ((1, 1), (2, 5), (6, 21), (22, 63))  # own-return lag buckets of ``xownb``


def _al62(p, c: Ctx, L: int = 21, peers: str = "all", level: str = "sub", strict: bool = False,
          ret: str = "ar", skip: int = 0, snap: bool = False, smin: float = TP_MIN,
          form: str = "mean", sel: str | None = None, src: np.ndarray | None = None,
          seed: int | None = None) -> np.ndarray:  # fmt: skip
    """AL62 score (see the block comment). ``peers``: ``all`` or ``xind`` (other sic2 only).
    ``smin``: peers with TECHSIM at least ``smin`` (``TP_MIN`` keeps the catalogue's set).
    ``form``: ``mean`` TECHPEER(S); ``focus`` times the company's technology focus; ``xown``
    the daily cross-sectional residual of TECHPEER(S) on the company's own S; ``xownb`` the
    residual on the company's own sums over lags 1, 2-5, 6-21 and 22-63; ``own`` the
    company's own S (control). ``sel``: ``small`` / ``large`` names in the lower / upper half
    of the universe by 63-session dollar volume at t-1; ``nobio`` names outside 2-digit SIC 28,
    80 and 87 (where most biotechnology companies are filed). ``src``: a (T, N) panel to average in
    place of S (controls). ``seed``: placebo, random E members as peers (same number and
    weights)."""
    G = _tp_graph(p, c, level, strict)
    S = _tp_sum(p, c, L, ret, skip, snap) if src is None else np.asarray(src, dtype=np.float64)
    own = _tp_sum(p, c, L, "ar", skip, snap) if form in ("xown", "own") else None
    if form == "xownb":  # the company's own sums over lags 1, 2-5, 6-21, 22-63
        own = [_tp_sum(p, c, b, "ar", a - 1).astype(np.float32) for a, b in _OWNB]
    x = np.full((p.T, p.N), np.nan, dtype=np.float64)
    ms = np.array(sorted(G), dtype=np.int64)
    for i, m in enumerate(ms):
        cols, sims, pa, px, sx, focus = G[m]
        pc, wt = (pa, sims) if peers == "all" else (px, sx)
        wt = np.where(wt >= smin, wt, 0.0)
        pc = np.where(wt > 0, pc, -1)
        if seed is not None:  # placebo: the same number of peers drawn at random from E
            rng = np.random.default_rng(seed + int(m))
            draw = cols[rng.integers(0, len(cols), pc.shape)]
            pc = np.where(pc >= 0, draw, -1)
        npeer = (pc >= 0).sum(axis=1)
        keep = npeer >= TP_NPEER if smin <= TP_MIN else npeer >= TP_LIVE
        f_cols, pc, wt, fo = cols[keep], pc[keep], wt[keep], focus[keep]
        if not len(f_cols):
            continue
        r1 = ms[i + 1] if i + 1 < len(ms) else p.T
        blk = S[m:r1][:, np.clip(pc, 0, None)]  # (rows, n, K)
        ok = np.isfinite(blk) & (pc >= 0)[None]
        sw = (wt[None] * ok).sum(axis=2)
        with np.errstate(invalid="ignore", divide="ignore"):
            v = (np.where(ok, blk, 0.0) * wt[None]).sum(axis=2) / sw
        v = np.where(ok.sum(axis=2) >= TP_LIVE, v, np.nan)
        if form == "focus":
            v = v * fo[None]
        elif form == "own":
            v = np.where(np.isfinite(v), own[m:r1][:, f_cols], np.nan)
        x[m:r1, f_cols] = v
    if form in ("xown", "xownb"):  # residual of x on own sums, cross-section by cross-section
        x = _xs_resid(x, [own] if form == "xown" else own)
    x = np.where(c.univ, x, np.nan)
    if sel in ("small", "large"):
        lq = ops.delay(c.liq_rank(63), 1)
        with np.errstate(invalid="ignore"):
            x = np.where((lq < 0) if sel == "small" else (lq >= 0), x, np.nan)
    elif sel == "nobio":  # drugs and chemicals (28), health services (80), research labs (87)
        x = np.where(np.isin(c.sic, (28, 80, 87)), np.nan, x)
    x[np.isfinite(x).sum(axis=1) < MIN_E] = np.nan
    return x.astype(np.float32)


_N62 = "r2_al62_tech_peer_momentum"
_D62 = (
    "AL62: technology peers (top 30 by cosine of patent-class vectors over 985 sessions, "
    "TECHSIM at least 0.15, rebuilt monthly, classes at issue) lead; x = TECHSIM-weighted mean "
    "of the peers' summed industry-adjusted returns over rows t-L .. t-1; E = E_pat with 5+ peers"
)


@alpha(_N62, FAMILY, "AL62", _D62 + "; L = 21 sessions, all peers (catalogue main)",
       horizon="weeks")  # fmt: skip
def al62_main(p, c):
    return _al62(p, c)


@alpha(f"{_N62}__l5", FAMILY, "AL62", _D62 + "; L = 5 sessions, all peers", horizon="weeks")
def al62_l5(p, c):
    return _al62(p, c, L=5)


@alpha(f"{_N62}__l63", FAMILY, "AL62", _D62 + "; L = 63 sessions, all peers", horizon="weeks")
def al62_l63(p, c):
    return _al62(p, c, L=63)


@alpha(f"{_N62}__xind", FAMILY, "AL62", _D62 + "; L = 21 sessions, peers outside the company's "
       "own 2-digit SIC only (the pure technology link)", horizon="weeks")  # fmt: skip
def al62_xind(p, c):
    return _al62(p, c, peers="xind")


@alpha(f"{_N62}__xind_l5", FAMILY, "AL62", _D62 + "; L = 5 sessions, peers outside the "
       "company's own 2-digit SIC only", horizon="weeks")  # fmt: skip
def al62_xind_l5(p, c):
    return _al62(p, c, L=5, peers="xind")


@alpha(f"{_N62}__xind_l63", FAMILY, "AL62", _D62 + "; L = 63 sessions, peers outside the "
       "company's own 2-digit SIC only", horizon="weeks")  # fmt: skip
def al62_xind_l63(p, c):
    return _al62(p, c, L=63, peers="xind")


@alpha(f"{_N62}__ctrl_own", FAMILY, "AL62", "AL62 control: the company's own industry-adjusted "
       "return summed over rows t-21 .. t-1 (short-term momentum; negative = reversal), on AL62's "
       "E", horizon="weeks")  # fmt: skip
def al62_ctrl_own(p, c):
    return _al62(p, c, form="own")


@alpha(f"{_N62}__ctrl_ind", FAMILY, "AL62", "AL62 control: industry momentum, the company's "
       "2-digit SIC mean return summed over rows t-21 .. t-1, on AL62's E, market-neutralised "
       "(industry neutralisation would remove it)", neutral="market+style", horizon="weeks")  # fmt: skip
def al62_ctrl_ind(p, c):
    e = np.isfinite(_al62(p, c, form="own"))
    return np.where(e, _tp_sum(p, c, 21, "ind"), np.nan).astype(np.float32)


def _al62_e(p, c: Ctx, x: np.ndarray) -> np.ndarray:
    """``x`` (float64 panel) on AL62's E (names with a catalogue-main score), else NaN."""
    e = np.isfinite(_al62(p, c, form="own"))
    x = np.where(e & np.isfinite(x), x, np.nan)
    x[np.isfinite(x).sum(axis=1) < MIN_E] = np.nan
    return x.astype(np.float32)


def _pa5_sum(p, c: Ctx, loc: str = "loc", L: int = 21) -> np.ndarray:
    """PA5's leave-one-out statistical-cluster mean of the PCA residual (``loc``; ``locx``
    members outside the stock's sic2), summed over rows t-L .. t-1; ``loc15``: the same for the
    partial day to 15:30 of t (L = 1)."""
    from veyra.research.alphas.r2.px_stat_arb import _pa5_engine

    if loc == "loc15":
        return np.asarray(_pa5_engine(p, c, snap=True)["loc15"], dtype=np.float64)
    v = np.asarray(_pa5_engine(p, c)[loc], dtype=np.float64)
    s, n = _wsum(v, 1, L), _wsum(np.isfinite(v), 1, L)
    return np.where(n >= L * 2 // 3, s, np.nan)


@alpha(f"{_N62}__ctrl_pind", FAMILY, "AL62", "AL62 control: TECHPEER of the peers' 2-digit SIC "
       "mean return summed over rows t-21 .. t-1 (the peers' industry momentum, the part of "
       "their total return the main leaves out)", horizon="weeks")  # fmt: skip
def al62_ctrl_pind(p, c):
    return _al62(p, c, ret="ind")


@alpha(f"{_N62}__ctrl_rnd", FAMILY, "AL62", "AL62 placebo: as the main (L = 21) with each "
       "company's peers drawn at random from E_pat (same number and weights), redrawn monthly",
       horizon="weeks")  # fmt: skip
def al62_ctrl_rnd(p, c):
    return _al62(p, c, seed=62)


@alpha(f"{_N62}__ctrl_own5", FAMILY, "AL62", "AL62 control: the company's own industry-adjusted "
       "return summed over rows t-5 .. t-1 (negative = 1-week reversal), on AL62's E",
       horizon="weeks")  # fmt: skip
def al62_ctrl_own5(p, c):
    return _al62(p, c, L=5, form="own")


@alpha(f"{_N62}__ctrl_clu", FAMILY, "AL62", "AL62 control: PA5 statistical-cluster momentum, the "
       "leave-one-out cluster mean of the PCA residual summed over rows t-21 .. t-1, on AL62's E",
       horizon="weeks")  # fmt: skip
def al62_ctrl_clu(p, c):
    return _al62_e(p, c, _pa5_sum(p, c, "loc", 21))


@alpha(f"{_N62}__ctrl_clux", FAMILY, "AL62", "AL62 control: PA5 statistical-cluster momentum "
       "from cluster members outside the stock's sic2, summed over rows t-21 .. t-1, on AL62's "
       "E", horizon="weeks")  # fmt: skip
def al62_ctrl_clux(p, c):
    return _al62_e(p, c, _pa5_sum(p, c, "locx", 21))


@alpha(f"{_N62}__ctrl_clu5", FAMILY, "AL62", "AL62 control: PA5 statistical-cluster momentum, "
       "the leave-one-out cluster mean of the PCA residual summed over rows t-5 .. t-1, on "
       "AL62's E", horizon="weeks")  # fmt: skip
def al62_ctrl_clu5(p, c):
    return _al62_e(p, c, _pa5_sum(p, c, "loc", 5))


# planned variants (registered before the first results)


@alpha(f"{_N62}__1530", FAMILY, "AL62", _D62 + "; L = 21 sessions ending at 15:30 of t (rows "
       "t-20 .. t-1 plus the partial day), all peers", horizon="weeks")  # fmt: skip
def al62_1530(p, c):
    return _al62(p, c, snap=True)


@alpha(f"{_N62}__l5_1530", FAMILY, "AL62", _D62 + "; L = 5 sessions ending at 15:30 of t, all "
       "peers", horizon="weeks")  # fmt: skip
def al62_l5_1530(p, c):
    return _al62(p, c, L=5, snap=True)


@alpha(f"{_N62}__xind_l5_1530", FAMILY, "AL62", _D62 + "; L = 5 sessions ending at 15:30 of t, "
       "peers outside the company's own 2-digit SIC only", horizon="weeks")  # fmt: skip
def al62_xind_l5_1530(p, c):
    return _al62(p, c, L=5, peers="xind", snap=True)


@alpha(f"{_N62}__grp", FAMILY, "AL62", _D62 + "; similarity on CPC groups in place of "
       "subclasses, L = 21, all peers", horizon="weeks")  # fmt: skip
def al62_grp(p, c):
    return _al62(p, c, level="grp")


@alpha(f"{_N62}__xind_grp", FAMILY, "AL62", _D62 + "; similarity on CPC groups, L = 21, peers "
       "outside the company's own 2-digit SIC only", horizon="weeks")  # fmt: skip
def al62_xind_grp(p, c):
    return _al62(p, c, level="grp", peers="xind")


@alpha(f"{_N62}__focus", FAMILY, "AL62", _D62 + "; L = 21, all peers, times the company's "
       "technology focus (1 - classes holding half its patent weight / 20)", horizon="weeks")  # fmt: skip
def al62_focus(p, c):
    return _al62(p, c, form="focus")


@alpha(f"{_N62}__xind_focus", FAMILY, "AL62", _D62 + "; L = 21, peers outside own 2-digit SIC, "
       "times the company's technology focus", horizon="weeks")  # fmt: skip
def al62_xind_focus(p, c):
    return _al62(p, c, peers="xind", form="focus")


@alpha(f"{_N62}__xown", FAMILY, "AL62", _D62 + "; L = 21, all peers, residual of a daily "
       "cross-sectional regression on the company's own summed return (orthogonal to own "
       "reversal)", horizon="weeks")  # fmt: skip
def al62_xown(p, c):
    return _al62(p, c, form="xown")


@alpha(f"{_N62}__xind_xown", FAMILY, "AL62", _D62 + "; L = 21, peers outside own 2-digit SIC, "
       "residual on the company's own summed return", horizon="weeks")  # fmt: skip
def al62_xind_xown(p, c):
    return _al62(p, c, peers="xind", form="xown")


@alpha(f"{_N62}__raw", FAMILY, "AL62", _D62 + "; L = 21, all peers, the peers' returns minus "
       "the equal-weighted market in place of industry-adjusted ones (keeps the peers' "
       "industry moves)", horizon="weeks")  # fmt: skip
def al62_raw(p, c):
    return _al62(p, c, ret="mkt")


@alpha(f"{_N62}__xind_raw", FAMILY, "AL62", _D62 + "; L = 21, peers outside own 2-digit SIC, "
       "their returns minus the market", horizon="weeks")  # fmt: skip
def al62_xind_raw(p, c):
    return _al62(p, c, peers="xind", ret="mkt")


@alpha(f"{_N62}__skip5", FAMILY, "AL62", _D62 + "; rows t-21 .. t-6 (the latest week left out), "
       "all peers", horizon="weeks")  # fmt: skip
def al62_skip5(p, c):
    return _al62(p, c, skip=5)


@alpha(f"{_N62}__strong", FAMILY, "AL62", _D62 + "; L = 21, peers with TECHSIM at least 0.4 "
       "only (at least 3)", horizon="weeks")  # fmt: skip
def al62_strong(p, c):
    return _al62(p, c, smin=0.4)


@alpha(f"{_N62}__xind_strong", FAMILY, "AL62", _D62 + "; L = 21, peers outside own 2-digit SIC "
       "with TECHSIM at least 0.4 only (at least 3)", horizon="weeks")  # fmt: skip
def al62_xind_strong(p, c):
    return _al62(p, c, peers="xind", smin=0.4)


@alpha(f"{_N62}__small", FAMILY, "AL62", _D62 + "; L = 21, all peers; names in the lower half of "
       "the universe by 63-session dollar volume only", horizon="weeks")  # fmt: skip
def al62_small(p, c):
    return _al62(p, c, sel="small")


@alpha(f"{_N62}__large", FAMILY, "AL62", _D62 + "; L = 21, all peers; names in the upper half of "
       "the universe by 63-session dollar volume only", horizon="weeks")  # fmt: skip
def al62_large(p, c):
    return _al62(p, c, sel="large")


@alpha(f"{_N62}__strict", FAMILY, "AL62", _D62 + "; L = 21, all peers; patents matched by exact "
       "name only (catalogue D7)", horizon="weeks")  # fmt: skip
def al62_strict(p, c):
    return _al62(p, c, strict=True)


@alpha(f"{_N62}__xind_strict", FAMILY, "AL62", _D62 + "; L = 21, peers outside own 2-digit SIC; "
       "patents matched by exact name only (catalogue D7)", horizon="weeks")  # fmt: skip
def al62_xind_strict(p, c):
    return _al62(p, c, peers="xind", strict=True)


@alpha(f"{_N62}__z", FAMILY, "AL62", _D62 + "; L = 21, all peers, winsorised z in place of rank",
       horizon="weeks", transform="z")  # fmt: skip
def al62_z(p, c):
    return _al62(p, c)


# second batch (after the lag profile, ``diag.py``): one at a time, peer sums at every lag are
# about 0 or negative for the next day, because they move with the company's own return,
# which reverses; next to the company's own sums (joint regression) every peer lag bucket is
# positive (t 0.6-1.2 each), and peers' returns 3-6 months back are positive on their own. So
# the peer signal is masked by own reversal: residualise on own returns, and try longer
# windows.


@alpha(f"{_N62}__xownb", FAMILY, "AL62", _D62 + "; L = 21, all peers, residual of a daily "
       "cross-sectional regression on the company's own summed return over lags 1, 2-5, 6-21 "
       "and 22-63", horizon="weeks")  # fmt: skip
def al62_xownb(p, c):
    return _al62(p, c, form="xownb")


@alpha(f"{_N62}__xind_xownb", FAMILY, "AL62", _D62 + "; L = 21, peers outside own 2-digit SIC, "
       "residual on the company's own summed return over lags 1, 2-5, 6-21 and 22-63",
       horizon="weeks")  # fmt: skip
def al62_xind_xownb(p, c):
    return _al62(p, c, peers="xind", form="xownb")


@alpha(f"{_N62}__l63_xown", FAMILY, "AL62", _D62 + "; L = 63, all peers, residual on the "
       "company's own summed return over the same 63 sessions", horizon="weeks")  # fmt: skip
def al62_l63_xown(p, c):
    return _al62(p, c, L=63, form="xown")


@alpha(f"{_N62}__xind_l63_xown", FAMILY, "AL62", _D62 + "; L = 63, peers outside own 2-digit "
       "SIC, residual on the company's own summed return over the same 63 sessions",
       horizon="weeks")  # fmt: skip
def al62_xind_l63_xown(p, c):
    return _al62(p, c, L=63, peers="xind", form="xown")


@alpha(f"{_N62}__l126", FAMILY, "AL62", _D62 + "; L = 126 sessions, all peers", horizon="weeks")
def al62_l126(p, c):
    return _al62(p, c, L=126)


@alpha(f"{_N62}__xind_l126", FAMILY, "AL62", _D62 + "; L = 126 sessions, peers outside own "
       "2-digit SIC", horizon="weeks")  # fmt: skip
def al62_xind_l126(p, c):
    return _al62(p, c, L=126, peers="xind")


@alpha(f"{_N62}__l126_xown", FAMILY, "AL62", _D62 + "; L = 126, all peers, residual on the "
       "company's own summed return over the same 126 sessions", horizon="weeks")  # fmt: skip
def al62_l126_xown(p, c):
    return _al62(p, c, L=126, form="xown")


# third batch: residualised on own returns the peer signal is there at h0 (L = 21: 0.03 ->
# 0.26 styled; L = 63: 0.21 -> 0.34, outside sic2 0.27 -> 0.39; L = 126: 0.47) and grows with
# the window. Next: the long windows outside sic2 and without the latest month, and the
# same-day lead at 15:30 (peers' move today before the company's), residualised likewise.


@alpha(f"{_N62}__xind_l126_xown", FAMILY, "AL62", _D62 + "; L = 126, peers outside own 2-digit "
       "SIC, residual on the company's own summed return over the same 126 sessions",
       horizon="weeks")  # fmt: skip
def al62_xind_l126_xown(p, c):
    return _al62(p, c, L=126, peers="xind", form="xown")


@alpha(f"{_N62}__l252_xown", FAMILY, "AL62", _D62 + "; L = 252, all peers, residual on the "
       "company's own summed return over the same 252 sessions", horizon="weeks")  # fmt: skip
def al62_l252_xown(p, c):
    return _al62(p, c, L=252, form="xown")


@alpha(f"{_N62}__l126_skip21_xown", FAMILY, "AL62", _D62 + "; rows t-126 .. t-22 (the latest "
       "month left out), all peers, residual on the company's own sum over the same rows",
       horizon="weeks")  # fmt: skip
def al62_l126_skip21_xown(p, c):
    return _al62(p, c, L=126, skip=21, form="xown")


@alpha(f"{_N62}__l5_1530_xown", FAMILY, "AL62", _D62 + "; L = 5 sessions ending at 15:30 of t, "
       "all peers, residual on the company's own sum over the same window", horizon="weeks")  # fmt: skip
def al62_l5_1530_xown(p, c):
    return _al62(p, c, L=5, snap=True, form="xown")


@alpha(f"{_N62}__xind_l5_1530_xown", FAMILY, "AL62", _D62 + "; L = 5 sessions ending at 15:30 "
       "of t, peers outside own 2-digit SIC, residual on the company's own sum over the same "
       "window", horizon="weeks")  # fmt: skip
def al62_xind_l5_1530_xown(p, c):
    return _al62(p, c, L=5, peers="xind", snap=True, form="xown")


@alpha(f"{_N62}__l1_1530_xown", FAMILY, "AL62", _D62 + "; the partial day only (close of t-1 to "
       "15:30 of t), all peers, residual on the company's own partial-day return",
       horizon="days")  # fmt: skip
def al62_l1_1530_xown(p, c):
    return _al62(p, c, L=1, snap=True, form="xown")


@alpha(f"{_N62}__xind_l1_1530_xown", FAMILY, "AL62", _D62 + "; the partial day only, peers "
       "outside own 2-digit SIC, residual on the company's own partial-day return",
       horizon="days")  # fmt: skip
def al62_xind_l1_1530_xown(p, c):
    return _al62(p, c, L=1, peers="xind", snap=True, form="xown")


# fourth batch: at 15:30 the lead is strongest. The peers' partial day (close of t-1 to 15:30
# of t), residualised on the company's own, gives 0.90 styled at h0 (0.96 plain); 5 sessions
# to 15:30 0.81; outside sic2 0.51 / 0.51. Next: the window plateau (1 / 2 / 5 / 10), the
# unresidualised partial day, the close-timing lag 1, a random-peer placebo, size halves, and
# the statistical-cluster control at 15:30 (PA5's partial-day cluster mean).


@alpha(f"{_N62}__l1_1530", FAMILY, "AL62", _D62 + "; the partial day only (close of t-1 to "
       "15:30 of t), all peers, not residualised", horizon="days")  # fmt: skip
def al62_l1_1530(p, c):
    return _al62(p, c, L=1, snap=True)


@alpha(f"{_N62}__l2_1530_xown", FAMILY, "AL62", _D62 + "; L = 2 sessions ending at 15:30 of t, "
       "all peers, residual on the company's own sum over the same window", horizon="days")  # fmt: skip
def al62_l2_1530_xown(p, c):
    return _al62(p, c, L=2, snap=True, form="xown")


@alpha(f"{_N62}__l10_1530_xown", FAMILY, "AL62", _D62 + "; L = 10 sessions ending at 15:30 of "
       "t, all peers, residual on the company's own sum over the same window", horizon="days")  # fmt: skip
def al62_l10_1530_xown(p, c):
    return _al62(p, c, L=10, snap=True, form="xown")


@alpha(f"{_N62}__l1_xown", FAMILY, "AL62", _D62 + "; L = 1 (row t-1, close timing), all peers, "
       "residual on the company's own return of t-1", horizon="days")  # fmt: skip
def al62_l1_xown(p, c):
    return _al62(p, c, L=1, form="xown")


@alpha(f"{_N62}__ctrl_rnd_l1_1530_xown", FAMILY, "AL62", "AL62 placebo: as ``__l1_1530_xown`` "
       "with each company's peers drawn at random from E_pat (same number and weights), "
       "redrawn monthly", horizon="days")  # fmt: skip
def al62_ctrl_rnd_l1_1530_xown(p, c):
    return _al62(p, c, L=1, snap=True, form="xown", seed=62)


@alpha(f"{_N62}__l1_1530_xown_small", FAMILY, "AL62", _D62 + "; the partial day, all peers, "
       "residual on own; names in the lower half of the universe by 63-session dollar volume",
       horizon="days")  # fmt: skip
def al62_l1_1530_xown_small(p, c):
    return _al62(p, c, L=1, snap=True, form="xown", sel="small")


@alpha(f"{_N62}__l1_1530_xown_large", FAMILY, "AL62", _D62 + "; the partial day, all peers, "
       "residual on own; names in the upper half of the universe by 63-session dollar volume",
       horizon="days")  # fmt: skip
def al62_l1_1530_xown_large(p, c):
    return _al62(p, c, L=1, snap=True, form="xown", sel="large")


@alpha(f"{_N62}__ctrl_clu15", FAMILY, "AL62", "AL62 control: PA5 statistical-cluster lead at "
       "15:30, the leave-one-out cluster mean of the partial-day PCA residual (close of t-1 to "
       "15:30 of t), residual on the company's own partial-day industry-adjusted return, on "
       "AL62's E", horizon="days")  # fmt: skip
def al62_ctrl_clu15(p, c):
    own = _tp_sum(p, c, 1, "ar", 0, True)
    return _al62_e(p, c, _xs_resid(_al62_e(p, c, _pa5_sum(p, c, "loc15")), [own]))


# fifth batch: the 15:30 window is a plateau (1 / 2 / 5 / 10 sessions: 0.90 / 0.96 / 0.81 /
# 0.72 styled at h0, plain 0.96 / 1.12 / 0.86 / 0.75), random peers give -0.31, both size
# halves hold (0.83 / 0.70), and the close-timing lag 1 is weaker (0.26): the lead is mostly
# the same day. The 2-session window is the candidate main; its peer set, mapping, shape and
# placebo next.

_D62b = _D62 + "; L = 2 sessions ending at 15:30 of t (row t-1 plus the partial day)"


@alpha(f"{_N62}__xind_l2_1530_xown", FAMILY, "AL62", _D62b + ", peers outside own 2-digit SIC, "
       "residual on the company's own sum over the same window", horizon="days")  # fmt: skip
def al62_xind_l2_1530_xown(p, c):
    return _al62(p, c, L=2, peers="xind", snap=True, form="xown")


@alpha(f"{_N62}__ctrl_rnd_l2_1530_xown", FAMILY, "AL62", "AL62 placebo: as ``__l2_1530_xown`` "
       "with each company's peers drawn at random from E_pat (same number and weights), "
       "redrawn monthly", horizon="days")  # fmt: skip
def al62_ctrl_rnd_l2_1530_xown(p, c):
    return _al62(p, c, L=2, snap=True, form="xown", seed=62)


@alpha(f"{_N62}__l2_1530_xown_grp", FAMILY, "AL62", _D62b + ", similarity on CPC groups, all "
       "peers, residual on own", horizon="days")  # fmt: skip
def al62_l2_1530_xown_grp(p, c):
    return _al62(p, c, L=2, snap=True, form="xown", level="grp")


@alpha(f"{_N62}__l2_1530_xown_strong", FAMILY, "AL62", _D62b + ", peers with TECHSIM at least "
       "0.4 only (at least 3), residual on own", horizon="days")  # fmt: skip
def al62_l2_1530_xown_strong(p, c):
    return _al62(p, c, L=2, snap=True, form="xown", smin=0.4)


@alpha(f"{_N62}__l2_1530_xown_strict", FAMILY, "AL62", _D62b + ", all peers, residual on own; "
       "patents matched by exact name only (catalogue D7)", horizon="days")  # fmt: skip
def al62_l2_1530_xown_strict(p, c):
    return _al62(p, c, L=2, snap=True, form="xown", strict=True)


@alpha(f"{_N62}__xind_l2_1530_xown_strict", FAMILY, "AL62", _D62b + ", peers outside own "
       "2-digit SIC, residual on own; patents matched by exact name only (catalogue D7)",
       horizon="days")  # fmt: skip
def al62_xind_l2_1530_xown_strict(p, c):
    return _al62(p, c, L=2, peers="xind", snap=True, form="xown", strict=True)


@alpha(f"{_N62}__l2_1530_xown_raw", FAMILY, "AL62", _D62b + ", all peers, the peers' returns "
       "minus the market (their industry moves kept), residual on own", horizon="days")  # fmt: skip
def al62_l2_1530_xown_raw(p, c):
    return _al62(p, c, L=2, snap=True, form="xown", ret="mkt")


@alpha(f"{_N62}__l2_1530_xown_z", FAMILY, "AL62", _D62b + ", all peers, residual on own, "
       "winsorised z in place of rank", horizon="days", transform="z")  # fmt: skip
def al62_l2_1530_xown_z(p, c):
    return _al62(p, c, L=2, snap=True, form="xown")


@alpha(f"{_N62}__ctrl_own_l2_1530", FAMILY, "AL62", "AL62 control: the company's own "
       "industry-adjusted return over row t-1 and the partial day to 15:30 of t (negative = "
       "short-term reversal), on AL62's E", horizon="days")  # fmt: skip
def al62_ctrl_own_l2_1530(p, c):
    return _al62(p, c, L=2, snap=True, form="own")


@alpha(f"{_N62}__ctrl_ind_l2_1530", FAMILY, "AL62", "AL62 control: industry momentum, the "
       "company's 2-digit SIC mean return over row t-1 and the partial day to 15:30 of t, on "
       "AL62's E, market-neutralised", neutral="market+style", horizon="days")  # fmt: skip
def al62_ctrl_ind_l2_1530(p, c):
    e = np.isfinite(_al62(p, c, form="own"))
    return np.where(e, _tp_sum(p, c, 2, "ind", 0, True), np.nan).astype(np.float32)


# main chosen on h0 gross: ``__l2_1530_xown_z`` (1.04 styled, 1.22 plain). D7 on it before cf:


@alpha(f"{_N62}__l2_1530_xown_z_strict", FAMILY, "AL62", _D62b + ", all peers, residual on "
       "own, winsorised z; patents matched by exact name only (catalogue D7)", horizon="days",
       transform="z")  # fmt: skip
def al62_l2_1530_xown_z_strict(p, c):
    return _al62(p, c, L=2, snap=True, form="xown", strict=True)


# the main's largest name-days are biotech jumps (ICPT, PBYI, INHX); biotech companies are
# filed under SIC 28, 80 and 87, so part of "outside sic2" can still be one industry. Check:


@alpha(f"{_N62}__l2_1530_xown_z_nobio", FAMILY, "AL62", _D62b + ", all peers, residual on own, "
       "winsorised z; names in 2-digit SIC 28, 80 and 87 left out", horizon="days",
       transform="z")  # fmt: skip
def al62_l2_1530_xown_z_nobio(p, c):
    return _al62(p, c, L=2, snap=True, form="xown", sel="nobio")


@alpha(f"{_N62}__xind_l2_1530_xown_z", FAMILY, "AL62", _D62b + ", peers outside own 2-digit "
       "SIC, residual on own, winsorised z (the main's outside-industry version)",
       horizon="days", transform="z")  # fmt: skip
def al62_xind_l2_1530_xown_z(p, c):
    return _al62(p, c, L=2, peers="xind", snap=True, form="xown")


# --- end of AL62
