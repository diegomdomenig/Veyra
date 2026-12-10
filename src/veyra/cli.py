"""Command line entry point: ``uv run veyra <command>``."""

from __future__ import annotations

import argparse
import json
import logging
from datetime import date

from veyra import config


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

    isub.add_parser("all", help="run every dataset in dependency order")

    bld = sub.add_parser("build", help="build the clean layer from raw data (Phase 2)")
    bld.add_argument(
        "target",
        choices=["identity", "prices", "all"],
        help="identity = security master + ticker map; prices = clean bars + total returns",
    )

    uni = sub.add_parser("universe", help="build the point-in-time monthly top-N universe")
    uni.add_argument("--size", type=int, default=1000)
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
        help="run the headline strategies on the 2022+ holdout (logged in reports/)",
    )
    bk.add_argument("--only", nargs="+", default=None, help="configurations to run (dev only)")
    bk.add_argument("--workers", type=int, default=None)

    sec = sub.add_parser("sec", help="SEC EDGAR: point-in-time fundamentals")
    ssub = sec.add_subparsers(dest="action", required=True)
    sf = ssub.add_parser("facts", help="map securities to CIKs; download XBRL company facts")
    sf.add_argument("--refresh", action="store_true", help="download again files we have")
    ssub.add_parser("build", help="extract facts and build point-in-time fundamentals")
    ssub.add_parser("all", help="facts, then build")

    al = sub.add_parser("alpha", help="alpha library: evaluate alphas and write reports")
    asub = al.add_subparsers(dest="action", required=True)
    asub.add_parser("list", help="list registered alphas")
    ae = asub.add_parser("eval", help="evaluate alphas (default: all) and update the reports")
    ae.add_argument("names", nargs="*", help="alpha names (default: every registered alpha)")
    ae.add_argument("--workers", type=int, default=6)
    ae.add_argument(
        "--pseudo-holdout",
        action="store_true",
        help="evaluate on 2020-2021 instead of 2012-2019 (finalists only; logged in reports/)",
    )
    ae.add_argument("--no-report", action="store_true", help="skip the library report")
    variant_help = (
        "a variant of every alpha instead of the default: 'plain' (industry or market "
        "neutral only), a factor set ('core', 'barra') or a list of styles ('beta,size')"
    )
    ae.add_argument("--variant", default=None, help=variant_help)
    ar = asub.add_parser("report", help="rewrite reports/alpha_library.md from the registry")
    ar.add_argument("--variant", default=None, help=variant_help)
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
        from veyra.sec import ciks, facts, fundamentals

        if args.action in ("facts", "all"):
            c = ciks.build()
            print(f"security CIKs: {c.height} pairs, {c['security_id'].n_unique()} securities")
            print(facts.download(refresh=getattr(args, "refresh", False)))
        if args.action in ("build", "all"):
            fundamentals.extract()
            df = fundamentals.build()
            print(f"fundamentals: {df.height} observations, {df['cik'].n_unique()} companies")
            from veyra.research import fund, panel

            fund.build(panel.cached())
            print(f"laid {len(fund.ITEMS)} items on the research panel")
    elif args.command == "alpha":
        from veyra.research import library
        from veyra.research.alphas import REGISTRY

        window = "ph" if getattr(args, "pseudo_holdout", False) else "is"
        if args.action == "list":
            for a in sorted(REGISTRY.values(), key=lambda a: (a.family, a.name)):
                print(f"{a.name:22s} {a.family} {a.idea:10s} {a.description}")
        elif args.action == "eval":
            library.run(args.names, window, args.workers, window == "ph", args.variant)
            if not args.no_report and window == "is":
                print(f"wrote {library.report(window, args.variant)}")
        elif args.action == "report":
            print(f"wrote {library.report(window, args.variant)}")
    elif args.command == "qa":
        from veyra.qa import report

        path = report.write_report()
        print(f"wrote {path}")


if __name__ == "__main__":
    main()
