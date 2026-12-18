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
