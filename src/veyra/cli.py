"""Command line entry point: ``uv run veyra <command>``."""

from __future__ import annotations

import argparse
import json
import logging
import sys
from datetime import date

from veyra import config
from veyra.lab import client as lab


def _date(s: str) -> date:
    return date.fromisoformat(s)


def build_parser() -> argparse.ArgumentParser:
    p = argparse.ArgumentParser(prog="veyra", description="Veyra stat-arb research tooling")
    p.add_argument("-v", "--verbose", action="store_true")
    sub = p.add_subparsers(dest="command", required=True)

    ing = sub.add_parser("ingest", help="download raw data from Massive")
    isub = ing.add_subparsers(dest="dataset", required=True)

    gd = isub.add_parser("grouped-daily", help="daily bars for all US stocks, one call per date")
    gd.add_argument("--start", type=_date, default=config.HISTORY_START)
    gd.add_argument("--end", type=_date, default=None, help="default: last complete session")
    gd.add_argument("--workers", type=int, default=16)
    gd.add_argument("--refresh-days", type=int, default=5)
    gd.add_argument("--force", action="store_true", help="re-download dates already on disk")

    ts = isub.add_parser("tickers-snapshots", help="point-in-time ticker lists at month-ends")
    ts.add_argument("--workers", type=int, default=8)
    ts.add_argument("--force", action="store_true")

    isub.add_parser("tickers-master", help="all current tickers, active and inactive")
    isub.add_parser("corporate-actions", help="splits and dividends")
    isub.add_parser("financials", help="income statements, balance sheets, cash flows")
    isub.add_parser("filings", help="SEC 10-K/10-Q filing index (original filing dates)")

    ev = isub.add_parser("events", help="ticker-change events by composite FIGI")
    ev.add_argument("--workers", type=int, default=16)
    ev.add_argument("--force", action="store_true")

    td = isub.add_parser(
        "ticker-details", help="point-in-time SIC, list date, shares: month-ends + listings"
    )
    td.add_argument("--workers", type=int, default=32)
    td.add_argument("--force", action="store_true")

    tc = isub.add_parser(
        "ticker-details-candidates",
        help="month-end details for universe candidates below the monthly liquidity cut "
        "(needs the clean layer; run after ticker-details)",
    )
    tc.add_argument("--workers", type=int, default=4)
    tc.add_argument(
        "--every", type=int, default=1, help="months between samples (3 = quarter-ends)"
    )
    tc.add_argument("--dry-run", action="store_true", help="count the requests only")

    isub.add_parser("all", help="run every dataset in dependency order")

    bld = sub.add_parser("build", help="build the clean layer from raw data (Phase 2)")
    bld.add_argument(
        "target",
        choices=["identity", "prices", "delistings", "all"],
        help="identity = security master + ticker map; prices = clean bars + total returns; "
        "delistings = classified stops of universe members (after the universe; through "
        "2023, or with VEYRA_HOLDOUT=open through the holdout end, under the holdout root); "
        "all = the three in this order, so delistings uses the universe already on disk: run "
        "`veyra universe` and then `build delistings` afterwards",
    )

    uni = sub.add_parser("universe", help="build the point-in-time monthly top-N universe")
    uni.add_argument("--size", type=int, default=config.UNIVERSE_SIZE)
    uni.add_argument("--buffer", type=int, default=None, help="default: 1.2 x size")
    uni.add_argument(
        "--check",
        action="store_true",
        help="also rebuild from truncated data and confirm no month changes (point-in-time)",
    )

    val = sub.add_parser("validate", help="check the clean layer against Massive adjusted data")
    val.add_argument("--n", type=int, default=40, help="number of securities to sample")

    sub.add_parser("qa", help="write the data quality report to reports/")

    bk = sub.add_parser("backtest", help="run the Phase 4 strategies and write the report")
    bk.add_argument(
        "--holdout",
        action="store_true",
        help=f"run the headline strategies on the {config.HOLDOUT_START.year}+ holdout "
        "(logged in reports/)",
    )
    bk.add_argument("--only", nargs="+", default=None, help="configurations to run (dev only)")
    bk.add_argument("--workers", type=int, default=None)

    sec = sub.add_parser("sec", help="SEC EDGAR: point-in-time fundamentals")
    ssub = sec.add_subparsers(dest="action", required=True)
    sf = ssub.add_parser(
        "facts", help="map securities to CIKs; download XBRL company facts and filing lists"
    )
    sf.add_argument(
        "--refresh",
        action="store_true",
        help="download again files we have: company facts and submissions pages (filing lists)",
    )
    ssub.add_parser("build", help="extract facts and build point-in-time fundamentals")
    ssub.add_parser("all", help="facts, then build")
    sfx = ssub.add_parser(
        "fundamentals-ext",
        help="extended point-in-time fundamentals (tax, payout, debt, working capital...) "
        "from the company facts on disk",
    )
    sfx.add_argument("--workers", type=int, default=2, help="parsing processes")
    sfx.add_argument(
        "--report", action="store_true", help="write the coverage report through the sealed end"
    )
    si = ssub.add_parser(
        "insider", help="insider transactions (Forms 3/4/5 data sets, after `sec facts`)"
    )
    si.add_argument("--refresh", action="store_true", help="download every quarter again")
    si.add_argument("--build-only", action="store_true", help="rebuild from the zips on disk")
    s13 = ssub.add_parser("13f", help="Form 13F holdings: download data sets, map CUSIPs, build")
    s13.add_argument("--build-only", action="store_true", help="rebuild from the zips on disk")
    s13.add_argument(
        "--figi-minutes", type=float, default=30.0, help="time budget for new OpenFIGI lookups"
    )
    sfs = ssub.add_parser(
        "fsds", help="SEC financial statement and notes data sets: class shares, segments"
    )
    sfs.add_argument("--start", default=None, help="first data-set period to fetch (ISO date)")
    sfs.add_argument("--workers", type=int, default=1, help="parallel downloads")
    sfs.add_argument(
        "--refresh",
        action="store_true",
        help="fetch the data sets again whose extract was made for an older CIK list",
    )
    sfs.add_argument("--build-only", action="store_true", help="rebuild from extracts on disk")
    sst = ssub.add_parser("stakes", help="Schedule 13D/13G stakes: rank, fetch, parse")
    sst.add_argument(
        "--max-priority", type=int, default=2, help="0: 13D 2008-2023; 1-2: +13G; omit tiers: all"
    )
    sst.add_argument("--minutes", type=float, default=None, help="download time budget")
    sst.add_argument("--build-only", action="store_true", help="rebuild from what is on disk")
    snp = ssub.add_parser("nport", help="Form N-PORT holdings, fund flows, flow-induced trading")
    snp.add_argument("--build-only", action="store_true", help="rebuild from the staged data")
    s13t = ssub.add_parser("13f-text", help="Form 13F text filings 2004-2013 from EDGAR")
    s13t.add_argument("--build-only", action="store_true", help="rebuild from the files on disk")
    s13t.add_argument("--minutes", type=float, default=None, help="fetch time budget")
    s13t.add_argument("--top", type=int, default=1500, help="largest filers fetched first")
    s13t.add_argument("--steps", default="1,2,3,4", help="plan steps to fetch")
    sev = ssub.add_parser(
        "events", help="EDGAR event calendar, IPOs and lock-ups, S&P 500 changes, Russell dates"
    )
    sev.add_argument("--headers", type=int, default=2000, help="filing headers to fetch this run")
    sev.add_argument("--build-only", action="store_true", help="rebuild from what is on disk")
    stx = ssub.add_parser(
        "text", help="10-K/10-Q/8-K earnings text: sections, LM tone, similarity, customers"
    )
    stx.add_argument(
        "--priority",
        type=int,
        default=1,
        help="1: 10-K; 2: +8-K earnings 2012-2023; 3: +10-Q 2012-2023; 4: all",
    )
    stx.add_argument("--minutes", type=float, default=None, help="download time budget")
    stx.add_argument("--build-only", action="store_true", help="rebuild from what is on disk")
    stx.add_argument("--workers", type=int, default=8, help="parsing processes")
    sadv = ssub.add_parser(
        "adv", help="Form ADV adviser data; hedge-fund/mutual-fund class of 13F filers"
    )
    sadv.add_argument("--build-only", action="store_true", help="rebuild from the zips on disk")
    smt = ssub.add_parser(
        "merger-terms", help="LLM extraction of merger terms from item 1.01 8-Ks on disk"
    )
    smt.add_argument(
        "--budget", type=float, default=0.0, help="dollars of OpenRouter spend (0: build only)"
    )

    bz = sub.add_parser("benzinga", help="Benzinga earnings calendar and news (Massive add-ons)")
    bzs = bz.add_subparsers(dest="action", required=True)
    for name, h in [
        ("earnings", "download updates and rebuild earnings.parquet"),
        ("news", "download recent or missing months and rebuild the news tables"),
        ("all", "earnings, then news"),
    ]:
        q = bzs.add_parser(name, help=h)
        q.add_argument(
            "--full", action="store_true", help="earnings: new snapshot; news: every month again"
        )
        q.add_argument("--build-only", action="store_true", help="rebuild from raw files only")

    nw = sub.add_parser(
        "news",
        help="Massive news archive (2021-04 on); arguments go to its own CLI "
        "(download [--refresh], build [--no-batch], report)",
    )
    nw.add_argument("news_args", nargs=argparse.REMAINDER)

    sh = sub.add_parser(
        "shorts", help="FINRA short volume and interest, ATS volume, SEC fails-to-deliver"
    )
    sh.add_argument(
        "action",
        choices=["download", "build", "all", "threshold"],
        help="threshold: Reg SHO threshold lists only (slow: NYSE rate-limits)",
    )

    it = sub.add_parser(
        "intraday",
        help="minute bars and daily features from them; arguments after the source go to "
        "its own CLI (e.g. `veyra intraday flat download --years 2026`)",
    )
    it.add_argument(
        "source",
        choices=["flat", "rest", "features", "trades"],
        help="flat: S3 flat files; rest: REST with per-bar VWAP; features: daily features; "
        "trades: auction, order-flow and 15:30 features from tick trades",
    )
    it.add_argument("rest_args", nargs=argparse.REMAINDER)

    lk = sub.add_parser("links", help="point-in-time firm graph: SIC, news, 13F, TNIC, customers")
    lk.add_argument("steps", nargs="*", help="sic news_bz news_massive tnic3 fic own13f customer")
    lk.add_argument("--report", action="store_true", help="also write data/clean/links/report.md")

    hl = sub.add_parser("health", help="FDA actions, ClinicalTrials.gov and patents (veyra.alt)")
    hl.add_argument("action", choices=["download", "build", "all"])
    hl.add_argument("--only", choices=["fda", "trials", "patents", "patent_classes"], default=None)

    wk = sub.add_parser(
        "wikipedia",
        help="Wikipedia page views per security; arguments go to its own CLI "
        "(e.g. `veyra wikipedia dumps --months 2012-01:2023-12`)",
    )
    wk.add_argument("rest_args", nargs=argparse.REMAINDER)

    gv = sub.add_parser(
        "gov", help="DoD contract awards, lobbying, USAspending, congressional trades (veyra.alt)"
    )
    gv.add_argument(
        "steps",
        nargs="*",
        default=["lobbying", "usaspending"],
        choices=["names", "dod", "lobbying", "usaspending", "congress", "votes", "bea"],
        help="what to refresh (default: lobbying usaspending)",
    )
    gv.add_argument("--build-only", action="store_true", help="rebuild from files on disk")

    mc = sub.add_parser(
        "macro", help="FRED/ALFRED vintages, release and FOMC calendars, Cboe vol, surveys"
    )
    mc.add_argument("--refresh", action="store_true", help="download again to get new vintages")
    mc.add_argument("--series", nargs="+", metavar="ID", help="only these FRED series")

    al = sub.add_parser("alpha", help="alpha library: evaluate alphas and write reports")
    asub = al.add_subparsers(dest="action", required=True)
    asub.add_parser("list", help="list registered alphas")
    ae = asub.add_parser("eval", help="evaluate alphas (default: all) and update the reports")
    ae.add_argument("names", nargs="*", help="alpha names (default: every registered alpha)")
    ae.add_argument(
        "--workers", type=int, default=None,
        help="evaluation processes (default: the evaluation slots, VEYRA_EVAL_SLOTS)",
    )  # fmt: skip
    ae.add_argument("--no-report", action="store_true", help="skip the library report")
    ae.add_argument("--open-steps", action="store_true",
                    help="start a run of the library although tables of its alphas are not built "
                    "(python -m veyra.research.own_tables --list)")  # fmt: skip
    ae.add_argument(
        "--since", metavar="TIME",
        help="leave out the alphas already evaluated on the window since this UTC time "
        "(2026-12-24T20:00): goes on with a run that was stopped",
    )  # fmt: skip
    window_help = (
        "evaluation window: 'ex' (2012-2021, the default), 'cf' (2022-2023) or 'is' "
        "(2012-2023); 'cf' and 'is' show 2022-2023 and are logged as confirmation views "
        "(decision 9)"
    )
    ae.add_argument("--window", choices=("ex", "cf", "is"), default="ex", help=window_help)
    variant_help = (
        "a variant of every alpha instead of the default: 'vol' (volatility-scaled "
        "positions), 'plain' (industry or market neutral only), a factor set ('core', "
        "'barra') or a list of styles ('beta,size')"
    )
    ae.add_argument("--variant", default=None, help=variant_help)
    tw = ae.add_mutually_exclusive_group()
    tw.add_argument(
        "--two-way", dest="two_way", action="store_true", default=None,
        help="also evaluate industry-only (or style-neutral for style theses) beside the "
        "headline; default only for r2_ alphas and style theses",
    )  # fmt: skip
    tw.add_argument("--one-way", dest="two_way", action="store_false",
                    help="headline neutralisation only, even for r2_ alphas")  # fmt: skip
    ak = asub.add_parser(
        "leaks", help="look-ahead check on the real data (research/real_leak.py), one or two "
        "alphas of every idea; only what has no result for its present code",
    )  # fmt: skip
    ak.add_argument("names", nargs="*", help="alpha names (default: picked for every idea)")
    ak.add_argument("--workers", type=int, default=2, help="processes, memory allowing (2)")
    ak.add_argument("--again", nargs="+", default=[], metavar="KIND",
                    help="check again what had this result, e.g. 'error' or 'not built'")  # fmt: skip
    ar = asub.add_parser("report", help="rewrite the library report from the registry "
                         "(reports/alpha_library_ex.md; alpha_library.md for 'is')")  # fmt: skip
    ar.add_argument("--variant", default=None, help=variant_help)
    ar.add_argument("--window", choices=("ex", "is"), default="ex",
                    help="'ex' (the default) or 'is' (shows 2022-2023: a logged view)")  # fmt: skip
    ar.add_argument("--all-panels", action="store_true",
                    help="also report alphas last evaluated on another panel (before a data "
                    "rebuild), marked (old panel)")  # fmt: skip
    ac = asub.add_parser(
        "combine", help="cost-aware combiner of the stored alpha scores (reports/combiner.md)"
    )
    ac.add_argument("--horizons", type=int, nargs="+", default=[1, 5, 20])
    ac.add_argument("--kappas", type=float, nargs="+", default=[0.05, 0.1, 0.2, 0.5, 1.0])
    ac.add_argument("--workers", type=int, default=6)
    ac.add_argument(
        "--add", nargs="+", default=[], metavar="ALPHA",
        help="alphas added to the default set (e.g. dx ideas, one version each)",
    )  # fmt: skip
    ac.add_argument(
        "--net-positive", action="store_true",
        help="keep only alphas whose net Sharpe on 'ex' (2012-2021) at their best smoothing "
        "is > 0",
    )  # fmt: skip
    ac.add_argument("--tag", default="", help="names the run: combiner_<tag>_*, combiner_<tag>.md")

    lab.add_parser(sub)

    db = sub.add_parser(
        "dashboard", help="local research dashboard: data coverage, alphas and round 2"
    )
    db.add_argument("--port", type=int, default=8765)
    db.add_argument("--no-browser", action="store_true", help="do not open a browser tab")
    db.add_argument(
        "--build-only", action="store_true",
        help="rebuild the snapshots (the main one and round 2) and exit",
    )  # fmt: skip
    db.add_argument(
        "--r2", action="store_true",
        help="with --build-only: rebuild only the round-2 view (from the trial registry); "
        "otherwise rebuild it before serving",
    )  # fmt: skip
    return p


def run_ingest(args: argparse.Namespace) -> dict:
    from veyra.ingest import bulk, details, events, grouped_daily, tickers

    ds = args.dataset
    if ds == "grouped-daily":
        return grouped_daily.ingest(
            args.start, args.end, args.workers, args.force, args.refresh_days
        )
    if ds == "tickers-snapshots":
        return tickers.ingest_snapshots(args.workers, args.force)
    if ds == "tickers-master":
        return tickers.ingest_master()
    if ds in bulk.GROUPS:
        return bulk.ingest_group(ds)
    if ds == "events":
        return events.ingest(args.workers, args.force)
    if ds == "ticker-details":
        return details.ingest(args.workers, args.force)
    if ds == "ticker-details-candidates":
        return details.ingest_candidates(args.workers, args.every, dry_run=args.dry_run)
    if ds == "all":
        out = {"grouped_daily": grouped_daily.ingest()}
        out["tickers_snapshots"] = tickers.ingest_snapshots()
        out["tickers_master"] = tickers.ingest_master()
        for group in bulk.GROUPS:
            out[group] = bulk.ingest_group(group)
        out["events"] = events.ingest()
        out["ticker_details"] = details.ingest()
        return out
    raise ValueError(ds)


def main(argv: list[str] | None = None) -> None:
    args = build_parser().parse_args(argv)
    # Windows consoles default to cp1252, which cannot print polars' table borders.
    for stream in (sys.stdout, sys.stderr):
        if hasattr(stream, "reconfigure"):
            stream.reconfigure(encoding="utf-8", errors="replace")
    logging.basicConfig(
        level=logging.DEBUG if args.verbose else logging.INFO,
        format="%(asctime)s %(levelname)s %(name)s: %(message)s",
    )
    # httpx logs every request at INFO; keep that out of normal output.
    logging.getLogger("httpx").setLevel(logging.WARNING)

    if args.command == "ingest":
        print(json.dumps(run_ingest(args), indent=2, default=str))
    elif args.command == "build":
        from veyra.clean import identity, prices

        out = {}
        if args.target in ("identity", "all"):
            out["identity"] = identity.build()
        if args.target in ("prices", "all"):
            out["prices"] = prices.build()
        if args.target in ("delistings", "all"):
            from veyra.clean import delistings

            out["delistings"] = delistings.build()
        print(json.dumps(out, indent=2, default=str))
    elif args.command == "universe":
        from veyra import universe

        buffer = args.buffer or round(args.size * 1.2)
        out = {"universe": universe.build(args.size, buffer)}
        if args.check:
            out["point_in_time_check"] = universe.check_point_in_time(args.size, buffer)
        print(json.dumps(out, indent=2, default=str))
    elif args.command == "validate":
        from veyra.clean import validate

        print(f"wrote {validate.write_report(args.n)}")
    elif args.command == "backtest":
        from veyra.research import report as research_report

        print(f"wrote {research_report.run(args.holdout, args.workers, args.only)}")
    elif args.command == "sec":
        from veyra.sec import ciks, facts, filings, fundamentals

        if args.action in ("facts", "all"):
            if getattr(args, "refresh", False):
                print(f"submissions pages: {facts.refresh_submissions()}")
            c = ciks.build()
            print(f"security CIKs: {c.height} pairs, {c['security_id'].n_unique()} securities")
            print(facts.download(refresh=getattr(args, "refresh", False)))
            f = filings.build()
            print(f"filings: {f.height}, earnings announcements: {filings.announcements(f).height}")
        if args.action in ("build", "all"):
            fundamentals.extract()
            df = fundamentals.build()
            print(f"fundamentals: {df.height} observations, {df['cik'].n_unique()} companies")
            from veyra.research import fund, panel

            fund.build(panel.cached())
            print(f"laid {len(fund.ITEMS)} items on the research panel")
        if args.action == "fundamentals-ext":
            from veyra.sec import fundamentals_ext

            print(f"facts_ext: {fundamentals_ext.extract(workers=args.workers)} rows")
            df = fundamentals_ext.build()
            print(f"fundamentals_ext: {df.height} observations, {df['cik'].n_unique()} companies")
            if args.report:
                print(f"wrote {fundamentals_ext.write_report()}")
        if args.action == "insider":
            from veyra.sec import insider

            out = insider.build() if args.build_only else insider.update(force=args.refresh)
            t = out["trades"]
            print(
                f"insider trades: {t.height} lines, "
                f"{t['accepted'].is_not_null().mean():.1%} with acceptance time"
            )
        if args.action == "13f":
            from veyra.sec import holdings13f

            if not args.build_only:
                holdings13f.download()
            print(holdings13f.build(figi_minutes=args.figi_minutes))
        if args.action == "fsds":
            from veyra.sec import fsds

            if not args.build_only:
                fsds.update(start=args.start, workers=args.workers, grown=args.refresh)
            print({k: v.height for k, v in fsds.build().items()})
        if args.action == "stakes":
            from veyra.sec import stakes

            out = (
                stakes.build()
                if args.build_only
                else stakes.update(args.max_priority, args.minutes)
            )
            print(f"13D/13G filings: {out.height}")
            if args.build_only:
                left = stakes.warn_missing(args.max_priority).height
                print(f"current targets not on disk: {left}")
        if args.action == "nport":
            from veyra.sec import nport

            print(nport.build() if args.build_only else nport.update())
            print(f"flow-induced trading: {nport.build_fit().height} security-months")
        if args.action == "13f-text":
            from veyra.sec import holdings13f_text as h13t

            if not args.build_only:
                steps = tuple(int(s) for s in args.steps.split(","))
                print(h13t.run_fetch(args.minutes, args.top, steps))
            print(h13t.build())
        if args.action == "events":
            from veyra.sec import events, index_changes

            out = events.build() if args.build_only else events.update(max_headers=args.headers)
            print(out)
            print(f"S&P 500 changes: {index_changes.build_sp500().height}")
            print(f"Russell reconstitution dates: {index_changes.build_russell().height}")
        if args.action == "text":
            from veyra.sec import text

            print(
                text.update(args.priority, args.minutes, args.workers, build_only=args.build_only)
            )
            print(text.split_rates())
            print(text.coverage())
        if args.action == "adv":
            from veyra.sec import adv

            if not args.build_only:
                adv.download()
            print({k: v.height for k, v in adv.build().items()})
        if args.action == "merger-terms":
            from veyra.sec import merger_terms

            cands = merger_terms.candidates()
            if args.budget > 0:
                print(merger_terms.extract(cands, budget=args.budget))
            print(f"merger terms: {merger_terms.build(cands).height} rows")
    elif args.command == "benzinga":
        from veyra.benzinga import earnings, news

        if args.action in ("earnings", "all"):
            if not args.build_only:
                earnings.download(full=args.full)
            print(f"benzinga earnings: {earnings.build().height} records")
        if args.action in ("news", "all"):
            if not args.build_only:
                news.download(force=args.full)
            print(f"benzinga news: {news.build().height} articles")
    elif args.command == "news":
        from veyra.news import massive_news

        massive_news.main(args.news_args)
    elif args.command == "shorts":
        from veyra.finra import ats, short_interest, short_volume
        from veyra.sec import ftd

        mods = (short_volume, short_interest, ats, ftd)
        if args.action == "threshold":
            from veyra.finra import threshold

            print(threshold.download())
            print(f"threshold list rows: {threshold.build().height}")
        if args.action in ("download", "all"):
            for m in mods:
                m.download()
        if args.action in ("build", "all"):
            for m in mods:
                m.build()
    elif args.command == "intraday":
        from veyra.intraday import features, flat, minute, trades

        mains = {"flat": flat.main, "rest": minute.main, "features": features.main}
        mains["trades"] = trades.main
        mains[args.source](args.rest_args)
    elif args.command == "links":
        from veyra import links
        from veyra.links import validate

        print(links.build(args.steps or links.STEPS))
        if args.report:
            validate.report()
    elif args.command == "health":
        from veyra.alt import fda, patents, trials
        from veyra.alt.sponsors import Matcher

        mods = [m for m in (fda, trials, patents) if args.only in (None, m.__name__.split(".")[-1])]
        if args.action in ("download", "all"):
            for m in mods:
                m.download()
            if fda in mods:
                fda.download_faers()
        if args.action in ("build", "all"):
            matcher = Matcher.load() if mods else None
            for m in mods:
                m.build(matcher)
        if args.only in (None, "patent_classes"):  # after patents: classes of the firm patents
            from veyra.alt import patent_classes

            convert = args.only is not None or not patent_classes.converted()
            if args.action in ("download", "all") and convert:
                patent_classes.download()
            if args.action in ("build", "all"):
                print(patent_classes.build(convert))
    elif args.command == "wikipedia":
        from veyra.alt import wikipedia

        wikipedia.main(args.rest_args)
    elif args.command == "gov":
        from veyra.alt import congress, contracts, lobbying
        from veyra.alt import names as nm

        fetch = not args.build_only
        for step in args.steps:
            if step == "names":
                nm.build_index()
            elif step == "dod":  # pages read from the Internet Archive (defense.gov blocks bots)
                if fetch:
                    contracts.dod_download()
                contracts.dod_build()
            elif step == "lobbying":
                if fetch:
                    lobbying.download()
                    lobbying.senate_archive_download()
                lobbying.build()
            elif step == "usaspending":
                if fetch:
                    contracts.usaspending_download()
                contracts.usaspending_build()
            elif step == "congress":  # 5 U.S.C. app. 105(c): private research only
                if fetch:
                    congress.senate_index()
                    congress.senate_download()
                    congress.house_download()
                congress.build()
            elif step == "votes":  # Voteview votes, legislators, committee membership
                from veyra.alt import congress_votes

                if fetch:
                    congress_votes.download()
                print({k: v.height for k, v in congress_votes.build().items()})
            elif step == "bea":  # BEA input-output use/make tables and NAICS concordance
                from veyra.alt import bea_io

                if fetch:
                    bea_io.download()
                print({k: v.height for k, v in bea_io.build().items()})
    elif args.command == "macro":
        from veyra.macro import pipeline

        pipeline.update(refresh=args.refresh, ids=args.series)
    elif args.command == "alpha":
        from veyra.research import library
        from veyra.research.alphas import REGISTRY

        if args.action == "list":
            for a in sorted(REGISTRY.values(), key=lambda a: (a.family, a.name)):
                print(f"{a.name:22s} {a.family} {a.idea:10s} {a.description}")
        elif args.action == "eval":
            failed: dict[str, str] = {}
            library.run(args.names, args.window, args.workers, v=args.variant,
                        two_way=args.two_way, since=args.since, results=False, failed=failed,
                        open_steps=args.open_steps)  # fmt: skip
            if args.no_report:
                pass
            elif args.window == "cf":  # no library report on the confirmation window alone
                print("no library report for 'cf': see summary_cf in the registry")
            else:
                print(f"wrote {library.report(args.window, v=args.variant)}")
            if failed:
                sys.exit(
                    f"{len(failed)} alphas not evaluated: see {library.failed_path(args.window)}"
                )
        elif args.action == "leaks":
            from veyra.research import real_leak_run

            n = real_leak_run.run(args.names or None, args.workers, tuple(args.again))
            print(f"{n} checked; all results: {real_leak_run.summary()}")
        elif args.action == "report":
            out = library.report(args.window, v=args.variant, all_panels=args.all_panels)
            print(f"wrote {out}")
        elif args.action == "combine":
            from veyra.research import combine

            names = combine.select(args.add, net_positive=args.net_positive)
            out = combine.run(
                "is", tuple(args.horizons), tuple(args.kappas), names=names,
                workers=args.workers, tag=args.tag,
            )  # fmt: skip
            print(f"wrote {out}")
    elif args.command == "lab":
        lab.run(args)
    elif args.command == "dashboard":
        from veyra.dashboard import build as dash_build
        from veyra.dashboard import r2 as dash_r2
        from veyra.dashboard import server as dash_server

        if args.build_only and not args.r2:
            snap = dash_build.build()
            print(f"wrote {dash_build.SNAPSHOT} ({len(snap['datasets'])} datasets, "
                  f"{len(snap['research']['alphas'])} alphas)")  # fmt: skip
        if args.build_only or args.r2:
            r = dash_r2.build()
            print(f"wrote {dash_r2.SNAPSHOT} ({len(r['theses'])} theses, "
                  f"{len(r['alphas']['rows'])} expressions, {r['build_seconds']}s)")  # fmt: skip
        if not args.build_only:
            dash_server.serve(args.port, not args.no_browser)
    elif args.command == "qa":
        from veyra.qa import report

        path = report.write_report()
        print(f"wrote {path}")


if __name__ == "__main__":
    main()
