"""The alpha map: every daily alpha idea, the data it reads and its thesis (``/alpha_map.html``).

An *idea* is a registered alpha together with its grid variants (``dx_x__w21_rank``,
``dx_x__w42_z`` ... all belong to ``dx_x``). Each idea gets:

- the data it uses: ``DATA`` keys, primary first, from ``FILE_TAGS`` (by the file that
  defines it) and ``TAGS`` (per idea, where an idea differs from its file);
- its thesis: why it should work, from the idea catalogues in ``docs/`` (falling back to the
  alpha's own description);
- earlier results, if a frozen results file exists (``OLD_RESULTS``: top 1000, in-sample
  2012-2019, before the 2026-12-16 reset), labelled as such.

Every alpha also uses daily returns to be evaluated; ``px`` is listed only where prices or
volume are part of the signal itself.
"""

from __future__ import annotations

import json
import re
import statistics
from datetime import UTC, datetime
from pathlib import Path

import polars as pl

from veyra import config

OUT = config.DATA_DIR / "dashboard" / "alpha_map.json"
# Results of the top-1000 work (in-sample 2012-2019), frozen when the universe changed.
OLD_RESULTS = config.DATA_DIR / "dashboard" / "alpha_results_u1000_is2012_2019.parquet"
OLD_LABEL = "top 1000, in-sample 2012-2019 (before the 2026-12-16 reset)"
ALPHAS_DIR = Path(__file__).resolve().parents[1] / "research" / "alphas"
DOCS = config.PROJECT_ROOT / "docs"

# key -> (label, what it is). The order is the order of the map's groups.
DATA: dict[str, tuple[str, str]] = {
    "px": ("Daily prices & volume", "Massive daily bars: returns, volume, ranges, VWAP."),
    "in": (
        "Intraday bars & trades",
        "Massive minute bars and tick trades: 5-minute returns, "
        "the 15:30 snapshot, retail and off-exchange flow, auctions.",
    ),
    "fu": (
        "Financial statements",
        "SEC XBRL company facts and financial statement data sets: "
        "income, balance sheet, cash flow, segments, share counts.",
    ),
    "ea": (
        "Earnings calendar & estimates",
        "Benzinga earnings: release dates, actual vs consensus EPS and revenue.",
    ),
    "an": ("Analyst actions", "Benzinga analyst ratings and price-target headlines."),
    "nw": ("News", "Benzinga and Massive news: articles, channels and tickers."),
    "is": ("Insider trades", "SEC Forms 3, 4 and 5."),
    "ow": ("Institutional ownership", "SEC 13F holdings, 13D/13G stakes and Form ADV."),
    "sh": ("Short selling", "FINRA short-sale volume and short interest, SEC fails-to-deliver."),
    "fl": (
        "SEC filings & text",
        "Filing events and timing (8-K items, offerings, S-4, "
        "CT orders) and 10-K, 10-Q and earnings-release text.",
    ),
    "lk": (
        "Peer & link graphs",
        "Linked companies: 10-K text similarity (TNIC), named "
        "competitors, customers and suppliers, news co-mentions, common holders, "
        "fundamental and return-correlation peers.",
    ),
    "ca": ("Dividends & index events", "Dividends, splits and S&P 500 membership changes."),
    "ma": (
        "Macro, rates & ETFs",
        "FRED series, VIX, sector, country, rate and credit ETFs, FX, macro release dates.",
    ),
    "al": (
        "Alternative & government",
        "Patents, FDA approvals and recalls, clinical trials, "
        "federal contracts and spending, congressional trades, Wikipedia views.",
    ),
    "ll": ("LLM scores", "Language-model reads: Jev news scores and filing-text features."),
}

# Default data by the file that defines the idea (path relative to research/alphas).
FILE_TAGS: dict[str, tuple[str, ...]] = {
    "momentum.py": ("px",), "reversal.py": ("px",), "microstructure.py": ("px",),
    "statarb.py": ("px",), "fundamental.py": ("fu",), "events.py": ("ca",),
    "ix/flow.py": ("in",), "ix/moments.py": ("in",), "ix/retail.py": ("in",),
    "ix/session.py": ("in",),
    "rx/comp.py": ("lk", "fl"), "rx/event.py": ("lk", "ea"), "rx/fund.py": ("lk", "fu"),
    "rx/news.py": ("lk", "nw"), "rx/own.py": ("ow", "lk"), "rx/sim.py": ("lk", "fl"),
    "rx/stat.py": ("lk", "px"), "rx/supply.py": ("lk", "fl"),
    "dx/ev_analyst.py": ("an",), "dx/ev_earn.py": ("ea",), "dx/ev_earn2.py": ("ea",),
    "dx/ev_earn3.py": ("ea",), "dx/ev2_earn.py": ("ea",), "dx/ev_events.py": ("fl",),
    "dx/ev_events2.py": ("is",), "dx/ev_filing.py": ("fl",), "dx/ev_filing2.py": ("fl",),
    "dx/ev2_filing.py": ("fu",), "dx/ev_insider.py": ("is",), "dx/ev_insider2.py": ("is",),
    "dx/ev_insider3.py": ("is",), "dx/ev2_insider.py": ("is",),
    "dx/ev_news.py": ("nw", "ll"), "dx/ev_news2.py": ("nw", "ll"), "dx/ev_news3.py": ("nw", "px"),
    "dx/ev2_news.py": ("lk", "nw", "ll", "fl"),
    "dx/fl_calendar.py": ("ma",), "dx/fl_div.py": ("ca",), "dx/fl_events.py": ("fl",),
    "dx/fl_flow.py": ("ma",), "dx/fl_links.py": ("lk",), "dx/fl_own.py": ("ow",),
    "dx/fl_short.py": ("sh",), "dx/fn_alt.py": ("al",), "dx/fn_capital.py": ("fl",),
    "dx/fn_comp.py": ("lk", "fl"), "dx/fn_events.py": ("nw",), "dx/fn_fund.py": ("fu",),
    "dx/fn_fund2.py": ("fu",), "dx/fn_geo.py": ("fu", "ma"), "dx/fn_misc.py": ("al",),
    "dx/fn_text.py": ("fl",), "dx/px_calendar.py": ("px",), "dx/px_factor.py": ("px",),
    "dx/px_followup.py": ("in",), "dx/px_intraday.py": ("in",), "dx/px_price.py": ("px",),
    # round 2: one module per catalogue (docs/alpha_research/implementation.md)
    "r2/px_momentum.py": ("px",), "r2/px_risk.py": ("px", "fu"), "r2/px_short.py": ("px", "in"),
    "r2/px_stat_arb.py": ("px", "in"), "r2/links_comovement.py": ("lk", "px"),
    "r2/fu_levels.py": ("fu",), "r2/fu_changes.py": ("fu",), "r2/fu_structure.py": ("fu",),
    "r2/earnings.py": ("ea", "fl"), "r2/filings_events.py": ("fl",),
    "r2/insider_trades.py": ("is",),
    "r2/institutional_holdings.py": ("ow",),
    "r2/macro_etf.py": ("ma", "px", "in"),
    "r2/news.py": ("nw", "px", "in"),
    "r2/short_selling.py": ("sh", "px"),
    "r2/alternative.py": ("al", "px"),
    "r2/cross_source.py": ("fl", "nw", "px"),
    "r2/analyst_actions.py": ("an", "nw", "px"),
    "dx/px_round3.py": ("in",), "dx/px_vol.py": ("px",), "dx/tx_llm.py": ("fl", "ll"),
}  # fmt: skip

# Ideas whose data differ from their file's default (idea name without the dx_/rx_/ix_ prefix).
TAGS: dict[str, tuple[str, ...]] = {
    # earnings
    "ea_nowcast_links": ("ea", "lk"), "ea_surprise_opacity": ("ea", "fu"),
    "cfo_surprise_late10q": ("fu", "ea"), "ea_return_busy": ("fl", "px", "ea"),
    "ea_surprise_high": ("ea", "px"), "nongaap_gap": ("ea", "fu"),
    "ea_seasonality": ("fu", "ea"), "cfo_surprise_10q": ("fu",),
    "ea_reaction_split": ("in", "ea"), "ea_resid_reaction": ("ea", "px"),
    "fund_accel": ("fu",), "gm_surprise": ("fu",), "ea_concurrent_filing": ("ea", "fl"),
    "penny_beat_quality": ("ea", "fu"), "ea_winner_runup": ("ea", "px"),
    "pt_rev_mom": ("an", "px"), "pt_implied_ret": ("an", "px"),
    # insiders
    "insider_silence_thru_ea": ("is", "ea"), "insider_sell_cluster_redact": ("is", "fl"),
    "insider_sell_cluster_offer": ("is", "fl"), "insider_trait": ("is", "ea"),
    "insider_sell_cluster": ("is", "px"), "buyback_with_insider_selling": ("is", "fu"),
    # filings and events
    "gov_distress_score": ("fl", "ll"), "goodwill_impairment_risk": ("fu",),
    "acq_vs_organic_growth": ("fu",), "cfo_exit_abrupt": ("fl", "ll"),
    "split_announce_drift": ("nw", "ca"), "stealth_restatement": ("fu", "fl"),
    "tenk_filing_drift": ("fl", "px"), "abtone_pr": ("fl", "ea"),
    "runway_offering_risk": ("fu", "fl"),
    # news
    "jev_mat_reversal": ("nw", "ll", "px", "fl"), "jev_stale_fade": ("nw", "ll", "px"),
    "news_price_divergence": ("nw", "ll", "px"), "analyst_down_drift": ("an", "ea", "px"),
    "rumor_fade": ("nw", "px", "fl"), "legal_shock_drift": ("nw", "ll", "px"),
    "rev_pending_mask": ("lk", "fl", "ea", "is"), "jev_news_drift_short": ("nw", "ll"),
    "rev_material_mask_fund": ("lk", "fu", "nw", "ll", "fl"),
    "buyback_announce_cond": ("nw", "px"), "trial_quiet_termination": ("al", "nw", "ll"),
    # calendar, macro and flows
    "tom_cash_reversal": ("ow",), "aday_beta_gate": ("ma", "px"),
    "fomc_constrained_lag": ("ma", "fu"), "sp500_event_path": ("ca",),
    "qend_window_dressing": ("ow", "px"), "tax_loss_owner_calendar": ("ow", "px"),
    "fomc_cycle_xs": ("ma", "px"), "short_exdiv_cover": ("ca", "sh"),
    "activism_threat": ("ow", "lk", "fu"), "rival_deal_spillover": ("fl", "lk"),
    "secondary_supply_recovery": ("fl", "px"), "sp500_queue": ("ca", "fu"),
    "retail_liqsupply": ("in",), "index_share_rebal": ("ca", "ow", "fu"),
    "analyst_coaction_graph": ("lk", "an"), "credit_to_equity": ("ma", "fu"),
    # ownership
    "own_press_stress": ("ow", "ma"), "common_blockholder": ("lk", "ow"),
    "hf_crowding_unwind": ("ow", "ma"),
    # short selling
    "svr_ex_retail": ("sh", "in"), "short_news_day": ("sh", "nw"), "rule201_trigger": ("in",),
    "short_pre_ea": ("sh", "ea", "in"), "peer_short_flow": ("sh", "lk", "in"),
    "short_utilisation": ("sh", "ow"), "arb_net_position": ("sh", "ow"),
    # alternative data
    "wiki_abn_attention": ("al", "nw"), "wiki_pre_earnings": ("al", "ea"),
    "gov_obligation_growth": ("al", "fu"), "innov_efficiency": ("al", "fu"),
    "patent_grant_low_attn": ("al", "nw"), "gov_dependency": ("al", "fu"),
    "recall_cluster": ("al", "fu"), "attention_no_materiality": ("al", "nw", "ll"),
    "div_change_drift": ("ca",), "div_raise_miss": ("ca",),
    "customer_conc_change": ("fl",), "segment_mix_shift": ("fu",),
    # fundamentals
    "comp_window_selling": ("fu", "ea"), "moat_persistence": ("fu", "lk"),
    "value_composite": ("fu", "px"), "ebit_ev": ("fu", "px"), "ea_return": ("fl", "px"),
    # prices and intraday
    "prospect_value": ("px",), "ac_gated_rev": ("px",), "overnight_beta": ("px",),
    "onvar_gated_rev": ("px",), "footprint_rev": ("in", "ma"),
    "basket_footprint_rev": ("in", "ma"), "vol_of_vol": ("in",),
    "delay_gated_catchup": ("in", "ma"), "delay_gated_catchup_d_plain": ("px", "ma"),
    "intraday_delay_d_etf": ("in", "ma"), "auction_horizon_rev": ("in", "px"),
    "auction_horizon_rev_d_plain": ("px",), "sim_pc_other126": ("lk", "px"),
    # relations: the source of each graph
    "event_eanewsz_newsbz_63": ("lk", "nw", "px"), "event_eanews_tnic3_42": ("lk", "ea", "px"),
    "event_eps_tnic3k25_42": ("lk", "ea"), "event_ea_own13f_pre": ("lk", "ow", "ea"),
    "event_shock_tnic3_gap1": ("lk", "px"), "event_shock_newsbz_1": ("lk", "nw", "px"),
    "event_shock_own13f_5": ("lk", "ow", "px"), "event_pt_sic_21": ("lk", "an"),
    "event_rating_own13f_63": ("lk", "ow", "an"),
    "event_eanews_newsbz25_252": ("lk", "nw", "px"),
    "event_guide_combo3_63": ("lk", "nw", "ow"), "event_comp_news": ("lk", "nw", "ea", "an"),
    "event_comp_news_noeps": ("lk", "nw", "an"), "news_rev1_tnic": ("lk", "nw"),
    "stat_attn_rev1": ("lk", "px"),
}  # fmt: skip

STRATEGY_ALPHAS_NOTE = "used in the 2022-2026 holdout strategies (DX_NET)"


# --------------------------------------------------------------------------- ideas


def idea_name(alpha: str) -> str:
    """The idea an alpha belongs to: its name without the grid suffix (``__w21_rank``)."""
    return alpha.split("__", 1)[0]


def _stem(name: str) -> str:
    return re.sub(r"^(dx|rx|ix)_", "", name)


def _alpha_files() -> dict[str, str]:
    """Path (relative to research/alphas) -> source text, for the files that define alphas."""
    return {
        p.relative_to(ALPHAS_DIR).as_posix(): p.read_text(encoding="utf-8")
        for p in ALPHAS_DIR.rglob("*.py")
        if not p.name.startswith("_") and p.name != "base.py"
    }


def defining_file(name: str, module: str, files: dict[str, str]) -> str | None:
    """The file that defines an idea. Alphas built by a factory (in a ``_`` module) are found
    by their name in the files; others by their module."""
    last = module.rsplit(".", 1)[-1]
    if not last.startswith("_"):
        rel = module.split("veyra.research.alphas.", 1)[-1].replace(".", "/") + ".py"
        if rel in files:
            return rel
    stem = _stem(name)
    for pat in (rf"[\"']{re.escape(stem)}[\"']", rf"[\"']{re.escape(name)}[\"']"):
        hits = [f for f, t in files.items() if re.search(pat, t)]
        if len(hits) == 1:
            return hits[0]
    parts = stem.split("_")  # families built with f-strings: the longest unique prefix
    for k in range(len(parts) - 1, 0, -1):
        pre = "_".join(parts[:k]) + "_"
        hits = [f for f, t in files.items() if re.search(rf"[\"']{re.escape(pre)}", t)]
        if len(hits) == 1:
            return hits[0]
    return None


def data_tags(name: str, file: str | None) -> list[str]:
    tags = TAGS.get(_stem(name)) or FILE_TAGS.get(file or "", ())
    if not tags and name.startswith("ix_"):
        tags = ("in",)  # every ix alpha is built from tick trades or minute bars
    return list(tags) or ["?"]


# --------------------------------------------------------------------------- theses


def _clean(md: str) -> str:
    md = re.sub(r"\*\*|`|\[[mMcCvVL]\]", "", md)
    return re.sub(r"\s+", " ", md).strip()


def _first_sentences(text: str, limit: int = 420) -> str:
    out = ""
    for s in re.split(r"(?<=[.!?])\s+", text):
        if out and len(out) + len(s) > limit:
            break
        out = f"{out} {s}".strip()
    return out if len(out) <= limit + 40 else out[:limit].rsplit(" ", 1)[0] + "…"


def daily_catalogue() -> dict[str, dict]:
    """Idea id -> {title, thesis} from the 2026-12-13 daily-idea catalogues (the dx_ alphas)
    and, keyed "r2:<id>", the round-2 catalogues in docs/alpha_research/ideas."""
    out: dict[str, dict] = {}
    for f in ("fundamental_alt.md", "market_relations.md"):
        text = (DOCS / "daily_ideas" / f).read_text(encoding="utf-8")
        for m in re.finditer(r"^#### (\S+) · `[^`]+` — (.+?)$(.*?)(?=^#### |^## |\Z)", text,
                             re.M | re.S):  # fmt: skip
            iid, title, body = m.group(1), m.group(2).strip(), m.group(3)
            t = re.search(r"\*\*Thesis[^*]*\*\*\s*(.+?)(?=\n- \*\*|\n\n)", body, re.S)
            out[iid] = {"title": title, "thesis": _first_sentences(_clean(t.group(1))) if t else ""}
        # section 4: numbered interactions (fundamental_alt) and K conditioners (market_relations)
        sec4 = text.split("## 4. Interactions and conditioning", 1)[-1].split("\n## 5.", 1)[0]
        for m in re.finditer(r"^(\d+)\. \*\*(.+?)\*\*\s*(.+)$", sec4, re.M):
            out[f"x4.{m.group(1)}"] = {
                "title": _clean(m.group(2)).rstrip("."),
                "thesis": _first_sentences(_clean(m.group(3))),
            }
        for m in re.finditer(
            r"^\| (K\d+) \| \*\*(.+?)\*\*[^|]*\| ([^|]*) \| ([^|]*) \|", sec4, re.M
        ):
            out[m.group(1)] = {
                "title": _clean(m.group(2)),
                "thesis": _first_sentences(_clean(m.group(4))),
            }
    # round 2 (docs/alpha_research/ideas): ids can repeat the 2026-12-13 ones, so keyed "r2:PS3"
    for f in sorted((DOCS / "alpha_research" / "ideas").glob("*.md")):
        text = f.read_text(encoding="utf-8")
        for m in re.finditer(r"^#### (\S+) · `[^`]+` — (.+?)$(.*?)(?=^#### |^## |\Z)", text,
                             re.M | re.S):  # fmt: skip
            iid, title, body = (
                m.group(1),
                re.sub(r"\s*\[[^]]*\]$", "", m.group(2).strip()),
                m.group(3),
            )
            t = re.search(r"\*\*Thesis[^*]*\*\*\s*(.+?)(?=\n- \*\*|\n\n)", body, re.S)
            out[f"r2:{iid}"] = {"title": title,
                                "thesis": _first_sentences(_clean(t.group(1))) if t else ""}  # fmt: skip
    return out


def research_catalogue() -> dict[str, dict]:
    """Idea id -> {title, thesis} from the original catalogue (docs/research_ideas.md)."""
    text = (DOCS / "research_ideas.md").read_text(encoding="utf-8")
    out = {}
    for m in re.finditer(r"^\| ([A-J]\d+) \| (.+?) \| (.+?) \|", text, re.M):
        out[m.group(1)] = {
            "title": _clean(m.group(2)),
            "thesis": _first_sentences(_clean(m.group(3))),
        }
    return out


def thesis(name: str, idea: str, daily: dict, research: dict) -> dict:
    """{title, thesis, source} for an idea id such as "EA1", "IN1x4.1", "NWx4.10b",
    "C16,G12" or "B*". The dx_ alphas come from the daily-idea catalogues, the others from
    research_ideas.md (both use letters like C and D for different families). Interactions
    ("x4.N") get the base idea's title and the interaction's reason."""
    first = idea.split(",")[0].strip()
    if name.startswith("r2_"):
        hit = daily.get(f"r2:{first}")
        return {**hit, "source": "docs/alpha_research/ideas"} if hit else {
            "title": "", "thesis": "", "source": ""}  # fmt: skip
    if name.startswith("dx_"):
        m = re.match(r"([A-Z]+\d*)x(4\.\d+)", first)
        if m:
            base, inter = daily.get(m.group(1), {}), daily.get(f"x{m.group(2)}", {})
            if base or inter:
                title = " + ".join(x for x in (base.get("title"), inter.get("title")) if x)
                return {"title": title, "thesis": inter.get("thesis") or base.get("thesis", ""),
                        "source": "docs/daily_ideas, interactions"}  # fmt: skip
        key = re.sub(r"(-diag|[a-z])$", "", first)
        if key in daily:
            return {**daily[key], "source": "docs/daily_ideas"}
    else:
        if first in research:
            return {**research[first], "source": "docs/research_ideas.md"}
        if first.startswith("B"):
            return {"title": "Lead-lag and information propagation",
                    "thesis": "News reaches linked firms slowly: a move in a company's peers, "
                              "customers, suppliers or co-held stocks predicts its own return "
                              "over the following days to months, and short-term spreads "
                              "against peers revert.",
                    "source": "docs/research_ideas.md, family B"}  # fmt: skip
    return {"title": "", "thesis": "", "source": ""}


# --------------------------------------------------------------------------- results


def freeze_old_results() -> None:
    """Copy the top-1000 in-sample summary to ``OLD_RESULTS`` once, before new results
    replace it in the registry."""
    from veyra.research import evaluate

    if not OLD_RESULTS.exists():
        cols = ["alpha", "sharpe_gross_h0", "sharpe_gross", "sharpe_net", "sharpe_net_model",
                "turnover", "halflife"]  # fmt: skip
        summ = evaluate.summary("is", all_panels=True)
        if summ.is_empty():
            return
        OLD_RESULTS.parent.mkdir(parents=True, exist_ok=True)
        summ.select(cols).write_parquet(OLD_RESULTS)


def _round(x) -> float | None:
    return None if x is None or x != x else round(float(x), 2)


def old_results() -> dict[str, dict]:
    if not OLD_RESULTS.exists():
        return {}
    return {r["alpha"]: r for r in pl.read_parquet(OLD_RESULTS).iter_rows(named=True)}


def summarise(variants: list[str], res: dict[str, dict]) -> dict | None:
    """Best and median in-sample gross Sharpe (unsmoothed) over an idea's variants, and the
    best net Sharpe under the cost model."""
    rows = [res[v] for v in variants if v in res and res[v]["sharpe_gross_h0"] is not None]
    if not rows:
        return None
    best = max(rows, key=lambda r: r["sharpe_gross_h0"])
    nets = [r["sharpe_net_model"] for r in rows if r["sharpe_net_model"] is not None]
    return {
        "gross_best": _round(best["sharpe_gross_h0"]),
        "gross_median": _round(statistics.median(r["sharpe_gross_h0"] for r in rows)),
        "net_best": _round(max(nets)) if nets else None,
        "best_variant": best["alpha"],
        "n": len(rows),
    }


# --------------------------------------------------------------------------- build


def build() -> dict:
    import veyra.research.alphas  # noqa: F401 - registers the library
    from veyra.research.alphas.base import REGISTRY
    from veyra.research.strategies import DX_NET

    freeze_old_results()
    files = _alpha_files()
    daily, research = daily_catalogue(), research_catalogue()
    res = old_results()
    strategy = set(DX_NET)

    ideas: dict[str, dict] = {}
    for name, a in REGISTRY.items():
        base = idea_name(name)
        if base not in ideas:
            ideas[base] = {"alpha": REGISTRY.get(base, a), "variants": []}
        ideas[base]["variants"].append(name)

    out = []
    for base, it in ideas.items():
        a = it["alpha"]
        f = defining_file(base, a.fn.__module__, files)
        th = thesis(base, a.idea, daily, research)
        out.append({
            "name": base,
            "file": f,
            "family": a.family,
            "idea": a.idea,
            "data": data_tags(base, f),
            "title": th["title"],
            "thesis": th["thesis"],
            "thesis_source": th["source"],
            "description": re.sub(r"\s*\[[^\]]*\]\s*$", "", a.description),
            "horizon": a.horizon,
            "variants": sorted(it["variants"]),
            "in_strategy": sorted(v for v in it["variants"] if v in strategy),
            "old": summarise(it["variants"], res),
        })  # fmt: skip

    snap = {
        "built": datetime.now(UTC).isoformat(timespec="seconds"),
        "data": [{"key": k, "label": lbl, "about": about} for k, (lbl, about) in DATA.items()],
        "ideas": sorted(out, key=lambda r: r["name"]),
        "n_alphas": len(REGISTRY),
        "old_label": OLD_LABEL,
        "strategy_note": STRATEGY_ALPHAS_NOTE,
    }
    OUT.parent.mkdir(parents=True, exist_ok=True)
    tmp = OUT.with_suffix(".tmp")
    tmp.write_text(json.dumps(snap, separators=(",", ":")), encoding="utf-8")
    tmp.replace(OUT)
    return snap


def load(rebuild: bool = False) -> dict:
    if rebuild or not OUT.exists():
        return build()
    return json.loads(OUT.read_text(encoding="utf-8"))
