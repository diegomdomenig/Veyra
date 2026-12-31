# Round 2: decisions before implementation

Settled with the owner after the ideation round (2026-12-16). Implementing agents follow these; they override the cards, briefs and catalogues where they differ.

## 1. Timing: the 15:30 snapshot

- A score for session *t* is computed at 15:30 ET (12:30 on early closes) and filled at the close of *t*.
- Day *t* is cut at 15:30: open, high, low, volume and VWAP over 09:30-15:30, the last trade before 15:30 as the price, and the return so far (close of *t*−1 to 15:30). The open of *t* and the overnight return into it are usable.
- The minute bars are the canonical source (they cover the top 2,000 in every year); the tick-trade features only check them. These are built directly from the minute bars, never by subtracting from the daily bar: daily volume covers the calendar day including extended hours and is about 17% above the sum of the minute bars (mostly the NYSE closing auction, which is in the daily bar but in no minute bar), so the two definitions don't mix.
- Compare like with like: day *t*'s partial-session numbers against the same 09:30-15:30 window on earlier days, not against full-day bars. About 77% of regular-session minute volume trades by 15:30.
- Sessions before *t* keep their full daily bars.
- Events (news, filings and so on) count if public by 15:30 of *t*.
- Anything needing data after 15:30 (closing auction, other instruments' closes) is used one session later.
- A stock with no trade by 15:30 has no snapshot that day.
- Enforced by a look-ahead test: changing day *t*'s close or full-day bar must not change the score for *t*.

## 2. Benzinga consensus

- Not point-in-time. Records edited more than two years after the release disagree with SEC first-reported EPS far more often (8-17% vs about 27% from 2015 on), and show about 4 points more exact meets and fewer beats within the same year. Edits rewrote values; we can't tell whether the consensus, the actual or both changed.
- Consensus surprise stays, but every consensus-based alpha must also hold on records last edited within 30 days of the release, and on 2019-2023 alone. If the edge comes mostly from late-edited records, it is treated as look-ahead and dropped.
- Don't filter the live signal on `updated_after_days`: it is known only today. Use it for diagnosis only.
- Pair every consensus surprise with a consensus-free one: the seasonal change from SEC first-reported numbers, and the announcement-day reaction.

## 3. Filing text for ranks 1001-2000

- Text was fetched only for companies ever in the old top 1,000, so the lower half is a biased sample until the SEC extension is complete.
- No text alpha is tested before the extension finishes. Before testing, verify that text exists for every company ever in the top 2,000, including delisted ones.

## 4. Clinical-trial look-ahead

- Stop and completion dates and collaborator lists are today's records, not point-in-time. Drop ideas that rest on them.
- Keep only trial ideas built on fields that don't change after the fact: the registration (first-posting) date, phase, and the results-posting date. Sponsor names only where the company-name aliases date the ownership (a trial of a firm acquired later must not be credited to the acquirer before the deal).
- Don't use enrollment or start date: for finished trials the record holds the actual enrollment and the actual start, not what was registered.
- Point-in-time history (ClinicalTrials.gov change records) may be pulled later if trial ideas look promising under these rules.

## 5. Evaluation: two neutralisations

- Every alpha is evaluated twice: the default (industry plus beta, volatility and size) and industry only.
- Alphas whose thesis is itself a style (risk-premium type: low volatility, low beta, idiosyncratic volatility and the like) are judged on the industry-only version. All others are judged on the default, with industry-only shown beside it.
- A much higher industry-only result means the edge is a style exposure.
- When a stock leaves the universe at the monthly rebalance, its score is blank and the position closes.

## 6. Data to rebuild or add (after the current downloads)

- Rebuild through 2023: analyst actions (now also keeping the rating level: buy, hold, sell), the intraday-derived event tables, the Benzinga earnings table (8-K release times for the new names), the company-link graphs and the old caches.
- Segments and share classes for the top 2,000 come with the SEC extension.
- Re-pull government contracts for 2022-2023.
- Index membership: the S&P 500 change events (from 2005) and their point-in-time membership estimate, and the Russell reconstitution dates, already exist; they go on the cards. Russell 1000/2000 membership is estimated from our own market-cap ranking on each year's rank day (`rank_day` in `events_russell.parquet`; late April to mid-May in most years, not the end of May as first written).
- A new intraday data card covers the minute bars, the trade features and the 15:30 snapshot fields of decision 1.
- Card and brief corrections raised by the ideation agents are made now.

## 7. Naming

- Each new alpha is named `r2_<id>_<name>` from its catalogue entry, ID lower-cased: `r2_xs1_rev_quiet_union`. Grid variants keep the usual suffix: `r2_xs1_rev_quiet_union__w5`.
- Conditioners are named the same way and kept in a separate list (inputs for the later model, not alphas to trade). Where a catalogue's conditioner IDs lack the file's prefix, add it: `C1` in px_momentum becomes `r2_pmc1_<name>`, `K1` in fu_structure becomes `r2_fsk1_<name>`, `CN1` in filings_text becomes `r2_ftcn1_<name>`.
- The catalogues keep their IDs as written. Their conditioners are:

| Catalogue | Conditioner IDs | Count |
|---|---|---|
| alternative | ALC1-ALC24 | 24 |
| analyst_actions | ANC1-ANC17 | 17 |
| cross_source | XSC1-XSC16 | 16 |
| earnings | EAC1-EAC18 | 18 |
| filings_events | FLC1-FLC16 | 16 |
| filings_text | CN1-CN16 | 16 |
| fu_changes | FCc1-FCc15 | 15 |
| fu_levels | FQC1-FQC18 | 18 |
| fu_structure | K1-K16 (table) | 16 |
| insider_trades | INC1-INC16 | 16 |
| institutional_holdings | OWC1-OWC16 | 16 |
| links_comovement | LCc1-LCc18 | 18 |
| links_economic | LE81-LE93 (numbered like theses) | 13 |
| macro_etf | MAC1-MAC22 | 22 |
| news | NWC1-NWC18 | 18 |
| px_momentum | C1-C25 | 25 |
| px_risk | PRC1-PRC20 | 20 |
| px_short | PSC1-PSC17 | 17 |
| px_stat_arb | PA83-PA98 (numbered like theses) | 16 |
| short_selling | SHC1-SHC18 | 18 |
| **Total** | | **355** |

## 8. Lobbying amounts (fixed in b3eae01)

- `lobbying.quarterly()` no longer adds a client's in-house expense report to its outside firms' income reports: the in-house figure already includes those fees. `amount` is the larger of the two, and both parts are kept (`inhouse_amount`, `outside_amount`).
- The old sum overstated the 2012-2023 total by 27%, and by a median 36% where both kinds of report exist. No alpha used it.

## 9. Implementation windows and process (2026-12-16)

- Agents explore on **2012-2021** (window `ex`) and check the expressions they pick on **2022-2023** (window `cf`). Every `cf` evaluation is recorded in the registry (`summary_cf.parquet`): that file is the log of confirmation views. `is` (2012-2023) stays available. 2024+ is untouched.
- A thesis gets many distinct expressions, explored with judgement, not a fixed grid: see `implementation.md`. No thesis is dropped because one expression failed, and no alpha is dropped on a threshold; the user judges.
- Pilot first (2026-12-16): three theses from the price catalogues, reviewed with the user before scaling up. The pilot ran before the correctness and speed audits reported back; its numbers are re-run if the audits change anything.

## 10. Returns of stocks that stop trading (2026-12-16)

- A held stock whose bars stop gets a delisting return on its first missing session instead of 0 forever.
- Mergers and acquisitions (an SEC completed-acquisition 8-K, item 2.01, on the target, or a cash or stock deal) get 0: the last close is close to the deal value.
- Performance delistings (bankruptcy, item 1.03; exchange delisting, Form 25 or item 3.01 without a merger; or a collapse before the last bar) get the standard academic estimates: about -30% for NYSE or NYSE American listings and -55% for Nasdaq.
- Unclassified stops get 0 and are listed for review.
- Amended 2026-12-17 (user agreed): a delisting filing (Form 25, 8-K item 3.01 or 1.03) counts as a performance delisting only if the price was also in distress (close under $5, or down more than 30% over 5 bars or 50% over 60). Form 25 is also filed at completed takeovers: without the condition, 60 of 64 first-build "delistings" were takeovers at stable prices. The unclassified stops are reviewed by hand, and clear failures the rule misses (such as the 2011 China reverse-merger frauds) get the performance return through a reviewed override list.
- Further 2026-12-17 (user agreed): a stock forced off its exchange for missed filings at a stable price, which went on trading over the counter (Mercury Interactive, Accretive Health, Hanger), gets 0, not the performance return: holders did not lose the money. Of the 83 reviewed stops, 2 clear frauds (China Agritech, Wonder Auto) get -55%.
- Holdout-year data corrections (user agreed 2026-12-17): identity errors found in 2024-2026 (9 unrelated companies joined by price continuity) are fixed like earlier ones. Such fixes use only the ticker map (names, CIKs, first and last bars), never returns or results, and each is logged in `docs/alpha_research/holdout_log.md`.
- Audit findings fixed overnight 2026-12-16/17 (user's go-ahead):
  - the leak-test hole through `q_1530`;
  - delisting returns;
  - corporate-action errors in clean returns;
  - style exposures delayed one session;
  - cache staleness keys;
  - the trial hash;
  - EWMA smoothing through gaps;
  - the small items.
  The pilot alphas are re-run on the fixed data afterwards.

## 11. After the pilot (2026-12-16)

- Every evaluation also reports the alpha's Sharpe after removing its exposure to momentum and short-term reversal factor returns (an extra column), so momentum-like ideas can be judged on what they add. The two headline neutralisations are unchanged.
- Harness and guide changes approved:
  - results recorded per alpha as it finishes;
  - attribution by name, side, size and year;
  - half-lives 40 and 60;
  - the gross headline taken at the best-gross half-life;
  - clearer timing, conditioning, `cf` and scratch rules in `implementation.md`;
  - each catalogue's data readiness checked before it is assigned.
- Overnight 2026-12-16/17: audit fixes, setup fixes and identical-result speed changes; then the three pilots re-run on fixed data; then more price-only theses, one or two at a time, keeping about 2 GB of memory free.

## 12. Lookback cap, panel start and precision (2026-12-17)

- No alpha looks back more than 4 years (about 1,008 sessions or 16 quarters), on any data: prices, fundamentals, filings, insiders, links. Catalogue theses written for 5 years, 60 months or 20 quarters run as 4-year, 48-month or 16-quarter versions.
- The research panel starts 4 years before the first evaluated session: January 2008 for `ex` (2012 on). Windows that start later (the holdout, walk-forward) move the start with them.
- Panel fields and the evaluator's working arrays are single precision (float32); long running sums and the neutraliser's regression stay in double precision. Before adoption, about a dozen existing alphas are re-run and their Sharpes must match the double-precision results to about 0.01.
- Purpose: an evaluation drops from 4.5-7 GB to about 2-3 GB, so about five run at once on the 32 GB machine with 2 GB kept free. The profile (2026-12-17) found the peak in computing the alpha's own score (4.3 GB for PS6), where every intermediate step is a full 5,033 x 5,166 double-precision grid.
- Built in the rebuild after the tick-trade and SEC downloads finish, together with the approved data fixes (delisting review, wrong CIKs, TMST and UCO/AROC checks, identity breaks re-cut into new ids, universe rebuilt on fixed returns).

## 13. Universe: no funds or BDCs (2026-12-17)

- The universe holds US operating common stocks only. Besides ADRs, REITs and MLPs, it excludes closed-end funds (which Massive types as common stock; 43 had been members, such as PSY) and every business development company (BDC), named "Fund" or not (user agreed 2026-12-17). REITs whose SIC code is not 6798 (such as GOV, UHT) are excluded too, as the existing no-REIT rule intends.

## 14. Judge alphas unsmoothed; smooth at the strategy level (2026-12-18)

- The alphas are features for a combined model (regression, XGBoost). Smoothing and turnover control belong to the strategy that combines them, where signals can partly cancel, not to each alpha (user, 2026-12-18).
- The evaluation headline is the gross Sharpe at h0 (unsmoothed). The main expression of a thesis is chosen on it, and its `cf` run judged on it. The best-gross half-life is reported beside it as a secondary column. This replaces "the gross headline taken at the best-gross half-life" in decision 11.
- No smoothing is added inside a score to cut turnover or to lift a slow half-life. Light smoothing that is part of the signal (an event's information horizon, supported by an event study) is allowed and explained in the report.
- The 54 theses finished before this decision were re-ranked by h0 from the stored runs, without new evaluations (`h0_review.md`). Their mains and `cf` runs stay as recorded. The user then approved one extra logged `cf` view of the 22 h0 picks that had none (same day; results in `h0_review.md`); no main was changed on it.
- Two later theses chose a main just below the top h0 score, within noise, before `cf`: PM64 (`__hiyld_w30_payers` 1.29 against `__hiyld_w30_yld` 1.32, cleaner book) and SH4 (`__s42_vwx` 1.26 against `__s126_vwx` 1.29, steadier IC and years). The user accepted both picks as recorded (2026-12-18). From then on agents pick strictly the highest styled h0 and argue for any alternative in the report.

## 15. Point-in-time fixes in the fundamentals frames (2026-12-18)

- Rule: a fundamentals quantity is dated at its own quarter's availability, and every lagged or extra input counts only if it was public by then. A row never moves later because an input is published later, and a quarter has a row only once the inputs it needs are out. Checked by building the frame on data cut at a date and comparing with the full build (0 differences required), not only by the seeded leak gate.
- `dx/_fn_data.lag_join` (e1bc5ea, user-approved): each lagged column is matched over rows where it is present, and period ends within 20 days count as one period represented by its first-published row. The 304 alphas that use it were re-run on `ex`: styled h0 gross moved by 0.002 on average, at most 0.025; no main changed.
- FC1 and FC3 (user-approved): FC1 dated standardised changes by the latest lag; FC3 dated a quarter at the release while its 10-Q lines were still missing, so the backtest kept the previous quarter's score that real time would not have (rank correlation with the real-time score 0.83-0.98). Both now follow the rule (0 truncation differences). All 90 FC1/FC3 expressions were re-run on `ex` (two moved by more than 0.1: FC1 `__seas`, FC3 `__late`); mains unchanged. FC3's main was re-run once on `cf` to replace its leaky run: 1.40 → 1.38. FC1's main and h0 pick trade identically before and after (the 60-session hold blanked the mis-dated rows); their `cf` runs stand. Details in the FC1 and FC3 reports.
- Later fundamentals theses are briefed with the rule and run the truncation check.

## 16. The owner's first check-in (2026-12-18)

After 107 theses the owner reviewed the round-2 dashboard and decided:

- **The main is chosen by judgement, not by the top Sharpe alone.** A strategy's performance will come from many uncorrelated alphas, so one alpha's Sharpe matters less than whether it is reliable, and a book of 20 names is too small a sample to trust. Breadth counts: a 0.85 book over about 500 names is preferred to a 1.0 book over 20. The agent picks the expression it judges most reliable among the strong ones, weighing styled h0 gross with breadth (names held per day), IC t-stat, year-by-year consistency and a plateau over nearby parameters, and says why in the report, naming the top-h0 expression when it differs. The main is still fixed before `cf` and never promoted after it. This replaces the strict highest-h0 rule of decision 14. The mains of the theses finished earlier stay as recorded.
- **Fewer hard-coded rules.** Agents judge each alpha on its own terms. For example, a main may be neutralised to market and style instead of industry when the idea does not live within industries (the question MA4 raised); the report says why.
- **The look-back cap is a default, not a wall.** Four years stays the default of decision 12. A thesis that needs a longer look-back may take it: its score is missing (NaN) until the full window exists, never computed on a shortened window or back-filled, so the start of `ex` is blank for it. The panel still starts in January 2008. Such alphas are listed with their reason in the exceptions of `tests/test_alpha_lookback_static.py`.
- **Recently listed stocks:** the universe keeps its rule of about a year of trading history for now (FL78's question); to revisit later.
- **Left for the end of the wave, when every thesis has run:** which alphas to keep or drop (including the 15:30 reversal alphas that fell on `cf`), the hindsight risk of AL32's 2026 alias table, adding old or control alphas (`dx_weekday_seasonality`, the SH26 control and SH9, OW80 `__conc_ctrl`, FQ46 `__xbp_init`), and the two EA24 diagnostics that read the future (they stay registered and flagged).
- **Approved small fixes:** the TCF / Chemical Financial identity break, with a scan for other merger ticker takeovers; the one-session lag of the MA26 / MA31 regime splits; a pre-rule placebo for PS45 on 2008-2010; AL1's FDA sponsor mapping and the point-in-time status of its rejection letters.
## 17. Strategies, windows and robust settings (2026-12-19)

The owner's decisions on 2026-12-19, after the first wave:
- **What a strategy is.** A strategy is a model that takes a set of alphas as features and gives one forecast per stock, which is then mapped to positions. The model may be a linear combination, a tree model (XGBoost or LightGBM) or, later, a neural network. Strategy work now gets real emphasis alongside alpha work.
- **Windows from now on.**
  - 2012-2023 is all in-sample and is used for alpha research. The old `cf` window (2022-2023) becomes part of it.
  - 2024-2026 is the holdout **for strategies only**. It is never looked at for a single alpha, only for a group of alphas inside a strategy (for example 10, 20 or 35).
  - Every look at it is logged and counted.
  - Each strategy's choices are frozen before it is opened: features, target, model, settings and the mapping to positions.
  - 2024-26 was seen once at strategy level by the old top-1000 run (see the holdout log).
- **Settings are chosen for robustness, not the in-sample peak.**
  - Search the settings in-sample with walk-forward validation (a grid or similar).
  - Prefer a region where nudging any setting up or down changes performance little, over a sharp best point.
  - No hard-coded selection rule: either the results go to the owner, who chooses, or the agent judges from all the evidence and says why.
- **Strategy 1** (deleted on 2026-12-31, git tag `daily-alphas-final`) is a pipeline test on the owner's 35 alphas at a $10M fund size. It is not for trading.
- **Strategy 1 plan (owner, 2026-12-19, before the overnight run).**
  - **One look at 2024-26, covering three strategies.** The coordinator picks every setting from the 2012-2023 walk-forward and writes it down. Then 2024-26 is opened once for three frozen strategies on the same alphas: XGBoost (with LightGBM alongside), an equal-weight average and a linear combination. No tuning after the look.
  - **Coverage check first.** An alpha whose 2024-26 coverage breaks down is dropped from all three strategies before the look. Coverage means names per month only; no returns are read.
  - **Costs: a rough estimate is fine** and not the focus. No threshold-list names on the short side, and a higher borrow charge where short interest is high.
  - **Smoothing levels are compared** for their effect on costs.
  - **Correctness over speed.** It need not finish overnight: stop before the holdout rather than open it on an unchecked build.
