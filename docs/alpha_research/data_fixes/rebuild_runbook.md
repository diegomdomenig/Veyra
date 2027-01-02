# Rebuild runbook: the approved data fixes of 2026-12-17

The fixes are in code (merged into main 2026-12-17, with decision 12; the top-2000 extension fixes of the same day on their own branch). Nothing under `data/` has been rebuilt yet. This is the order to rebuild in, and what to check after each step. The panel changes of decision 12 (panel from January 2008, float32 arrays, 4-year lookback cap) are being made by another agent in `research/panel.py` and the evaluator. Merge that work before step 8.

## What changes

| Fix | Where | Effect on rebuild |
|---|---|---|
| 97 identity breaks re-cut into new security ids: the 29 found on 2026-12-16, 45 false price-continuity links, the old Jefferies line, 9 false links in 2024-2026 (holdout years, data-only, user-approved, logged in `docs/alpha_research/holdout_log.md`), and 13 more from the top-2000 CIK review (2026-12-17, all before 2024): SPACs that reused a ticker (CLAC, EAGL twice, HCAC three times, HCACU, FMCI, LCA, GSAH), CBL's preferred into NavSight warrants (CBLpC), Motive Inc into Motive Capital (MOTV) and Quicksilver Gas Services into Kodiak Gas (KGS) | `clean/identity.py` `IDENTITY_BREAKS` | Each break bar starts a new security `ticker@date`. That security has no predecessor, and the old line gets no successor. The old company stops at its last bar. |
| 4 manual links: TSAI→ACIW, LUK→JEF, QSII→NXGN, ECR→MR | `identity.MANUAL_LINKS` | Renames the linker missed. LUK no longer runs into Perspecta's when-issued line. Eclipse Resources runs on as Montage Resources (ECR@2014-06-20) over the BNCL→MR break. |
| ECR→MR 1-for-15 reverse split on 2019-03-01 | `prices.SPLIT_OVERRIDES` | Factor 1/15 on ECR@2014-06-20; the bar's return is about −8.7% (ECR 1.17, MR 16.02). |
| 278 CIK corrections: 264 existing ids, 5 ids the re-cut creates, then (top-2000 extension) 4 right CIKs that failed the name check (REAL, SONE, TSYS, WHI), ANR and SDRL@2010-04-15, ECR@2014-06-20 and SDRL@2022-10-14, and EV (Eaton Vance Corp had a fund trust's CIK, found by the BDC and fund check) | `clean/cik_overrides.py` | Applied in `identity.build_master` and `sec.ciks.build`. Fixes AET, ALXN, MACR and TRA, among others. Review: `cik_review.csv` and `cik_review_top2000.csv`. |
| 10 rejected (security, CIK) pairs, mostly a SPAC that held the ticker before the line's own | `cik_overrides.CIK_REJECTS` | Dropped in `sec.ciks.build`, on the listed id and the ids the re-cut makes of it. Nine of the ten lines are now cut in two, so their pairs are keyed to the new security (for example `GSAH@2020-08-20` must not take GS Acquisition I's 0001674101; the old line `GSAH@2018-07-30` is GS Acquisition I now). |
| Dated CIKs: ANR (old Alpha to 2009-07-30, Foundation Coal renamed Alpha after), SDRL@2010-04-15 (old Seadrill to 2018-07-01, new after) | `cik_overrides.DATED_CIKS` | `security_ciks` gets a `dated` column; those rows replace the security's others, and `for_ids` keeps their windows exactly. |
| One owner CIK per accession, every (accession, CIK) pair kept | `sec/filings.py` | `filings.parquet` stays one row per accession, now under its owner (our master CIK, our CIK, the accession prefix, the lowest CIK) with `n_ciks`; `filing_ciks.parquet` holds every pair. Lookups by CIK (announcements, events, 8-K and overnight targets, delistings, Benzinga audit) use both. 16,399 shared accessions had gone to an arbitrary CIK (Southern Co's earnings releases to Alabama Power). Text targets take the owner too. |
| Closed-end funds out of the universe | `universe.FUND_NAME` | New reason `fund`: 43 former member securities (2,057 member-months, up to 37 a month), PSY among them. Massive types them CS. |
| BDCs and registered funds out of the universe (decision 13) | `sec/investco.py`, `universe.add_sec_status`, `BDC_NAME`, `BDC_IDS` | From the cached submissions (10-K/10-Q under an `814-` file number, N-54A, N-54C) and the full-index (N-CSR and the like), point in time. New reason `bdc`: 34 former member securities (2,493 member-months): ARCC, MAIN, HTGC, PSEC, AINV/MFIC, GBDC, FSK, ACAS, ORCC/OBDC, TSLX, OCSL, PNNT and 22 more, MVC by hand. 4 registered funds the name rule missed get `fund` (TY, TYY, OXLC, Altaba from 2017-08: 164 member-months). BXSL, MSDL and SVVC stay `fund` by name, GSBD `not_common`. |
| REITs without SIC 6798 | `universe.flag_reits`, `REIT_IDS`, `REIT_KEEP` | Massive SIC carried forward over missing months, EDGAR SIC (FSDS, latest 10-K/10-Q), "REIT" in the month's name, or a 65xx SIC with a REIT-style name; 6 REITs by hand. 38 former member securities newly `reit` (2,060 member-months), GOV, UHT, PDM, TRNO, UE, HPP, IIPR, INVH, DFT and EFC (from 2019) among them. Howard Hughes, Walter Investment (from 2011-07) and Regional Health Properties are kept as non-REITs (Howard Hughes was excluded before: 179 rows come back). |
| Non-economic share classes out of the class-sum market cap | `fsds.NON_ECONOMIC_CLASSES` | Rumble's Class D (95.8M voting-only shares) is no longer valued at RUM's close in `class_market_cap` (the gap filler of `fundamentals.market_cap`). The main path already used Rumble's weighted-average Class A+C count. One security affected. |
| Name matcher: no prefix match on an ambiguous one-word head | `alt/sponsors.py` | FDA, trials and patents: 3,018 of about 2.21M mapped rows drop (RUBICON RESEARCH, Magenta Medical, Mueller International and the like). Then (review of 2026-12-17) about 130 true ones come back as dated aliases (Eagle Biologics, Harris Technology and Harris IP, Quality IP, Cardinal IP); the 51 one-word heads with the most rows that plainly name the security's company become aliases (about 45,000 rows, unchanged); Merck Patent, Merck Biosciences and Thomson Licensing are blocked (about 4,000 rows drop); 12 more heads need agreeing tails (Astec International, Sage Products, Noble Systems... about 2,200 rows drop). About 630 heads (13,700 rows) are not reviewed. |
| Intraday downloaders keep finished sessions whose scope hash alone changed | `intraday/trades.py`, `intraday/flat.py` | See the step 2 warning. |
| 83 delisting stops reviewed: 2 performance, 3 forced_stable, 77 stay at 0, 1 inconclusive | `clean/delistings.py` `DELISTING_OVERRIDES` | Applied after `classify` and `by_name`. The 2 performance stops are CAGC and WATG at −55%. MERQ, AH and HGR (forced off for missed filings at a stable price, traded OTC) are `forced_stable` at 0 (user, 2026-12-17). |
| UCO@2004-01-02, 2015-11-04: Exterran Corp spinoff | `prices.MANUAL_FACTORS` | The return on that bar goes from −45.4% to about −12.0%. |
| TIWI, 2005-09-06 and 2005-09-19: CAD returns of capital | `prices.UNVALUED_ACTIONS` | `ret` becomes null on both bars. |
| Dividends Massive records only in another currency (code review, 2026-12-17) | `clean/fx.py`, `prices.load_dividend_events`, `_dividends_to_usd` | Converted to USD at the ex-date FRED H.10 rate (last rate at most 14 days old). A foreign record within 15 days of a USD one is the same payment and dropped; one equal in amount to a USD record within 120 days is a mislabelled USD payment; ADR records (ratio unknown) stay out. About 2,635 records converted (CAD 2,517, EUR 64, CHF 28, ...), 2,647 new dividend bars: RY, TD, BNS, BMO gain about 3 pp of total return a year, ENB and CNI before 2010. About 72 records have no rate (ILS 67) and stay out. `validate.check_dividends` now lists Massive records with no dividend on their bar. |
| Point-in-time ticker details for every universe candidate (code review) | `ingest/details.py` `ingest_candidates`, `universe.details_scope`, `universe.add_pit_name` | Candidates down to eligible rank 2,600 get details every month-end (about 125,000 requests, new `monthly/*.cN.parquet` files only). The name rules use the last earlier point-in-time name, never the master's latest name. |
| sic2 carried forward per security in the panel (code review) | `panel.sic2_asof`, `CACHE_VERSION` 9 | Member-months with sic2 = −1 fall from about 61,000 to about 49,000. |
| dx and rx caches keyed on their input tables, builder code and panel (code review) | `research/sources.py`, `dx/_cache.py`, `rx.cache_dir` | After the rebuild each cache rebuilds itself on first use in a new folder; old folders are no longer read. |
| Holdout delistings table (code review) | `clean/delistings.py` `PATH`/`END`, `check_target` | Open mode builds and reads `<holdout root>/holdout/delistings.parquet` through 2026; sealed mode refuses an end after 2023 and drops later rows. |
| TSAI and QSII delisting overrides removed (code review) | `DELISTING_OVERRIDES` | The manual links make both lines continue, so they are no longer stops: 83 to 81 reviewed rows. |
| Long gaps need the same FIGI or CIK (code review) | `identity._hard_same`, `find_breaks` | Across 60+ sessions a line stays together only on the same composite FIGI, or the same CIK with no FIGI conflict; a similar name no longer counts. About 302 new `long_gap` breaks, 30 on ever-member lines (AGN, ASD/TT, DOW, MBLY, KRON, AMCR, HCA, BJ, PFGC, JILL, DELL, SNDK and others, all reviewed; DNJR rejoined by hand). Same-CIK re-IPOs after buyouts cut by hand: EDMC, DG, FDC, BXG, SFD 2025-01-28, AHL 2025-05-08 (the last two holdout-year, data-only, logged). New false links found and cut: ADRX→IARw, TT→FNA; SPAC warrants pinned (MUDSW, EAGLW, PAX.WS). DowDuPont `MANUAL_FACTORS` re-keyed to `DOW@2004-01-02`. |
| Return across a long pause is unknown (code review) | `prices.MAX_GAP_SESSIONS` (30) | The first bar more than 30 sessions after its security's previous bar is `ret_unknown` (flag `gap_unvalued`); `tr_index` stays flat there. About 3,100 bars, 0 on member sessions. |
| Spinoff parents linked to their old line (code review) | `identity.PARENT_LINKS` | 18 links (`link_reason` "spinoff_parent"): VIA/VIA.B→CBS/CBS.A, ACV→SBH, FAF→CLGX, ALEX→MATX, NWS/NWSA→FOX/FOXA, GCI→TGNA, ENR→EPC, MSG→MSGN, AA→ARNC→HWM, DLPH→APTV, IR→TT, AAN→PRG, BAM→BN, MSGE→SPHR, LAC→LAAC. The link bar's return is null unless a spinoff factor values it. Two more no-gap spinoff breaks: AA 2016-11-01 (Alcoa Corp) and FOXA/FOX 2019-03-19 (Fox Corp). Acquirers that took the target's ticker joined by hand: GDI→IR, NEWM→GCI, ERI→CZR, CFCO→FG (CIK override for CFCO@2016-07-20). |
| TMST in January 2016, and AROC in March 2020 | `data_fixes/split_review.csv` | Both are real moves. No change. |
| Point-in-time company for the panel's `primary` line (2026-12-19) | `research/panel.company_keys`, `sec.ciks` `filer_since`, `cik_overrides` (VARI; WCN and WMGI dated; 5 rejects) | Lines that later came to share a CIK through a merger are two companies until then: 15 pairs, 795 member-months (593 from 2008) gain a primary line. See "Point-in-time company" below and `company_pit_review.csv`. |
| Acquirers that took the target's ticker (data fix 11a, 2026-12-19) | `identity.IDENTITY_BREAKS`, `MANUAL_LINKS`, `cik_overrides` | 5 breaks and 5 links: ACE→CB 2016-01-15, PBNY→STL 2013-11-01, SBC→T 2005-12-01, RCKB→UBNK 2014-05-01, BDGE→DCOM 2021-02-01. The old CB, STL, T, UBNK and DCOM lines (Chubb Corp, Sterling Bancorp, AT&T Corp, old United Financial, old Dime) stop at the merger; the acquirer's line runs on under the new ticker. CIKs pinned for all ten lines. |
| Identity fix 12 (2026-12-19) | `identity.IDENTITY_BREAKS`, `MANUAL_LINKS`, `PARENT_LINKS`, `resolve_ids`; `prices.MANUAL_FACTORS`, `UNVALUED_ACTIONS`; `cik_overrides` | Under Armour 2016-12-07: the UA line no longer runs from class A into class C (break, UA→UAA and UA.C→UA links; the `UNVALUED_ACTIONS` row is gone). Crane 2023-04-04: the old line runs on as Crane NXT (break, `PARENT_LINKS` CR→CXT, valued +4.7% by the re-keyed factor; CIK 0000025445 pinned); the new Crane Company is `CR@2023-04-04`. L Brands 2021-08-03: `PARENT_LINKS` LB→BBWI, valued +6.9% (1 VSCO per 3 LB). `resolve_ids` keeps a row dated on a break date on the listed line when that line still has a bar that day (the parent's link bar). |
| CIK bounds point in time (2026-12-19) | `sec.ciks.for_ids` (`_bounds`) | A line's master CIK is read only from the day after its previous CIK's last month when another line carried the master then (a merger): Johnson Controls reads Tyco's filings from 2016-09, Merck Schering-Plough's from 2009-11. Simulated on current tables: 42 lines' bounds change, 22 lose rows, about 12,000 fundamentals rows drop, none added; share classes, ANR, SDRL, WCN, WMGI and VARI unchanged. Fund cache version 5. |
| Company per session for the alphas, Liberty tracking stocks (2026-12-19) | `Panel.company`, `panel.companies`/`company_*`, `cik_overrides.TRACKING_STOCKS`; `pairs.py`, `px_stat_arb`, `cross_source`, `news`, `analyst_actions`, `alternative`, `links_comovement`, `rx/_own_build`, `rx/_event_build`, `fundamentals.market_cap`, `fsds.class_market_cap` | "Same company" is the point-in-time company of the session, not the latest CIK. Liberty's tracking stocks are companies of their own (owner decision): 130 member-months gain a primary line (LSXMK 63, LVNTA 55, FWONK 4, LINTA 4, LSTZA 4). Panel `CACHE_VERSION` 12. Re-run list: `scratchpad/fixes/cik_rerun.md`. |
| Spinoff ex-days and splits missing from every record (2026-12-19) | `prices.MANUAL_FACTORS`, `SPLIT_OVERRIDES`, `UNVALUED_ACTIONS` | 108 bars valued by hand (106 spinoffs and share distributions, 2 special cash distributions), 11 split overrides (10 missed splits and Windstream 2015) and 5 bars made `ret_unknown`. BAX 2015-07-01 goes from −44.4% to +0.6%, HPQ 2015-11-02 from −48.7% to +5.0%. See "Spinoff review" below and `spinoff_review.csv`. |

Hand-list rows keyed to an id from before a re-cut follow the bar to its new security (`identity.resolve_ids`): the Liberty Capital split (`UNVALUED_ACTIONS`, L@2004-01-02, 2008-03-04) moves to LCAPA@2006-05-10, and the Envision factor (`MANUAL_FACTORS`, ASCA@2004-01-02, 2016-12-02) moves to EVHC@2013-08-14.

## 0. Before starting

- Wait until the tick-trade download, the SEC fetch and every running alpha evaluation have finished. Every step below changes data their caches depend on.
- The identity and prices builds load all grouped daily bars (about 50 million rows). Run them alone, with no other heavy job alongside.
- dx and rx caches need no action: after this rebuild each rebuilds itself on first use under a new folder (`dx_*/<key>/`, `rx_*_<end>_<stamp>/`). Old folders are not read; delete them when convenient. Under `data/research` (the top-1000 work): dx about 18.0 GB, rx about 1.2 GB, ix 3.3 GB. The ix cache (`ix/_ix_data._key`) is not keyed on its inputs yet: rebuild it by hand after the tick features are re-keyed.
- The FRED raw cache must hold DEXCAUS, DEXUSEU, DEXUSUK, DEXJPUS, DEXSZUS, DEXUSAL, DEXNOUS and DEXSDUS (all there on 2026-12-17). Without them, prices logs `fx: <id> not in the FRED cache` and those dividends stay out.
- Keep copies of the current map: `data/clean/ticker_map.parquet` to `data/clean/ticker_map_before_recut.parquet`, and `security_master.parquet` to `security_master_before_recut.parquet`. Step 2 needs the old map to re-key caches, and the copies let you compare.

## 1. Identity

```
uv run veyra build identity
```

Check:
- The log shows no `identity: breaks without a bar` and no `manual links without matching segments`.
- `identity.recut(identity.load_ticker_map()).height == len(identity.IDENTITY_BREAKS)` (118 on 2026-12-19, with data fixes 11a and 12): every break bar now belongs to another security than the one listed.
- Data fixes 11a and 12: `SBC@2004-01-02` holds T from 2005-12-01 and `T@2004-01-02` ends 2005-11-30; `ACE@2004-01-02` holds CB from 2016-01-15 and `CB@2004-01-02` ends 2016-01-14 (likewise PBNY→STL, RCKB→UBNK, BDGE→DCOM). `UARM@2005-11-18` holds UAA from 2016-12-07 and `UA.Cw@2016-03-23` holds UA (class C); no `UAA@2016-12-07` id. `CR@2004-01-02` holds CXT from 2023-04-04 (`spinoff_parent`) and `CR@2023-04-04` is the new Crane Company; no `CXT@2023-04-04` id. `LTD@2004-01-02` holds BBWI from 2021-08-03 (`spinoff_parent`); no `BBWI@2021-08-03` id.
- About 5,688 breaks in all (5,372 before the long-gap rule), about 36,130 securities, about 5,900 links, 79 spinoff factors (81 before: two Fox Corp factors go). The 23 `spinoff_parent` links exist (for example `TT` continues `IR@2004-01-02`'s line, `APTV` continues `DLPH`'s).
- `AGN@2004-01-02` ends 2015-03-16; `ASD@2004-01-02` ends 2008-06-05; `DELL@2004-01-02` ends 2013-10-29.
- The 13 new cuts exist: `CLAC@2015-12-07`, `EAGL@2013-09-19`, `EAGL@2018-03-08` (Platinum Eagle, then Target Hospitality as TH), `HCAC@2015-10-12`, `HCAC@2017-08-01`, `HCAC@2019-04-16`, `HCACU@2019-03-01`, `FMCI@2018-09-12`, `LCA@2019-06-06`, `GSAH@2020-08-20` (then MIR), `NSH.WS@2020-11-03` (then SPIR), `MOTV@2021-02-01` (then FRGE) and `KGS@2023-06-29`. `KGS@2007-08-07` ends 2010-10-04, `MOTV@2004-06-25` ends 2005-11-23 and `CBLpC@2004-01-02` ends 2020-11-02.
- New ids exist, for example: `WAGE@2012-05-10`, `CBS@2006-01-03`, `ENR@2015-07-01`, `MSG@2015-10-01`, `AMV@2022-09-27` and `SDRL@2022-10-14`.
- `LUK@2004-01-02` contains JEF from 2018-05-24, `TSAI@2004-01-02` contains ACIW, `QSII@2004-01-02` contains NXGN, and `ECR@2014-06-20` contains MR from 2019-03-01 (no `MR@2019-03-01` id; BNCL@2007-07-16 ends 2019-02-28).
- No old line has a successor. In the ticker map, the security of each old line ends on its last bar before the break.
- The master CIKs of ALXN@2004-01-02, MACR@2004-01-02, TRA@2004-01-02 and AET@2004-01-02 are 0000899866, 0000913949, 0000722079 and 0001122304.

## 2. Re-key the caches built on the old ids (before prices)

`prices.build` reads closing-auction prints from the tick-trade features by (security_id, date). Those features, the minute bars (`data/raw/minute/flat`) and the intraday feature parts all carry the old ids. Re-key them one monthly file at a time:

```python
import polars as pl
from veyra.clean import identity

old = pl.read_parquet("data/clean/ticker_map_before_recut.parquet")
new = identity.load_ticker_map()
df = pl.read_parquet(path)
identity.remap_ids(df, old, new, on="session_date").write_parquet(path)  # or on="date"
```

Only securities whose segments changed are touched. Each row goes to whichever security holds, in the new map, the ticker it had on that date.

Re-key every store, listed explicitly (the run of 2026-12-17 missed the 2022-2026 tick-trade parts, which put other companies' auction prints into 2022-23 closes):
- `data/clean/intraday/trades/parts/<year>/*.parquet` (2004-2021) and `data/clean/intraday/trades/parts_holdout/<year>/*.parquet` (2022-2026; ids only, a data-only correction: log it in `holdout_log.md`)
- `data/clean/intraday/parts`, the daily features, quote spreads, `data/raw/minute/flat` and the per-security `data/raw/minute/<year>/<id>.parquet` files
- any other table built before the identity step and not rebuilt in steps 5 and 7

Then run the id check (`veyra.qa` stale-id check): every security-keyed table's ids must be in the new `security_master.parquet`, and each trade feature's ticker must equal the bar's ticker for its (id, date).

Warning: the tick-trade and minute flat-file downloaders record a scope hash per session (trades) or month (flat) in `_manifest.parquet`. The hash covers every (ticker, security_id) window in scope, so the re-cut and the new universe change it for nearly every past session. Both downloaders now keep a finished session or month whose hash alone changed, and report it as `scope_changed_kept`. They re-fetch only for a new feature version, a month that gained sessions, an error, a missing file, or when run with `--refetch-changed-scope` (`refetch_changed_scope=True`); for trades that flag re-downloads terabytes, so re-key the existing parts with `identity.remap_ids` as above instead. Past sessions are not re-fetched for securities that newly entered scope: treat a non-zero `scope_changed_kept` as a coverage note, not an error. The quote downloader (`intraday/quotes.py`) has the same per-session check without the guard: don't run it over past years after the rebuild.

## 3. Prices

```
uv run veyra build prices
```

Check the stats:
- `identity_breaks_recut` is 108, and the `identity_breaks` flag count is 0.
- `gap_unvalued` is about 3,100; `parent_links` is 18 and `parent_links_unvalued` is 18; `manual_factors_without_bar` is 0. The DowDuPont factors fit only the new ticker map: never run prices on the old map. Each break bar is now a first bar, whose `ret` is null anyway.
- Every `*_without_bar` is 0: `split_overrides`, `manual_factors`, `unvalued_actions` and `identity_breaks`.
- UCO@2004-01-02 on 2015-11-04 has `ret` of about −0.120.
- TIWI@2004-01-02 has a null `ret` on 2005-09-06 and 2005-09-19.
- ECR@2014-06-20 has `ret` of about −0.087 on 2019-03-01.
- The spinoff-review bars: see "Spinoff review" below (BAX 2015-07-01 about +0.006, CNI 2013-12-02 about +0.027).
- Foreign dividends (may shift a little after the re-cut): `dividends_foreign_records` ≈ 2,781, `_dropped_usd_record` ≈ 46, `_taken_as_usd` ≈ 21, `_dropped_adr` ≈ 7, `_converted` ≈ 2,635 (CAD ≈ 2,517, EUR 64, CHF 28), `_no_rate` ≈ 72 (ILS 67). `dividends_non_usd_skipped` no longer exists.
- RY, TD, ENB and CNI have 4 dividend bars in every year 2005-2023.
- `veyra validate`: `n_without_bar` for RY, TD, ENB, CNI and LOGI is about 0 (before the fix 70, 67, 31, 30 and 12).

## 3b. Ticker details for universe candidates

```
uv run veyra ingest ticker-details-candidates --dry-run
uv run veyra ingest ticker-details-candidates --workers 10
```

- The bulk of this download (124,783 requests on the pre-rebuild ids) was run on 2026-12-17 after the tick download. After the re-cut, run the dry run again: it should give only a few hundred or thousand new pairs (new ids, and lower names pulled into scope by the new exclusions). Fetch them, and repeat until the dry run is near 0.
- Only `monthly/YYYY-MM-DD.cN.parquet` files are added; no existing month file changes.
- Monthly updates from now on: run it after `ticker-details` and `build prices`.

## 4. Universe

```
uv run veyra universe --size 2000 --check
```

The universe takes returns, types and names from the rebuilt clean layer, so it picks up the new ids with no code change. A new id needs 240 of its last 252 bars before it can be a member. A spinoff or new company that was cut off therefore joins about a year after its first bar, the same as any new listing. The old line leaves the universe at its last bar.

Compare with the old universe: membership changes only around the re-cut securities, the corrected returns and the new exclusions; the places they leave go to the next eligible stocks. Counts below are former members of the old universe:
- `fund`: about 47 securities (43 by name, such as PSY, HYV, the Calamos and Nuveen funds; TY, TYY, OXLC and Altaba from 2017-08 by their N-CSR filings).
- `bdc`: about 34 securities, among them ARCC, MAIN, HTGC, PSEC, AINV, GBDC, FSIC, ACAS, ORCC, TSLX, MVC; NEWT (NewtekOne) only until its N-54C of 2023-01-06, TINY only until 2017-03-30 (then `fund`).
- `reit`: about 38 more securities, among them GOV, UHT, PDM, TRNO, UE, HPP, IIPR, INVH, GTY, DFT, EFC from 2019; CXW only 2014-2016 and EQIX from 2015 (point in time). HHC (Howard Hughes) is now eligible.
- The log line `investco: N of M CIKs have no cached submissions` counts CIKs read only from the full-index and the name. Step 5 fetches submissions for CIKs new after the corrections; if N is large, run this step again after step 5. On 2026-12-17, before the rebuild, it read 6,529 of 12,802.
- Member-months with a null `pit_name` are about 0 (before step 3b about 1,326, all 2004-2016). MMLP, CRT and PVG stay `partnership`; EGF is `fund` from 2009-02.
- `--check` still shows 0 differences.
- Check a few by hand: `ARCC@2004-10-05` is `bdc` every month; `NKBS@2004-01-02` is `bdc` to 2022-12 and eligible from 2023-01; `YHOO@2004-01-02` is `fund` from 2017-08; `GOV@2009-06-03` is `reit`; `CBG@2004-06-10` (CBRE), `JLL@2004-01-02` and `JOE@2004-01-02` are not.

Minute bars of new members. Finished months of the minute files are not fetched again, so a stock that the new universe (or a re-cut id) makes a member of past years has no price at 09:25 and 15:45 in the lab: after 2026-12-19 that was 1.5-2.8% of the members' stock-days of each year. `veyra universe` says so at its end, and so does `python -m veyra.intraday.gaps check`. To fill them (REST, about 1,600 requests and a minute for 1,330 security-years; only before the holdout):

```
uv run python -m veyra.intraday.gaps download   # data/raw/minute/gaps/<year>/<security_id>.parquet
uv run python -m veyra.intraday.gaps build      # clean/intraday/premarket_new and preclose_new
```

Then stop the lab, rename the folders `premarket` and `preclose` out of the way and the `_new` ones into place. `daily_features`, `parts`, `trades` and the 5-minute bars of the intraday research do not get these stocks.

## 5. SEC: CIKs, fundamentals and the other SEC tables

```
uv run veyra sec facts      # sec.ciks.build, then company facts and filing lists
uv run veyra sec build
```

- `sec.ciks.build` checks EDGAR names for every candidate CIK. For CIKs not in `data/raw/sec/submissions`, it fetches them, which is a network call. The same goes for `facts.download` with CIKs that are new after the corrections.
- CIKs set by hand in `cik_overrides` skip the name check.
- `veyra sec facts` also runs `filings.build`, which now writes `filing_ciks.parquet` beside `filings.parquet`. The log line gives the accessions listed by several CIKs (about 16,400).
- Check `security_ciks.parquet`:
  - ALXN@2004-01-02 has master CIK 0000899866 and no Vanda row.
  - CHUX@2004-01-02 has 0000864233.
  - WAGE@2012-05-10 has 0001158863.
  - ANR@2005-02-15 has exactly two rows, both `dated`: 0001310243 to 2009-07-30 and 0001301063 (master) from 2009-07-31. SDRL@2010-04-15 likewise: 0001351413 to 2018-07-01, 0001737706 (master) from 2018-07-02.
  - REAL@2019-06-28, SONE, TSYS and WHI (2004-01-02) have their master CIK; the log's "rejected by hand" count is the `CIK_REJECTS` pairs present (up to 10), and none of them is in the file (for example `GSAH@2020-08-20` has no 0001674101, while `GSAH@2018-07-30`, now GS Acquisition I, may).
- Check `filings.parquet`: one row per `accn`; Southern Co's 8-Ks reporting item 2.02 sit under 0000092122, not Alabama Power's 0000003153; `filing_ciks.parquet` lists both.
- Text: refresh the targets so each accession is under its owner CIK, then rebuild the sections: `text.targets(refresh=True)` (reads the cached submissions pages; it fetches only pages that are missing) and `text.build(rebuild=True)`, then the features. The raw filings need no new download. Refresh the cached 8-K targets the same way (`eightk.targets(refresh=True)`, and `r2_overnight.targets/late_targets(refresh=True)`).
- Rebuild every other SEC table keyed by security_id from what is on disk: `sec fundamentals-ext`, `sec insider --build-only`, `sec 13f --build-only`, `sec fsds --build-only`, `sec stakes --build-only`, `sec nport --build-only`, `sec 13f-text --build-only`, `sec events --build-only` and `sec text`. Or re-key them with `identity.remap_ids` where the build would fetch.
- Order matters:
  - `sec 13f` writes `cusip_map.parquet`, which `sec nport` and `sec stakes` read: build 13F first.
  - The text features (`features.parquet`, `major_customers.parquet`) come from the sections: rebuild them after the sections, then `veyra links` (customer edges).
  - Build `fundamentals` after any change to the cutoff rules: its announced items use `filings.announcements()`.
- Also rebuild or re-key `sec/merger_terms.parquet`.

## 6. Delistings

```
uv run veyra build delistings
```

This needs the universe (step 4) and `security_ciks` (step 5).

Check:
- `path` is `data/clean/delistings.parquet` and `end` is `2023-12-31`.
- `reviewed` is 81 and `reviewed_not_found` is 0 (TSAI and QSII were removed: their manual links mean they no longer stop). A not-found row means that stop moved; look it up in the log.
- `continued` covers 4 reviewed stops (PBCT, MWA.B, NWSB, CMG.B), plus whatever the rules find.
- About 36 ever-member lines now stop earlier (the buyouts and lines cut by the long-gap rule: AGN 2015-03-16, DELL 2013-10-29, ASD 2008-06-05, the 21st Century Fox lines 2019-03-18); they should be `merger`. About 21 stops disappear (parent lines and acquirer renames). Review any new `unclassified`.
- `cik_overrides`: `FG@2017-12-01` and `MR@2019-03-01` match no security any more; that is expected.
- `performance` is the 11 found by the rules plus the 2 reviewed (CAGC, WATG); `forced_stable` is 3 (MERQ, AH, HGR).
- New stops appear: the old lines cut off by the re-cut. These include O'Charley's (CHUX, 2012-05-09), MBNA (KRB, 2005-12-30), Mellon (MEL, 2007-06-29), the old Jefferies (2013), and the old parent lines of the 29 spinoff and takeover breaks. Most will classify as `merger`. Review the new `unclassified` ones and add them to `DELISTING_OVERRIDES`.

## 6b. Holdout delistings (only when the holdout is opened)

`VEYRA_HOLDOUT=open VEYRA_DATA_DIR=<holdout root> uv run veyra build delistings`. Check that `path` is `<holdout root>/holdout/delistings.parquet`, `end` is `2026-12-31` and `reviewed_not_found` is 0. Data only: do not look at returns. Without this table an open-mode panel build stops with `FileNotFoundError`.

## 7. Other security-keyed tables

Rebuild these, or re-key them with `identity.remap_ids`, before using them:
- links (`veyra links`)
- news (Massive and Benzinga)
- Benzinga earnings
- FINRA (`veyra shorts build`)
- alt data: health, gov, wikipedia (including `article_map` / `map_resolved`, not only the page views), patents (`firm_cpc`, `firm_citation_links`), congress (health and patents pick up the stricter name matcher: about 3,000 fewer mapped rows)
- FINRA Reg SHO threshold list (`finra/threshold.parquet`)
- `links/mcap_quarter_end.parquet`
- intraday event tables and features
- the dashboard catalog

Health tables, names to securities (2026-12-24). They read the universe (members and their names), `security_master.parquet`, `ticker_map.parquet`, `sec/security_ciks.parquet` and the cached EDGAR company names, so build them after steps 4 and 5 and again whenever one of these changes, even by one member month:

1. `veyra health build` does all of it in the right order: FDA, trials, patents, then the patent classes. By hand: `alt.fda.build()`, `alt.trials.build()`, `alt.patents.build()`, `alt.patent_classes.build(convert=False)` (`convert=True` only after a new PatentsView download). The first two are small and in any order; patents and the classes need about 13 GB free (peaks of 9 and 11 GB), one at a time.
2. The patent classes always follow the patents: `firm_cpc` and `firm_citation_links` are joined to `patent_firms`.
3. More mapped patents mean another scan of the citation file (`raw/alt/patents/derived`: `citations_to_mapped.parquet` and `cited_universe.parquet`, about 10 GB of temporary disk). Copy the two with the clean tables. For a few hundred new patents the scan is not needed: `clean/alt/patents/us_citations` holds the same pairs (3,000 patents compared, no difference).
4. Copy together: `clean/alt/fda`, `clean/alt/trials`, and of the patents `patent_firms`, `weekly`, `firm_cpc`, `firm_citation_links` and the two derived files. Tables of two builds do not fit each other.
5. Run `tests/test_matcher_names_in_time.py` with the new data in place: it asks every member for its own name of the date. A new member whose name cannot lead back to it needs an alias in `alt/sponsors.py`, or an entry with its reason in the test's `NOT_ITSELF`.
6. A new trials download: look at `alt.trial_owners.unknown_owners` for companies bought since, whose studies now show the buyer, and add rows to `OWNERS`. New deals also need dated rows in `sponsors.ALIASES`.
7. A new openFDA download: PMAs and drug applications show the present holder on every row, so each new deal needs a chain in `alt/fda_owners.py`. `fda_owners.not_checked(new, number, old)` lists the mapped numbers no one has looked at. The tables have a column `holder_then` (the name that was mapped).

What stays wrong in the health tables (measured 2026-12-24, second repair of that day):

- **Having none is not a signal.** Trials, approvals, PMAs and patents are found through names, and the lists of former owners were written knowing who was bought; a gap is likelier for a company bought early. Share of company-years (2006-2023, start of year, 3 years back) bought within 730 days, without against with:

| | before the lists of former owners | now | bought without: seen / expected at equal size and year |
|---|---|---|---|
| lead trials, drug makers | 14.0% / 10.6% | 13.2% / 10.9% | 78 / 67.6 (z 1.6) |
| lead trials, device makers | 15.1% / 7.3% | 12.7% / 9.0% | 51 / 51.4 |
| approvals, drug makers | 12.4% / 9.2% | 11.5% / 11.1% | 205 / 197.6 (z 1.1) |
| PMAs, device makers | 12.2% / 7.2% | 11.1% / 9.3% | 72 / 73.1 |
| 510(k)s, device makers | 12.6% / 9.6% | 11.1% / 10.2% | 30 / 30.2 |
| patents, health | 14.6% / 10.4% | 13.7% / 10.6% | 80 / 69.5 (z 1.5) |
| patents, technology | 10.3% / 9.4% | 10.4% / 9.4% | 236 / 237.2 |

  What is left can be size (small companies are bought more often and have less) or gaps; drug makers' trials and patents still lean the wrong way. Use the events themselves; do not use "has none", a count of few, or "has at least one" as a signal or a filter without checking it against these numbers. One company counts in up to two years, so the z values are on the high side.
- Generics (ANDAs): 9,920 mapped rows of 2,731 applications show the present holder and were not checked. None is `material`.
- About 2,170 lead trials look like those of a company bought since, without a mark that says whose they were (`trial_owners.unknown_owners`). They count for the present name.
- Closing days marked "about" in the lists are not proven to the day.
- `weekly.parquet` of the patents ends with the security's last trading day; citations of dead companies are gone from it.

Any research cache keyed by security_id or built on the old universe is stale. dx, rx and ix caches handle this themselves (their keys follow the tables, the identity files and the code). Research-round tables under `data/research` do not: `intraday/r2_earnings/{paths,analyst_articles}.parquet` and `llm/units/*.parquet` must be rebuilt (or re-keyed) by hand, and must reach 2023-12-31 for `cf`.

Finish with the stale-id check over all of `data/clean` and `data/research`: no file may hold an id missing from the security master.

## 8. Panel and alphas (decision 12)

- The panel cache version is 12 (9: sic2 carried forward; 10: session VWAP from trade features whose ticker matches the bar; 11: point-in-time `primary`; 12: `Panel.company` and Liberty's tracking stocks). The fund cache version is 5, the PA26 / PA27 / NW73 disk caches have new version keys.
- Rebuild the research panel with the decision 12 code: start January 2008 for `ex`, float32 fields, and the 4-year lookback cap.
- `research/panel.py` reads `delistings.load()` and the `identity_break` flags from the bars. After the re-cut no bar is flagged; the old lines simply stop, and the delisting return is booked on their first missing session.
- Re-run the pilot and the dozen alphas that decision 12 names for the float32 comparison. Expect small changes from the corrected data itself, separate from precision: the re-cut securities, the 5 performance stops, the UCO and TIWI bars, and fundamentals under corrected CIKs.

## Point-in-time company (2026-12-19)

The panel keeps one tradable (`primary`) line per company. The company used to be the latest CIK of each security (the master CIK), which also joins two companies that a later merger put under one CIK. While both were members only the better-ranked one was tradable, for every alpha: ACE and old Chubb (2,034 sessions from 2008), Johnson Controls and Tyco (2,204), Knight and Swift (1,467), IAC and Match (922), BancorpSouth and Cadence (904), HRG and Spectrum Brands (755), Tornier and Wright Medical (210), and 8 more.

What changed:
- `panel.company_keys`: two lines of one latest CIK are one company on a formation date only if they carried the same CIK then. A line's CIK at the date comes from its own windows in `security_ciks` (name-checked monthly records and the dated hand rows): a window holding the date; else the last window before it; else the line's latest CIK, if that CIK already filed with EDGAR (SBC before its first record); else the line joins its company's line that holds the latest CIK, or its best-ranked line (GOOGL before its first record, while GOOG was Google Inc.). A window counts only from its CIK's first EDGAR filing, so a record that gives an old line a later company's CIK is ignored before that company existed. Lines with different latest CIKs are never joined; nothing is newly merged.
- `sec.ciks.build` adds `filer_since` (each CIK's first EDGAR filing, from the cached submissions; it fetches only documents not cached) to `security_ciks.parquet`.
- `cik_overrides`: VARI@2004-01-02 (Varian Inc.) had Varian Medical's CIK as its master: now 0001079028, and the 0000203527 pair is rejected. WCN@2004-01-02 and WMGI@2004-01-02 ran on as the merged company under the other party's CIK, and Massive gave their own pre-merger CIK as Westfield Capital's (a 13F filer): both are dated (Waste Connections 0001057058 to 2016-06-01; Wright Medical Group 0001137861 to 2015-10-01). Rejected as records of another filer: LINTA 0001669600 (Liberty Expedia), LMDIA, FWONK and FWONA 0000869614 (an older Liberty Media Corporation filer). FWONA's and most of FWONK's rows are holdout-year records: a data-only change.
- Panel `CACHE_VERSION` 11; `security_ciks.parquet` is now in the panel's input stamp.

Which steps pick it up: step 1 (the VARI, WCN and WMGI master CIKs), step 4 (the universe's `cik` column: VARI's changes), step 5 (`sec.ciks.build`: rejects, dated rows, `filer_since`), step 8 (the panel). The panel reads `security_ciks.parquet`, so build it after step 5. Without the file it warns and falls back to the latest CIK.

Check after rebuilding:
- `security_ciks.parquet` has a `filer_since` column, null only for CIKs EDGAR does not know. WCN@2004-01-02 and WMGI@2004-01-02 have exactly two `dated` rows each; VARI@2004-01-02 has 0001079028 and no 0000203527; LINTA@2006-05-10 has no 0001669600; LMDIA, FWONK and FWONA have no 0000869614.
- `panel.company_keys(universe.load(2000).filter("member"), panel.security_ciks())` against the latest-CIK grouping: about 795 member-months (593 from 2008) gain a primary line and none loses one; the 15 pairs split are those of `company_pit_review.csv` with `verdict` = split, each only before its merger (ANR/FCL are one company on the merger-day formation, 2009-07-31, with ANR primary).
- The 35 other groups (share classes: GOOG/GOOGL, BRK.A/BRK.B, FOX/FOXA, NWS/NWSA, LEN/LEN.B, HEI/HEI.A, DISCA/DISCK, LBTYA/LBTYK, Z/ZG, UA/UAA...; Liberty tracking stocks) keep one primary line in every month.
- In the panel, ACE@2004-01-02 and CB@2004-01-02 are both `primary` on their member sessions from 2008 until ACE's last bar (2016-01-14), JCI@2004-01-02 and TYC@2004-01-02 until TYC's (2016-09-02), KNGT@2004-01-02 and SWFT@2010-12-16 until SWFT's (2017-09-08).

Follow-up (same day): `Panel.cik` stays the latest CIK, but the alphas' "same company" now reads `Panel.company` ((T, N) int32, the company of `company_keys` on each session, carried over non-member sessions; `panel.companies`, `company_row`, `company_at`, `company_cols`, `company_spread`, `company_reduce`, `company_best`): `pairs.form`, `px_stat_arb` (PA26, PA27, PA32, PA36, PA37 candidate exclusions on the rebuild row; PA50 pairs only while one company), `cross_source` and `news` (an article on one class counts for the classes of the company on its publication row), `analyst_actions` (company of an item on its known row; removals follow the lines the item was added to), `alternative` (company sums and maxima per session, trial and patent companies by row), `links_comovement`, `rx/_own_build`, `fundamentals.market_cap` and `fsds.class_market_cap` (the most liquid line of the company that session). `rx/_event_build.insider` maps Form 4s through `sec.insider.with_security` (CIK bounds) instead of the latest CIK. `sec.ciks.for_ids` bounds a master CIK another line carried before a merger (see the table). Still keyed by the latest CIK, as a filer identity rather than "same company": `dx/fl_flow.stake_holder_edges` (13D/G filer = panel security), `r2/fu_structure._split_events` (splits joined to filings by CIK) and `r2/fu_changes` line ~6923 (another agent's module).

Tracking stocks (owner decision, 2026-12-19): Liberty's tracking stocks are companies of their own, each with its tradable line; the classes of one tracking stock stay one company (FWONA with FWONK, LSXMA with LSXMK, like GOOG/GOOGL). `cik_overrides.TRACKING_STOCKS` lists them by security and date window: Liberty Interactive / QVC Group / Qurate (LINTA, LINTB, QRTEB), Liberty Capital (LCAPA, LCAPB on LMC.B@2004-01-02, 2006-05-10 to 2011-09-22), Liberty Entertainment (LMDIA, LMDIB), Liberty Starz (LSTZA 2009-11-20 to 2011-09-22), Liberty Ventures (LVNTA, LVNTB), and from the 2016-04-18 recapitalisation Liberty SiriusXM (LSXMA on LSTZA@2009-11-20, LSXMK, LSXMB), Liberty Media / Formula One (LMCA on LMC.B@2004-01-02, LMCK, FWONA, FWONK), Braves (BATRA, BATRK, to 2023-07-18) and Live (LLYVA, LLYVK). `company_keys` appends the group to the company key on formation dates inside the window. Only Liberty Media (0001560385) and Liberty Interactive (0001355096) have tracking stocks among lines sharing a latest CIK; LiLAC, Carolina Group, Celera and the Braves and Live groups have CIKs of their own. Simulated on the current tables: 130 member-months gain a primary line, none loses one: LSXMK@2016-04-18 63 (2018-01 to 2023-11), LVNTA@2012-08-10 55 (2013-07 to 2018-02), FWONK@2017-01-25 4, LINTA@2006-05-10 4, LSTZA@2009-11-20 (LSXMA) 4. LMCA and LMCK stay one company (one stock before 2016-04-18, both Media Group after).

Check after step 8: `panel.cached()` has `company`; on 2015-06-30 `ACE@2004-01-02` and `CB@2004-01-02` have different codes; `GOOG@2004-08-19` and `GOOGL@2014-04-03` share one on every session both trade; FWONA and FWONK share one, LSXMA (`LSTZA@2009-11-20`) and LSXMK share another, different from the first, from 2016-05.

## Spinoff review (2026-12-19)

Spinoff ex-days and some splits sat in the clean bars at split factor 1: neither Massive nor the derived ex-distribution factors (`identity.spinoff_adjustments`) had them, so the panel showed fake crashes (BAX −44.4% on 2015-07-01, HPQ −48.7% on 2015-11-02, CNI's 2:1 split as −48.6% on 2013-12-02). The review covers 2008-2023, ever-members of the top 2000. Candidates came from three scans of the clean bars: drops of 8% or more on a member's bar with no factor and no earnings 8-K that day, new securities starting in the week of a parent's drop (spinoff tickers), and moves within 1.5% of a round split ratio. Every event is in `spinoff_review.csv` (217 rows) with the bar's return before and after.

| Outcome | Bars | Where |
|---|---|---|
| Valued by hand: (ex close + ratio × spinoff's first regular-way close) / ex close; ratio from the parent's 8-K / press release on EDGAR | 106 | `MANUAL_FACTORS` |
| Special cash distributions Massive's dividends miss (INSP 2008-01-09 $9.00, LAUR 2021-11-01 $7.01), as a factor (close + cash) / close | 2 | `MANUAL_FACTORS` |
| Missed splits (AAN, WCN, WLL, FTI, IIVI, TMK, SNHY, CNI, PZZA, MGEE) | 10 | `SPLIT_OVERRIDES` |
| Windstream 2015-04-27: 1-for-6 reverse split and the CS&L spinoff on one bar, factor 1/6 + 0.2 × 27.51 / 10.61 | 1 | `SPLIT_OVERRIDES` |
| Cannot be valued: Technip Energies (FTI 2021-02-16, Paris only), Iveco (CNHI 2022-01-03, Milan only), OmniAb (LGND 2022-11-02, unlisted earnout shares), Virtus (PNX 2009-01-02, too thin to price) | 4 | `UNVALUED_ACTIONS` (the UA/UAA class swap, first listed here, is an identity re-cut since fix 12) |
| Already handled: a Massive or derived factor (44), the CA_MOVE rule (10), a parent link (13), an identity cut (4) | 71 | no change |
| Skipped: under about 3% or no drop on any nearby bar (8), never a member (10) | 18 | no change |
| Real moves checked: ATNI 2020-03-18/19, FGEN 2023-06-26, KOD 2022-02-23 | 4 | no change |

Valued bars land within a normal day's move: 19 of the 119 keep more than 5%, 3 more than 10% (MYGN 2009-07-01 −24.2%, a real move on 7x normal volume; FST 2011-10-03 −13.8%, with Lone Pine itself −13% that day; TRN 2018-11-01 +11.7%, Arcosa +24% intraday on its first day). NACCO 2017-10-02 (+8.5%) values the unlisted Hamilton Beach class B share at the class A close. Five of the valued bars are on non-member sessions.

Massive's own spinoff factor differs from the first-close value on six bars already handled (MTW 2016-03-04, BCO 2008-11-03, SNX 2020-12-01, NUAN 2019-10-02, XPO 2022-11-01, EQT 2018-11-13); they are listed in the table and left as they are.

Rows are keyed to the ids of the ticker map before this rebuild; `identity.resolve_ids` moves a row to the security that holds its bar after a re-cut (the AT&T row, after data fix 11a's SBC->T link).

Check after `veyra build prices` (step 3):
- `manual_factors_without_bar`, `split_overrides_without_bar` and `unvalued_actions_without_bar` are 0. A non-zero count means an identity change moved a bar from under a row: find it in `spinoff_review.csv`.
- `MANUAL_FACTORS` has 113 rows (with fix 12's L Brands factor), `SPLIT_OVERRIDES` 21 and `UNVALUED_ACTIONS` 38 (fix 12 removed the UA row).
- Fix 12: `CR@2004-01-02` on 2023-04-04 (its CXT link bar) has `ret` about +0.047; `LTD@2004-01-02` on 2021-08-03 (its BBWI link bar) about +0.069; `UARM@2005-11-18` on 2016-12-07 (UAA) about +0.043 and `UA.Cw@2016-03-23` on 2016-12-07 (UA) about +0.064; `SBC@2004-01-02` on 2022-04-11 about +0.062 (the AT&T factor followed the bar).
- Named bars (`ret`; small shifts from the closing-auction prints are fine):

| security_id | date | before | expected `ret` |
|---|---|---|---|
| BAX@2004-01-02 | 2015-07-01 | −0.444 | +0.006 |
| HPQ@2004-01-02 | 2015-11-02 | −0.487 | +0.050 |
| CEY@2004-01-02 (FIS) | 2008-07-03 | −0.459 | −0.039 |
| PNR@2004-01-02 | 2018-05-01 | −0.334 | +0.004 |
| T@2004-01-02 (SBC@2004-01-02 once data fix 11a re-cuts AT&T Corp's line; `resolve_ids` moves the row) | 2022-04-11 | −0.187 | +0.062 |
| LAUR@2017-02-01 | 2021-11-01 | −0.417 | −0.012 |
| CNI@2004-01-02 | 2013-12-02 | −0.486 | +0.027 (`split_factor` 2, `split_override`) |
| VCG@2005-02-09 (WIN) | 2015-04-27 | +0.355 | −0.072 (`split_factor` 0.6852) |
| FTI@2004-01-02 | 2021-02-16 | −0.215 | null (`ret_unknown`) |

- Bars of 2008-2023 whose previous session was a member session, with `split_factor` 1, `ret_unknown` false and `ret` below −0.40: 477 before the fix, about 462 after (15 are review bars). The rest were in the review's scan of drops with no factor and were not found to be corporate actions (trial results such as FGEN and KOD, frauds, 2008-09 crashes).

## Not applied yet (coordinator handles during the rebuild)

- Linker: about 724 links jump more than 1.5x in price, mostly SPAC units, warrants and common matched on CIK alone. Only the ever-member cases the long-gap rule exposed are fixed; a price check on CIK-only links would be the general fix.
- Not reviewed one by one: the 272 new long-gap breaks off ever-member lines, 3 new interleaved holes (ALLB, ARDM, AULT). IACI→MTCH is not linked (MTCH keeps the old Match Group history). ACV→SBH follows the reviewer; the parent is unclear.

- ANR, SDRL and ECR→MR, listed here before, are now applied (see the table).
- The possible identity errors of the CIK review (CBLpC, KGS, MOTV and the SPAC pairs) are now re-cut (see the table); HCAC, which had the same SPAC reuse, too.
- Not reviewed: about 630 one-word prefix heads of the name matcher (13,700 rows; the largest left are DELPHI, TRANE, BRADY, KING, GARMIN, I2, QUEST, OPKO, CYTEC). Quest Medical is not Quest Diagnostics.
- Non-economic share classes other than Rumble's are not listed; local data gives counts by class but not their economic rights.

## Run of 2026-12-17

Run in this order after the code-review fixes (main 9802465 onwards); every check above passed except as noted.

- Identity: 5,688 breaks, 36,133 securities, 5,895 links, 79 spinoff factors, recut 108. `CBS@2006-01-03` no longer exists: the VIA.B line now runs on as CBS, VIAC and PARA (parent link).
- Re-key: 83.4M intraday rows moved in 1,201 files (tick-trade and minute features, daily features, quote spreads, minute flat files, per-security minute files), 0 on ids missing from the new map.
- Prices: all stats as expected. RY 2005, TD 2006 and CNI 2020 have 3 dividends: Massive has no record of the fourth in any currency.
- Details top-up: 3,051, then 46, then 1 requests.
- Universe: PIT check 0 differences on all three cutoffs; 15,661 of 528,000 member-months changed, mostly the same companies under new ids; re-run after SEC changed nothing. 85 member-months keep a null `pit_name` (second share classes such as GOOGL and LBRDK in 2015-2016).
- SEC: 102,975 accessions listed by several CIKs (top-2000 CIK set). `CHUX@2004-01-02` has no CIK row: it is never a member once WageWorks is cut off.
- Delistings: 4 closed-end fund overrides dropped (decision 13), 6 new stops labelled (SBTV, FRC, XRTX merger; NAB voluntary; TARO, PQE forced_stable); 0 unclassified. WATG's override is not found: it is never a member in the rebuilt universe.
- Panel: 2008-01-02 to 2023-12-29, 4,027 sessions, 4,547 securities, float32; fund and snapshot rebuilt.
- Steps 5 and 7 from disk after the early-close cutoff fix. The 13F build ran out of memory (over 23 GB); its full-table steps now run by batches of report periods (exact; peak about 10 GB).
- Research caches (dx, rx, ix) rebuild on first use under their new keys.
- The second code review found that this run missed several things:
  - The 2022-2026 tick-trade parts were not re-keyed. About 10 members got another company's auction closes in 2022-23 (TT −70% and HWM +90% on 2022-01-03).
  - Tables left on old ids: nport (built before `cusip_map`), wikipedia, the FINRA threshold list, merger_terms, patents firm_cpc and `links/mcap_quarter_end`.
  - The text features were not rebuilt after the sections.
  - Fundamentals were built before the early-close fix.
  - The research-round tables were never rebuilt.

  All of these are redone in the run of 2026-12-18.

## Run of 2026-12-17 evening (second review)

After the second code review's fixes (main 87a038b onwards). Scripts are in the session scratchpad (`rb2/`).

- Identity: 36,278 securities, 5,750 links (145 fewer: the cross-type rule), 5,689 breaks, 79 spinoff factors, recut 109 (adds the LVNTA break). Hand link added for AVZ→IVZ (Amvescap ADS to Invesco common, 1:1). FLML→AVDL (Flamel ADR to Avadel common, 2017) stays split: Avadel joins the universe a year after its first common bar.
- Re-key:
  - From today's first map: 5.9M rows moved in 741 files, 0 orphans.
  - 2022-2026 tick-trade parts from the 12-09 map: 73,779 rows moved in 60 files, 0 orphans.
  - Clean tables left on the 12-09 map (wikipedia maps, patents, FINRA threshold list, merger terms, quarter-end market caps): 0 ids left missing.
  - `identity.remap_ids` dropped rows with a null id: fixed (3008263). The earlier re-keys asserted equal row counts, so none lost rows.
- Prices:
  - `auction_prints_other_ticker` is 0. `closes_from_auction` is 209 in all (2022: 3, 2023: 0; before: 1,520 and 1,748).
  - `parent_links` is 21/21 unvalued. `linker_links_unvalued` is 480.
  - All `*_without_bar` are 0.
  - TT on 2022-01-03 has `ret` −3.6% (was −70.5%), HWM +1.6% (was +89.6%).
- Details top-up: 557 requests (556 found), then 0.
- Universe: PIT check 0 differences on all three cutoffs. NLSN, PDCO, HSC, BXS, INFA, IVZ (AVZ line), SPTN and CVGW are members again (100-229 member-months each).
- SEC, delistings and steps 5/7 from disk, in the order above:
  - 13F before N-PORT and stakes.
  - Text features after the sections.
  - Fundamentals after the cutoff fix.
  - The 13F text build ran out of memory (about 20 GB in one collect). It now writes holdings by batches of report periods (be9b959): 38,263,018 rows, 74 s.
- Panel: 2008-01-02 to 2023-12-29, 4,027 sessions, 4,557 securities, float32, cache version 10; fund and snapshot rebuilt.
- Research tables (every one was on the 12-09 map):
  - Re-keyed: paid Jev answers (`news_jev`), `r2_edgar` and the rx text graphs. 3.3M rows in 618 files, 0 ids missing after.
  - Moved to `data/research/_stale_rb2` to rebuild on use: price-derived intraday caches (`ix_news`, `r2_auction_orders`, `r2_sharpen`, `jev_8k`, `jev_news`, `r2_earnings`, `ph/*`) and the obsolete top-level `dx_fl` files.
  - Rebuilt: 5-minute bars 2011-2023 (`bars.build_year`, against the new panel), then `ix_news` and the earnings paths. Analyst articles were rebuilt for 2009-2023: 508,079 rows.
- LLM text units:
  - Cached answers re-keyed to the new ids: 3,439 uids changed; nothing is asked again.
  - Units rebuilt for 2012-2023 on the top 2,000. 149,469 new units have no answer, estimated at $26.
  - `llm.CAP` ($40 in all, $26.16 spent before) allows only part of that: `risk_new` (about $5.40) and as much of `plans` as fits. The rest (`release`, about $12.80) waits for the owner. Until then TX7, TX9, TX11 and CA2 run on `ex` with the answers on hand (top 1,000 to 2021) and raise on `cf`.
- `qa.stale_ids`: 0 files in `data/clean` and `data/research` with ids missing from the security master; trade-part tickers match the bars.
## Run of 2026-12-19 (rebuild 3: data fixes 9-12, spinoff review, point-in-time company)

Code at main 1f07473. Scripts in the session scratchpad (`rb3/`): phase1.sh, phase1b.sh, phase2.sh, phase3.sh, check_prices.py, cmp_ftd.py. Old maps kept as `*_before_recut3.parquet`.

- Identity: 36,275 securities, 5,763 links, 5,699 breaks, 23 spinoff_parent links, 79 derived spinoff factors; recut 118.
- Re-key: 13 old ids changed; 10.9M rows moved in 872 files (trade and intraday parts, minute files), 0 orphans; 2022-2026 trade parts 8,619 rows (ids only, logged in the holdout log); stale clean tables (wikipedia maps, patents, threshold, merger terms, quarter-end caps) 0 ids left missing.
- Prices: all `*_without_bar` 0, `identity_breaks_recut` 118, `parent_links` 23 (21 unvalued), `gap_unvalued` 3,112. The 15 named bars of the spinoff review and fixes 11a/12 match (BAX +0.6%, HPQ +5.0%, SBC 2022-04-11 +6.2%, CR +4.7%, LTD +6.9%, UA/UAA, CNI, VCG, FTI null...). TCF 2019-08-01 on the CHFC line is -2.0% (was +92.6%). The build peaks at about 15 GB: run it alone (the first attempt was stopped by the memory guard with a test run alongside).
- Details top-up: 5 requests. Universe: PIT check 0 differences (also after SEC).
- SEC: `security_ciks` has `filer_since` (no nulls); WCN, WMGI dated rows and VARI as listed above.
- Delistings: 1,766 stops, 82 reviewed, 0 not found; 1 unclassified (BXS, as before, dlret 0).
- Memory: the FINRA/FTD build (about 19 GB) and `veyra links` (about 19 GB) were stopped by the guard. FTD now dedups and maps one settlement year at a time (1f07473: same 28,211,371 rows, identical apart from moved ids). `veyra links` passed alone with `POLARS_MAX_THREADS=4` (peak 18.5 GB): run it alone.
- Panel: 2008-01-02 to 2023-12-29, 4,027 sessions, 4,554 securities, cache version 12, `company` present; ACE and CB both primary on 2015-06-30 with different codes; GOOG/GOOGL and FWONA/FWONK share codes.
- Research tables: rx/news_jev/r2_edgar re-keyed (0 missing); LLM units re-keyed and rebuilt (no LLM calls); price-derived intraday caches moved to `data/research/_stale_rb3`; bars5 2011-2023, ix_news, analyst articles (508,079) and earnings paths rebuilt. Old r2_an and u2000 rx caches moved to `_stale_rb3/u2000` to rebuild on use.
- `qa.stale_ids` after all of this: only `research/r2_edgar/i6_units_meta.parquet` (1 row on UAA@2016-12-07) and the moved caches; to re-key when i6 is next run.
