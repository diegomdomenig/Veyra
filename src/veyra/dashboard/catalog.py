"""The datasets the dashboard lists: what each one is, and where to measure its coverage.

Coverage (first and last date, number of securities, rows, size on disk) is measured from the
clean layer by ``veyra.dashboard.build``; the words here are written by hand. To add a dataset,
add an entry. ``paths`` are globs under the data directory; ``date`` is the column that dates a
row (the event or period, not the ``known`` date); ``ids`` counts distinct securities,
companies or series (None: count nothing).

Only dates and identifiers are read, never values, so listing the holdout years' coverage does
not open the sealed window to research.
"""

from __future__ import annotations

from dataclasses import dataclass, field

from veyra import config

# (short label, full note)
MASSIVE = (
    "Individual-use licence",
    "Massive.com Advanced is licensed for individual, non-professional use. Check the licence "
    "before any commercial or fund use.",
)
BENZINGA = (
    "Individual use only: keep local",
    "Benzinga data via Massive is for individual use only. Keep it local; never commit or "
    "share it.",
)
CONGRESS = (
    "Private research only",
    "Approved for private research only. Needs legal review before any commercial or fund use.",
)


@dataclass(frozen=True)
class Dataset:
    key: str
    name: str
    group: str
    description: str
    source: str
    known: str  # when a row becomes usable (the point-in-time rule)
    paths: tuple[str, ...]
    date: str
    ids: str | None = "security_id"
    id_label: str = "securities"
    licence: tuple[str, str] | None = None
    notes: tuple[str, ...] = field(default=())
    module: str = ""
    where: str | None = None  # a boolean column: count only rows where it is true
    per_year: bool = True  # False when a per-year count means nothing (the security master)


GROUPS = ("Market data", "SEC filings", "News and text", "Alternative data", "Firm links", "Macro")

DATASETS: tuple[Dataset, ...] = (
    # ------------------------------------------------------------------ market data
    Dataset(
        "bars", "Daily prices", "Market data",
        "Daily open, high, low, close, volume and VWAP for every US-listed stock, with "
        "total returns built from splits and dividends. Bad prints are repaired, and closes "
        "more than 1% from the closing-auction print are replaced by the auction price.",
        "Massive grouped daily bars", "The close is known at the close of its session.",
        ("clean/bars/*/*.parquet",), "date", licence=MASSIVE, module="veyra.clean.prices",
    ),
    Dataset(
        "universe", f"Top-{config.UNIVERSE_SIZE} universe", "Market data",
        f"The monthly point-in-time universe: the {config.UNIVERSE_SIZE:,} largest US common "
        "stocks by dollar volume, with no ADRs, REITs or MLPs. Both share classes are kept, but pairs use one "
        "line per company.",
        "Built from daily prices and the security master",
        "Formed on the last session of each month, effective the next month.",
        (f"universe/top{config.UNIVERSE_SIZE}.parquet",), "formation_date", module="veyra.universe",
        where="member",
    ),
    Dataset(
        "security_master", "Security master", "Market data",
        "One row per security: ticker history, CIK, security type and listing dates. It "
        "handles ticker reuse, so an old ticker never points at a new company.",
        "Massive ticker snapshots, ticker events and SEC CIK lists",
        "Each ticker mapping has its own start and end date.",
        ("clean/security_master.parquet",), "first_date", module="veyra.clean.identity",
        per_year=False,
    ),
    Dataset(
        "minute_bars", "Minute-bar daily features", "Market data",
        "Daily summaries of 1-minute bars: VWAP, the last 30 minutes, pre- and post-market "
        "volume, first-30-minute return and the official close. The raw minute bars are "
        "the base for future intraday alphas.",
        "Massive S3 minute flat files", "Known at the close of the session.",
        ("clean/intraday/parts/*/*.parquet",), "session_date", licence=MASSIVE,
        module="veyra.intraday",
    ),
    Dataset(
        "trades", "Tick trades", "Market data",
        "Every trade, reduced to daily features per stock: opening and closing auction "
        "prices, order-flow imbalance, retail flow (BJZZ), block trades, odd lots and a "
        "15:30 snapshot for the execution test.",
        "Massive S3 trade flat files",
        "Full-day features are known at the close; the 15:30 snapshot at 15:30.",
        ("clean/intraday/trades/parts/*/*.parquet",
         "clean/intraday/trades/parts_holdout/*/*.parquet"),
        "session_date", licence=MASSIVE,
        notes=("No odd lots before 2013-12-09.", "The universe starts in 2005."),
        module="veyra.intraday.trades",
    ),  # fmt: skip
    Dataset(
        "short_volume", "FINRA short volume", "Market data",
        "Daily off-exchange short-sale volume per stock.",
        "FINRA Reg SHO daily files", "Published after the close; usable the next session.",
        ("clean/finra/short_volume/*.parquet",), "date", module="veyra.finra.short_volume",
        notes=("Off-exchange volume only: use changes and ranks, not levels.",),
    ),
    Dataset(
        "short_interest", "FINRA short interest", "Market data",
        "Twice-monthly short interest per stock, days to cover and the change between "
        "reports.",
        "FINRA equity short interest", "Known 8 business days after the settlement date.",
        ("clean/finra/short_interest.parquet",), "settlement_date",
        module="veyra.finra.short_interest",
    ),
    Dataset(
        "ats", "ATS weekly volume", "Market data",
        "Weekly dark-pool (ATS) volume per stock.",
        "FINRA OTC transparency", "Published 3 to 5 weeks after the week.",
        ("clean/finra/ats_weekly.parquet",), "week_start", module="veyra.finra.ats",
    ),
    Dataset(
        "ftd", "Fails-to-deliver", "Market data",
        "Shares that failed to settle, per stock and settlement date: a sign of borrow "
        "stress and squeezes.",
        "SEC fails-to-deliver data", "Publication dates are estimated before 2020-12.",
        ("clean/sec/ftd.parquet",), "settlement_date", module="veyra.sec.ftd",
    ),
    # ------------------------------------------------------------------ SEC filings
    Dataset(
        "fundamentals", "Fundamentals (XBRL)", "SEC filings",
        "Income statement, balance sheet and cash-flow items from company filings, as first "
        "reported, with point-in-time market cap from EDGAR share counts.",
        "SEC EDGAR company facts",
        "Known from the session after the filing date; earnings items from the earnings 8-K "
        "when it came first.",
        ("clean/sec/fundamentals.parquet",), "filed", ids="cik", id_label="companies",
        module="veyra.sec",
    ),
    Dataset(
        "insider", "Insider transactions", "SEC filings",
        "Insider buys and sells from Forms 3, 4 and 5, with 10b5-1 plan flags and late "
        "filings.",
        "SEC insider transaction data sets", "Known from the filing's acceptance time.",
        ("clean/sec/insider_trades.parquet",), "filed", ids="issuer_cik",
        id_label="companies", module="veyra.sec.insider",
    ),
    Dataset(
        "holdings13f", "13F holdings", "SEC filings",
        "Quarterly long positions of every institutional manager over $100M.",
        "SEC Form 13F data sets", "Usable once filed, up to 45 days after the quarter.",
        ("clean/sec/holdings_13f.parquet",), "period", module="veyra.sec.holdings13f",
        notes=("The CUSIP map uses hindsight; holdings and dates do not.",),
    ),
    Dataset(
        "holdings13f_text", "13F holdings (text era)", "SEC filings",
        "The same 13F holdings for the years before machine-readable filings, parsed from "
        "the filing text. Extends 13F signals back through 2008.",
        "SEC EDGAR 13F text filings", "Usable once filed, up to 45 days after the quarter.",
        ("clean/sec/13f_text/holdings_13f_text.parquet",), "period",
        notes=("Exclude rows flagged suspect (3.7%).",),
        module="veyra.sec.holdings13f_text",
    ),
    Dataset(
        "stakes", "13D/13G stakes", "SEC filings",
        "5%-or-more ownership filings: activists (13D) and passive holders (13G), with stake "
        "size, intent flags and 13G-to-13D switches.",
        "SEC EDGAR Schedule 13D/13G", "Known from the filing's acceptance time.",
        ("clean/sec/stakes_filings.parquet",), "filed", module="veyra.sec.stakes",
    ),
    Dataset(
        "nport", "N-PORT fund holdings", "SEC filings",
        "Monthly holdings of mutual funds and ETFs, with fund flows and flow-induced trading.",
        "SEC Form N-PORT data sets", "Known about 56 days after the report date.",
        ("clean/sec/nport_holdings/*.parquet",), "report_date", module="veyra.sec.nport",
        notes=("Starts in 2019-Q4.",),
    ),
    Dataset(
        "fsds", "Share classes and segments", "SEC filings",
        "Share counts per class (for multi-class market cap) and business and geographic "
        "segments.",
        "SEC financial statement and notes data sets", "Known from the filing date.",
        ("clean/sec/fsds/class_map.parquet",), "filed", module="veyra.sec.fsds",
    ),
    Dataset(
        "events", "Event calendar", "SEC filings",
        "Corporate events from EDGAR: 8-K items, 13D/13G and tender offers, IPOs and "
        "lock-up expiries, S&P 500 changes and Russell reconstitution dates.",
        "SEC EDGAR full index and filing headers", "Known from the filing's acceptance time.",
        ("clean/sec/events.parquet",), "filed", module="veyra.sec.events",
    ),
    # ------------------------------------------------------------------ news and text
    Dataset(
        "filing_text", "Filing text", "News and text",
        "Sections of every 10-K, 10-Q and 8-K earnings release, with Loughran-McDonald tone, "
        "year-on-year similarity ('lazy prices') and 10% customer disclosures.",
        "SEC EDGAR filing documents", "Known from the filing's acceptance time.",
        ("clean/sec/text/features.parquet",), "filed", ids="cik", id_label="companies",
        notes=("The tone dictionary is one later version (mild look-ahead).",),
        module="veyra.sec.text",
    ),
    Dataset(
        "bz_earnings", "Earnings calendar", "News and text",
        "Earnings dates and times, EPS and revenue against consensus.",
        "Benzinga via Massive",
        "Use known_best: the first session a 15:30 decision can use the release (the 8-K's "
        "time when Benzinga's is missing or unreliable).",
        ("clean/benzinga/earnings.parquet",), "date", licence=BENZINGA,
        module="veyra.benzinga.earnings",
    ),
    Dataset(
        "bz_news", "Benzinga news", "News and text",
        "News headlines and bodies tagged to stocks.",
        "Benzinga via Massive", "Known from the publication time.",
        ("clean/benzinga/news_tickers.parquet",), "known", licence=BENZINGA,
        notes=("Many articles are headline-only before 2019; reliable from 2012.",),
        module="veyra.benzinga.news",
    ),
    Dataset(
        "massive_news", "Massive news", "News and text",
        "News articles tagged to stocks, with sentiment from 2024-07.",
        "Massive news API", "Hourly batches: the effective cutoff is 15:00.",
        ("clean/news/massive_article_tickers.parquet",), "known", licence=MASSIVE,
        module="veyra.news.massive_news",
    ),
    # ------------------------------------------------------------------ alternative data
    Dataset(
        "wikipedia", "Wikipedia page views", "Alternative data",
        "Daily page views of each company's Wikipedia article: a measure of retail "
        "attention.",
        "Wikimedia page-view dumps", "Known two days after the view date.",
        ("clean/alt/wikipedia/pageviews.parquet",), "date", module="veyra.alt.wikipedia",
        notes=("Definition break at 2015-05.",),
    ),
    Dataset(
        "fda", "FDA actions", "Alternative data",
        "Drug approvals, complete response letters, device clearances and recalls.",
        "openFDA and Drugs@FDA", "Known from the action or letter date.",
        ("clean/alt/fda/approvals.parquet",), "action_date", module="veyra.alt.fda",
    ),
    Dataset(
        "trials", "Clinical trials", "Alternative data",
        "Trial starts, completions and result postings for listed sponsors.",
        "ClinicalTrials.gov", "Known from the posting date.",
        ("clean/alt/trials/events.parquet",), "event_date", module="veyra.alt.trials",
    ),
    Dataset(
        "patents", "Patents", "Alternative data",
        "Weekly patent grants per company, with citation-based value.",
        "USPTO PatentsView", "Known on the grant date (Tuesday).",
        ("clean/alt/patents/weekly.parquet",), "grant_date", module="veyra.alt.patents",
    ),
    Dataset(
        "dod", "Defence contracts", "Alternative data",
        "Daily Department of Defense contract announcements over $7.5M, matched to companies.",
        "defense.gov via the Internet Archive", "Announced at 17:00: usable the next session.",
        ("clean/alt/gov/dod_contracts.parquet",), "release_date", module="veyra.alt.contracts",
    ),
    Dataset(
        "usaspending", "Federal spending", "Alternative data",
        "Federal contract award actions matched to companies.",
        "USAspending.gov", "Known from the initial report date.",
        ("clean/alt/gov/usaspending_actions.parquet",), "action_date",
        module="veyra.alt.contracts",
    ),
    Dataset(
        "lobbying", "Lobbying", "Alternative data",
        "Quarterly lobbying spend by company.",
        "Senate LDA filings", "Known from the filing date.",
        ("clean/alt/gov/lobbying.parquet",), "filing_date", module="veyra.alt.lobbying",
    ),
    Dataset(
        "congress", "Congressional trades", "Alternative data",
        "Stock trades disclosed by members of Congress.",
        "House and Senate periodic transaction reports", "Known from the filing date.",
        ("clean/alt/gov/congress_trades.parquet",), "transaction_date", licence=CONGRESS,
        module="veyra.alt.congress",
    ),
    # ------------------------------------------------------------------ firm links
    Dataset(
        "links", "Firm graph", "Firm links",
        "Point-in-time links between companies: same industry (SIC, TNIC, FIC), news "
        "co-mentions, common 13F ownership and supplier-customer ties.",
        "Built from SEC, news and Hoberg-Phillips data",
        "Each edge has its own known date.",
        ("clean/links/edges_*.parquet",), "period", ids="src_id", module="veyra.links",
    ),
    # ------------------------------------------------------------------ macro
    Dataset(
        "macro", "Macro series (vintages)", "Macro",
        "Economic series as they were first published and revised (ALFRED vintages), with "
        "release times.",
        "FRED / ALFRED", "Use the value as of the decision date (asof).",
        ("clean/macro/vintages.parquet",), "date", ids="series_id", id_label="series",
        module="veyra.macro",
    ),
    Dataset(
        "calendars", "Release and FOMC calendar", "Macro",
        "Dates and times of macro releases (CPI, payrolls and more) and FOMC statements.",
        "FRED release calendar and the Federal Reserve", "Known in advance.",
        ("clean/macro/releases.parquet",), "date", ids=None, module="veyra.macro",
    ),
    Dataset(
        "cboe", "Cboe volatility indices", "Macro",
        "VIX and related volatility indices, and put/call ratios.",
        "Cboe", "Known at the close.",
        ("clean/macro/cboe.parquet",), "date", ids=None, module="veyra.macro",
    ),
)  # fmt: skip
