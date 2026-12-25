"""Daily ideas, group FN: filing text (docs/daily_ideas/fundamental_alt.md TX themes), from
the local text features (``data/clean/sec/text/features.parquet``, ``veyra.sec.text``); no
LLM. ``known`` is the first session a 15:30 decision can use the filing. Grids are fixed in
``GRID`` before evaluation (see ``fn_fund``).
"""

from __future__ import annotations

import numpy as np
import polars as pl

from veyra import config
from veyra.research import ops
from veyra.research.alphas.dx import _fn_data as D

FEATURES = config.DATA_DIR / "clean" / "sec" / "text" / "features.parquet"

GRID: dict[str, dict] = {
    # TX1: sessions the risk-factor similarity is held after the 10-K
    "rf_change": {"param": "h", "values": (63, 126, 252), "base": 126},
}


def section_feature(
    p, section: str, col: str, forms: tuple[str, ...]
) -> tuple[np.ndarray, np.ndarray]:
    """(value, age): the feature of the latest filing's section, laid on the panel by fiscal
    period and dated from ``known``; age in sessions since that filing became usable."""

    def f():
        x = (
            pl.scan_parquet(FEATURES)
            .filter((pl.col("section") == section) & pl.col("form").is_in(forms))
            .select(
                "cik",
                pl.col("period").alias("end"),
                pl.col(col).alias("x"),
                pl.col("known").alias("avail"),
                "accn",
            )  # fmt: skip
            .drop_nulls(["cik", "end", "avail"])
            .sort("avail", "accn")
            .unique(["cik", "end"], keep="first", maintain_order=True)
            .collect()
        )
        v, s = D.lay(p, x)
        return np.stack([v, D.age(s)])

    a = D.cached(p, f"text_{section}_{col}_{'_'.join(forms)}", f)
    return a[0], a[1]


def rf_change(p, c, h: int) -> np.ndarray:
    v, ag = section_feature(p, "1A", "cos_prev", ("10-K", "10-KT"))
    return np.where(ag < h, v, np.nan)


D.register(
    GRID, "TX1", "rf_change",
    "Risk-factor stability: cosine similarity of the 10-K Item 1A to the firm's previous 10-K "
    "Item 1A (low = large edits = sell), held h sessions after the 10-K",
    "1-6m", rf_change,
)  # fmt: skip


# --------------------------------------------------------------------------- more TX ideas

GRID.update(
    {
        # TX2: sessions the residual MD&A change is held after the 10-K/10-Q
        "unexplained_text_change": {"param": "h", "values": (32, 63, 126), "base": 63},
        # TX3: sessions the legal-proceedings growth is held after the 10-K
        "legal_item3_growth": {"param": "h", "values": (63, 126, 252), "base": 126},
        # TX4: sessions the MD&A tone change is held
        "mda_tone_chg": {"param": "h", "values": (32, 63, 126), "base": 63},
        # TX5: sessions the abnormal release tone is held
        "abtone_pr": {"param": "h", "values": (32, 63, 126), "base": 63},
        # TX8: sessions the release-template break is held
        "pr_template_break": {"param": "h", "values": (32, 63, 126), "base": 63},
        # TX12: sessions the constraining-language change is held
        "constraining_lang": {"param": "h", "values": (63, 126, 252), "base": 126},
        # TX14: sessions the business-description similarity is held
        "biz_desc_shift": {"param": "h", "values": (63, 126, 252), "base": 126},
    }
)

MDA = (("7", ("10-K", "10-KT")), ("I-2", ("10-Q",)))
SUBSTANTIVE_8K = ("8k_1.01", "8k_2.01", "8k_2.03", "8k_2.05", "8k_5.02")


def _features(sections: tuple[tuple[str, tuple[str, ...]], ...], cols: list[str]) -> pl.DataFrame:
    """Rows of the given (section, forms), with each column's value in the same section of
    the previous filing (``<col>_prev``, via ``prev_accn``), sorted by (cik, known) and
    the period of filings made on one day."""
    f = pl.scan_parquet(FEATURES)
    cond = None
    for s, forms in sections:
        c_ = (pl.col("section") == s) & pl.col("form").is_in(forms)
        cond = c_ if cond is None else cond | c_
    keep = ["cik", "accn", "section", "known", "period", "prev_accn", *cols]
    f = f.filter(cond).select(*dict.fromkeys(keep)).collect()
    prev = f.select(
        pl.col("accn").alias("prev_accn"), "section", *[pl.col(c).alias(f"{c}_prev") for c in cols]
    )
    f = f.join(prev.unique(["prev_accn", "section"]), on=["prev_accn", "section"], how="left")
    return f.drop_nulls(["cik", "known", "period"]).sort("cik", "known", "period", "accn")


def _lay_frame(p, c, name: str, frame_fn) -> tuple[np.ndarray, np.ndarray]:
    def f():
        fr = frame_fn().select(
            "cik", pl.col("period").alias("end"), "x", pl.col("known").alias("avail")
        )
        fr = fr.sort("avail", maintain_order=True).unique(
            ["cik", "end"], keep="first", maintain_order=True
        )
        v, s = D.lay(p, fr)
        return np.stack([v, D.age(s)])

    a = c.get(f"dx_fntx_{name}", lambda: D.cached(p, f"text_{name}", f))
    return a[0], a[1]


def _own_z(col: str, n: int = 8) -> pl.Expr:
    """``col`` standardised against the firm's previous n values (at least 4)."""
    mu = pl.col(col).shift(1).rolling_mean(n, min_samples=4).over("cik")
    sd = pl.col(col).shift(1).rolling_std(n, min_samples=4).over("cik")
    return pl.when(sd > 0).then((pl.col(col) - mu) / sd).otherwise(None)


def unexplained_text_change(p, c, h: int) -> np.ndarray:
    v, ag = _lay_frame(
        p,
        c,
        "tx2",
        lambda: _features(MDA, ["cos_prev"]).with_columns((1 - pl.col("cos_prev")).alias("x")),
    )
    y = np.where(ag < h, v, np.nan)
    from veyra.research.alphas.dx import fn_capital as K

    def ev():
        e = sum(K._events(p, c, (k,)) for k in SUBSTANTIVE_8K)
        return ops.ts_sum(e, 252, min_periods=1)

    n8k = c.get("dx_fntx_n8k", ev)
    a, r = c.fund("assets"), c.fund("revenue_ttm")
    with np.errstate(divide="ignore", invalid="ignore"):
        ga = np.abs(np.log(a / ops.delay(a, 252)))
        gr = np.abs(np.log(r / ops.delay(r, 252)))
    m = c.univ
    res = D.cs_resid_multi(
        y, [n8k, np.where(np.isfinite(ga), ga, np.nan), np.where(np.isfinite(gr), gr, np.nan)], m
    )
    return -res


def legal_item3_growth(p, c, h: int) -> np.ndarray:
    def fr():
        f = _features((("3", ("10-K", "10-KT")),), ["lm_litigious", "n_words", "dlog_words"])
        return f.with_columns(
            (
                pl.col("lm_litigious") / pl.col("n_words")
                - pl.col("lm_litigious_prev") / pl.col("n_words_prev")
            ).alias("dlit")
        )

    f = c.get("dx_fntx_tx3_frame", fr)
    dw, ag = _lay_frame(p, c, "tx3_dw", lambda: f.with_columns(pl.col("dlog_words").alias("x")))
    dl, _ = _lay_frame(p, c, "tx3_dl", lambda: f.with_columns(pl.col("dlit").alias("x")))
    m = c.univ
    act = ag < h
    s = -(ops.cs_rank(np.where(act, dw, np.nan), m) + ops.cs_rank(np.where(act, dl, np.nan), m))
    return s


def mda_tone_chg(p, c, h: int) -> np.ndarray:
    def fr():
        f = _features(MDA, ["tone"]).with_columns((pl.col("tone") - pl.col("tone_prev")).alias("d"))
        return f.with_columns(_own_z("d").alias("x"))

    v, ag = _lay_frame(p, c, "tx4", fr)
    return np.where(ag < h, v, np.nan)


def abtone_pr(p, c, h: int) -> np.ndarray:
    v, ag = _lay_frame(
        p,
        c,
        "tx5",
        lambda: _features((("EX-99", ("8-K",)),), ["tone"]).with_columns(pl.col("tone").alias("x")),
    )
    y = np.where(ag < h, v, np.nan)
    m = c.univ
    sue = c.fund("eps_sue")
    r = c.fund("revenue_ttm")
    with np.errstate(divide="ignore", invalid="ignore"):
        gr = np.log(r / ops.delay(r, 252))
    loss = np.where(
        np.isfinite(c.fund("net_income_ttm")),
        (c.fund("net_income_ttm") < 0).astype(np.float64),
        np.nan,
    )
    xs = [ops.cs_rank(sue, m), ops.cs_rank(np.where(np.isfinite(gr), gr, np.nan), m), loss,
          ops.cs_rank(ops.ts_sum(c.lr, 63), m)]  # fmt: skip
    return -D.cs_resid_multi(y, xs, m)


def pr_template_break(p, c, h: int) -> np.ndarray:
    v, ag = _lay_frame(
        p,
        c,
        "tx8",
        lambda: _features((("EX-99", ("8-K",)),), ["cos_prev"]).with_columns(
            _own_z("cos_prev").alias("x")
        ),
    )
    return np.where(ag < h, v, np.nan)


def constraining_lang(p, c, h: int) -> np.ndarray:
    def fr():
        f = _features((("7", ("10-K", "10-KT")),), ["lm_constraining", "n_words"])
        return f.with_columns(
            (
                pl.col("lm_constraining") / pl.col("n_words")
                - pl.col("lm_constraining_prev") / pl.col("n_words_prev")
            ).alias("x")
        )

    v, ag = _lay_frame(p, c, "tx12", fr)
    lev = c.fund("liabilities") / np.where(c.fund("assets") > 0, c.fund("assets"), np.nan)
    top = ops.cs_rank(lev, c.univ) >= 0.3  # top quintile of leverage (ranks in [-0.5, 0.5])
    return np.where((ag < h) & top, -v, np.nan)


def biz_desc_shift(p, c, h: int) -> np.ndarray:
    v, ag = section_feature(p, "1", "cos_prev", ("10-K", "10-KT"))
    return np.where(ag < h, v, np.nan)


for _id, _nm, _desc, _hz, _fn in [
    ("TX2", "unexplained_text_change",
     "Unexplained MD&A change: minus the residual of (1 - cosine similarity of the latest 10-K "
     "Item 7 / 10-Q MD&A to the previous one) on the trailing-year count of substantive 8-Ks "
     "(1.01, 2.01, 2.03, 2.05, 5.02), |asset growth| and |revenue growth|; held h sessions",
     "1-3m", unexplained_text_change),
    ("TX3", "legal_item3_growth",
     "Legal proceedings growth: minus (rank of the log change in Item 3 words + rank of the "
     "change in its litigious-word share) against the previous 10-K, held h sessions",
     "3-12m", legal_item3_growth),
    ("TX4", "mda_tone_chg",
     "MD&A tone change: change of LM tone in the 10-K Item 7 / 10-Q MD&A against the previous "
     "one, z-scored against the firm's previous 8 changes; held h sessions",
     "1-3m", mda_tone_chg),
    ("TX5", "abtone_pr",
     "Abnormal release tone: minus the residual of the EX-99 earnings release's LM tone on "
     "ranks of SUE, revenue growth, the 63-session return and a loss dummy; held h sessions",
     "1-3m", abtone_pr),
    ("TX8", "pr_template_break",
     "Release template break: the EX-99's cosine similarity to the previous release, z-scored "
     "against the firm's previous 8 (low = the release changed shape = sell); held h sessions",
     "1-3m", pr_template_break),
    ("TX12", "constraining_lang",
     "Constraining language: minus the change in the constraining-word share of 10-K Item 7 "
     "against the previous 10-K, top leverage quintile only; held h sessions",
     "3-12m", constraining_lang),
    ("TX14", "biz_desc_shift",
     "Business description stability: cosine similarity of 10-K Item 1 to the previous one "
     "(low = the business changed); held h sessions",
     "3-12m", biz_desc_shift),
]:  # fmt: skip
    D.register(GRID, _id, _nm, _desc, _hz, _fn)


# --------------------------------------------------------------------------- TX10, TX13 (regex on text)

GRID.update(
    {
        # TX10: sessions a guidance stop is held (short)
        "guidance_stop": {"param": "h", "values": (60, 120, 240), "base": 120},
        # TX13: sessions the employee-growth change is held after the 10-K
        "emp_growth_text": {"param": "h", "values": (63, 126, 252), "base": 126},
    }
)

SECTIONS = config.DATA_DIR / "clean" / "sec" / "text" / "sections"
FIRST_TEXT_YEAR = 2004
GUIDE_WORD = r"(?i)\b(outlook|guidance)\b"
GUIDE_RANGE = (r"(?i)(?:expect|anticipat|project|reaffirm|rais|lower|updat|narrow|maintain)\w*"
               r"[^.]{0,250}?\$?\s?\d[\d.,]*\s*(?:million|billion|%)?\s*(?:to|-|–|and)\s*\$?\s?\d")  # fmt: skip
EMPLOYEES = (r"(?i)(?:approximately|about|had|employed|employ|total of|workforce of)\s+([\d,]{2,9})\s+"
             r"(?:full[- ]time\s+|total\s+|regular\s+)?(?:employees|associates|team members|people|"
             r"persons|workers)")  # fmt: skip
GUIDE_STREAK = 4
EMP_MAX_LOG = float(np.log(4.0))


def _scan_text(form: str, section: str, exprs: dict[str, pl.Expr], last_year: int) -> pl.DataFrame:
    """(cik, accn, known, period, <exprs>) for one section of every filing, a year at a time
    (the text column is never held for more than one year); files after the panel's last
    year are not read."""
    out = []
    for y in range(FIRST_TEXT_YEAR, last_year + 1):
        f = SECTIONS / f"year={y}" / f"{form}.parquet"
        if not f.exists():
            continue
        out.append(
            pl.scan_parquet(f).filter(pl.col("section") == section)
            .select("cik", "accn", "known", "period", **exprs).collect()
        )  # fmt: skip
    return pl.concat(out)


def _last_year(p) -> int:
    return int(str(p.dates[-1])[:4])


def guidance_flags(last_year: int) -> pl.DataFrame:
    """Per earnings release (8-K EX-99, any exhibit of the filing): ``guided`` when the text
    names an outlook/guidance and states a numeric range after an expectation verb. Sorted by
    (cik, known, accn), so releases known the same day always come in the same order."""
    t = _scan_text("8-K", "EX-99", {"g": pl.col("text").str.contains(GUIDE_WORD),
                                     "r": pl.col("text").str.contains(GUIDE_RANGE)}, last_year)  # fmt: skip
    return (
        t.group_by("cik", "accn").agg(pl.col("known").min(), (pl.col("g") & pl.col("r")).any().alias("guided"))
        .sort("cik", "known", "accn")
    )  # fmt: skip


def _guidance_stops(last_year: int) -> pl.DataFrame:
    return stops_from_flags(guidance_flags(last_year))


def stops_from_flags(g: pl.DataFrame) -> pl.DataFrame:
    """(cik, known) of releases without guidance that follow GUIDE_STREAK guided ones;
    ``g`` sorted by (cik, known)."""
    streak = (
        pl.col("guided")
        .cast(pl.Int32)
        .shift(1)
        .rolling_sum(GUIDE_STREAK, min_samples=GUIDE_STREAK)
        .over("cik")
    )
    return (
        g.with_columns(streak.alias("streak"))
        .filter(~pl.col("guided") & (pl.col("streak") == GUIDE_STREAK))
        .select("cik", "known")
    )


def guidance_stop(p, c, h: int) -> np.ndarray:
    def f():
        s = _guidance_stops(_last_year(p)).select("cik", pl.col("known").alias("end"), pl.lit(1.0).alias("x"),
                                     pl.col("known").alias("avail"))  # fmt: skip
        v, since = D.lay(p, s.unique(["cik", "end"]))
        return np.stack([v, D.age(since)])

    a = c.get("dx_fntx_gstop", lambda: D.cached(p, "text_guidance_stop", f))
    return np.where(c.univ, np.where(a[1] < h, -a[0], 0.0), np.nan)


def _employees(last_year: int) -> pl.DataFrame:
    t = _scan_text("10-K", "1", {"n": pl.col("text").str.extract(EMPLOYEES, 1)}, last_year)
    t = t.with_columns(
        pl.col("n").str.replace_all(",", "").cast(pl.Float64, strict=False).alias("emp")
    )
    t = (
        # two years filed on one day (URI, March 2006) in the order of the years
        t.filter(pl.col("emp") >= 10).sort("cik", "known", "period", "accn")
        .unique(["cik", "period"], keep="first", maintain_order=True)
    )  # fmt: skip
    t = t.with_columns(
        pl.col("emp").shift(1).over("cik").alias("emp_prev"),
        pl.col("period").shift(1).over("cik").alias("period_prev"),
    )
    ok = (pl.col("period") - pl.col("period_prev")).dt.total_days().is_between(300, 430)
    ok = ok & (
        (pl.col("emp") / pl.col("emp_prev")).log().abs() <= EMP_MAX_LOG
    )  # larger jumps: mostly misreads
    return t.with_columns(
        pl.when(ok).then(-(pl.col("emp") / pl.col("emp_prev")).log()).otherwise(None).alias("x")
    )


def emp_growth_text(p, c, h: int) -> np.ndarray:
    v, ag = _lay_frame(p, c, "tx13", lambda: _employees(_last_year(p)))
    return np.where(ag < h, v, np.nan)


for _id, _nm, _desc, _hz, _fn in [
    ("TX10", "guidance_stop",
     "Guidance stop: minus 1 for h sessions after an earnings release (8-K EX-99) "
     "without a numeric outlook after 4 straight releases with one (regex: outlook/guidance "
     "word plus an expectation verb followed by a numeric range)", "3-6m", guidance_stop),
    ("TX13", "emp_growth_text",
     "Hiring: minus the log change in the employee count stated in 10-K Item 1 (regex) "
     "against the previous fiscal year's 10-K, held h sessions", "6-12m", emp_growth_text),
]:  # fmt: skip
    D.register(GRID, _id, _nm, _desc, _hz, _fn)
