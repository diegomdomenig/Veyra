# Rebuild runbook: the approved data fixes of 2026-12-17

The fixes are in code (branch `worktree-agent-a32989ae5044f8b7b`). Nothing under `data/` has been rebuilt yet. This is the order to rebuild in, and what to check after each step. The panel changes of decision 12 (panel from January 2008, float32 arrays, 4-year lookback cap) are being made by another agent in `research/panel.py` and the evaluator. Merge that work before step 8.

## What changes

| Fix | Where | Effect on rebuild |
|---|---|---|
| 75 identity breaks re-cut into new security ids: the 29 found on 2026-12-16, 45 false price-continuity links and the old Jefferies line | `clean/identity.py` `IDENTITY_BREAKS` | Each break bar starts a new security `ticker@date`. That security has no predecessor, and the old line gets no successor. The old company stops at its last bar. |
| 3 manual links: TSAI→ACIW, LUK→JEF, QSII→NXGN | `identity.MANUAL_LINKS` | Renames the linker missed. LUK no longer runs into Perspecta's when-issued line. |
| 269 CIK corrections: 264 existing ids, plus 5 ids the re-cut creates | `clean/cik_overrides.py` | Applied in `identity.build_master` and `sec.ciks.build`. Fixes AET, ALXN, MACR and TRA, among others. |
| 83 delisting stops reviewed: 5 performance, 77 stay at 0, 1 inconclusive | `clean/delistings.py` `DELISTING_OVERRIDES` | Applied after `classify` and `by_name`. The 5 performance stops are CAGC, WATG and MERQ at −55%, and AH and HGR at −30%. |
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
- `identity.recut(identity.load_ticker_map()).height == 75`: every break bar now belongs to another security than the one listed.
- New ids exist, for example: `WAGE@2012-05-10`, `CBS@2006-01-03`, `ENR@2015-07-01`, `MSG@2015-10-01`, `AMV@2022-09-27` and `SDRL@2022-10-14`.
- `LUK@2004-01-02` contains JEF from 2018-05-24, `TSAI@2004-01-02` contains ACIW, and `QSII@2004-01-02` contains NXGN.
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

Warning: the tick-trade and minute downloaders record a scope hash per session in `_manifest.parquet`. The hash covers every (ticker, security_id) pair in scope that day. After the re-cut and the new universe, any session whose scope changed looks unfinished. A later `veyra intraday trades` or `flat download` run over past years would then download it again, and for trades that is terabytes. Before such a run, either rewrite the manifest specs with the new plan for every session whose set of tickers is unchanged (only the ids changed, and the features are per ticker and day), or limit the run to new sessions.

## 3. Prices

```
uv run veyra build prices
```

Check the stats:
- `identity_breaks_recut` is 75, and the `identity_breaks` flag count is 0. Each break bar is now a first bar, whose `ret` is null anyway.
- Every `*_without_bar` is 0: `split_overrides`, `manual_factors`, `unvalued_actions` and `identity_breaks`.
- UCO@2004-01-02 on 2015-11-04 has `ret` of about −0.120.
- TIWI@2004-01-02 has a null `ret` on 2005-09-06 and 2005-09-19.

## 4. Universe

```
uv run veyra universe --size 2000 --check
```

The universe takes returns, types and names from the rebuilt clean layer, so it picks up the new ids with no code change. A new id needs 240 of its last 252 bars before it can be a member. A spinoff or new company that was cut off therefore joins about a year after its first bar, the same as any new listing. The old line leaves the universe at its last bar.

Compare with the old universe: membership changes only around the re-cut securities and the corrected returns.

## 5. SEC: CIKs, fundamentals and the other SEC tables

```
uv run veyra sec facts      # sec.ciks.build, then company facts and filing lists
uv run veyra sec build
```

- `sec.ciks.build` checks EDGAR names for every candidate CIK. For CIKs not in `data/raw/sec/submissions`, it fetches them, which is a network call. The same goes for `facts.download` with CIKs that are new after the corrections.
- CIKs set by hand in `cik_overrides` skip the name check.
- Check `security_ciks.parquet`:
  - ALXN@2004-01-02 has master CIK 0000899866 and no Vanda row.
  - CHUX@2004-01-02 has 0000864233.
  - WAGE@2012-05-10 has 0001158863.
- Rebuild every other SEC table keyed by security_id from what is on disk: `sec fundamentals-ext`, `sec insider --build-only`, `sec 13f --build-only`, `sec fsds --build-only`, `sec stakes --build-only`, `sec nport --build-only`, `sec 13f-text --build-only`, `sec events --build-only` and `sec text`. Or re-key them with `identity.remap_ids` where the build would fetch.

## 6. Delistings

```
uv run veyra build delistings
```

This needs the universe (step 4) and `security_ciks` (step 5).

Check:
- `reviewed` is 83 and `reviewed_not_found` is 0. A not-found row means that stop moved; look it up in the log.
- `performance` is the 11 found by the rules plus the 5 reviewed (CAGC, WATG, MERQ, AH and HGR).
- New stops appear: the old lines cut off by the re-cut. These include O'Charley's (CHUX, 2012-05-09), MBNA (KRB, 2005-12-30), Mellon (MEL, 2007-06-29), the old Jefferies (2013), and the old parent lines of the 29 spinoff and takeover breaks. Most will classify as `merger`. Review the new `unclassified` ones and add them to `DELISTING_OVERRIDES`.

## 7. Other security-keyed tables

Rebuild these, or re-key them with `identity.remap_ids`, before using them:
- links (`veyra links`)
- news (Massive and Benzinga)
- Benzinga earnings
- FINRA (`veyra shorts build`)
- alt data: health, gov, wikipedia, congress
- intraday event tables and features
- the dashboard catalog

Any research cache keyed by security_id or built on the old universe is stale.

## 8. Panel and alphas (decision 12)

- Rebuild the research panel with the decision 12 code: start January 2008 for `ex`, float32 fields, and the 4-year lookback cap.
- `research/panel.py` reads `delistings.load()` and the `identity_break` flags from the bars. After the re-cut no bar is flagged; the old lines simply stop, and the delisting return is booked on their first missing session.
- Re-run the pilot and the dozen alphas that decision 12 names for the float32 comparison. Expect small changes from the corrected data itself, separate from precision: the re-cut securities, the 5 performance stops, the UCO and TIWI bars, and fundamentals under corrected CIKs.

## Not applied, pending a decision

- 9 false price-continuity links in 2024-2026 (the holdout) are listed in `data_fixes/identity_review.csv` but not applied: OSG→SUNS, YMAB→CHOW, RMAX→ADBT, MHN→ADAC, MUI→TIC, EGF→SVCC, ESMT→AVBP, HRT→ALMS and DNMR→ONEG. Each is one more line in `IDENTITY_BREAKS` once approved. The well-formedness test caps break dates at 2023-12-31 and would need widening.
- ANR@2005-02-15 and SDRL@2010-04-15 each had two issuer CIKs over their life, and a single master CIK cannot express both. They are left as they are (`cik_review.csv`).
- Eclipse Resources (ECR) became Montage Resources (MR) on 2019-03-01 with a 1-for-15 reverse split. The re-cut makes MR a new id. A manual ECR→MR link would need the split factor checked first.
