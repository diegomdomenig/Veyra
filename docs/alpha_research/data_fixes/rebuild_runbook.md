# Rebuild runbook: the approved data fixes of 2026-12-17

The fixes are in code (merged into main 2026-12-17, with decision 12; the top-2000 extension fixes of the same day on their own branch). Nothing under `data/` has been rebuilt yet. This is the order to rebuild in, and what to check after each step. The panel changes of decision 12 (panel from January 2008, float32 arrays, 4-year lookback cap) are being made by another agent in `research/panel.py` and the evaluator. Merge that work before step 8.

## What changes

| Fix | Where | Effect on rebuild |
|---|---|---|
| 84 identity breaks re-cut into new security ids: the 29 found on 2026-12-16, 45 false price-continuity links, the old Jefferies line, and 9 false links in 2024-2026 (holdout years, data-only, user-approved, logged in `docs/alpha_research/holdout_log.md`) | `clean/identity.py` `IDENTITY_BREAKS` | Each break bar starts a new security `ticker@date`. That security has no predecessor, and the old line gets no successor. The old company stops at its last bar. |
| 4 manual links: TSAI→ACIW, LUK→JEF, QSII→NXGN, ECR→MR | `identity.MANUAL_LINKS` | Renames the linker missed. LUK no longer runs into Perspecta's when-issued line. Eclipse Resources runs on as Montage Resources (ECR@2014-06-20) over the BNCL→MR break. |
| ECR→MR 1-for-15 reverse split on 2019-03-01 | `prices.SPLIT_OVERRIDES` | Factor 1/15 on ECR@2014-06-20; the bar's return is about −8.7% (ECR 1.17, MR 16.02). |
| 277 CIK corrections: 264 existing ids, 5 ids the re-cut creates, then (top-2000 extension) 4 right CIKs that failed the name check (REAL, SONE, TSYS, WHI), ANR and SDRL@2010-04-15, ECR@2014-06-20 and SDRL@2022-10-14 | `clean/cik_overrides.py` | Applied in `identity.build_master` and `sec.ciks.build`. Fixes AET, ALXN, MACR and TRA, among others. Review: `cik_review.csv` and `cik_review_top2000.csv`. |
| 10 rejected (security, CIK) pairs, mostly a SPAC that held the ticker before the line's own | `cik_overrides.CIK_REJECTS` | Dropped in `sec.ciks.build`, on the listed id and the ids the re-cut makes of it. |
| Dated CIKs: ANR (old Alpha to 2009-07-30, Foundation Coal renamed Alpha after), SDRL@2010-04-15 (old Seadrill to 2018-07-01, new after) | `cik_overrides.DATED_CIKS` | `security_ciks` gets a `dated` column; those rows replace the security's others, and `for_ids` keeps their windows exactly. |
| One owner CIK per accession, every (accession, CIK) pair kept | `sec/filings.py` | `filings.parquet` stays one row per accession, now under its owner (our master CIK, our CIK, the accession prefix, the lowest CIK) with `n_ciks`; `filing_ciks.parquet` holds every pair. Lookups by CIK (announcements, events, 8-K and overnight targets, delistings, Benzinga audit) use both. 16,399 shared accessions had gone to an arbitrary CIK (Southern Co's earnings releases to Alabama Power). Text targets take the owner too. |
| Closed-end funds out of the universe | `universe.FUND_NAME` | New reason `fund`: 43 former member securities (2,057 member-months, up to 37 a month), PSY among them. Massive types them CS. |
| Name matcher: no prefix match on an ambiguous one-word head | `alt/sponsors.py` | FDA, trials and patents: 3,018 of about 2.21M mapped rows drop (RUBICON RESEARCH, Magenta Medical, Mueller International and the like). |
| Intraday downloaders keep finished sessions whose scope hash alone changed | `intraday/trades.py`, `intraday/flat.py` | See the step 2 warning. |
| 83 delisting stops reviewed: 2 performance, 3 forced_stable, 77 stay at 0, 1 inconclusive | `clean/delistings.py` `DELISTING_OVERRIDES` | Applied after `classify` and `by_name`. The 2 performance stops are CAGC and WATG at −55%. MERQ, AH and HGR (forced off for missed filings at a stable price, traded OTC) are `forced_stable` at 0 (user, 2026-12-17). |
| UCO@2004-01-02, 2015-11-04: Exterran Corp spinoff | `prices.MANUAL_FACTORS` | The return on that bar goes from −45.4% to about −12.0%. |
| TIWI, 2005-09-06 and 2005-09-19: CAD returns of capital | `prices.UNVALUED_ACTIONS` | `ret` becomes null on both bars. |
| TMST in January 2016, and AROC in March 2020 | `data_fixes/split_review.csv` | Both are real moves. No change. |

Hand-list rows keyed to an id from before a re-cut follow the bar to its new security (`identity.resolve_ids`): the Liberty Capital split (`UNVALUED_ACTIONS`, L@2004-01-02, 2008-03-04) moves to LCAPA@2006-05-10, and the Envision factor (`MANUAL_FACTORS`, ASCA@2004-01-02, 2016-12-02) moves to EVHC@2013-08-14.

## 0. Before starting

- Wait until the tick-trade download, the SEC fetch and every running alpha evaluation have finished. Every step below changes data their caches depend on.
- The identity and prices builds load all grouped daily bars (about 50 million rows). Run them alone, with no other heavy job alongside.
- Keep copies of the current map: `data/clean/ticker_map.parquet` to `data/clean/ticker_map_before_recut.parquet`, and `security_master.parquet` to `security_master_before_recut.parquet`. Step 2 needs the old map to re-key caches, and the copies let you compare.

## 1. Identity

```
uv run veyra build identity
```

Check:
- The log shows no `identity: breaks without a bar` and no `manual links without matching segments`.
- `identity.recut(identity.load_ticker_map()).height == 84`: every break bar now belongs to another security than the one listed.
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

Warning: the tick-trade and minute flat-file downloaders record a scope hash per session (trades) or month (flat) in `_manifest.parquet`. The hash covers every (ticker, security_id) window in scope, so the re-cut and the new universe change it for nearly every past session. Both downloaders now keep a finished session or month whose hash alone changed, and report it as `scope_changed_kept`. They re-fetch only for a new feature version, a month that gained sessions, an error, a missing file, or when run with `--refetch-changed-scope` (`refetch_changed_scope=True`); for trades that flag re-downloads terabytes, so re-key the existing parts with `identity.remap_ids` as above instead. Past sessions are not re-fetched for securities that newly entered scope: treat a non-zero `scope_changed_kept` as a coverage note, not an error. The quote downloader (`intraday/quotes.py`) has the same per-session check without the guard: don't run it over past years after the rebuild.

## 3. Prices

```
uv run veyra build prices
```

Check the stats:
- `identity_breaks_recut` is 84, and the `identity_breaks` flag count is 0. Each break bar is now a first bar, whose `ret` is null anyway.
- Every `*_without_bar` is 0: `split_overrides`, `manual_factors`, `unvalued_actions` and `identity_breaks`.
- UCO@2004-01-02 on 2015-11-04 has `ret` of about −0.120.
- TIWI@2004-01-02 has a null `ret` on 2005-09-06 and 2005-09-19.
- ECR@2014-06-20 has `ret` of about −0.087 on 2019-03-01.

## 4. Universe

```
uv run veyra universe --size 2000 --check
```

The universe takes returns, types and names from the rebuilt clean layer, so it picks up the new ids with no code change. A new id needs 240 of its last 252 bars before it can be a member. A spinoff or new company that was cut off therefore joins about a year after its first bar, the same as any new listing. The old line leaves the universe at its last bar.

Compare with the old universe: membership changes only around the re-cut securities, the corrected returns and the closed-end funds (reason `fund`: about 43 securities that were members, such as PSY, HYV, the Calamos and Nuveen funds, leave; their places go to the next eligible stocks).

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
  - REAL@2019-06-28, SONE, TSYS and WHI (2004-01-02) have their master CIK; the log's "rejected by hand" count is the `CIK_REJECTS` pairs present (up to 10), and none of them is in the file (for example GSAH@2018-07-30 has no 0001674101).
- Check `filings.parquet`: one row per `accn`; Southern Co's 8-Ks reporting item 2.02 sit under 0000092122, not Alabama Power's 0000003153; `filing_ciks.parquet` lists both.
- Text: refresh the targets so each accession is under its owner CIK, then rebuild the sections: `text.targets(refresh=True)` (reads the cached submissions pages; it fetches only pages that are missing) and `text.build(rebuild=True)`, then the features. The raw filings need no new download. Refresh the cached 8-K targets the same way (`eightk.targets(refresh=True)`, and `r2_overnight.targets/late_targets(refresh=True)`).
- Rebuild every other SEC table keyed by security_id from what is on disk: `sec fundamentals-ext`, `sec insider --build-only`, `sec 13f --build-only`, `sec fsds --build-only`, `sec stakes --build-only`, `sec nport --build-only`, `sec 13f-text --build-only`, `sec events --build-only` and `sec text`. Or re-key them with `identity.remap_ids` where the build would fetch.

## 6. Delistings

```
uv run veyra build delistings
```

This needs the universe (step 4) and `security_ciks` (step 5).

Check:
- `reviewed` is 83 and `reviewed_not_found` is 0. A not-found row means that stop moved; look it up in the log.
- `performance` is the 11 found by the rules plus the 2 reviewed (CAGC, WATG); `forced_stable` is 3 (MERQ, AH, HGR).
- New stops appear: the old lines cut off by the re-cut. These include O'Charley's (CHUX, 2012-05-09), MBNA (KRB, 2005-12-30), Mellon (MEL, 2007-06-29), the old Jefferies (2013), and the old parent lines of the 29 spinoff and takeover breaks. Most will classify as `merger`. Review the new `unclassified` ones and add them to `DELISTING_OVERRIDES`.

## 7. Other security-keyed tables

Rebuild these, or re-key them with `identity.remap_ids`, before using them:
- links (`veyra links`)
- news (Massive and Benzinga)
- Benzinga earnings
- FINRA (`veyra shorts build`)
- alt data: health, gov, wikipedia, congress (health and patents pick up the stricter name matcher: about 3,000 fewer mapped rows)
- intraday event tables and features
- the dashboard catalog

Any research cache keyed by security_id or built on the old universe is stale.

## 8. Panel and alphas (decision 12)

- Rebuild the research panel with the decision 12 code: start January 2008 for `ex`, float32 fields, and the 4-year lookback cap.
- `research/panel.py` reads `delistings.load()` and the `identity_break` flags from the bars. After the re-cut no bar is flagged; the old lines simply stop, and the delisting return is booked on their first missing session.
- Re-run the pilot and the dozen alphas that decision 12 names for the float32 comparison. Expect small changes from the corrected data itself, separate from precision: the re-cut securities, the 5 performance stops, the UCO and TIWI bars, and fundamentals under corrected CIKs.

## Not applied yet (coordinator handles during the rebuild)

- ANR, SDRL and ECR→MR, listed here before, are now applied (see the table).
- Possible identity errors seen in the CIK review, not re-cut: CBLpC@2004-01-02 runs from CBL's preferred into NavSight's warrants and Spire Global (2020-11-03); KGS@2007-08-07 joins Quicksilver Gas Services (2007-2010) to Kodiak Gas Services (2023); MOTV@2004-06-25 joins Motive Inc (2004-05) to Motive Capital Corp (2020); GSAH, EAGL, FMCI, HCACU, LCA and CLAC each join two SPACs that used one ticker. Their wrong CIKs are rejected; the price lines are untouched.
