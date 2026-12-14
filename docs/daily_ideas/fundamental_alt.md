# Daily alpha ideas: fundamentals, filings, text, events and alternative data

*Ideation only (2026-12-13). Nothing here was implemented or backtested, and no data after 2019-12-31 was read. Local feasibility checks were limited to schemas, tag coverage and event counts for dates up to 2019.*

## 1. Preface

**Approach.** I read the data inventory, the idea catalogue (`docs/research_ideas.md`), the alpha library and the intraday event reports, then checked what each local dataset can support (schemas, XBRL tag coverage in raw company facts, EDGAR form counts, Form 4 transaction codes, Jev caches). Three literature sweeps ran in parallel (filings and text; insiders, payout and events; fundamentals and alternative data). Their web-search budget ran out part-way, so every citation below carries a tag:

- **[V]** abstract or journal record checked in this session's sweep;
- **[S]** number taken from a secondary summary;
- **[M]** cited from memory, not checked this session: verify before relying on it;
- **[L]** a local in-sample result from `reports/` (2012-2019);
- **[C]** my own conjecture.

**Where the existing library is thin.** The daily library has 13 own-name fundamental and event alphas (`value_composite`, `ebit_ev`, `gross_prof`, `cash_prof`, `accruals`, `asset_growth`, `net_issuance`, `sue`, `sue_rev`, `roe`, `droa`, `ea_return`, `div_month`) and a large relationship set (`rx_*`) that propagates *peers'* returns, earnings news, guidance and analyst actions. It has **no own-name alpha** built on insider trades, filing text, 8-K items, filing timing, analyst actions, LLM news scores, Wikipedia, FDA and trials, patents or government contracts, although every one of those datasets is on disk. That gap is the main opportunity.

**What the in-sample numbers already say** (gross Sharpe, unsmoothed, 2012-2019):
- Cash-flow information is prized: `cash_prof` 1.07, `accruals` 0.91, against `roe` 0.08 and `gross_prof` 0.56.
- Classic value and investment had the wrong sign in this window: `value_composite` -0.12, `asset_growth` -0.14 (IC negative).
- Announcement-time information beats filing-time information: `ea_return` 0.74 and `sue_rev` 0.63, against `sue` 0.24, which is dated from the 10-Q.
- The predicted dividend month does not pay (`div_month` -0.26).

So I lean toward (a) cash and quality signals with a specific accounting mechanism, (b) event-dated signals taken from the announcement, not the periodic filing, and (c) decompositions that explain why a classic factor failed (acquired against organic growth, cash-backed against accrual-backed surprise).

**Most promising themes.**
1. **Events where EDGAR is the only channel.** The intraday round found that Form 4 purchases have no pre-acceptance move and still earn 62 bp to d+3, all of it outside the top 100 names [L]. Slow daily cousins (insider drift, routine-seller silence, option exercise-and-hold, 10-Q-only cash-flow news, changes to prior-period numbers) share that property: nobody issues a press release.
2. **Earnings information the library does not yet use:** consensus surprise from the announcement date, the gap between street and GAAP EPS, earnings seasonality, the split of the reaction into its headline and "informed" parts, and reporting lags.
3. **LLM materiality as a conditioner of reversal.** The library's best gross numbers are short-horizon peer-spread reversals. The intraday round showed that a no-news filter built from Jev and 8-Ks lifts the fade from 34.1 to 35.7 bp at a higher t [L]. Jev scores for 2012-2021 already exist, so the daily version costs nothing.
4. **Geography and currency exposure from segment notes.** Sales-weighted foreign market and currency moves are slow, low-turnover, updated daily, and unrelated to everything in the library.
5. **Capital-structure calendars:** cash runway and shelf status that predict offerings, at-the-market programmes as a supply overhang, conditional buybacks, dividend-raise misses.
6. **Quiet disclosures in alternative data:** trial terminations with no press release, overdue trial results, federal obligations for contractors, patent grants with low attention.

**Honest priors.** Most accounting anomalies are weak in a top-1000 universe and several decayed after publication (Dorey et al. 2017 for the Abarbanell-Bushee signals [V]; Fu & Huang 2016 for unconditional buyback and SEO drift [V]; Boehme & Sorescu 2002 for value-weighted dividend initiations [V]; informal large-cap replications of full-document Lazy Prices [S]). I mark those plainly and prefer conditional or less-explored versions. Many events are sparse: they are small sleeves that earn their place by being orthogonal, as in the intraday round. Following the project's rule, no idea is dropped for cost; the lever is noted.

**Timing convention.** "Known" follows the project rule: usable at the close of session t if public before 15:30 ET that day (filings by acceptance time, FINRA and Wikipedia the next session, and so on).

**Count.** 130 ideas in 14 themes (EA 17, AN 4, NW 9, TX 14, FB 8, IN 13, CA 14, EV 10, FN 16, SG 4, AT 4, HC 8, PT 4, GV 5), plus 25 interactions (section 4), 23 LLM features (section 5), a data wish list (section 6) and a list of ideas considered and set aside (section 7). IDs carry a theme prefix (EA, AN, NW, TX, FB, IN, CA, EV, FN, SG, AT, HC, PT, GV) so they do not collide with the A-J catalogue.

## 2. Top 25

Ranked by overall preference: conviction first, then moved up or down for novelty against the library and for how ready the data is, so the conviction column is not strictly descending. Horizon is the expected holding period of the signal.

| # | id | name | thesis in one line | data | horizon | novelty | conv. |
|---|---|---|---|---|---|---|---|
| 1 | IN1 | `insider_buy_drift` | Filtered open-market purchases keep drifting for days to weeks after the Form 4; EDGAR is the only channel | `insider_trades` | 3-40 d | med | 5 |
| 2 | EA13 | `nongaap_gap` | Recurring "one-off" exclusions (street EPS minus GAAP EPS) predict lower cash flows and returns | Benzinga earnings + SEC EPS | 1-6 m | high | 4 |
| 3 | EA1 | `ea_cons_surprise` | Consensus-based EPS and revenue surprise dated from the announcement, not the 10-Q | Benzinga earnings | 1-60 d | low-med | 4 |
| 4 | NW2 | `jev_mat_reversal` | Fade moves with no material news, follow moves that an LLM calls material | Jev scores + returns | 1-5 d | med | 4 |
| 5 | FB1 | `filing_lag_chg` | Filing later than your own habit signals trouble; filing earlier signals a clean quarter | `filings` timestamps | 1-3 m | high | 4 |
| 6 | EA4 | `ea_seasonality` | Investors are surprised by the quarter that is seasonally large every year | fundamentals + 8-K dates | 1 m window | high | 4 |
| 7 | NW1 | `jev_news_drift` | Daily aggregate of LLM direction times materiality drifts, mostly on the short side | Jev scores | 1-5 d | med | 4 |
| 8 | SG1 | `geo_segment_mom` | Foreign market returns weighted by geographic sales reach the stock with a lag | `segments` + country ETFs | 1-3 m | high | 3.5 |
| 9 | SG2 | `fx_sales_shock` | Sales-weighted currency moves predict revenue surprises and drift for months | `segments` + FRED FX | 1-6 m | high | 3.5 |
| 10 | AN1 | `analyst_down_drift` | Unprompted downgrades keep drifting; upgrades do not | Benzinga analyst channels | 1-20 d | med | 4 |
| 11 | TX1 | `rf_change` | Risk-factor edits (10-K Item 1A, non-boilerplate 10-Q updates) are the live part of Lazy Prices | text `features` | 1-6 m | med | 3.5 |
| 12 | EA15 | `cfo_surprise_10q` | The cash-flow statement arrives with the 10-Q; cash-backed surprises drift, accrual-backed ones fade | fundamentals | 1-3 m | med-high | 3.5 |
| 13 | IN3 | `insider_silence` | A routine seller who stops selling is the signal | `insider_trades` | 1-3 m | high | 3.5 |
| 14 | IN5 | `insider_trait` | Follow insiders whose past pre-earnings trades were profitable; works value-weighted and on the short side | `insider_trades` + 8-K dates | 1-3 m | high | 3.5 |
| 15 | CA9 | `runway_offering_risk` | Short cash runway plus a live shelf predicts an offering; the dilution is not priced until launch | raw company facts + `events` | 1-3 m | high | 3.5 |
| 16 | TX7 | `pr_moving_targets` | Metrics that vanish from the earnings release were going badly | 8-K EX-99 text | 1-3 m | high | 3.5 |
| 17 | FB4 | `stealth_restatement` | Prior-period numbers quietly revised in the next filing mark weak reporting quality | `facts` (all filings of a period) | 3-12 m | high | 3 |
| 18 | FN2 | `def_rev_growth` | Growth in deferred revenue leads sales and margins; investors underreact | raw company facts | 3-6 m | high | 3.5 |
| 19 | FN4 | `tax_surprise` | Seasonally differenced tax expense carries earnings news beyond EPS | raw company facts | 1-3 m | high | 3.5 |
| 20 | EA11 | `ea_reaction_split` | The call-window and regular-session parts of the reaction predict drift; the first headline move does not | minute bars + earnings times | 2-20 d | high | 3.5 |
| 21 | TX6 | `sue_txt` | A text-based surprise from the release drifts where the numeric surprise no longer does | 8-K EX-99 text | 1-3 m | high | 3.5 |
| 22 | CA2 | `buyback_announce_cond` | Buyback drift survives only when conditioned: beaten-down, volatile, insiders buying | news + `events` + insider | 1-12 m | med | 3 |
| 23 | HC2 | `trial_quiet_termination` | Phase 2-3 terminations for efficacy or safety that never get a press release | trials `events`, `studies` | 5-40 d | high | 3 |
| 24 | FN1 | `ccc_spread` | A short cash conversion cycle earns a premium that holds in large caps | raw company facts | 6-12 m | med-high | 3.5 |
| 25 | EV1 | `gov_distress_score` | A trailing count of governance and distress filings drifts for months | `events` + Jev typed 8-Ks | 1-6 m | med-high | 3 |

## 3. Catalogue

Each entry gives: thesis and mechanism; why it should persist and the main risk; data and timing; construction and variants; horizon, turnover and capacity; overlap with the library; evidence; conviction (1-5) and novelty against the library.

---

### EA. Earnings: surprise, timing and quality

#### EA1 · `ea_cons_surprise` — consensus surprise from the announcement
- **Thesis and mechanism.** Post-earnings drift measured against analyst consensus is larger and cleaner than drift against a seasonal random walk, because consensus already contains what the time-series model treats as news. The library's `sue` is a time-series surprise dated from the 10-Q (gross 0.24), while `ea_return` and `sue_rev` show the announcement is where the information lands. The other side is investors who anchor on their prior and analysts who revise slowly.
- **Persistence and risk.** Underreaction to earnings is the oldest anomaly and large-cap drift has shrunk (Martineau 2022, in the catalogue); expect the pay-off in the first 5-10 sessions. Crowding is high.
- **Data.** `data/clean/benzinga/earnings.parquet`: `actual_eps_raw`, `estimated_eps_raw`, `actual_revenue`, `estimated_revenue`, `known_best`. Pitfalls: values were edited later, so the stored consensus is not strictly point in time; `*_raw` share basis is right in 88% of checkable cases. Cross-check `actual_eps_raw` against `sec_eps` and drop mismatches.
- **Construction.** (actual - estimate) / close before the announcement, winsorised, ranked; active from `known_best` with a linear decay over 40 sessions. *Variants:* scale by the firm's own trailing std of surprises; revenue surprise in percent; the average of EPS and revenue ranks; first 5 sessions only.
- **Horizon / turnover / capacity.** 1-60 d; about 3% a day; capacity high.
- **Overlap.** `sue`, `sue_rev`, `ea_return` (expect 0.4-0.6 correlation). Adds the consensus benchmark and the right date.
- **Evidence.** Livnat & Mendenhall (2006), "Comparing the post-earnings announcement drift for surprises calculated from analyst and time series forecasts", JAR [M]: analyst-based drift is larger. Jegadeesh & Livnat (2006) for revenue (cited in the catalogue).
- **Conviction 4; novelty low-medium** (D12 is in the catalogue, but this construction is not in the library).

#### EA2 · `ea_rev_eps_concord` — is the beat backed by revenue?
- **Thesis.** An EPS beat with a revenue beat is demand; an EPS beat with a revenue miss is cost cutting, tax or buybacks, which is less persistent. Investors price the headline EPS number first and sort out its quality over the following weeks.
- **Persistence and risk.** Simple, so probably partly priced on day 0 in large caps; the drift part should concentrate in names with few analysts.
- **Data.** As EA1. Known at `known_best`.
- **Construction.** Four cells from the signs of EPS and revenue surprise; score = +1 (both beat), -1 (both miss), small negative for an EPS beat with a revenue miss, small positive for the reverse; or the product of the two ranks added to EA1. *Variants:* use gross-margin change (EA17) in place of revenue; condition on `ea_return` having the opposite sign.
- **Horizon.** 5-60 d; turnover 3%; capacity high.
- **Overlap.** EA1, `sue_rev`. It is an interaction term, not a new information source.
- **Evidence.** Jegadeesh & Livnat (2006) report that drift is stronger when both surprises agree [M]; Ertimur, Livnat & Martikainen (2003), "Differential market reactions to revenue and expense surprises", RAST [M].
- **Conviction 3; novelty low-medium.**

#### EA3 · `ea_resid_reaction` — the reaction the numbers do not explain
- **Thesis.** The announcement return minus what the EPS and revenue surprises predict is the market's read of guidance, the call and the quality of the quarter. That residual is "soft" information, which diffuses more slowly than a headline number.
- **Persistence and risk.** The raw announcement return is known; the residual is less traded. Risk: part of the residual is liquidity noise that reverses, so it needs a volume or news filter.
- **Data.** Panel returns around `known_best`; EA1 surprises. Known at the close of the reaction session.
- **Construction.** Cross-sectional regression (rolling, past events only) of the 2-session market- and industry-relative reaction on EPS and revenue surprise ranks; hold the residual for 40 sessions. *Variants:* sign-disagreement only (beat with a negative reaction, miss with a positive one); weight by abnormal volume; drop the top 100 names.
- **Horizon.** 5-60 d; turnover 4%.
- **Overlap.** `ea_return` (parent). Adds the part orthogonal to EA1.
- **Evidence.** Brandt, Kishore, Santa-Clara & Venkatachalam (2008), "Earnings announcements are full of surprises" (working paper) [M]: the announcement-return strategy beats SUE and the two are largely independent.
- **Conviction 3.5; novelty medium.**

#### EA4 · `ea_seasonality` — surprised by the unsurprising
- **Thesis.** Some firms earn a predictably large share of annual profit in one quarter. Investors overweight the recent, seasonally low quarters when forming expectations and are positively surprised when the big quarter arrives, every year. The effect is in the announcement month of the historically largest quarter.
- **Persistence and risk.** It is a recurring expectation error with no announcement of its own; it survived value weighting in the original paper. Risk: consensus forecasts have absorbed seasonality better since publication (2017).
- **Data.** Quarterly `eps_q` or `net_income_q` in `fundamentals.parquet` (five or more years of history, so XBRL from 2009 gives usable ranks from about 2014; Massive statements can extend the look-back). Expected announcement date from last year's 8-K item 2.02 date. Known in advance.
- **Construction.** For each fiscal quarter, the average rank (1-4) of that quarter's earnings within its fiscal year over the past 5 years; long firms whose upcoming announcement is their top-ranked quarter, short those at their bottom-ranked quarter, from 10 sessions before the expected date to 2 after. *Variants:* revenue seasonality; hold the whole expected month; scale by how concentrated the seasonal pattern is.
- **Horizon.** A 10-20 session window per name per year; turnover about 5%; capacity high.
- **Overlap.** `seasonality` (return seasonality, gross 1.27) may partly be this effect; test the residual of each on the other. Also EA8.
- **Evidence.** Chang, Hartzmark, Solomon & Soltes (2017), "Being surprised by the unsurprising: earnings seasonality and stock returns", RFS [V]: 65 bp a month four-factor alpha for the top seasonality quintile against 31 bp for the bottom; value-weighted results of 55-76 bp in secondary sources [S].
- **Conviction 4; novelty high.**

#### EA5 · `fund_accel` — earnings and revenue acceleration
- **Thesis.** The change in year-on-year growth (the second derivative) predicts returns beyond the level of the surprise. Investors extrapolate growth linearly and miss turning points.
- **Persistence and risk.** Published in 2020, strongest for profitable firms with stable earnings, which suits large caps. Risk: overlaps SUE and momentum.
- **Data.** `eps_q`, `revenue_q`, `gross_profit_q` in `fundamentals.parquet`; dated from the 8-K 2.02 where the pipeline has the release figure, else the filing.
- **Construction.** [(E_q - E_q-4) - (E_q-1 - E_q-5)] / price, or the change in year-on-year revenue growth in points; rank; hold 40 sessions after the announcement. *Variants:* acceleration of gross margin; two consecutive accelerations; acceleration with the opposite sign to SUE (turning points only).
- **Horizon.** 1-3 m; turnover 3%.
- **Overlap.** `sue`, `sue_rev`, `droa`.
- **Evidence.** He & Narayanamoorthy (2020), "Earnings acceleration and stock returns", JAE [V]: about 1.8% over a one-month window in the working paper, 1972-2015.
- **Conviction 3; novelty medium.**

#### EA6 · `ea_streak` — streaks of same-sign surprises
- **Thesis.** After a run of beats, a further beat is treated as likely to reverse (gambler's fallacy), so the reaction to surprises that extend a streak is too small and the drift is larger. A first miss after a long streak is also under-reacted to, because investors read it as a blip.
- **Persistence and risk.** A behavioural conditioner on drift, not a separate source; modest.
- **Data.** EA1 surprises, eight or more quarters of history per name.
- **Construction.** EA1 surprise times (1 + streak length of the same sign, capped at 4). *Variants:* streak-break events only; streaks in revenue surprises; streaks measured on `ea_return` sign.
- **Horizon.** 5-60 d.
- **Overlap.** EA1.
- **Evidence.** Loh & Warachka (2012), "Streaks in earnings surprises and the cross-section of stock returns", Management Science [M].
- **Conviction 2.5; novelty medium.**

#### EA7 · `ea_overdue` — not reported by the usual date
- **Thesis.** Managers report good news promptly and delay bad news. A firm that has passed its habitual announcement date without an item-2.02 8-K is, on average, sitting on worse news. The equity market does not react to the delay itself until the announcement.
- **Persistence and risk.** Observable in real time but needs a per-firm calendar, which few systematic books maintain. Risk: benign delays (holiday shifts, calendar rotations); the scheduled date, once announced, is public and we do not have a point-in-time schedule history.
- **Data.** 8-K item 2.02 acceptance history in `data/clean/sec/filings.parquet` and `events.parquet`; Benzinga `date` as a cross-check (its values are edited, so use it only for past dates).
- **Construction.** Expected date = same fiscal quarter last year, aligned to the same weekday-of-month; score = -(sessions overdue), active from the expected date until the release; positive score for names that report 3 or more sessions early, held to the release. *Variants:* standardise by the firm's own date dispersion; only firms with stable past dates; carry the sign through the announcement (worse news follows).
- **Horizon.** 3-15 d before the release; turnover 6%.
- **Overlap.** None in the library. Complements FB1 (lag of the periodic filing).
- **Evidence.** Johnson & So (2018), "Time will tell: information in the timing of scheduled earnings news", JFQA [V]: later-than-expected scheduling precedes worse news and prices do not adjust until the announcement. deHaan, Shevlin & Thornock (2015), JAE [V].
- **Conviction 3; novelty medium** (E2 in the catalogue, not built).

#### EA8 · `ea_premium_pred` — announcement premium on predicted dates
- **Thesis.** Stocks earn a premium in their announcement window as compensation for scheduled information risk and from attention-driven buying. It must be traded on predicted dates only.
- **Persistence and risk.** Well documented; there are claims that the US premium has shrunk. It is a calendar risk premium, so it survives being known.
- **Data.** Expected date as in EA7. Known in advance.
- **Construction.** +1 from the close 2 sessions before the expected date to the close 1 session after, against industry non-announcers. *Variants:* weight by the historical share of annual volume in past announcement windows (Frazzini-Lamont); only firms with stable dates; exclude names flagged by EA7.
- **Horizon.** 3 sessions; turnover high (about 15%); capacity high. Lever: net it against slower earnings signals in the combiner.
- **Overlap.** EA4, `seasonality`.
- **Evidence.** Frazzini & Lamont (2007); Savor & Wilson (2016); Barber et al. (2013) (all in the catalogue, E1).
- **Conviction 3; novelty low.**

#### EA9 · `ea_winner_runup` — past winners around earnings
- **Thesis.** Stocks with the strongest 12-month returns attract attention-driven buying before their announcement and give it back afterwards.
- **Persistence and risk.** A timing overlay on momentum, which the library holds in several forms; risk is a small sample of extreme winners per day.
- **Data.** Panel returns, expected dates (EA7).
- **Construction.** For names in the top 5% of 12-month return: +1 from 5 sessions before the expected date to the last close before it, -1 for 5 sessions after the release. *Variants:* top 10%; require high Wikipedia or news attention growth (AT1); losers' mirror.
- **Horizon.** 5 d each side.
- **Overlap.** `mom_12_1` and its copies (this trades against momentum after the event), EA8.
- **Evidence.** Aboody, Lehavy & Trueman (2010), "Limited attention and the earnings announcement returns of past stock market winners", RAST [M].
- **Conviction 2.5; novelty medium.**

#### EA10 · `ea_concurrent_filing` — drift when the 10-K or 10-Q lands with the release
- **Thesis.** When the periodic report is filed the same day as the release, investors face far more information at once; the immediate reaction is muted and the drift larger. It is an attention constraint on processing.
- **Persistence and risk.** The share of concurrent filers has risen, so the sample grows over time. It conditions drift; it is not a signal alone.
- **Data.** Acceptance times of the 2.02 8-K and of the 10-Q or 10-K in `filings.parquet`.
- **Construction.** EA1 (or EA3) score times 1.5 when the periodic report is accepted within one session of the release, times 1 otherwise. *Variants:* interact with report length (`n_words` in text `features`); firms that switch to concurrent filing.
- **Horizon.** 5-60 d.
- **Overlap.** EA1, EA3.
- **Evidence.** Arif, Marshall, Schroeder & Yohn (2019), JAE [V]: concurrent releases rose from about 9% (2002) to 33% (2013), with a muted reaction and greater drift.
- **Conviction 3; novelty medium-high.**

#### EA11 · `ea_reaction_split` — which part of the reaction carries the drift
- **Thesis.** The reaction has four parts: the first after-hours move on the headline, the move during the call, the remaining overnight move to the open, and the regular session. The intraday round found that the later, better-informed parts dominate: following the post-headline path earns 31 bp on day 0, and the call window overrides the headline (52 bp) [L]. The daily question is whether those parts also predict days 1-20, as slow institutional trading would imply.
- **Persistence and risk.** Needs extended-hours bars and release times, so few daily books have it. Risk: thin extended-hours prints (the same reports show the edge vanishes with fewer than 30 pre-open trades).
- **Data.** Minute bars (`data/raw/minute`), Benzinga `time` refined by 8-K acceptance (`release_anchor` in the intraday code), tick-trade 15:30 snapshot. Known at the close of the reaction session.
- **Construction.** Split the close-to-close reaction into headline, call, overnight remainder and open-to-close; score = call + open-to-close parts (vol-scaled), held from the close of day 0. *Variants:* the sign-disagreement case (the later parts reverse the headline); open-to-close part only, which needs no extended-hours data; require an active pre-open tape.
- **Horizon.** 2-20 d; turnover 5%.
- **Overlap.** `ea_return` (the sum of the parts), `mom_id_12m` (intraday returns continue).
- **Evidence.** [L] `reports/intraday/r2_earnings.md` rows 2-3; the multi-day continuation is [C].
- **Conviction 3.5; novelty high.**

#### EA12 · `preannounce_drift` — warnings and positive pre-announcements
- **Thesis.** A pre-announcement between quarter end and the regular date is a partial disclosure. The market reaction on the day is large, but the full results still surprise in the same direction, because managers pre-announce only part of the news.
- **Persistence and risk.** Sparse (a few hundred a year in the universe). Warned firms were once thought to be over-penalised; the literature is mixed.
- **Data.** 8-K items 2.02 and 7.01 dated between the period end and the expected date (README notes the pipeline already keeps the latest release so a partial pre-announcement does not date the results); Benzinga `guidance` channel with Jev direction.
- **Construction.** Sign of the pre-announcement day's abnormal return (above 2 sigma), held to the regular announcement plus 5 sessions. *Variants:* Jev-signed guidance articles in the last 3 weeks of a quarter and the first 3 after; negative only.
- **Horizon.** 5-30 d.
- **Overlap.** NW9, `rx_event_guide_combo3_63` (peers' guidance).
- **Evidence.** Kasznik & Lev (1995), "To warn or not to warn", TAR [M]; Tucker (2007), "Is openness penalized? Stock returns around earnings warnings", TAR [M].
- **Conviction 2.5; novelty medium.**

#### EA13 · `nongaap_gap` — recurring exclusions
- **Thesis.** Street EPS excludes items that managers call non-recurring. When the gap between street and GAAP EPS is large and repeats quarter after quarter, the excluded costs are real (restructuring, stock compensation, amortisation of acquired intangibles, legal) and predict lower future cash flows. Analysts and investors price the street number.
- **Persistence and risk.** The market beats-and-misses convention is built on street EPS, so the anchoring is institutional. Risk: in 2012-2019, technology firms with heavy stock-compensation exclusions outperformed, so the signal must be industry-neutral and focused on the change and on non-SBC items.
- **Data.** `actual_eps_raw` (street) against `sec_eps` (GAAP) in `earnings.parquet`, or `eps_q` from `fundamentals.parquet`; both known at the release. Check the share basis (the `split_source` field) before differencing.
- **Construction.** Exclusion = (street - GAAP) / price, summed over the last 4 quarters; rank within industry; short high. *Variants:* count of quarters with a positive gap in the last 8; change in the gap from a year earlier; gap divided by |street EPS|; exclude financials.
- **Horizon.** 1-6 m; turnover 2%; capacity high.
- **Overlap.** `accruals`, `cash_prof` (both are quality measures; this one is from the income statement side). Expect correlation of 0.2-0.3.
- **Evidence.** Doyle, Lundholm & Soliman (2003), "The predictive value of expenses excluded from pro forma earnings", RAST [M]: each dollar excluded predicts lower future cash flow and returns over three years.
- **Conviction 4; novelty high** (the two EPS fields sit side by side in a table on disk).

#### EA14 · `penny_beat_quality` — small beats made with low-quality earnings
- **Thesis.** Firms that beat consensus by a cent or less while cutting R&D or showing high accruals have managed to the number. The short-term reward is real; over the following one to three years they underperform firms that missed narrowly with high-quality earnings.
- **Persistence and risk.** Small cells; long horizon. Risk: the classification depends on a consensus that Benzinga may have edited.
- **Data.** EA1 surprise in cents; `accruals` inputs; `rnd_q`, `sga_q` growth from `fundamentals.parquet`. Complete only at the 10-Q (accruals), so date from the filing.
- **Construction.** Among |surprise| of 1 cent or less: -1 for beats with top-tercile accruals or a year-on-year cut in R&D to sales; +1 for misses with bottom-tercile accruals and rising R&D. *Variants:* a continuous version (surprise within 2 cents times accrual rank); zero-cent beats several quarters running.
- **Horizon.** 3-12 m; turnover 1%.
- **Overlap.** `accruals`.
- **Evidence.** Bhojraj, Hribar, Picconi & McInnis (2009), "Making sense of cents: an examination of firms that marginally miss or beat analyst forecasts", JF [M].
- **Conviction 2.5; novelty high.**

#### EA15 · `cfo_surprise_10q` — the cash-flow statement arrives later
- **Thesis.** Many releases omit the cash-flow statement, so operating cash flow and accruals for the quarter become public only with the 10-Q. A surprise backed by cash persists; one backed by accruals fades. The library's results (cash profitability 1.07 and accruals 0.91 gross against 0.24 for `sue`) say the market is slow on exactly this information.
- **Persistence and risk.** The 10-Q has no headline and few readers on the day. Risk: firms that do publish cash flow in the release have no second information event; identify them from EX-99 text and treat them separately.
- **Data.** `cfo_q`, `net_income_q`, `assets` with `avail` dates in `fundamentals.parquet`. Known the session after the filing.
- **Construction.** Seasonally differenced quarterly CFO over assets, standardised by its 8-quarter std; hold 40 sessions from the filing. *Variants:* CFO surprise minus earnings surprise (the accrual surprise, negative sign); only when the sign differs from the EPS surprise; exclude releases that already had a cash-flow statement.
- **Horizon.** 1-3 m; turnover 2.5%.
- **Overlap.** `accruals`, `cash_prof` (levels; this is the quarterly innovation, dated).
- **Evidence.** Collins & Hribar (2000), "Earnings-based and accrual-based market anomalies: one effect or two?", JAE [M]; Louis, Robinson & Sbaraglia (2008) on accrual disclosure at the release [M].
- **Conviction 3.5; novelty medium-high.**

#### EA16 · `ea_nowcast_links` — predicting the surprise from linked firms that already reported
- **Thesis.** Before a firm reports, its customers, suppliers, segment pure-plays and text peers that reported earlier in the season have revealed demand and cost conditions. The `rx_event_*` alphas propagate peers' announcement returns; this one forecasts the firm's own revenue surprise from peers' *fundamental* surprises, which is a cleaner object than their returns.
- **Persistence and risk.** Read-through at the open is fast (13 bp at the auction, halving by 2019 [L]); the slower part is the accumulation over several peers and the weeks before the firm's own date.
- **Data.** EA1 revenue surprises; firm-graph edges (`customer`, `tnic3`); segment weights from `segments.parquet`. Known as each peer reports.
- **Construction.** Weighted mean of revenue surprises of linked firms that have reported this season, shrunk by coverage; active until the firm's own release, then dropped. *Variants:* customers only (their cost-of-revenue growth is the supplier's revenue); segment-weighted pure-play surprises for multi-segment firms; residualise on the firm's own return since the peers reported.
- **Horizon.** 5-25 d; turnover 4%.
- **Overlap.** `rx_event_eps_tnic3k25_42`, `rx_event_comp_news`; this is the fundamental-surprise and pre-announcement version.
- **Evidence.** Thomas & Zhang (2008) on information transfers (in the catalogue, B13); the segment-weighted nowcast is [C].
- **Conviction 3; novelty medium.**

#### EA17 · `gm_surprise` — gross-margin and cost surprise
- **Thesis.** A change in gross margin that revenue does not explain reflects pricing power or input costs, both persistent. The headline reaction keys on EPS and revenue; margin composition is digested later.
- **Persistence and risk.** Gross profit is tagged for about 60% of members; cost classifications differ by firm, so only within-firm changes are safe.
- **Data.** `gross_profit_q`, `revenue_q`, `sga_q` in `fundamentals.parquet`.
- **Construction.** Seasonal difference of gross margin (in points), standardised over 8 quarters; hold 40 sessions. *Variants:* residual of margin change on revenue surprise; operating margin excluding gross margin (SG&A leverage); margin change against the TNIC-peer mean.
- **Horizon.** 1-3 m.
- **Overlap.** `sue`, `droa`, `gross_prof` (level).
- **Evidence.** Novy-Marx (2015), fundamental momentum (in the catalogue); Abarbanell & Bushee (1998) gross-margin signal, which decayed after publication (Dorey, Kim & Shin 2017 [V]).
- **Conviction 3; novelty low-medium.**

---

### AN. Analyst actions parsed from news

The intraday round already parsed 284k single-ticker analyst headlines into broker, action and targets (`analyst_articles.parquet`, structured fields only). The library uses them only through peers (`rx_event_pt_sic_21`, `rx_event_rating_own13f_63`).

#### AN1 · `analyst_down_drift` — unprompted downgrades
- **Thesis.** A downgrade that does not follow a big price move or earnings carries the analyst's own information. Institutions that follow the broker sell over days, not minutes. Upgrades are noisier because of the incentive to be positive.
- **Persistence and risk.** On day 0 the unprompted downgrade short earns 9.4 bp (17.4 bp with an agreeing gap), while upgrades lose money in almost every slice [L]. Risk: negative in 2019 in-sample, like the J-B news book; borrow on the short side.
- **Data.** Benzinga channels `downgrades`, `upgrades`, `analyst ratings`; the parsed table from `r2_earnings`; panel returns. Known at publication (15:30 rule).
- **Construction.** -1 for each downgrade with |previous-day z| below 2 and no earnings within a session, decayed over 10 sessions; summed over brokers. *Variants:* require the day-0 return to agree; double downgrades (two brokers within 5 sessions); downgrade to sell; add upgrades with half weight to test the asymmetry.
- **Horizon.** 1-20 d; turnover 6%; capacity high.
- **Overlap.** NW1 (Jev direction on analyst articles), `rx_event_rating_own13f_63` (peers).
- **Evidence.** Womack (1996), JF (catalogue E19); [L] `reports/intraday/r2_earnings.md` rows 4 and 4'.
- **Conviction 4; novelty medium.**

#### AN2 · `pt_rev_mom` — price-target revision momentum
- **Thesis.** Target changes are serially correlated across brokers (herding and slow updating), so a cluster of cuts predicts more cuts and continued selling.
- **Persistence and risk.** Day-0 evidence is weak and mostly on the short side (10.9 bp, t 2.0 [L]). Coverage of targets in headlines is uneven by year (8,647 events in 2012, 302 in 2017), which makes the signal patchy in 2014-2017.
- **Data.** `pt_events.parquet` from the intraday cache (broker, old and new target).
- **Construction.** Mean log(new/old) over the last 21 sessions across brokers, minus the stock's own return over the same span (the innovation); rank. *Variants:* count of cuts minus raises; bottom decile only; normalise by year to absorb coverage shifts.
- **Horizon.** 5-40 d.
- **Overlap.** AN1, `mom_*` (raw target changes follow price; the innovation removes that).
- **Evidence.** Asquith, Mikhail & Au (2005), "Information content of equity analyst reports", JFE [M]; [L] I20.
- **Conviction 2.5; novelty medium.**

#### AN3 · `coverage_change` — initiations and lost coverage
- **Thesis.** New coverage widens the investor base and comes with marketing by the broker; a fall in the number of active brokers raises information asymmetry and the required return in the short run.
- **Persistence and risk.** The breadth count comes from headlines, so it measures Benzinga's coverage as well as analysts'; normalise by year and size.
- **Data.** Channel `initiation`; distinct `broker_key` per security over trailing 12 months.
- **Construction.** Change in distinct brokers over 6 months, residualised on size and on the year's average change. *Variants:* initiations with a positive rating in the last 21 sessions; first-ever initiation by a top-10 broker.
- **Horizon.** 1-3 m.
- **Overlap.** Size and liquidity styles (neutralised by default).
- **Evidence.** Irvine (2003), "The incremental impact of analyst initiation of coverage", J. Corporate Finance [M]; Kelly & Ljungqvist (2012), RFS [M], on coverage terminations.
- **Conviction 2; novelty medium.**

#### AN4 · `pt_implied_ret` — target-implied return within industry, and target dispersion
- **Thesis.** Analysts are good at ranking stocks inside their industry and poor across industries, so the consensus target over price, taken relative to industry peers, carries information. Separately, wide dispersion of targets marks disagreement, and with short-sale constraints the optimists set the price.
- **Persistence and risk.** Targets in headlines are sparse in 2014-2017; implied returns are biased upward for volatile names, hence industry- and volatility-neutral.
- **Data.** Latest target per broker (at most 12 months old) from `pt_events`; close.
- **Construction.** Median target / price - 1, demeaned within industry and regressed on volatility. Dispersion = cross-broker std of targets / price (negative sign). *Variants:* three or more brokers required; change in implied return not driven by price.
- **Horizon.** 1-3 m.
- **Overlap.** `rev_21d` (a price fall mechanically raises the implied return): residualise on 21-day return.
- **Evidence.** Da & Schaumburg (2011), "Relative valuation and analyst target price forecasts", J. Financial Markets [M]; Diether, Malloy & Scherbina (2002), JF [M].
- **Conviction 2; novelty medium.**


---

### NW. News scored by the LLM (Jev)

Jev scores exist for every Benzinga article on a universe company for 2012-2021 (direction probabilities, confidence, sentiment, surprise 0-4, materiality 0-3, category, novelty), cached under `data/research/news_jev/v1/anon`. All daily uses below are free. Article time is `published` (reliable from 2012); the 15:30 rule applies. The scores were made on anonymised text, which is the right guard against look-ahead in a large-cap universe (Glasserman & Lin 2023 [V]).

#### NW1 · `jev_news_drift` — daily direction times materiality
- **Thesis.** News is absorbed over hours to days, not minutes: analyst actions and guidance keep drifting all day in the intraday tests, and the edge grows with the holding period out to the close [L]. The other side is liquidity providers and slow institutions.
- **Persistence and risk.** The published LLM-headline drift is declining as adoption rises (Lopez-Lira & Tang, v6 2025 [V]), and the intraday books were weak in 2019. Shorts carry most of it (23.5 bp against 3.6 bp at the open [L]).
- **Data.** Jev cache; `news_tickers.parquet` for the mapping.
- **Construction.** Per name and session: sum over articles published from 15:30 of t-1 to 15:30 of t of (P(up) - P(down)) x materiality, confidence at least 0.8, earnings and price-commentary categories dropped; EWMA with a 2-session half-life. *Variants:* shorts only; overnight articles only (76% of the flow); surprise at least 3; residualise on the same-day return so the signal is the part the price has not yet done.
- **Horizon.** 1-5 d; turnover 15-20%; capacity high. Lever: use as a timing tilt on slower signals.
- **Overlap.** `rx_event_comp_news` (peers), AN1, NW9.
- **Evidence.** [L] `reports/intraday/jev_news.md` (J-A 11.9 bp, t 7.8; J-C held to the close 13.4 bp, t 5.5); Tetlock, Saar-Tsechansky & Macskassy (2008) (catalogue).
- **Conviction 4; novelty medium** (F2 in the catalogue; no daily alpha yet).

#### NW2 · `jev_mat_reversal` — fade moves without material news, follow moves with it
- **Thesis.** A large move with no material news is a liquidity shock and reverts; a move on material, novel news is information and continues. The library's reversal alphas pool the two. Article presence is a poor separator in large caps, where there is an article most days; the LLM's materiality and category do the separating.
- **Persistence and risk.** Liquidity provision is paid as long as someone demands immediacy. The intraday fade decayed in 2018-2019 (C1' at 6 and 2 bp) [L].
- **Data.** Jev cache, 8-K acceptance (`events.parquet`), panel residual returns.
- **Construction.** For |residual return| above 1.5 sigma on day t: score = -r if no article with materiality of 2 or more and no 8-K since the previous close; score = +r if a material article agrees in direction; zero otherwise. *Variants:* a continuous form, -r x (1 - 2m) with m the maximum materiality scaled to 0-1; 5-day cumulative versions; high-volatility names only (the C2' result); apply the same switch to the peer-spread signals (`rx_news_rev1`).
- **Horizon.** 1-5 d; turnover 20%+; capacity medium.
- **Overlap.** `rx_news_rev1_nonews` (gross 1.92 with a cruder filter), `rev_1d`, `rev_volume_5d`. The claim is a better conditioner, to be judged on residual IC.
- **Evidence.** [L] `reports/intraday/finalists.md` L1 (35.7 bp, t 7.4, with the no-news definition from Jev plus 8-Ks); Chan (2003) (catalogue).
- **Conviction 4; novelty medium.**

#### NW3 · `jev_stale_fade` — reaction to old news
- **Thesis.** Investors react to repeated coverage of information that is already public. Moves on low-novelty news reverse over the following week.
- **Persistence and risk.** Retail attention drives it, so it is larger in widely followed names and around sensational stories. Small effect.
- **Data.** Jev `novelty`; same-day return.
- **Construction.** -r_t for sessions where every article is low novelty and at least 3 articles appeared. *Variants:* use text similarity to the firm's previous 10 articles from bodies in `news_body/`; interact with Wikipedia views (AT1).
- **Horizon.** 2-7 d.
- **Overlap.** NW2 (this is the middle case: news, but not new).
- **Evidence.** Tetlock (2011), "All the news that's fit to reprint", RFS (catalogue F4).
- **Conviction 2.5; novelty medium.**

#### NW4 · `news_sent_mom` — slow cumulative sentiment
- **Thesis.** Aggregated over weeks, the tone of firm news predicts returns for up to a quarter, with negative news absorbed more slowly than positive.
- **Persistence and risk.** It may be a proxy for fundamental momentum; needs residualising on returns and earnings signals.
- **Data.** Jev `sentiment` and direction; 21- and 63-session windows, normalised by article count and year.
- **Construction.** Mean signed sentiment of material articles over 63 sessions, minus its cross-sectional relation to the 63-session return. *Variants:* negative articles only; by category (legal, management, product); count-weighted against equal-weighted by day.
- **Horizon.** 1-3 m; turnover 2-3%.
- **Overlap.** Momentum, `sue_rev`, NW1 (fast leg).
- **Evidence.** Heston & Sinha (2017), "News vs. sentiment: predicting stock returns from news stories", FAJ [M].
- **Conviction 3; novelty medium.**

#### NW5 · `news_price_divergence` — news the price ignored
- **Thesis.** When a run of material positive news comes with no price response (or the reverse), either the news was expected or the price is late. On average some of it is lateness, especially when attention is elsewhere.
- **Persistence and risk.** Conjecture. The opposite reading (the market knows better than the scorer) is plausible; the test decides.
- **Data.** Jev scores, panel residual returns.
- **Construction.** Rank of 10-session cumulative Jev direction x materiality minus the rank of the 10-session residual return. *Variants:* restrict to days with low market-wide attention (many announcers, Fridays); only the negative-news side.
- **Horizon.** 5-20 d.
- **Overlap.** `rev_resid_5d` (shares the minus-return leg): report the IC after removing it.
- **Evidence.** [C], motivated by Jiang, Li & Wang (2021), "Pervasive underreaction" (catalogue).
- **Conviction 2.5; novelty high.**

#### NW6 · `rumor_fade` — takeover rumours that go nowhere
- **Thesis.** Merger rumours in the press lift the target sharply; most never lead to a bid, and the price gives back part of the jump over the next two weeks. Readers overweight sensational, low-accuracy stories.
- **Persistence and risk.** A real bid costs the short a large gap, so sizing must be small and diversified. About 45k articles carry the `rumors` channel in 2012-2019; far fewer are takeover rumours on members.
- **Data.** Benzinga channels `rumors`, `m&a`; Jev category `deal` and confidence; exclude names with merger filings in `events.parquet`.
- **Construction.** -1 from the close of the rumour day for 10 sessions when the day's abnormal return exceeds 3%, no 8-K or tender filing follows within a session, and the article is a rumour (see the LLM question in section 5). *Variants:* weight by the LLM's "named source and price mentioned" answer (credible rumours are not faded); long the rumoured acquirer.
- **Horizon.** 2-10 d.
- **Overlap.** NW2 (this is its merger-specific case).
- **Evidence.** Ahern & Sosyura (2015), "Rumor has it: sensationalism in financial media", RFS [M].
- **Conviction 2.5; novelty high.**

#### NW7 · `short_report_drift` — public short theses
- **Thesis.** A published short thesis with new allegations starts a slow repricing: other holders need time to verify, auditors and regulators respond over months, and long-only holders are slow to sell.
- **Persistence and risk.** Few events among top-1000 names; squeezes after weak reports. An LLM must separate a new forensic report from routine coverage of short interest.
- **Data.** Channels `short sellers`, `short ideas`; Jev materiality; article bodies for the custom question.
- **Construction.** -1 for 40 sessions after a first report with new allegations and a day-0 abnormal return below -3%. *Variants:* stop if the firm files an 8-K rebuttal and the price recovers the gap; add when a second seller joins.
- **Horizon.** 5-60 d.
- **Overlap.** EV1; the other agent's short-interest signals.
- **Evidence.** Ljungqvist & Qian (2016), "How constraints on arbitrage affect prices and returns", RFS [M].
- **Conviction 2.5; novelty high.**

#### NW8 · `legal_shock_drift` — investigations and litigation
- **Thesis.** The first disclosure of a regulatory investigation, subpoena or large lawsuit understates the eventual cost; the full loss arrives through later news.
- **Persistence and risk.** Legal news is frequent and mostly immaterial for large caps; the materiality filter is essential.
- **Data.** Jev category `legal` with materiality of 2 or more and direction down; 8-K items 8.01 and 7.01 text; the growth of 10-K Item 3 (TX3).
- **Construction.** -1 decayed over 40 sessions after a material legal article with a day-0 abnormal return below -2%. *Variants:* government investigations only (LLM-typed); repeated events within 6 months.
- **Horizon.** 5-60 d.
- **Overlap.** NW1.
- **Evidence.** Karpoff, Lee & Martin (2008) on the cost of enforcement actions [M]; the drift claim is [C].
- **Conviction 2; novelty medium.**

#### NW9 · `guide_own_drift` — the firm's own guidance changes
- **Thesis.** Guidance revisions are the most direct statement of management's expectations and are followed by analyst revisions over days. The library propagates peers' guidance news but does not trade the firm's own.
- **Persistence and risk.** In the intraday J-B book, guidance and analyst actions were 85% of trades and earned 31 bp each [L]. Much is priced at the open; the daily remainder is the question.
- **Data.** Channel `guidance` (86k articles in 2012-2019); Jev direction and surprise; the day-0 return.
- **Construction.** Jev direction x surprise for guidance articles, held 20 sessions; add the sign-agreeing day-0 residual return. *Variants:* guidance outside earnings days only; raised-and-beat against raised-only; cuts only.
- **Horizon.** 2-20 d.
- **Overlap.** EA1, EA3 (guidance at earnings sits inside the residual reaction), `rx_event_guide_combo3_63`.
- **Evidence.** Catalogue E20; [L] `jev_news.md`.
- **Conviction 3; novelty medium.**

---

### TX. Filing text

`data/clean/sec/text/features.parquet` has, for 2012-2019, about 25k 10-K sections of each kind, 76k 10-Q MD&As, 30k 10-Q risk-factor sections and 103k earnings-release exhibits, each with word counts, Loughran-McDonald counts and cosine and Jaccard similarity to the firm's previous same section. No alpha uses them yet.

#### TX1 · `rf_change` — risk-factor edits
- **Thesis.** Lawyers add a risk factor when management knows of a specific new exposure. Readers skip the section because it is long and mostly unchanged. The change is public on the filing day and has no announcement return.
- **Persistence and risk.** Full-document similarity looks dead in large caps in informal replications (S&P 100, 2009-2026, best t 1.34; an S&P 500 study reports +15 bp a month, t 1.74, for Item 1A alone against -6 bp for the full document) [S]. So the section-level signal is the candidate, with modest expectations.
- **Data.** `features.parquet` sections `1A` (10-K) and `II-1A` (10-Q): `cos_prev`, `jac_prev`, `dlog_words`, `d_headings`. Known by acceptance time. Winsorise heading counts.
- **Construction.** -rank(1 - cos_prev) for Item 1A, with the 10-K compared to the previous 10-K; hold 60-120 sessions. *Variants:* 10-Q updates: most 10-Qs say there are no material changes, so a 10-Q risk section that grows (`dlog_words` above zero, or a first non-empty section) is an event; count of added headings; low tail only.
- **Horizon.** 1-6 m; turnover 1-2%; capacity high.
- **Overlap.** None in the library. Likely mild correlation with `ivol` and distress.
- **Evidence.** Cohen, Malloy & Nguyen (2020), JF [V]: up to 188 bp a month, with risk-factor, litigation and executive-team language the most informative; decay evidence above [S].
- **Conviction 3.5; novelty medium** (F7 and F8 in the catalogue, unbuilt).

#### TX2 · `unexplained_text_change` — MD&A change that events do not explain
- **Thesis.** A firm that made an acquisition, raised debt or restructured must rewrite its MD&A; that change is not news. A large rewrite with no such event is discretionary and more likely to hide a problem. Separating the two should sharpen a signal that is otherwise diluted.
- **Persistence and risk.** Requires joining text change to an event history, which is more work than the published version. A blog backtest of plain 10-Q MD&A similarity shows the Sharpe falling from 1.79 (2016-19) to 0.54 (2020-25) [S].
- **Data.** `cos_prev` for sections `7` and `I-2`; counts of substantive 8-K items (1.01, 2.01, 2.03, 2.05, 5.02) over the same period; changes in assets, debt and segment count.
- **Construction.** Residual of (1 - cos_prev) on the trailing-year count of substantive 8-K items, |asset growth| and |revenue growth|; short high residual. *Variants:* compare the 10-Q to the same quarter a year earlier, not to the previous quarter; Jaccard in place of cosine; combine with TX1.
- **Horizon.** 1-6 m.
- **Overlap.** TX1, FB3.
- **Evidence.** Brown & Tucker (2011), JAR [V]; Bochkay, Chychyla, Joffre & Krupa, "Capturing firm economic events", Management Science [V] for the event-count control; the return test of the residual is [C].
- **Conviction 3; novelty high.**

#### TX3 · `legal_item3_growth` — legal proceedings section
- **Thesis.** Growth in the legal-proceedings section and in litigious language tracks new cases before any accrual is booked. Loss contingencies are booked only when probable and estimable, so text leads numbers.
- **Persistence and risk.** Small and slow. Some firms move legal text to the notes, so within-firm changes only.
- **Data.** Section `3`: `dlog_words`, `lm_litigious`; raw tag `LossContingencyAccrualAtCarryingValue` where present.
- **Construction.** -rank of `dlog_words` of Item 3 plus the change in litigious share across the 10-K. *Variants:* first appearance of a long Item 3 after years of a short one; interact with NW8.
- **Horizon.** 3-12 m.
- **Overlap.** TX1.
- **Evidence.** Lazy Prices section results [V]; otherwise [C].
- **Conviction 2; novelty medium.**

#### TX4 · `mda_tone_chg` — change in MD&A tone
- **Thesis.** The change in tone of management's discussion from the previous filing adds to the earnings surprise in predicting drift: managers describe the quarter's quality in words before it shows in numbers.
- **Persistence and risk.** Dictionary tone is noisy and its weights matter more than the list (Jegadeesh & Wu 2013 [V]); the LM dictionary on disk is a later version (mild look-ahead).
- **Data.** `tone`, `neg_share`, `unc_share` for sections `7` and `I-2`, differenced against `prev_accn`.
- **Construction.** Change in tone, standardised within firm over the past 8 filings; hold 60 sessions from the filing. *Variants:* negative-share change only; uncertainty change; residualise on SUE.
- **Horizon.** 1-3 m.
- **Overlap.** `sue`, TX5.
- **Evidence.** Feldman, Govindaraj, Livnat & Segal (2010), "Management's tone change, post earnings announcement drift and accruals", RAST [M].
- **Conviction 2.5; novelty medium.**

#### TX5 · `abtone_pr` — abnormally upbeat earnings releases
- **Thesis.** Tone that fundamentals do not justify is managed tone. It lifts the announcement reaction and predicts weaker future earnings and cash flows.
- **Persistence and risk.** The sweep confirmed the link to future earnings and cash flows from a secondary source, not the return reversal; treat the return leg as untested.
- **Data.** `tone` of section `EX-99` (103k releases); EA1 surprises, `sue`, revenue growth, return over the quarter.
- **Construction.** Residual of release tone on surprise, growth, loss dummy and past return (rolling cross-section); short high residual for 60 sessions. *Variants:* within-firm abnormal tone (against its own 8-quarter mean); only when insiders sold in the following month (IN6).
- **Horizon.** 1-6 m.
- **Overlap.** EA3 (the opposite side: tone that the market did believe).
- **Evidence.** Huang, Teoh & Zhang (2014), "Tone management", TAR [V, earnings link from a secondary source]; Davis, Piger & Sedor (2012), CAR [V].
- **Conviction 2.5; novelty medium-high.**

#### TX6 · `sue_txt` — a text-based earnings surprise
- **Thesis.** A model trained on past release text against past announcement reactions yields a surprise measure that does not use the EPS number. Its drift is reported to exceed classic drift and to persist in the years when numeric drift is near zero, because text captures what the consensus number cannot.
- **Persistence and risk.** The published version uses call transcripts; ours would use the release exhibit, which is more formulaic. Walk-forward training only.
- **Data.** Section text for `EX-99` in `sections/year=Y/`; day-0 abnormal returns of past events.
- **Construction.** Each year, fit a regularised logistic model (bag of words or embeddings) on the previous 3 years of releases to predict the sign of the reaction; score new releases; hold the predicted probability for 60 sessions, residualised on the actual reaction. *Variants:* target the reaction residual of EA3; restrict to the outlook paragraphs; LLM scoring of the release in place of the fitted model.
- **Horizon.** 1-3 m; turnover 3%.
- **Overlap.** EA1, EA3, `ea_return`.
- **Evidence.** Meursault, Liang, Routledge & Scanlon (2023), "PEAD.txt", JFQA [V].
- **Conviction 3.5; novelty high.**

#### TX7 · `pr_moving_targets` — metrics that disappear from the release
- **Thesis.** Managers choose which metrics to headline. When a metric they stressed a year ago is absent this year, it has usually deteriorated. Investors cannot easily notice an omission.
- **Persistence and risk.** Evidence is from calls and from small samples of large firms; the release version is untested. Needs careful extraction so that renamed metrics are not counted as dropped.
- **Data.** `EX-99` section text, the same fiscal quarter a year apart.
- **Construction.** Extract the set of named metrics with numbers from the highlights part of each release (LLM or rules; see section 5); score = -(share of last year's metrics missing now); hold 60 sessions. *Variants:* non-GAAP and operating metrics only; metrics dropped from the first paragraph but kept in tables; added metrics as a weak positive.
- **Horizon.** 1-3 m.
- **Overlap.** TX8, EA13.
- **Evidence.** Cohen & Nguyen (2024), "Moving targets" (working paper) [S]: about 78 bp underperformance in the next quarter; Choi et al. (2025), arXiv 2510.03195 [V]: -0.52% a month five-factor alpha (t -2.55) in the S&P 100, with a weak Fama-MacBeth result.
- **Conviction 3.5; novelty high.**

#### TX8 · `pr_template_break` — the release stops looking like the last one
- **Thesis.** Earnings releases follow a template. A sharp fall in similarity to the previous release means the firm changed what it reports or how it frames it, which tends to accompany changes in the business that management would rather present freshly. This is Lazy Prices applied to the document investors do read, where the test is whether structure, not content, is informative.
- **Persistence and risk.** Conjecture. Template changes also follow mergers and new management, so condition as in TX2.
- **Data.** `cos_prev` and `jac_prev` for `EX-99` (100k values in 2012-2019); compare to the same quarter last year where possible.
- **Construction.** -rank(1 - cos_prev) within firm history (z-score against the firm's own past similarities). *Variants:* exclude merger and CEO-change quarters; interact with the sign of EA3.
- **Horizon.** 1-3 m.
- **Overlap.** TX7 (a cruder, cheaper cousin), TX2.
- **Evidence.** [C]; the column already exists.
- **Conviction 2.5; novelty high.**

#### TX9 · `capex_plan_llm` — stated investment plans
- **Thesis.** Managers' stated plans to raise capital spending predict realised investment for up to nine quarters, and firms planning to invest more earn lower returns, consistent with the investment factor but known earlier than the accounts show it.
- **Persistence and risk.** In 2012-2019 the realised `asset_growth` signal had the wrong sign in this universe, so the planned version may too; EV4 offers a decomposition. Published evidence is on calls; ours would use MD&A liquidity sections and release outlooks.
- **Data.** 10-K Item 7 and 10-Q MD&A text; `capex_q`.
- **Construction.** LLM score in [-1, 1] for the expected change in capital spending over the next year (section 5); short high. *Variants:* the surprise against trailing capex growth; the same question for hiring and for buybacks.
- **Horizon.** 3-12 m.
- **Overlap.** `asset_growth`, FN13.
- **Evidence.** Jha, Qian, Weber & Yang (2024), "ChatGPT and corporate policies", NBER w32161 [V].
- **Conviction 2.5; novelty high.**

#### TX10 · `guidance_stop` — firms that stop guiding
- **Thesis.** A firm that drops its quarterly or annual outlook has usually lost visibility or expects bad news. Analysts' forecasts become more dispersed and too high.
- **Persistence and risk.** Detection is the work: guidance sections vary. Clean in 2012-2019 (no pandemic wave of withdrawals).
- **Data.** `EX-99` text; Benzinga `guidance` channel as a cross-check.
- **Construction.** Flag releases with an outlook section (regex on headings and forward-looking numeric ranges, or an LLM yes/no); event = no outlook after 4 or more consecutive quarters with one; -1 for 120 sessions. *Variants:* narrowing from quantitative to qualitative guidance; widening of the guided range.
- **Horizon.** 1-6 m.
- **Overlap.** NW9, EA12.
- **Evidence.** Chen, Matsumoto & Rajgopal (2011), "Is silence golden? An empirical analysis of firms that stop giving quarterly earnings guidance", JAE [M].
- **Conviction 3; novelty high.**

#### TX11 · `rf_new_topic_llm` — what the new risk factor is about
- **Thesis.** TX1 treats all edits alike. An added risk about a named customer, a covenant, an investigation or a product safety issue is specific and near-term; an added risk about climate or cyber is generic and industry-wide. Typing the additions should concentrate the signal.
- **Persistence and risk.** No published return test of LLM-typed risk-factor additions was found in the sweep; this is an open gap, which cuts both ways.
- **Data.** Item 1A text, paragraphs with no close match in the previous year's section (the diff is cheap; only new paragraphs go to the LLM).
- **Construction.** Count of new firm-specific, near-term risk paragraphs (LLM-typed, section 5), short; generic additions ignored. *Variants:* severity-weighted; removed risks as a weak positive; industry-level share of firms adding the same topic as a sector signal.
- **Horizon.** 1-6 m.
- **Overlap.** TX1 (parent).
- **Evidence.** Campbell, Chen, Dhaliwal, Lu & Steele (2014), RAST [V] (risk-factor content reflects real risk); typing is [C].
- **Conviction 3; novelty high.**

#### TX12 · `constraining_lang` — covenant and obligation language
- **Thesis.** The share of "constraining" words in the 10-K measures financial constraint as management describes it, and predicts dividend omissions, equity recycling and underfunded pensions. A rise marks tightening before the ratios show it.
- **Persistence and risk.** Event prediction is documented; no return alpha is claimed in the source. Top-1000 names are rarely constrained, so expect signal only in the tail.
- **Data.** `lm_constraining` / `n_words` for Item 7, level and change.
- **Construction.** -rank of the change in constraining share from the previous 10-K, top quintile of leverage only. *Variants:* level within industry; combine with FN12.
- **Horizon.** 3-12 m.
- **Overlap.** FN12, `bab`, distress.
- **Evidence.** Bodnaruk, Loughran & McDonald (2015), JFQA [V].
- **Conviction 2; novelty medium.**

#### TX13 · `emp_growth_text` — hiring from the 10-K
- **Thesis.** Firms that expand headcount fastest earn lower returns (adjustment costs and over-investment in labour); sales per employee measures efficiency. Company facts carry no employee count for our firms, but Item 1 states it.
- **Persistence and risk.** Annual and slow. Same caveat as other investment signals in 2012-2019.
- **Data.** Item 1 text of the 10-K: a regex for the employee count (with an LLM fallback for odd phrasing); `revenue_ttm`.
- **Construction.** -rank of the log change in employees over a year. *Variants:* change in revenue per employee (positive); hiring minus revenue growth (labour hoarding or anticipation).
- **Horizon.** 6-12 m.
- **Overlap.** `asset_growth`, EV4.
- **Evidence.** Belo, Lin & Bazdresch (2014), JPE [V]: a 10-point higher hiring rate goes with a 1.5-point lower annual return.
- **Conviction 2.5; novelty medium.**

#### TX14 · `biz_desc_shift` — the business description changes
- **Thesis.** A large change in Item 1 means the product mix or strategy moved. Repositioning firms are harder to value and analysts' models lag. Direction is not obvious: pivots toward hot themes are overpriced, exits from weak lines underpriced.
- **Persistence and risk.** Low prior; mostly a conditioner for peer graphs (a firm whose description moved has stale TNIC edges, known only a year later).
- **Data.** `cos_prev` for section `1`.
- **Construction.** Use as a filter: down-weight TNIC-based alphas for names in the bottom decile of Item 1 similarity; test -rank(1 - cos_prev) as a stand-alone. *Variants:* LLM summary of what was added (section 5).
- **Horizon.** 6-12 m.
- **Overlap.** `rx_sim_txt_*`.
- **Evidence.** Hoberg, Phillips & Prabhala (2014), JF [M], on product-market fluidity; the stand-alone return claim is [C].
- **Conviction 1.5; novelty medium.**

---

### FB. Filing behaviour and reporting quality

#### FB1 · `filing_lag_chg` — reporting lag against the firm's own habit
- **Thesis.** Closing the books late means disputes with the auditor, complex transactions or weak controls. Filing earlier than usual means the quarter was clean. The lag is a number nobody announces.
- **Persistence and risk.** Tested on accelerated filers above $750M after 2007, which is our universe. Risk: deadline bunching makes lags discrete; a change in fiscal calendar or a merger shifts the lag harmlessly.
- **Data.** Period end and acceptance time of each 10-K and 10-Q in `data/clean/sec/filings.parquet` (`report`, `accepted`). Known at acceptance.
- **Construction.** Lag in days minus the firm's mean lag for the same form over the previous 8 filings, in units of its own std; negative sign; hold until the next periodic filing. *Variants:* level of the lag within industry (long shortest quintile); days of slack before the SEC deadline; the gap between the earnings release and the periodic filing; first-ever filing in the last two days before the deadline.
- **Horizon.** 1-3 m; turnover 1.5%; capacity high.
- **Overlap.** EA7 (the announcement version), FB5. None in the library.
- **Evidence.** Bannouh, Geng & Peeters (2019), "Filing, fast and slow: reporting lag and stock returns" [S]: 34-40 bp a month gross, equal-weighted, about 1,500 US stocks, 2007-2018. Brooks, Cheng, Liu & Yu (2024) [V]: earlier-than-before filers have better future earnings and returns in large- and small-cap subsamples.
- **Conviction 4; novelty high.**

#### FB2 · `tenk_filing_drift` — the reaction to the 10-K itself
- **Thesis.** When the 10-K comes days or weeks after the release, its filing-window return reflects the new details (notes, segment data, risk factors). Long and complex reports are under-reacted to, so that return continues.
- **Persistence and risk.** Small moves; needs the window to exclude the earnings date. One-third of firms now file concurrently (see EA10) and drop out.
- **Data.** 10-K and 10-Q acceptance; `n_words` from text `features`; panel returns.
- **Construction.** 3-session abnormal return around the filing, for filings at least 3 sessions after the release; hold 60 sessions; weight by report length rank. *Variants:* 10-Q; abnormal volume on the filing day as the trigger; sign-agree with EA15.
- **Horizon.** 1-3 m.
- **Overlap.** EA15 (the same event, read from prices), `ea_return`.
- **Evidence.** You & Zhang (2009), "Financial reporting complexity and investor underreaction to 10-K information", RAST [M].
- **Conviction 2.5; novelty medium.**

#### FB3 · `eightk_intensity` — how often the firm files 8-Ks
- **Thesis.** Firms that disclose often leave less uncertainty and less for investors to discover; those with few 8-Ks earn higher returns. The reading is a premium for information risk, strongest when prior volatility is high.
- **Persistence and risk.** Large firms file more for mechanical reasons, so the count must be residualised on size, industry and deal activity.
- **Data.** 8-K counts by item from `events.parquet` (178k 8-Ks in 2012-2019).
- **Construction.** -rank of the trailing-12-month 8-K count, residualised on size and industry. *Variants:* substantive items only (1.01, 2.01, 2.03, 2.05, 5.02) against voluntary items (7.01, 8.01); a fall in voluntary disclosure against the firm's own history (going quiet).
- **Horizon.** 6-12 m.
- **Overlap.** Volatility styles (neutralised), TX2.
- **Evidence.** Zhao (2017), "Does information intensity matter for stock returns? Evidence from Form 8-K filings", Management Science [V]: about 4.3% a year long-short.
- **Conviction 2.5; novelty high.**

#### FB4 · `stealth_restatement` — prior-period numbers that change quietly
- **Thesis.** Most corrections never get an item-4.02 8-K: the firm simply shows a different prior-year figure in the comparative column of the next filing. Such revisions mark weak controls and aggressive earlier reporting. The project's fundamentals keep the first-reported value and the SEC facts keep every later one, so the revision is measurable.
- **Persistence and risk.** Hard to see without point-in-time data, which is why it should be under-used. Risk: many revisions are benign (discontinued operations, segment recasts, new accounting standards such as the 2018 revenue rules, stock splits for EPS). Those must be screened out.
- **Data.** `data/clean/sec/facts.parquet`: the same `item`, `start`, `end` reported in more than one `accn`; `filed` dates. Known when the later filing is accepted.
- **Construction.** For net income, revenue, CFO and equity: (later value - first value) / assets for periods re-reported within 15 months; score = signed downward revisions summed over the last year, negative sign, plus a penalty for any large revision regardless of sign. *Variants:* net income and equity only (least affected by reclassification); exclude quarters with a discontinued-operations tag or a standard adoption; count of revised items.
- **Horizon.** 3-12 m; turnover 1%.
- **Overlap.** `accruals` (aggressive accruals precede revisions).
- **Evidence.** [C]. Related: the literature on revision restatements and practitioner restatement studies [S].
- **Conviction 3; novelty high.**

#### FB5 · `restatement_shadow` — after a non-reliance notice or an amended report
- **Thesis.** The day-0 loss on a non-reliance 8-K is large, but the investigation, the restated numbers and the management changes arrive over months. Long-only holders exit slowly.
- **Persistence and risk.** Rare (195 item-4.02 8-Ks and about 1,500 10-K/As among our CIKs in 2012-2019; most 10-K/As are harmless Part III additions and must be excluded). One practitioner study finds no abnormal return in days 1-30 and a mixed pattern later, so the prior is weak.
- **Data.** `events.parquet` (`8k_4.02`, `periodic_amendment`); Jev typed 8-K cache (`non-reliance`).
- **Construction.** -1 from the session after the filing for 120 sessions, exit on the restated filing. *Variants:* only when the restatement takes more than 30 days; amended 10-Qs; add late-filing notices (too few to stand alone: about 19 a year, and the intraday test found the bad news priced before the open and a rebound over five sessions [L]).
- **Horizon.** 1-6 m.
- **Overlap.** EV1 (this is one component), FB4.
- **Evidence.** Palmrose, Richardson & Scholz (2004), JAE [V, reaction only]; Audit Analytics study of 5,111 restatements, 2005-2016 [S].
- **Conviction 2; novelty medium.**

#### FB6 · `reporting_opacity` — XBRL complexity, custom tags and digit patterns
- **Thesis.** Three cheap measures of how hard the accounts are to trust: the share of custom (extension) tags, the number of distinct tags (reporting complexity), and the deviation of first digits from Benford's law. Each is linked to restatements, lower earnings persistence or SEC enforcement.
- **Persistence and risk.** No return alpha was verified for any of them; they are candidates as conditioners (earnings signals should be trusted less in opaque firms) more than as stand-alone signals.
- **Data.** `segments.parquet` has a `custom` flag; raw company facts give tag counts per filing; all reported values per filing for the digit test.
- **Construction.** Rank-average of custom-tag share, log tag count residualised on size and segments, and the Benford deviation over all values in the 10-K; negative sign. *Variants:* year-on-year change in each; use as a multiplier on EA1 and `cash_prof`.
- **Horizon.** 6-12 m.
- **Overlap.** FB4, `accruals`.
- **Evidence.** Hoitash & Hoitash (2018), TAR [V]; Amiram, Bozanic & Rouen (2015), RAST [V]; Chen, Miao & Shevlin (2015), JAR [V].
- **Conviction 2; novelty high.**

#### FB7 · `comment_letter_release` — SEC review letters becoming public
- **Thesis.** SEC staff letters questioning a firm's accounting, and the firm's replies, are released on EDGAR at least 20 business days after the review closes. Insiders sell before release of revenue-recognition letters and the stock drifts down afterwards, more so when insider sales were heavy. Almost nobody reads the letters on the day.
- **Persistence and risk.** The date in the filing index is the letter's date, not its release date. The release date must be rebuilt (the completion letter's date plus 20 business days is a conservative floor); get this wrong and the signal looks ahead. Verify against the EDGAR full index on disk before any test.
- **Data.** Forms `UPLOAD` (16k) and `CORRESP` (15k) in `filings.parquet` for 2012-2019; the letters themselves would need fetching for topic typing (they are small).
- **Construction.** -1 for 60 sessions after the estimated release of a review thread with 3 or more rounds. *Variants:* interact with net insider selling in the 60 sessions before release (IN6); topic typing by LLM (revenue recognition, impairment, non-GAAP); number of rounds as severity.
- **Horizon.** 1-3 m.
- **Overlap.** IN6, FB4.
- **Evidence.** Dechow, Lawrence & Ryans (2016), "SEC comment letters and insider sales", TAR [V]; Ryans (2021), RAST [V].
- **Conviction 2.5; novelty high.**

#### FB8 · `redaction_ct_order` — confidential treatment of contract terms
- **Thesis.** Firms ask the SEC to let them redact terms of material contracts. Sometimes that protects trade secrets; sometimes it hides bad terms. The published separator is short interest: redaction with high residual short interest is followed by worse accounting and stock performance.
- **Persistence and risk.** Short interest on disk starts in December 2017, so the in-sample test of the interaction is two years; FINRA short-volume changes are a weaker stand-in from 2009. Concentrated in biotech and technology.
- **Data.** Form `CT ORDER` (3.7k for 730 CIKs in 2012-2019) in `filings.parquet`.
- **Construction.** Count of confidential-treatment orders in the last 12 months, interacted with the short-interest rank (or the 63-session trend in the off-exchange short ratio); short the high-high cell. *Variants:* first-ever order; orders clustered around an item-1.01 8-K.
- **Horizon.** 3-12 m.
- **Overlap.** The other agent's short-selling signals.
- **Evidence.** Bao, Kim & Su (2022), TAR [V via summary].
- **Conviction 2; novelty high.**


---

### IN. Insiders (Form 4)

`data/clean/sec/insider_trades.parquet` has, for universe issuers in 2012-2019 (originals only), about 47k open-market purchase lines, 405k sale lines, 241k option-exercise lines, 205k tax-withholding lines and 43k gifts, with role flags, shares owned after the trade, direct or indirect ownership, an equity-swap flag and a plan-footnote flag. The median Form 4 arrives two business days after the trade and three quarters are accepted after 15:30, so most are usable from the next session. The library has no insider alpha.

#### IN1 · `insider_buy_drift` — purchases, held for days to weeks
- **Thesis and mechanism.** An insider who buys in the open market with their own money, outside a plan, knows more than the market. The filing is the first and only disclosure: the intraday test found no price move before acceptance (+1 bp, t 0.6) and a reaction that builds for days. The other side is investors who do not monitor EDGAR for names outside the largest hundred.
- **Persistence and risk.** In-sample 37.8 bp from the opening to the closing auction on the first session (t 6.9, 8/8 years), 62.2 bp to d+3, and nothing in the top 100 names [L]. A daily book that enters at the first close after the filing misses the first session for overnight filings, so its expected capture is the remainder (about 24 bp over d+1 to d+3 on these numbers, plus any slower drift). No peer-reviewed test of value-weighted large-cap purchase alpha after 2010 was found.
- **Data.** Code `P`, non-derivative, originals; `known`; role and title; `plan_fn`; `is_ten_pct`.
- **Construction.** The intraday filter: $250k or more per filing and owner ($100k for a CEO or CFO), not plan-flagged, pure 10% holders dropped, one event per company and session. Score +1 at the first usable close, linear decay over 40 sessions, summed over events. *Variants:* first purchase in two years (61.6 bp on day 0 [L]); purchases after a 2-sigma five-day fall (56.6 bp [L]); CEO and CFO only (44.5 bp against 33.3 bp [L]); value scaled by the insider's prior holding; drop purchases within 60 sessions of the firm's own acquisition announcement, which carry no drift in a 2026 working paper (Kravet & Lee [S]).
- **Horizon.** 3-40 d; turnover about 4%; capacity medium (names ranked 100-1000).
- **Overlap.** `rev_5d` (insiders buy after falls: the four sessions before the filing return -169 bp [L]); report the IC net of reversal. Otherwise orthogonal: at most 3.5% name-day overlap with any intraday book [L].
- **Evidence.** [L] `reports/intraday/r2_edgar.md` I11; Jeng, Metrick & Zeckhauser (2003), REStat [V]: purchases earn above 6% a year; Brochet (2010), TAR [V].
- **Conviction 5; novelty medium** (E7 in the catalogue; the daily drift is untested).

#### IN2 · `insider_opportunistic` — routine against opportunistic traders
- **Thesis.** An insider who trades in the same calendar month every year is rebalancing or following a programme; their trades carry no information. Everyone else's do. Removing the routine half sharpens both the buy and the sell signal.
- **Persistence and risk.** Published in 2012 and widely known; vendors sell versions of it. Still the standard cleaning step.
- **Data.** Three years of each owner's history (`owner_cik`, `trans_date`), codes P and S.
- **Construction.** Routine = traded in the same month in each of the previous three years. Signal = opportunistic buys minus opportunistic sells over 21 sessions, scaled by shares outstanding. *Variants:* count of distinct opportunistic insiders; buys only; with IN10 weights.
- **Horizon.** 1 m; turnover 4%.
- **Overlap.** IN1 (this is the broader, lower-threshold version).
- **Evidence.** Cohen, Malloy & Pomorski (2012), JF (catalogue E7): 82 bp a month value-weighted for opportunistic trades, about zero for routine ones.
- **Conviction 3.5; novelty low.**

#### IN3 · `insider_silence` — the routine seller who stops
- **Thesis.** When an insider who sells every year in the same month does not sell, they are choosing to keep the shares: a positive signal that produces no filing at all. A routine buyer who stops is the negative mirror. Signals built from filings cannot see an absence.
- **Persistence and risk.** Routine sellers are common in large caps (scheduled diversification), so the sample is adequate. Risk: the absence can be a blackout or a pending deal; plan-driven sales after 2023 change the base rate.
- **Data.** As IN2; the expected month is known in advance, the absence is known when the month ends plus the two-day filing lag.
- **Construction.** For each routine seller, flag the expected month; if no sale is filed by the 5th session of the next month, +1 for the firm for 60 sessions, summed over silent insiders and scaled by the number of routine insiders. Mirror for routine buyers. *Variants:* officers only; silence that persists a second year; weight by the size of the habitual sale.
- **Horizon.** 1-3 m; turnover 2%.
- **Overlap.** IN2, IN6 (their inverse). None in the library.
- **Evidence.** Hong & Li (2019), "The information content of sudden insider silence", JFQA [V]: 6-10% a year long-short; my recollection that the effect is concentrated at later earnings announcements is unchecked [M]. Related: Gao, Ma, Ng & Wu (2022), Management Science [V], on what complete insider inactivity implies.
- **Conviction 3.5; novelty high.**

#### IN4 · `insider_horizon` — short-horizon insiders
- **Thesis.** Insiders who switch often between buying and selling their own stock behave like traders and time their trades on short-lived information; those who only ever accumulate or only ever sell are long-horizon and less informative per trade.
- **Persistence and risk.** Short-horizon insiders cluster in smaller, weaker-governance firms, so expect dilution in the top 1000.
- **Data.** Each owner's signed trade history over up to ten years (data start in 2006, so horizons stabilise by about 2012).
- **Construction.** Horizon = |sum of signed trades| / sum of |trades| per owner; weight each new opportunistic trade by (1 - horizon). *Variants:* firm-level average horizon of active insiders as a conditioner on IN2.
- **Horizon.** 1 m.
- **Overlap.** IN2, IN5.
- **Evidence.** Akbas, Jiang & Koch (2020), "Insider investment horizon", JF [V]: 2.04% a month for short-horizon against 0.77% for long-horizon insiders [S].
- **Conviction 2.5; novelty high.**

#### IN5 · `insider_trait` — insiders with a record of trading before earnings
- **Thesis.** Opportunism is a personal trait. Insiders whose past trades just before earnings announcements were profitable keep exploiting information; follow all of their trades, including sales.
- **Persistence and risk.** The only insider result in the sweep with a verified value-weighted alpha above 1% a month and a significant short side. Needs a few years of each insider's history.
- **Data.** Trades in the 21 sessions before each item-2.02 8-K; the announcement return; expanding window per `owner_cik`.
- **Construction.** Score each insider by the mean signed announcement return following their past pre-announcement trades (shrunk toward zero by count); firm signal = sum over the last 21 sessions of signed trade value x the trader's score. *Variants:* top-quintile insiders only; firm-level trait (share of the firm's insiders in the top quintile); sales only.
- **Horizon.** 1-3 m; turnover 3%.
- **Overlap.** IN1, IN2.
- **Evidence.** Ali & Hirshleifer (2017), "Opportunism as a firm and managerial trait: predicting insider trading profits and misconduct", JFE [V].
- **Conviction 3.5; novelty high.**

#### IN6 · `insider_sell_cluster` — discretionary selling by several officers
- **Thesis.** A single sale is noise (diversification, taxes). Several officers selling outside plans in the same weeks, each parting with a large share of their holding, is not. Sales are most informative before bad news that the firm controls the timing of.
- **Persistence and risk.** Sales are far weaker than purchases in the literature (not significant in Jeng et al. [V]); the claim rests on the filters.
- **Data.** Code `S` with `plan_fn` false; tax-withholding code `F` excluded; `shares_after` gives the fraction of the holding sold.
- **Construction.** Over 21 sessions: number of distinct officers and directors with a non-plan sale of at least 20% of their direct holding; negative sign; residualise on the 126-session return (insiders sell after run-ups). *Variants:* sales in the 30 sessions before a comment-letter release (FB7); sales right after an upbeat release (TX5); first sale in three years.
- **Horizon.** 1-3 m.
- **Overlap.** Momentum (negative correlation after residualising), IN3.
- **Evidence.** Lakonishok & Lee (2001), RFS [M]; Dechow, Lawrence & Ryans (2016) [V] for the comment-letter case.
- **Conviction 2.5; novelty medium.**

#### IN7 · `insider_plan_redflag` — abusive trading-plan patterns
- **Thesis.** Plans meant to remove discretion can be gamed: adopt a plan when you know bad news is coming and let it sell before the news. The red flags are a short gap between adoption and first sale, a plan that covers a single trade, and adoption just before earnings.
- **Persistence and risk.** Before April 2023 the plan flag is a footnote match and adoption dates sit only in the footnote text, so the dates must be extracted from the raw data sets (`data/raw/sec/insider/`, footnotes file). Coverage of adoption dates will be partial.
- **Data.** `plan_fn` (before April 2023 a footnote text match, which also fires on "not pursuant to a plan": re-parse the footnote); raw footnotes in `data/raw/sec/insider/` for the adoption date; earnings dates.
- **Construction.** -1 for 120 sessions after a plan sale that starts within 30 days of adoption, or is the plan's only trade, or precedes that quarter's release. *Variants:* any large first-ever plan sale by a CEO; severity = number of flags.
- **Horizon.** 1-6 m.
- **Overlap.** IN6.
- **Evidence.** Larcker, Lynch, Quinn, Tayan & Taylor (2021), "Gaming the system" [V]: industry-adjusted -2.5% over 120 sessions for a cooling-off under 30 days, about -4% for single-trade plans, on 2016-2020 data. Jagolinzer (2009), Management Science [V].
- **Conviction 2.5; novelty high.**

#### IN8 · `insider_exercise_hold` — exercising options and keeping the shares
- **Thesis.** Exercising early and holding costs the option's time value and a tax bill. An executive does it only to start the capital-gains clock before good news. Exercise followed by immediate sale is the weak opposite.
- **Persistence and risk.** Over a quarter of exercised shares are held more than 30 days in the source paper, so events are plentiful. Risk: exercises near expiry are forced and carry nothing; they must be excluded.
- **Data.** Code `M` lines with `exercise_price`, `expiration_date`; same owner's `S` and `F` lines in the following 30 days.
- **Construction.** +value of shares exercised and still held 30 days later, for options with more than a year to expiry, scaled by market cap; known 30 days after the exercise. *Variants:* use the fraction held; CEO and CFO only; exercise-and-sell of far-from-expiry options as the negative leg.
- **Horizon.** 1-6 m.
- **Overlap.** IN1.
- **Evidence.** Aboody, Hughes, Liu & Su (2008), RAST [V]; Cicero (2009), JF [V].
- **Conviction 3; novelty high.**

#### IN9 · `insider_gift_timing` — large stock gifts
- **Thesis.** Executives time charitable gifts of stock at price peaks, since the tax deduction is the market value on the gift date. Large gifts therefore precede declines.
- **Persistence and risk.** Gifts may be reported late (on Form 5), and some are backdated, which weakens a real-time signal. Use the filing date.
- **Data.** Code `G`, non-derivative (43k lines in 2012-2019), disposals by officers and directors; value from the close.
- **Construction.** -1 for 60 sessions from the filing when the gift exceeds $1M and 5% of the holding. *Variants:* several insiders gifting within a quarter; gifts filed promptly on a Form 4 only (the filer wanted the date on record).
- **Horizon.** 1-3 m.
- **Overlap.** Momentum (gifts follow run-ups): residualise.
- **Evidence.** Yermack (2009), "Deductio ad absurdum", JFE [V]; Avci, Schipani, Seyhun & Verstein (2021), "Insider giving", Duke Law Journal [V, existence].
- **Conviction 2.5; novelty high.**

#### IN10 · `insider_indirect` — trades through family, trust and foundation accounts
- **Thesis.** Trades in indirectly owned accounts draw less scrutiny than an executive's own account and are reported with the same form. They earn more and predict earnings surprises and large price moves better.
- **Persistence and risk.** A single field separates them. About 10% of our lines are indirect.
- **Data.** `ownership == "I"`, `nature` text.
- **Construction.** Opportunistic net purchases (IN2) restricted to indirect accounts; or weight indirect trades twice. *Variants:* by `nature` (trust, spouse, LLC); sales only.
- **Horizon.** 1-3 m.
- **Overlap.** IN2.
- **Evidence.** Goldie, Jiang, Koch & Wintoki (2023), "Indirect insider trading", JFQA [V].
- **Conviction 3; novelty high.**

#### IN11 · `insider_hedge` — collars, forwards and swaps on own stock
- **Thesis.** An insider who hedges their holding with a collar or a prepaid forward has reduced exposure without a visible sale. Such hedges follow run-ups and precede abnormal declines.
- **Persistence and risk.** Very rare (about 1,300 swap-flagged lines in eight years); a component for a composite, not a book.
- **Data.** `equity_swap` flag; derivative lines whose `security_title` names a collar or forward contract.
- **Construction.** -1 for 120 sessions after a hedge covering at least 10% of the holding. *Variants:* add to IN6 as a "hidden sale".
- **Horizon.** 3-6 m.
- **Overlap.** IN6.
- **Evidence.** Bettis, Bizjak & Kalpathy (2015), "Why do insiders hedge their ownership?", Financial Management [M].
- **Conviction 2; novelty high.**

#### IN12 · `new_exec_first_buy` — a new chief's first purchase
- **Thesis.** A newly appointed CEO or CFO has just finished due diligence on the firm from the inside. A voluntary open-market purchase in the first months, beyond any sign-on grant, is a statement about what they found.
- **Persistence and risk.** Conjecture; perhaps a few dozen events a year. Some boards require purchases, which dilutes the signal.
- **Data.** Item-5.02 appointments in `events.parquet`; Form 3 date (`insider_holdings.parquet`); first code-`P` line within 126 sessions.
- **Construction.** +1 for 60 sessions after the first purchase by an officer whose Form 3 is less than 6 months old. *Variants:* externally hired only; new chiefs who do not buy after a 20% fall (negative).
- **Horizon.** 1-3 m.
- **Overlap.** IN1 (a subset with a different prior).
- **Evidence.** [C].
- **Conviction 2.5; novelty high.**

#### IN13 · `buyback_with_insider_selling` — the firm buys while insiders sell
- **Thesis.** A buyback that coincides with net insider selling is price support or dilution offset, not a signal of undervaluation. A buyback that coincides with insider buying is the real thing. The pair splits an event that has lost its unconditional drift.
- **Persistence and risk.** Both legs are public but live in different databases.
- **Data.** Quarterly repurchases (raw tag `PaymentsForRepurchaseOfCommonStock`, CA1); IN2 net trades over the same quarter.
- **Construction.** Repurchase intensity rank x sign of opportunistic insider net trades; short where the firm buys and insiders sell, long where both buy. *Variants:* announcement-dated version with CA2.
- **Horizon.** 3-6 m.
- **Overlap.** `net_issuance`, IN2, CA1, CA2.
- **Evidence.** Bonaimé & Ryngaert (2013), J. Corporate Finance [V]; Dittmar & Field (2015), JFE [V].
- **Conviction 3; novelty high.**

---

### CA. Capital allocation and financing

Raw company facts carry the financing tags the built fundamentals leave out (buyback payments, issuance proceeds, debt proceeds and repayments, stock compensation, option-exercise proceeds, remaining buyback authorisation); a sample of 250 CIKs showed 45-80% coverage for the main ones. `events.parquet` has offerings, shelf registrations, issuer tenders and item-3.02 and 2.03 8-Ks; the intraday round classified 11k prospectus covers by security type.

#### CA1 · `buyback_intensity_infreq` — actual repurchases, and who rarely makes them
- **Thesis.** Money spent matters more than money authorised. Firms that repurchase rarely do so when their shares are cheap and earn positive returns for up to three years; habitual repurchasers buy regardless of price. The library's `net_issuance` (gross 0.20) mixes the two and adds stock compensation.
- **Persistence and risk.** Unconditional buyback drift disappeared for 2003-2012 events (Fu & Huang 2016 [V]); the conditional version is what the later evidence supports.
- **Data.** `PaymentsForRepurchaseOfCommonStock` by quarter from raw company facts, at the 10-Q date; market cap.
- **Construction.** Quarterly repurchase / market cap, times (1 - share of the last 12 quarters with a repurchase). *Variants:* net payout yield (dividends plus repurchases minus issuance); repurchase in a quarter when the stock fell; exclude amounts that only offset option exercises.
- **Horizon.** 3-12 m; turnover 1%.
- **Overlap.** `net_issuance`, IN13.
- **Evidence.** Dittmar & Field (2015), JFE [V]; Boudoukh, Michaely, Richardson & Roberts (2007), JF [M].
- **Conviction 3; novelty medium.**

#### CA2 · `buyback_announce_cond` — announcements, conditioned
- **Thesis.** A new authorisation is cheap talk on average. It is informative when the stock is beaten down, idiosyncratic volatility is high (the option to time is worth more and the firm is harder to value), the amount is large, and insiders are not selling.
- **Persistence and risk.** As CA1. Risk: announcement detection from text needs care (renewals against new programmes).
- **Data.** Benzinga `buybacks` channel (8k articles) with Jev scores; 8-K items 8.01 and 7.01 text; size from the text; `ivol`; IN2.
- **Construction.** Event score = authorised amount / market cap x rank(-126-session return) x rank(ivol), zero if insiders were net sellers; hold 120 sessions. *Variants:* first authorisation in three years; accelerated programmes only (CA3); firms whose past completion rate was high (announced amounts were actually spent).
- **Horizon.** 1-12 m.
- **Overlap.** `rev_21d`, value, IN13.
- **Evidence.** Peyer & Vermaelen (2009), RFS [V]; Evgeniou, Junqué de Fortuny, Nassuphis & Vermaelen (2018), "Volatility and the buyback anomaly", J. Corporate Finance [V]; Bonaimé (2012), JFQA [V], on completion rates.
- **Conviction 3; novelty medium.**

#### CA3 · `issuer_tender_asr` — tenders and accelerated repurchases
- **Thesis.** A self-tender or an accelerated repurchase commits cash now and cannot be quietly abandoned, so it is a more credible signal than an open-market programme. Tenders are priced as if every holder will tender, which leaves a known anomaly around expiry.
- **Persistence and risk.** Small sample (232 issuer tender filings in 2012-2019; accelerated programmes need text detection). Accelerated repurchases used to manage EPS show no later outperformance.
- **Data.** `tender_offer_issuer` events; 8-K text for accelerated programmes; size from the offer.
- **Construction.** +1 from the announcement for 120 sessions, scaled by size / market cap. *Variants:* Dutch auctions only; skip accelerated programmes announced in a quarter where EPS would otherwise have missed (EA14 logic).
- **Horizon.** 1-6 m.
- **Overlap.** CA2.
- **Evidence.** Peyer & Vermaelen (2009) [V]; Bargeron, Kulchania & Thomas (2011), JFE [V]; Kurt (2018) [V].
- **Conviction 2.5; novelty medium.**

#### CA4 · `buyback_runway` — how much authorisation is left
- **Thesis.** A steady repurchaser that is about to exhaust its authorisation must either announce a new one (a small positive, predictable event) or stop buying (loss of a steady bid). Remaining authorisation over the recent pace gives the date.
- **Persistence and risk.** Conjecture. The tag is present for about a fifth of sampled firms; the rest state the figure in text.
- **Data.** `StockRepurchaseProgramRemainingAuthorizedRepurchaseAmount1` and repurchase payments from raw company facts; 10-Q dates.
- **Construction.** Quarters of runway = remaining / mean quarterly repurchase; for runway under 1.5, +1 in the 40 sessions around the next release (when renewals are announced) for firms that renewed every time in the past. *Variants:* negative for firms with falling free cash flow and a short runway (the stop case).
- **Horizon.** 1-2 m.
- **Overlap.** CA1, CA2.
- **Evidence.** [C].
- **Conviction 2; novelty high.**

#### CA5 · `buyback_blackout` — when the corporate bid is absent
- **Thesis.** Most firms stop repurchasing from about two weeks before quarter end until two sessions after the release. For firms whose repurchases are a meaningful share of their volume, a steady buyer vanishes and returns in a known window.
- **Persistence and risk.** Practitioner lore; the academic evidence I recall is mixed, and plans allow some buying during blackouts. A calendar effect of this kind is cheap to test.
- **Data.** Repurchase dollars (CA1) over 63-session dollar volume; expected release dates (EA7).
- **Construction.** For names where repurchases exceed 3% of volume: -1 in the blackout window, +1 for 10 sessions after it ends. *Variants:* scale by the share of volume; only names that fell during the blackout (the firm buys dips when it returns).
- **Horizon.** 5-15 d.
- **Overlap.** EA8 (the announcement window sits inside the blackout): test net of it.
- **Evidence.** [C]; practitioner notes only [M].
- **Conviction 2; novelty high.**

#### CA6 · `nef_xbrl` — net external financing
- **Thesis.** Firms raising net capital (equity plus debt) earn lower returns and disappoint on profitability; analysts are too optimistic about issuers. Firms returning capital do the opposite.
- **Persistence and risk.** Largely subsumed by total accruals in later work, and issuance drift has weakened. The debt leg is the less-used part.
- **Data.** Raw tags for stock issuance and repurchase, dividends, debt proceeds and repayments, by quarter, summed over 4 quarters; assets.
- **Construction.** -(net equity issuance + net debt issuance) / assets. *Variants:* debt leg only; change in leverage (rising leverage predicts lower returns, more so with high leverage); residual on `accruals`.
- **Horizon.** 6-12 m.
- **Overlap.** `net_issuance`, `accruals`, `asset_growth`.
- **Evidence.** Bradshaw, Richardson & Sloan (2006), JAE [V]; Cai & Zhang (2011), J. Corporate Finance [V].
- **Conviction 2.5; novelty low-medium.**

#### CA7 · `fin_event_score` — financing events as they happen
- **Thesis.** The same idea as CA6, dated from the event and not from the annual accounts: equity offerings, convertibles, private placements and new debt obligations each tell you management chose to raise outside capital now.
- **Persistence and risk.** Unconditional post-offering drift faded after 2003 [V]. On day 0, convertible issuance is the strong case: a short from the opening to the closing auction earns 51 bp (t 3.2, 8/8 years) from arbitrageurs' hedging, with no reversal over five sessions; common offerings show no day-one support [L]. The slow leg is the open question.
- **Data.** `offering`, `resale_offering`, `8k_3.02`, `8k_2.03` events; prospectus cover types from the intraday cache (931 common, 183 convertible, 138 preferred, 1,340 debt in 2012-2019).
- **Construction.** Sum over 126 sessions of event weights (common and convertible 1, private placement 1, new debt 0.5) x size / market cap; negative sign. *Variants:* convertibles issued with a concurrent buyback get half weight (less hedging pressure); equity raised after a run-up only; acquirers excluded.
- **Horizon.** 1-6 m.
- **Overlap.** CA6, `net_issuance`.
- **Evidence.** [L] `r2_edgar.md` I13-I14; Duca, Dutordoir, Veld & Verwijmeren (2012), JBF [V]; de Jong, Dutordoir & Verwijmeren (2011), JFE [V]; Hertzel, Lemmon, Linck & Rees (2002), JF [V].
- **Conviction 2.5; novelty medium.**

#### CA8 · `atm_overhang` — at-the-market programmes
- **Thesis.** An at-the-market programme is a standing order to sell new shares into the market over months, at management's discretion, typically into strength. It caps rallies and tells you management is content to sell at these prices. Unlike a marketed offering there is no pricing event to clear the overhang.
- **Persistence and risk.** On the announcement day, buying after an overnight programme prospectus loses 84 bp (t -2.6) on 58 events: a post hoc lead [L]. Programmes are concentrated in biotech and utilities within the universe. Whether the drag lasts is untested.
- **Data.** Prospectus covers typed as at-the-market in the intraday cache; share-count growth from cover-page counts to estimate usage.
- **Construction.** -1 from the prospectus for 126 sessions or until share count has grown by the programme size. *Variants:* stronger weight after a 63-session run-up; scale by programme size / market cap; stop when a 10-Q reports the programme complete.
- **Horizon.** 1-6 m.
- **Overlap.** CA7, CA9.
- **Evidence.** [L] `r2_edgar.md`; Billett, Floros & Garfinkel (2019), "At-the-market offerings", JFQA [V, existence]: by 2016 these were 63% of seasoned offerings by count.
- **Conviction 3; novelty high.**

#### CA9 · `runway_offering_risk` — who has to raise equity next
- **Thesis.** A loss-making firm with under a year of cash must issue. The offering comes at a discount and the stock falls on the launch; the need is visible in the accounts months ahead but the timing is not, and holders do not price a certain dilution until it is announced. Firms issue after run-ups, which makes the timing partly predictable.
- **Persistence and risk.** Concentrated in biotech and early-stage technology (perhaps 60-100 members at a time). Short-side borrow can be costly there. A positive readout or a partnership removes the need at once.
- **Data.** Cash and short-term investments, quarterly CFO and capex (`fundamentals.parquet`); `shelf_registration` events and `EFFECT` notices for a live shelf; past offerings.
- **Construction.** Runway = (cash + investments) / trailing-4-quarter burn; for runway under 5 quarters: score = -(1 / runway) x 1[live shelf] x (1 + rank of 63-session return); zero for 60 sessions after an offering (the need is met). *Variants:* long after the offering prices; exclude names with an at-the-market programme (CA8 handles them); pre-revenue firms only.
- **Horizon.** 1-3 m; turnover 2%.
- **Overlap.** `cash_prof` (same names on the short side, different timing), CA8, HC4.
- **Evidence.** DeAngelo, DeAngelo & Stulz (2010), "Seasoned equity offerings, market timing, and the corporate lifecycle", JFE [M]: a near-term cash need is the main driver of offerings. The return test is [C].
- **Conviction 3.5; novelty high.**

#### CA10 · `secondary_holder_sale` — sponsors selling down
- **Thesis.** When a private-equity sponsor or founder sells through a registered secondary, an informed holder is leaving and more supply is known to follow until the stake is gone. Each sale is at a discount. When the stake finally falls below 5%, the overhang is cleared.
- **Persistence and risk.** Conjecture on the multi-month pattern; a few hundred events. In the intraday test, secondaries after a gap looked better than primaries on day 0 (22 bp, t 0.8, 71 trades) [L], so the day-0 sign is not the same as the overhang sign.
- **Data.** `resale_offering` events and prospectus covers with selling holders (839 in 2012-2019); `stakes_filings.parquet` for the remaining percent.
- **Construction.** -1 for 60 sessions after a secondary while the seller still holds over 10%; +1 for 60 sessions after the filing that takes the seller below 5%. *Variants:* count of sell-downs so far; with a concurrent company buyback of part of the block (positive).
- **Horizon.** 1-3 m.
- **Overlap.** CA7; the other agent's ownership signals.
- **Evidence.** [C]; Field & Hanka (2001), JF [V], for the related lock-up effect.
- **Conviction 2.5; novelty high.**

#### CA11 · `div_change_drift` — initiations, large raises and cuts
- **Thesis.** A dividend change is a costly commitment about future cash flow; the market under-reacts.
- **Persistence and risk.** Initiation drift is insignificant value-weighted and not robust across subsamples [V], so expect little in the top 1000. Cuts and omissions are the better half.
- **Data.** `data/raw/dividends.parquet` (declaration, ex and pay dates, amount, frequency, type); the declaration date is a date only, so use the next session.
- **Construction.** +1 for initiations (first regular dividend in 2 years) and raises above 15%; -1 for cuts and for a missed expected declaration; hold 120 sessions. *Variants:* cuts only; specials excluded; weight by yield.
- **Horizon.** 3-12 m.
- **Overlap.** Dividend-yield style, CA12.
- **Evidence.** Michaely, Thaler & Womack (1995), JF [V]: +7.5% and -11.0% over 12 months; Boehme & Sorescu (2002), JF [V].
- **Conviction 2; novelty low.**

#### CA12 · `div_raise_miss` — the raise that did not come
- **Thesis.** Many firms raise their dividend once a year in the same quarter. When the usual declaration arrives unchanged, or the raise is well below the firm's habit, the board is signalling caution without any event that a database would flag as a cut. A declaration later than the firm's habitual date carries the same message.
- **Persistence and risk.** Conjecture on returns; the timing result is old and small-sample. The signal is specific and costs nothing to compute.
- **Data.** Declaration history per security in `dividends.parquet` (declaration dates present for about 70% of regular dividends).
- **Construction.** Expected raise = median of the last 4 annual raises, expected in the habitual quarter; score = (actual - expected raise) in percent, standardised; -1 extra for a declaration more than 10 sessions late. *Variants:* firms with 5 or more consecutive annual raises only; raise acceleration as the positive leg.
- **Horizon.** 1-6 m; turnover 1%.
- **Overlap.** CA11, dividend-yield style.
- **Evidence.** Kalay & Loewenstein (1986) on late announcements [S]; otherwise [C].
- **Conviction 3; novelty high.**

#### CA13 · `payout_funding_gap` — payouts the business does not fund
- **Thesis.** Dividends plus buybacks in excess of free cash flow are paid from borrowing or the cash pile. That can run for years but ends in a cut or a stop, and it raises leverage while flattering EPS.
- **Persistence and risk.** With low rates in 2012-2019, leveraged payouts were rewarded for long stretches; expect the signal to work mainly when credit tightens. A regime-conditional alpha.
- **Data.** `dividends_paid_ttm`, `cfo_ttm`, `capex_ttm` (fundamentals); repurchases and net debt issuance (raw tags).
- **Construction.** -(dividends + repurchases - (CFO - capex)) / market cap, for firms where the gap has been positive for 2 years and debt rose. *Variants:* interact with a credit-spread regime from the macro data; high-leverage half only.
- **Horizon.** 6-12 m.
- **Overlap.** CA6, FN12, leverage style.
- **Evidence.** [C].
- **Conviction 2.5; novelty medium.**

#### CA14 · `employee_exercise` — rank-and-file option exercises
- **Thesis.** Broad-based employees exercise options when they think the stock is high. Their combined exercises show up as cash proceeds in the financing section. A spike relative to the firm's history, beyond what the price run-up explains, predicts lower returns.
- **Persistence and risk.** Options have given way to restricted stock since about 2015, so the signal thins out over time. Known only at the 10-Q.
- **Data.** `ProceedsFromStockOptionsExercised` (raw company facts); the excess-tax-benefit tag as a second proxy before 2017.
- **Construction.** Quarterly proceeds / market cap, z-scored against the firm's last 12 quarters, residualised on the 126-session return; negative sign. *Variants:* technology and healthcare only (where options are broad-based); employee purchase-plan proceeds as a positive.
- **Horizon.** 3-6 m.
- **Overlap.** IN6, momentum.
- **Evidence.** Huddart & Lang (2003), "Information distribution within firms: evidence from stock option exercises", JAE [M]; Babenko & Sen (2016), Management Science [M].
- **Conviction 2.5; novelty high.**

---

### EV. Corporate events and governance

#### EV1 · `gov_distress_score` — a running count of warning filings
- **Thesis.** Auditor resignations, non-reliance notices, exchange deficiency notices, debt acceleration, impairments, late-filing notices and abrupt CFO exits each say the same thing about controls and financial condition. One is noise; several in a year are a pattern that long-only holders act on slowly.
- **Persistence and risk.** On day 0 the pooled short earns 17.4 bp (t 2.1, 7/8 years), carried by rare non-reliance and acceleration filings; covenant relief had the opposite sign (it is good news) [L]. The slow version is untested and the events are sparse in a top-1000 universe.
- **Data.** `events.parquet` items 4.01, 4.02, 3.01, 2.04, 2.06, `late_filing`, `periodic_amendment`; the Jev typed cache for 8-K classes (`data/research/news_jev/r2_edgar/typed`).
- **Construction.** Sum of severity weights over the trailing 252 sessions with a 126-session half-life; negative sign; active only when at least two distinct types have fired. *Variants:* drop covenant relief; add material-weakness language from Item 9A (needs a new text section); add FB4.
- **Horizon.** 1-6 m; turnover 1%.
- **Overlap.** FB5, EV2, distress and volatility styles.
- **Evidence.** [L] `r2_edgar.md` I8; Whisenant, Sankaraguruswamy & Raghunandan (2003) on auditor-change 8-Ks [S].
- **Conviction 3; novelty medium-high.**

#### EV2 · `cfo_exit_abrupt` — the CFO leaves without a story
- **Thesis.** A CFO who resigns effective immediately, with no successor named and no stated reason, has often lost a disagreement about the numbers. Planned retirements with a named successor carry nothing.
- **Persistence and risk.** Day 0 is weak (10.6 bp, t 1.4, on 587 overnight CFO exits [L]); the sweep found no verified drift study. The LLM typing of abrupt against planned is the whole idea.
- **Data.** Item-5.02 8-K text (already fetched for overnight filings in 2012-2019); Jev typed class `CFO exit`.
- **Construction.** -1 for 60 sessions after an exit typed as abrupt (section 5). *Variants:* exit within 30 sessions before a release; exit followed by a late filing; CEO exits typed the same way.
- **Horizon.** 1-3 m.
- **Overlap.** EV1.
- **Evidence.** [L]; otherwise [C].
- **Conviction 2.5; novelty high.**

#### EV3 · `bigbath_reset` — new chief, big write-offs, then a low bar
- **Thesis.** An incoming CEO takes every available charge in the first two quarters, blames the predecessor and resets guidance low. Later quarters then beat a depressed base.
- **Persistence and risk.** A long-standing accounting result on the earnings pattern; the return test is my conjecture. Few events a year.
- **Data.** Item-5.02 appointments typed as an external CEO hire; items 2.05 and 2.06; the size of the gap between GAAP and street EPS (EA13) in the next two quarters.
- **Construction.** +1 from the second release after the appointment for 252 sessions, when charges in the first two quarters exceed 2% of assets. *Variants:* require IN12 (the new chief buys); exclude firms with EV1 flags.
- **Horizon.** 6-12 m.
- **Overlap.** EA13 (opposite sign on the same charges, at a different time: say so in the combiner).
- **Evidence.** Pourciau (1993), "Earnings management and nonroutine executive changes", JAE [M].
- **Conviction 2; novelty high.**

#### EV4 · `acq_vs_organic_growth` — two kinds of asset growth
- **Thesis.** The investment anomaly says growing firms underperform, but `asset_growth` had the wrong sign in 2012-2019 in this universe. My reading: organic investment by firms with high returns on capital was rewarded, while growth bought through acquisitions (goodwill, stock-financed deals) kept its negative sign. Splitting the two should recover a signal from a factor that looks dead.
- **Persistence and risk.** A decomposition of a known factor; the acquisition half has long-run support. Risk: this is an explanation fitted to one decade.
- **Data.** Raw tags `PaymentsToAcquireBusinessesNetOfCashAcquired`, `Goodwill`, intangibles; `capex_ttm`, `rnd_ttm`, `assets`.
- **Construction.** Acquired growth = (acquisition spend + change in goodwill and intangibles) / lagged assets, negative sign; organic growth = (capex + R&D - depreciation) / lagged assets x rank(`cash_prof`), positive sign; test each and the difference. *Variants:* stock-financed deals only (EV10); serial acquirers (3 or more years of spend).
- **Horizon.** 6-12 m.
- **Overlap.** `asset_growth`, `cash_prof`.
- **Evidence.** Loughran & Vijh (1997), JF [V]; Titman, Wei & Xie (2004), JFQA [V]; the split is [C].
- **Conviction 3; novelty medium-high.**

#### EV5 · `goodwill_impairment_risk` — write-downs waiting to happen
- **Thesis.** Under current rules goodwill is written down late, at management's discretion. Firms with a lot of goodwill, weak profitability and a market value near or below book are carrying an impairment the market has not fully priced.
- **Persistence and risk.** The published evidence is for 2003-2009; in a top-1000 universe few firms trade below book. The write-down itself is non-cash, so the signal is really about the earnings weakness it confirms.
- **Data.** `Goodwill` (raw tag, about 70% of sampled firms), `assets`, `equity`, `op_income_ttm`, market cap.
- **Construction.** -rank(goodwill / assets) x rank(-ROA) x 1[book-to-price in the top third]. *Variants:* segment-level operating losses from `segments.parquet`; goodwill added in the last 3 years only; exit after an item-2.06 8-K.
- **Horizon.** 6-12 m.
- **Overlap.** `value_composite` (opposite side of cheap, goodwill-heavy names), EV4.
- **Evidence.** Li & Sloan (2017), "Has goodwill accounting gone bad?", RAST [V].
- **Conviction 3; novelty medium-high.**

#### EV6 · `sp500_eligibility` — first-time eligibility for the index
- **Thesis.** The S&P 500 requires positive GAAP earnings over the last four quarters and in the latest quarter. A large, liquid non-member that crosses that line becomes a candidate, and anticipatory buying may start before any announcement.
- **Persistence and risk.** The inclusion effect itself has shrunk to under 1% [V], so there is little to anticipate. Low prior; listed because the inputs are on disk.
- **Data.** `net_income_q` (four-quarter sum and latest), market cap rank, `events_sp500.parquet` for membership.
- **Construction.** +1 for 60 sessions after the release that first satisfies the earnings rule, for non-members above the size threshold. *Variants:* only when a deletion slot is known (a member is being acquired).
- **Horizon.** 1-3 m.
- **Overlap.** `sue` (the eligibility quarter is usually a positive surprise).
- **Evidence.** Greenwood & Sammon (2025), "The disappearing index effect", JF [V].
- **Conviction 1.5; novelty medium.**

#### EV7 · `spinoff_window` — parents and spun-off companies
- **Thesis.** Index funds and holders who received shares they did not choose sell the new company in its first weeks; both parent and child are then more focused businesses with new incentives.
- **Persistence and risk.** A spun-off company needs about a year of history to enter the universe, so only parents are tradable at first. Evidence since 2000 is mixed and outlier-dependent.
- **Data.** `spinoff_registration` and `spinoff_listing` events; the clean layer's 81 spin-off factors.
- **Construction.** Parent: +1 from the Form 10 effectiveness to 126 sessions after the distribution. *Variants:* child from the session it enters the universe; parents whose insiders buy after the split.
- **Horizon.** 6-12 m.
- **Overlap.** None.
- **Evidence.** Cusatis, Miles & Woolridge (1993) (catalogue E13); McConnell and co-authors (2015) [S].
- **Conviction 2; novelty low.**

#### EV8 · `vote_dissent` — shareholder votes
- **Thesis.** Low support for pay or directors and passing governance proposals mark a board under pressure to change. Passing a governance proposal adds about 1.3% on the vote day in a close-vote design, with a larger implied value.
- **Persistence and risk.** Most of the effect is on the vote day, at an unknown time; a drift afterwards is conjecture. Needs vote counts parsed from item-5.07 text.
- **Data.** Item-5.07 8-Ks (14k in 2012-2019); vote tables in the text.
- **Construction.** +1 for 60 sessions after a governance proposal passes against the board's recommendation; -1 after pay support below 70%. *Variants:* with a 13D holder present (the other agent's data).
- **Horizon.** 1-3 m.
- **Overlap.** None.
- **Evidence.** Cuñat, Giné & Guadalupe (2012), "The vote is cast", JF [V].
- **Conviction 1.5; novelty high.**

#### EV9 · `split_announce_drift` — forward splits
- **Thesis.** A split signals management's confidence and draws retail attention; the old literature found a drift after the announcement.
- **Persistence and risk.** Largely gone since 2000 and splits were rare in 2012-2019. A small-sample event.
- **Data.** Benzinga news for the announcement date; `data/raw/splits.parquet` for the execution date.
- **Construction.** +1 from the announcement to the execution date, then -1 for 10 sessions (attention fades). *Variants:* reverse splits excluded (too few in the universe).
- **Horizon.** 2-8 w.
- **Overlap.** Momentum (splits follow run-ups).
- **Evidence.** Ikenberry, Rankine & Stice (1996) (catalogue E10).
- **Conviction 1.5; novelty low.**

#### EV10 · `acquirer_stock_deal` — paying with shares
- **Thesis.** A firm that pays with its own stock believes the stock is rich; acquirers in stock mergers underperform for years, while cash tender acquirers do not.
- **Persistence and risk.** On day 0 the short was inconclusive (21 bp, t 0.8, 49 large deals) [L]. The long-run evidence is from 1970-1989. A registration on Form S-4 identifies a stock deal without any text work.
- **Data.** `merger_registration` events (about 1,100 original S-4s in 2012-2019; `role` is empty, and many S-4s register exchange notes and not a merger, so confirm with `merger_communication` filings or the cover text); deal size from the Jev typed class; third-party tender offers for the cash case.
- **Construction.** -1 for 252 sessions from the S-4 for deals above 10% of the acquirer's market cap; +0.5 for cash tender acquirers. *Variants:* exit at completion; only acquirers in the top third of valuation.
- **Horizon.** 6-12 m.
- **Overlap.** EV4, `net_issuance`.
- **Evidence.** Loughran & Vijh (1997), JF [V]: -25% five-year excess return for stock-merger acquirers; Savor & Lu (2009), JF [V].
- **Conviction 2.5; novelty medium.**


---

### FN. Fundamental signals with a specific accounting mechanism

The built `fundamentals.parquet` has 38 items. Most signals below need tags that are only in raw company facts (`data/raw/sec/companyfacts/*.json.gz`): payables, deferred revenue, tax items, stock compensation, inventory components, allowances, debt maturities, goodwill. Coverage in a 250-CIK sample of pre-2020 filings is given per idea. Each raw fact carries its own `filed` date, so point-in-time handling is the same as for the built items: usable from the session after the filing unless accepted before 15:30. Annual-only tags (maturity tables, tax footnotes, pensions) update once a year.

#### FN1 · `ccc_spread` — cash conversion cycle
- **Thesis and mechanism.** Days of inventory plus days of receivables minus days of payables measures how long a firm finances its own operations. A short cycle means customers and suppliers fund the business; a lengthening one is an early sign of weak demand or lost bargaining power. It is a working-capital signal that the accrual anomaly only partly captures, since `accruals` looks at changes and this looks at the level and the mix.
- **Persistence and risk.** The published premium is 5-7% a year, survives standard factor models and is reported to hold among large firms. Sector differences are large (retail against software), so it must be ranked within industry. Risk: it overlaps with profitability, which this universe already rewards.
- **Data.** `inventory`, `receivables`, `cogs`, `revenue_ttm` (built); `AccountsPayableCurrent` (raw; 158/250).
- **Construction.** CCC = 365 x (inventory/COGS + receivables/revenue - payables/COGS), ranked within sector; negative sign. *Variants:* four-quarter change in CCC; payables leg alone (stretching suppliers can be distress: test the sign); exclude financials and firms with no inventory.
- **Horizon / turnover / capacity.** 6-12 m; turnover under 1% a day; capacity high.
- **Overlap.** `accruals`, `cash_prof`, `gross_prof`. Report the alpha net of all three.
- **Evidence.** Wang (2019), "The cash conversion cycle spread", JFE [V].
- **Conviction 3.5; novelty medium-high.**

#### FN2 · `def_rev_growth` — growth in deferred revenue
- **Thesis.** Cash collected before revenue is recognised sits in deferred revenue. Its growth is next quarter's revenue already in the bank, and the margin on it is high because the selling cost has been expensed. Investors anchor on reported revenue and under-react. In subscription software, billings (revenue plus the change in deferred revenue) is the number specialists watch, yet the generalist reaction is to revenue against consensus.
- **Persistence and risk.** Only about 40% of sampled firms report the tag, concentrated in software, services and media, so this is a sector sleeve. The 2018 revenue standard renamed the tag to contract liabilities and changed some balances: splice the two tags and skip the transition quarter.
- **Data.** `DeferredRevenueCurrent` (95/250) and `ContractWithCustomerLiabilityCurrent` (76/250), plus the non-current tags; `revenue_q`.
- **Construction.** (Change in deferred revenue over 4 quarters) / trailing revenue, minus revenue growth; ranked within sector. *Variants:* billings surprise against a seasonal random walk; current portion only; the sign flip when deferred revenue falls while revenue still grows (pull-forward).
- **Horizon.** 3-6 m; turnover 1%.
- **Overlap.** `sue_rev`, `accruals` (a rise in deferred revenue lowers accruals, so part of the accrual alpha may be this).
- **Evidence.** Zhong, Wang & Ning (2016) on under-reaction to deferred revenue changes [V]; Prakash & Sinha (2013), CAR [citation only].
- **Conviction 3.5; novelty high.**

#### FN3 · `rpo_coverage` — remaining performance obligations
- **Thesis.** Since 2018 firms disclose contracted revenue not yet recognised. The ratio to trailing revenue and its growth is a backlog measure with audited numbers. The older backlog literature found that the market over-weights backlog; no return study of the new disclosure turned up in the sweep, so the sign is open.
- **Persistence and risk.** Only two in-sample years (2018-2019) and about 16% tag coverage: it cannot be validated in-sample on its own. Record it for the period after the holdout is opened.
- **Data.** `RevenueRemainingPerformanceObligation` (41/250), from 2018.
- **Construction.** Four-quarter growth in the obligation minus revenue growth. *Variants:* the share due within 12 months where disclosed; combine with FN2 as one "contracted growth" score.
- **Horizon.** 3-6 m.
- **Overlap.** FN2.
- **Evidence.** Rajgopal, Shevlin & Venkatachalam (2003), RAST [V], on order backlog (the market over-prices it); the new disclosure is [C].
- **Conviction 2; novelty high.**

#### FN4 · `tax_surprise` — tax expense as a second earnings signal
- **Thesis.** Tax expense is computed on taxable income, which is harder to manage than book income. A seasonally differenced rise in tax expense says that real profits rose, and it predicts returns after controlling for the earnings surprise. A fall in the effective rate that produces an EPS beat is low quality and reverses.
- **Persistence and risk.** The 2017 tax law makes late 2017 and 2018 unusable without care (remeasurement of deferred taxes, the repatriation charge): drop those quarters or use cash taxes. The effect is partly a quality filter on `sue`.
- **Data.** `IncomeTaxExpenseBenefit` (207/250) by quarter; `IncomeTaxesPaidNet` (117/250); `assets`; pretax income = net income plus tax.
- **Construction.** (Tax expense this quarter - same quarter last year) / lagged assets, residualised on `sue`. *Variants:* cash taxes paid in place of expense; an "ETR-driven beat" flag (EPS surprise positive only because the rate fell: negative); loss firms excluded.
- **Horizon.** 1-3 m; turnover 2%.
- **Overlap.** `sue`, `sue_rev`, EA1.
- **Evidence.** Thomas & Zhang (2011), "Tax expense momentum", JAR [V]; Lev & Nissim (2004), TAR [V], weaker in later samples.
- **Conviction 3.5; novelty high.**

#### FN5 · `val_allowance_release` — the allowance against deferred tax assets
- **Thesis.** A firm with past losses books an allowance against its tax assets when it doubts it will earn enough to use them, and releases it when management and the auditor conclude that profits are now more likely than not. Both are private forecasts of taxable income made under audit. For loss firms the allowance change predicts whether losses persist.
- **Persistence and risk.** Annual footnote, so slow. A release inflates one quarter's EPS, which some investors misread as operating strength: the release quarter's surprise should be discounted while the multi-year signal is positive.
- **Data.** `DeferredTaxAssetsValuationAllowance` (179/250), annual; deferred tax assets gross.
- **Construction.** -(change in allowance) / assets for firms with a loss in any of the last 3 years; long releases, short increases. *Variants:* a new full allowance (first time above 80% of deferred tax assets) as a distress flag; exclude the release quarter from EA1.
- **Horizon.** 6-12 m.
- **Overlap.** `droa`, profitability.
- **Evidence.** Dhaliwal, Kaplan, Laux & Weisbrod (2013), "The information content of tax expense for firms reporting losses", JAR [V].
- **Conviction 2.5; novelty high.**

#### FN6 · `inventory_composition` — raw materials against finished goods
- **Thesis.** Total inventory growth is a known negative signal. The components point in opposite directions: a build in raw materials and work in progress means management is producing into expected demand; a build in finished goods means goods are not selling and markdowns follow.
- **Persistence and risk.** Manufacturers only (36-51 of 250 sampled firms report components). A sleeve for industrials, technology hardware and consumer goods.
- **Data.** `InventoryRawMaterials…`, `InventoryWorkInProcess…`, `InventoryFinishedGoods…` (raw tags); `cogs`.
- **Construction.** (Growth in raw materials and work in progress) - (growth in finished goods), each scaled by COGS, four-quarter change. *Variants:* finished goods days alone, negative; with falling gross margin (EA17) as confirmation.
- **Horizon.** 3-6 m.
- **Overlap.** `accruals` (inventory is its largest part), `asset_growth`.
- **Evidence.** Thomas & Zhang (2002), "Inventory changes and future returns", RAST [V]; the component split is from the fundamental-analysis literature (Lev & Thiagarajan 1993 [M]) and decayed in aggregate (Dorey, Kim & Shin 2017 [V]).
- **Conviction 2.5; novelty medium-high.**

#### FN7 · `dso_shock` — receivables growing faster than sales
- **Thesis.** A jump in days sales outstanding means revenue was booked on looser terms or pulled forward at quarter end. The next quarter pays for it.
- **Persistence and risk.** An old red flag (it is one leg of the Beneish score), weak on average after 2000. The useful part is the event: a large jump in a quarter that just met consensus.
- **Data.** `receivables`, `revenue_q`; EA14's small-beat flag.
- **Construction.** Seasonal change in DSO (this quarter against the same quarter last year), z-scored against the firm's history; negative sign. *Variants:* only when the revenue surprise was within +/-1% of consensus; unbilled receivables where tagged; with FN2 falling (both say pull-forward).
- **Horizon.** 1-3 m.
- **Overlap.** `accruals`, EA14.
- **Evidence.** Beneish (1999) [M]; Abarbanell & Bushee (1998) [V, decayed].
- **Conviction 2.5; novelty medium.**

#### FN8 · `reserve_release` — earnings from shrinking reserves
- **Thesis.** Cutting the bad-debt allowance or the warranty accrual relative to the business it covers adds to earnings without any cash. Surprises built on reserve releases reverse; firms that add to reserves in good quarters are storing earnings.
- **Persistence and risk.** Coverage is partial (allowance 128/250, warranty 31/250), and banks need their own treatment (loan-loss reserves; skip them here).
- **Data.** `AllowanceForDoubtfulAccountsReceivableCurrent`, `ProductWarrantyAccrual` (raw); `receivables`, `revenue_ttm`.
- **Construction.** Change in (allowance / gross receivables) and in (warranty accrual / revenue), four-quarter; positive sign for reserve builds. *Variants:* interact with a small EPS beat (EA14); use as a discount on EA1.
- **Horizon.** 3-6 m.
- **Overlap.** `accruals`.
- **Evidence.** [C] on returns; the earnings-management use of these reserves is standard in the accounting literature [M].
- **Conviction 2; novelty high.**

#### FN9 · `opex_stickiness` — costs that do not fall with sales
- **Thesis.** Selling and administrative costs rise with sales but fall less when sales fall. A rising cost ratio in a quarter of falling sales is read as bad cost control, yet it can mean management expects sales to return and is keeping capacity. The reverse case, costs cut hard while sales still grow, flatters margins now at the expense of later growth.
- **Persistence and risk.** The evidence on the positive reading is a citation I could not check; the sign is an empirical question here.
- **Data.** `sga`, `revenue_q`, `op_income_q`.
- **Construction.** Seasonal change in SG&A / revenue, split by the sign of revenue growth: positive weight when revenue fell (retained capacity), negative when revenue rose (cost bloat). *Variants:* operating leverage (fixed-cost share from a rolling regression of costs on sales) times recent revenue surprise: high-leverage firms' revenue beats are worth more.
- **Horizon.** 3-6 m.
- **Overlap.** `sue_rev`, FN10.
- **Evidence.** Anderson, Banker & Janakiraman (2003), "Are selling, general and administrative costs sticky?", JAR [V]; Anderson, Banker, Huang & Janakiraman (2007) on the return implication [citation only]; Novy-Marx (2011), "Operating leverage", Review of Finance [V].
- **Conviction 2.5; novelty medium-high.**

#### FN10 · `org_capital` — organisation capital and research ability
- **Thesis.** Part of SG&A is investment in people, processes and brands that accounting expenses at once. Firms with a large capitalised stock of it relative to assets earn higher returns (the capital is embodied in key staff who can leave, so holders bear a risk). Separately, firms whose past R&D reliably turned into sales growth are under-valued when they spend more on R&D.
- **Persistence and risk.** A slow characteristic, closer to a style than an alpha; useful as a conditioner on `value_composite`, which misses intangibles and had the wrong sign in-sample.
- **Data.** `sga`, `rnd`, `revenue` history from 2009 (XBRL) in the built items.
- **Construction.** Capitalise 30% of SG&A at 15% depreciation; rank stock / assets within industry. *Variants:* research ability = slope of sales growth on lagged R&D / sales over the firm's history, times current R&D intensity (PT4 uses the same regression with patents); an intangibles-adjusted book value for `value_composite`.
- **Horizon.** 12 m.
- **Overlap.** `gross_prof`, `rx_sim_rd_mom12_1`, PT1, PT4.
- **Evidence.** Eisfeldt & Papanikolaou (2013), "Organization capital and the cross-section of expected returns", JF [V]: 4.6% a year; Cohen, Diether & Malloy (2013), "Misvaluing innovation", RFS [V].
- **Conviction 3; novelty medium.**

#### FN11 · `sbc_adjusted_quality` — profitability after stock compensation
- **Thesis.** `cash_prof` is the library's best fundamental alpha, and operating cash flow adds back stock compensation. For heavy issuers that overstates what owners keep: the cost shows up as dilution or as buybacks that only hold the share count flat. Subtracting stock compensation should sharpen the signal exactly where it is most exposed (technology and biotech).
- **Persistence and risk.** In 2012-2019 heavy stock-compensation firms were the market's winners, so the adjustment may have hurt in-sample; it is a statement about what the factor measures, to be tested with that in mind.
- **Data.** `ShareBasedCompensation` (raw; 195/250), `cfo_ttm`, `capex_ttm`, `assets`.
- **Construction.** (CFO - stock compensation) / assets as a replacement for `cash_prof`; and the difference between the two as its own signal. *Variants:* stock compensation / revenue ranked within sector, negative; buybacks net of stock compensation as the true payout in CA1.
- **Horizon.** 6-12 m.
- **Overlap.** `cash_prof` (a correction of it), `net_issuance`.
- **Evidence.** [C]; practitioner debate only.
- **Conviction 3; novelty medium-high.**

#### FN12 · `debt_maturity_wall` — debt due within a year
- **Thesis.** A large share of debt maturing in the next 12 months, against thin cash and coverage, forces a refinancing at whatever the market offers. In calm credit markets nothing happens; when spreads widen these names fall first. Published results disagree on the unconditional sign (one paper finds a premium for long-maturity firms, another for short-maturity ones), which points to a regime-conditional signal.
- **Persistence and risk.** Low rates made refinancing easy through most of 2012-2019, so the in-sample test has few stress months (2015-16 energy, late 2018).
- **Data.** `LongTermDebtMaturitiesRepaymentsOfPrincipalInNextTwelveMonths` (121/250), current debt tags, `cash`, `InterestExpense` (168/250), `op_income_ttm`; a credit-spread series from the macro data.
- **Construction.** (Debt due in 12 months - cash) / market cap for firms with interest coverage under 3; negative sign, scaled by the 63-session change in the high-yield spread. *Variants:* unconditional; exit after an item-2.03 or debt-prospectus event (refinanced); revolver headroom from `LineOfCreditFacilityRemainingBorrowingCapacity` (47/250).
- **Horizon.** 3-12 m.
- **Overlap.** Leverage and volatility styles, CA13.
- **Evidence.** Chaderina, Weiss & Zechner (2022), "The maturity premium", JFE [V]; Friewald, Nagler & Wagner (2022), "Debt refinancing and equity returns", JF [V] (opposite unconditional signs).
- **Conviction 2.5; novelty high.**

#### FN13 · `roic_reinvestment` — returns on the capital just added
- **Thesis.** The investment anomaly failed in-sample because the market paid for growth. What should still matter is the return earned on new capital: the change in operating profit over the change in invested capital across three years. High incremental returns with heavy reinvestment is the compounding case; heavy investment at low incremental returns is where the old anomaly should survive.
- **Persistence and risk.** Noisy for firms with small changes in capital; needs winsorising and a minimum investment rate.
- **Data.** `op_income_ttm`, `assets`, `current_liabilities`, `cash`, `capex_ttm`, `rnd`.
- **Construction.** Incremental ROIC = (operating income now - 3 years ago) / (invested capital now - 3 years ago), for firms whose capital grew over 15%; rank x rank of the reinvestment rate. *Variants:* the low-return, high-investment corner as a short-only signal; R&D capitalised.
- **Horizon.** 12 m.
- **Overlap.** `asset_growth`, `roe`, `droa`, EV4.
- **Evidence.** [C]; related to Titman, Wei & Xie (2004) [V] and to the investment and profitability factors.
- **Conviction 2.5; novelty medium.**

#### FN14 · `moat_persistence` — profitability that competitors cannot reach
- **Thesis.** High margins revert unless something protects them. A firm with high profitability and few close product-market peers (low total text-based similarity to others) keeps its margins; the same margins in a crowded product space attract entry. The market prices current profitability and under-weights how long it will last.
- **Persistence and risk.** Similarity scores are annual and from 10-K text, so slow. The Hoberg-Phillips file runs to 2023 and each year's scores come from that year's 10-Ks: lag by a year to be safe.
- **Data.** `tnic3` links (sum of similarity per firm, by year) in `data/clean/links`; `gross_prof`, `cash_prof`; margin volatility from `fundamentals`.
- **Construction.** rank(`cash_prof`) x rank(-total similarity) x rank(-std of gross margin over 12 quarters). *Variants:* change in total similarity (rising = new entrants, negative; this is TX14's cousin); profitable firms only.
- **Horizon.** 12 m.
- **Overlap.** `gross_prof`, `cash_prof`, `rx_sim_*` (same links, different use).
- **Evidence.** Hoberg & Phillips (2016), JPE [M], for the data and for product-market fluidity; the return test is [C].
- **Conviction 2.5; novelty high.**

#### FN15 · `hidden_liabilities` — pension deficits and leases
- **Thesis.** Before 2019 operating leases were off the balance sheet, and pension deficits sit in a footnote. Both are debt. Firms with large hidden obligations relative to market value look cheaper and less levered than they are; the published work finds under-funded firms earn lower returns and lease-heavy firms carry more risk than their reported leverage shows.
- **Persistence and risk.** The pension tag is sparse (27/250) and the effect is concentrated in old industrials. The lease standard change in 2019 removes the lease half going forward (it becomes plain leverage).
- **Data.** `DefinedBenefitPlanFundedStatusOfPlan` (27/250), `OperatingLeasesFutureMinimumPaymentsDue` (186/250), annual.
- **Construction.** -(pension deficit + lease commitments discounted at 6%) / market cap, ranked within sector. *Variants:* adjust `ebit_ev` and leverage for both; pension deficit change after a year of falling rates (deficits grow mechanically and contributions follow).
- **Horizon.** 12 m.
- **Overlap.** Leverage style, `ebit_ev`.
- **Evidence.** Franzoni & Marin (2006), "Pension plan funding and stock market efficiency", JF [V]; Dogan (2016) on operating leases [V].
- **Conviction 2; novelty medium-high.**

#### FN16 · `btd_quality` — book income far above taxable income
- **Thesis.** When book income greatly exceeds the income implied by the tax bill, the difference is accruals and judgement. Large positive book-tax differences mark less persistent earnings; investors treat them as if they were as durable as the rest.
- **Persistence and risk.** The 2017 tax law breaks the mapping from tax expense to taxable income (the rate changed from 35% to 21%, with one-off items). Use year-specific rates and drop the transition year.
- **Data.** Current tax expense (raw tag `CurrentIncomeTaxExpenseBenefit`, annual) or `IncomeTaxesPaidNet`; pretax income; `UnrecognizedTaxBenefits` (186/250) for the aggressive-planning variant.
- **Construction.** -(pretax book income - current tax / statutory rate) / assets, top and bottom quintile only. *Variants:* growth in unrecognised tax benefits (aggressive positions; negative); cash effective rate below 10% for three years.
- **Horizon.** 12 m.
- **Overlap.** `accruals`, FN4.
- **Evidence.** Hanlon (2005), "The persistence and pricing of earnings, accruals, and cash flows when firms have large book-tax differences", TAR [V].
- **Conviction 2.5; novelty high.**

---

### SG. Segments, geography and customers

`segments.parquet` has revenue by axis for 1,879 CIKs: business segments (1,458), geography (1,297), product or service (1,245) and major customers (181), each with a `known` date and a `custom` flag for company-specific members. Geographic members are free text ("Europe", "EMEA", "China", "Rest of world") and need a mapping table to countries, regions and currencies; that mapping is the main build cost. Country and currency ETFs (EWJ, EWG, EWU, FXI, EWZ, EEM, EFA, FXE, FXY and others) are in the raw grouped-daily files though not in the clean ETF set.

#### SG1 · `geo_segment_mom` — foreign markets weighted by where the firm sells
- **Thesis and mechanism.** A firm selling 30% in Europe and 20% in China is exposed to those economies, but US investors price it mainly off US news and its US industry. Returns of the regional markets, weighted by the firm's sales mix, lead the stock by weeks. The other side is investors who do not process the geographic note.
- **Persistence and risk.** The original result is about 0.8% a month on 1999-2010 data across all sizes; multinationals in a top-1000 universe are well covered, so expect a fraction. The signal changes daily while weights change yearly, so turnover is low and the capacity high. Risk: it loads on the dollar and on global beta; neutralise against both.
- **Data.** `segments.parquet` (axis Geographical, item revenue, latest `known` 10-K); country and regional ETF total returns from raw grouped daily; SPY to take out the US market.
- **Construction.** Signal = sum over regions of sales share x (regional ETF return over the past 21 sessions, in excess of SPY), skipping the US share; rank within sector. *Variants:* 5, 63 and 126-session windows; local-currency market return and currency return separately (SG2 takes the currency leg); firms with over 30% foreign sales only; regional industry returns in place of market returns.
- **Horizon / turnover / capacity.** 1-3 m; turnover 2-3%; capacity high.
- **Overlap.** `rx_*` relationship alphas use firm-to-firm links, not geography; macro betas in the other agent's list. Expected correlation with the library near zero.
- **Evidence.** Huang (2015), "Thinking outside the borders: investors' underreaction to foreign operations information", RFS [V]; Nguyen (2012), "Geographic momentum" [S]; Finke & Weigert (2017), Review of Finance [V]; Li, Richardson & Tuna (2014), "Macro to micro: country exposures, firm fundamentals and stock returns", JAE [V].
- **Conviction 3.5; novelty high.**

#### SG2 · `fx_sales_shock` — currency moves weighted by foreign sales
- **Thesis.** A stronger dollar lowers the translated value of foreign sales and shows up as a revenue miss two or three months later. The effect is mechanical and computable the day the currency moves, yet analysts adjust slowly and the stock drifts for months.
- **Persistence and risk.** Hedging programmes blunt the effect for some firms, and companies now report "constant currency" growth, which may speed up pricing. Large moves are rare: 2014-15 is the main in-sample episode, so the sample is effectively a few regimes.
- **Data.** Geographic sales shares as SG1; currency ETF returns from raw grouped daily, or FRED H.10 rates (`DEXUSEU`, `DEXJPUS`, `DEXUSUK`, `DEXCHUS` and others in the macro vintages). The H.10 rates are published weekly on Mondays, so the FRED series lag by up to a week: use the ETFs for daily timing and FRED as a check.
- **Construction.** Signal = sum over regions of sales share x currency return against the dollar over the last 63 sessions; long firms whose sales currencies rose. *Variants:* quarter-to-date currency change against the same quarter last year (what the next release will report); only the 30 sessions before a release; net of foreign cost share where the geographic note gives operating income; a text flag for hedging to down-weight hedgers.
- **Horizon.** 1-6 m; turnover 1-2%.
- **Overlap.** SG1 (take the currency leg here and the local-market leg there), EA16.
- **Evidence.** Bae, Da & Zurita (2023), "Digesting FOREXS: information transmission across asset classes", Management Science [V]: drift lasts up to seven months.
- **Conviction 3.5; novelty high.**

#### SG3 · `customer_conc_change` — losing or gaining a major customer
- **Thesis.** Firms must name or count customers above 10% of sales. A customer dropping out of the note, or the top customer's share falling sharply, is revenue at risk that the headline does not show. A new major customer is a concentrated bet that the market often reads as growth.
- **Persistence and risk.** About 8k rows in `major_customers.parquet` and 181 CIKs on the XBRL axis: a small sleeve, mostly suppliers in technology hardware, health care and autos. The relationship alphas already use these links to pass on customers' returns; this uses changes in the links themselves.
- **Data.** `major_customers.parquet`, `segments.parquet` (axis MajorCustomers), annual; `known`.
- **Construction.** Change in the top customer's share and in the number of 10% customers against last year's filing; negative for a lost or shrinking top customer. *Variants:* concentration level as a conditioner (high concentration makes `rx_supply_*` stronger); disappearance where the customer's own revenue grew (lost share, not lost market).
- **Horizon.** 3-6 m.
- **Overlap.** `rx_supply_*` (same links).
- **Evidence.** Patatoukas (2012), TAR [S]; Dhaliwal, Judd, Serfling & Shaikh (2016), JAE [V], on concentration and risk; the change signal is [C].
- **Conviction 2.5; novelty medium-high.**

#### SG4 · `segment_mix_shift` — the growing segment that the multiple ignores
- **Thesis.** A conglomerate is priced on its consolidated numbers and its legacy industry. When a high-margin, fast-growing segment becomes a larger share of sales, consolidated growth understates where the firm is heading. The same data give segment-level industry momentum: each segment's pure-play industry return, weighted by segment sales.
- **Persistence and risk.** Segment members are company-specific labels (`custom`), so mapping segments to industries needs text matching or an LLM pass (section 5). Firms redefine segments, which breaks the series; a redefinition is itself a weak negative signal in the literature I recall.
- **Data.** `segments.parquet` (axis BusinessSegments; items revenue, op_income, assets), quarterly.
- **Construction.** (a) Mix shift = change in the sales share of the firm's highest-margin segment over 4 quarters. (b) Pseudo-conglomerate return = segment-sales-weighted return of pure-play industry portfolios over the last 21 sessions, minus the firm's own return. *Variants:* a loss-making segment shrinking (positive); segment redefinition flag (negative).
- **Horizon.** (a) 3-6 m; (b) 1 m.
- **Overlap.** (b) with `rx_sim_*` and industry momentum: test net of both.
- **Evidence.** Cohen & Lou (2012), "Complicated firms", JFE [V]: about 1% a month on pseudo-conglomerate returns; (a) is [C].
- **Conviction 3; novelty medium-high.**

---

### AT. Attention

`alt/wikipedia/pageviews.parquet` gives daily views per security from 2012 with a `known` date one session later, and a break in counting method in 2015-05 (use desktop views across it, changes against a trailing window, and divide by the day's cross-section). Coverage is 91-94% of member-days. The other agent covers retail order flow; these are the non-price attention measures.

#### AT1 · `wiki_abn_attention` — abnormal page views
- **Thesis and mechanism.** A burst of page views means people who do not usually follow the stock are looking it up. Such buying pressure lifts the price for a few days and then fades; the alternative reading is that views measure information demand and speed up the pricing of news. The two give opposite signs, and the test tells them apart.
- **Persistence and risk.** The only return paper found reports that changes in views predict returns and that weekly changes do better than monthly ones; the sign and size were not visible in the abstract. Bursts coincide with news days, so the signal must be measured net of the day's return and news count.
- **Data.** `views_desktop` (or `views` from 2015-05), `known`; restart windows when `page_id` changes.
- **Construction.** log(views over 5 days) - log(median over the prior 60 days), cross-sectionally demeaned, residualised on |5-day return| and Jev article count; sign to be set in-sample on 2012-2015 and confirmed on 2016-2019. *Variants:* 1-day spike; spikes with no news and no price move ("unexplained attention"); desktop share as a proxy for who is looking.
- **Horizon / turnover.** 1-4 w; turnover 5-10%.
- **Overlap.** Short-horizon reversal, the other agent's retail-flow and volume signals.
- **Evidence.** Pyun (2024), "The Wikipedia effect", Economics Letters [V, sign not verified]; Da, Engelberg & Gao (2011), "In search of attention", JF [V, citation]: search-volume spikes predict higher prices for two weeks and a reversal within the year; Moat et al. (2013), Scientific Reports [V].
- **Conviction 2.5; novelty high.**

#### AT2 · `wiki_pre_earnings` — attention before the announcement
- **Thesis.** When many people look a company up in the days before its release, the news is absorbed faster: a larger first reaction and less drift. Low pre-announcement attention marks the releases where the drift is left on the table. This is a conditioner for the earnings alphas more than a signal on its own.
- **Persistence and risk.** Shown for EDGAR searches and for institutional attention on Bloomberg; no Wikipedia version was found, so the transfer is my conjecture.
- **Data.** Abnormal views (AT1) over the 5 sessions before the item-2.02 8-K; EA1, `ea_return`.
- **Construction.** EA1 x (1 - rank of pre-announcement abnormal views). *Variants:* same for `ea_return` and EA11; abnormal views on the announcement day itself as the conditioner; high attention plus a large reaction as a fade candidate.
- **Horizon.** 5-40 d.
- **Overlap.** EA1, `sue`, `ea_return` (a weighting of them).
- **Evidence.** Drake, Roulstone & Thornock (2015), "The determinants and consequences of information acquisition via EDGAR", CAR [V]; Ben-Rephael, Da & Israelsen (2017), "It depends on where you search", RFS [V]; the Wikipedia version is [C].
- **Conviction 3; novelty high.**

#### AT3 · `wiki_demand_trend` — a slow rise in views of a consumer company
- **Thesis.** For companies whose product is the company (restaurants, apparel brands, consumer internet, media), sustained growth in page views over a quarter relative to last year tracks consumer interest and may lead revenue. For industrial firms views carry no demand information.
- **Persistence and risk.** Conjecture. The year-on-year comparison crosses the 2015 counting break once; the cross-sectional rank handles most of it. Product pages (not company pages) would be better and are not in the data.
- **Data.** `views_desktop`, 63-session sum against the same window a year earlier; sector from SIC.
- **Construction.** Year-on-year log growth in 63-session views, ranked within consumer sectors only; used as a predictor of `revenue_sue` first and of returns second. *Variants:* growth through the fiscal quarter only, known before the release; net of a view spike from a single news day (cap daily views at the 90th percentile).
- **Horizon.** 1-3 m.
- **Overlap.** EA16.
- **Evidence.** [C]; the web-search analogue for revenue is Da, Engelberg & Gao (2011), "In search of fundamentals" [M].
- **Conviction 2; novelty high.**

#### AT4 · `attention_no_materiality` — many articles, nothing new
- **Thesis.** A stock with a jump in article count and page views but low LLM materiality and surprise is being talked about without information. Attention-driven buying of that kind reverses. The measure separates volume of coverage from content, which a count-based media signal cannot.
- **Persistence and risk.** Related to NW2 and NW3; the distinct element is the attention measure on the left-hand side in place of the price move.
- **Data.** Jev scores (materiality, surprise, novelty) per article; article counts; AT1.
- **Construction.** rank(abnormal article count + abnormal views) x (1 - rank of max materiality over the last 3 sessions); negative sign when the 3-day return is positive, zero otherwise. *Variants:* symmetric version; no-coverage premium (names with no articles for 21 sessions, positive).
- **Horizon.** 3-10 d.
- **Overlap.** NW2, NW3, `rx_news_rev1_nonews`.
- **Evidence.** Barber & Odean (2008) on attention-driven buying [M]; Fang & Peress (2009), "Media coverage and the cross-section of stock returns", JF [M], for the no-coverage premium; Focke, Ruenzi & Ungeheuer (2020) [V] find advertising-driven attention has little price effect.
- **Conviction 2.5; novelty medium-high.**

---

### HC. Biopharma and medical devices

These apply to roughly 80-120 universe members at a time. They are small sleeves, but the events are large relative to daily volatility and unrelated to anything else in the library. Big foreign pharma is outside the universe. Trial status changes are dated by the record's last update, so they can be late but never early.

#### HC1 · `fda_approval_drift` — after an approval
- **Thesis.** An approval is the best-anticipated event in the sector: the decision date is known months ahead and positive decisions are the base case. The literature finds a pre-decision run-up and little after. The useful version is conditional: approvals of a first product for a small company (which then has to fund a launch, see CA9) against label expansions for a large one.
- **Persistence and risk.** Low prior on a plain drift. Included because the data are on disk and a null result closes the question.
- **Data.** `alt/fda/approvals` with `material`, `submission_type`, `review_priority`, `known`.
- **Construction.** +1 for 20 sessions after a material approval; test separately by priority review, first approval for the sponsor, and market cap. *Variants:* short the first-approval small caps with a short cash runway (launch financing); supplements as a slow count signal (number of efficacy supplements approved in 12 months).
- **Horizon.** 5-20 d.
- **Overlap.** CA9, `ea_return` (none in practice).
- **Evidence.** Hwang (2013), PLoS ONE [V]; Rothenstein et al. (2011), JNCI [V]: the move comes before the announcement (+9.4% before positive against -4.5% before negative events over 120 days), which is evidence of leakage, not of drift.
- **Conviction 2; novelty high.**

#### HC2 · `trial_quiet_termination` — a late-stage trial stopped without a press release
- **Thesis and mechanism.** Sponsors must update the public registry when a trial is terminated or withdrawn, and state why. Material failures of lead programmes get a press release; failures in second-line programmes, or at large sponsors, often appear only as a registry update. The other side is investors who track the pipeline from company presentations. In-sample there are 935 terminated Phase 2 and 558 terminated Phase 3 trials among universe sponsors.
- **Persistence and risk.** No academic return study was found: an open gap. The stated reason matters (business decision or slow enrolment against efficacy or safety), which is an LLM classification of a short field. The update may lag the decision by weeks, so some terminations will already be in the price.
- **Data.** `alt/trials/events` (terminated, withdrawn; phase), `studies.why_stopped`, `enrollment`; Jev news scores to check for same-week company news.
- **Construction.** -1 for 40 sessions after a Phase 2 or 3 termination typed as efficacy, safety or futility, with no article of materiality 2 or more in the surrounding 5 sessions; weight by 1 / (number of the sponsor's active Phase 2-3 trials). *Variants:* all terminations regardless of reason; withdrawn before enrolment (weaker); terminations of a partner's trial of the firm's drug.
- **Horizon.** 5-40 d.
- **Overlap.** None.
- **Evidence.** [C]; the registry rules are in FDAAA 801 and its 2017 final rule.
- **Conviction 3; novelty high.**

#### HC3 · `silent_trial_overdue` — results that are late
- **Thesis.** Good results are announced quickly. When a trial's primary completion date has passed by many months with no results posted and no company news, the delay is informative: sponsors are slower to publish disappointing outcomes. The mirror of FB1 (late filers) in trial data.
- **Persistence and risk.** Results posting is legally due within 12 months and compliance is poor across the board, so the base rate of lateness is high; the signal is lateness relative to the sponsor's own habit. Top-line results reach investors by press release well before the registry, so the absence of news has to be measured in the news data.
- **Data.** `studies.primary_completion_date`, `results_first_post_date`, `events`; Benzinga `fda` channel article counts with Jev categories.
- **Construction.** For Phase 2-3 trials: days since primary completion with no results event and no trial-related article; -rank within sponsors, weighted by the trial's share of the sponsor's late-stage pipeline; reset on any news. *Variants:* primary completion date pushed back in successive snapshots (needs the dated snapshots the build keeps); small sponsors only.
- **Horizon.** 1-3 m.
- **Overlap.** HC4.
- **Evidence.** [C]. Reporting-delay evidence in the medical literature [M].
- **Conviction 2.5; novelty high.**

#### HC4 · `readout_window` — into a scheduled readout
- **Thesis.** The registry gives each trial's expected primary completion date. Small-company stocks run up into pivotal readouts as speculators buy the event, and holders who do not want the binary outcome sell just before. A known calendar of pressure, like the pre-earnings premium.
- **Persistence and risk.** Widely traded by specialists ("run-up trades"); the registry date is an estimate that sponsors move. Exiting before the readout avoids the binary outcome, which is the point.
- **Data.** `studies.primary_completion_date` as known at the time (snapshots), phase, enrolment; market cap.
- **Construction.** +1 from 60 to 5 sessions before the expected primary completion of a Phase 3 trial that is the sponsor's largest, for sponsors below the universe's median market cap; flat through the readout. *Variants:* short the last 5 sessions; scale by implied importance (enrolment share); with CA9 (offerings cluster after positive readouts).
- **Horizon.** 2-12 w.
- **Overlap.** HC3, CA9.
- **Evidence.** [C]; practitioner lore. Rothenstein et al. (2011) [V] document pre-announcement drift by eventual outcome, which is a different object.
- **Conviction 2.5; novelty high.**

#### HC5 · `generic_entry_anda` — generic approvals against a brand
- **Thesis.** When the FDA approves the first generic of a drug, the brand owner loses most of that product's sales within a year. Patent expiry dates are known, but the timing and number of approved generics is news, and for mid-sized brand owners with one main product it is material.
- **Persistence and risk.** Needs a map from active ingredient to the brand owner and a view of how much the product matters to the owner; FAERS report counts by brand can proxy product importance. Many first generics are settled in advance (authorised entry dates), so much is priced.
- **Data.** `alt/fda/approvals` (application type ANDA, `active_ingredients`, `action_date`, `known`), the NDA holder for the same ingredient; `faers_quarterly` for product weight.
- **Construction.** -1 for 60 sessions on the brand owner at the first ANDA approval for an ingredient where the owner holds the NDA, weighted by the product's share of the owner's FAERS reports. *Variants:* count of ANDA approvals over 12 months against the owner's portfolio (pressure index); +1 for the generic maker on a first approval.
- **Horizon.** 1-3 m.
- **Overlap.** None.
- **Evidence.** [C]; price-erosion facts from FDA and industry reports [M].
- **Conviction 2; novelty high.**

#### HC6 · `device_clearance_flow` — the rate of device clearances
- **Thesis.** For device makers, 510(k) clearances and PMA approvals are the product pipeline. A rise in a firm's clearance count against its own history precedes launches and revenue growth; each clearance is too small for a press release at a large firm.
- **Persistence and risk.** No return study found. Clearances are frequent and mostly incremental, so the signal is the trend, not the event.
- **Data.** `alt/fda/device_510k`, `device_pma` (decision dates, `known`).
- **Construction.** Clearances in the last 12 months / average of the prior 3 years, within device makers; original PMAs count 5x. *Variants:* a new product code for the firm (entering a category); time from submission to decision shortening.
- **Horizon.** 3-12 m.
- **Overlap.** PT1 (innovation output), `rx_sim_rd_mom12_1`.
- **Evidence.** [C].
- **Conviction 2; novelty high.**

#### HC7 · `faers_signal` — adverse-event reports
- **Thesis.** A sharp rise in adverse-event reports for a firm's main product, beyond what prescription growth explains, precedes label warnings, litigation and slower uptake. The same counts, read as volume, proxy the product's usage trend.
- **Persistence and risk.** The quarterly files are published about four months after quarter end (the build uses quarter end plus 120 days), reports are stimulated by publicity and lawsuits, and there is no denominator. Vendors sell cleaned versions to funds, so the raw signal is not secret. Low prior.
- **Data.** `alt/fda/faers_quarterly` (counts per brand and quarter, `known`).
- **Construction.** For each firm's top 3 brands by report count: growth in serious-outcome reports minus growth in all reports, four-quarter; negative sign. *Variants:* report growth as a usage proxy for recently launched drugs (positive); brand concentration as a weight.
- **Horizon.** 3-6 m.
- **Overlap.** NW8 (legal news).
- **Evidence.** [C]; no return study found in the sweep.
- **Conviction 1.5; novelty high.**

#### HC8 · `recall_cluster` — repeated recalls
- **Thesis.** One recall is routine. Several Class I or II recalls within a year, across products, point to a manufacturing or quality-system problem that leads to warning letters and supply interruptions.
- **Persistence and risk.** The published evidence finds no significant stock penalty for device recalls on average, so the prior on a single event is null; the cluster and the class are the conditioning.
- **Data.** `alt/fda/recalls` (classification, `known`; from 2012-06).
- **Construction.** Count of Class I (weight 3) and Class II (weight 1) recalls over 252 sessions, scaled by the firm's revenue; negative sign above the sector's 90th percentile. *Variants:* first Class I recall in 3 years as an event; food and consumer firms as a separate group.
- **Horizon.** 1-6 m.
- **Overlap.** EV1 (a quality-distress analogue).
- **Evidence.** Thirumalai & Sinha (2011), "Product recalls in the medical device industry", Management Science [V]: no significant market penalty on average.
- **Conviction 1.5; novelty high.**

---

### PT. Patents

`alt/patents/weekly` and `patent_firms` give weekly grants, claims, point-in-time forward citations and the KPSS economic value per company (`xi_known` marks when the value estimate is usable, since it is built from the grant-week return). There are no technology classes and no citation links, so technology-proximity and originality measures are on the wish list.

#### PT1 · `innov_efficiency` — patents per dollar of R&D
- **Thesis.** Firms that get more patents, or more cited patents, per dollar of R&D capital earn higher returns. Investors can see R&D spending but have limited attention for its output, which arrives in a weekly government gazette.
- **Persistence and risk.** Published in 2013 on data to 2007; slow, and partly a quality characteristic. Patent counts changed meaning as firms shifted to trade secrets and defensive filing, most of all in software.
- **Data.** `patent_firms` (grants, claims, citations as known at each date); `rnd` (built item).
- **Construction.** Grants over the last 12 months / R&D capital (5-year sum, 20% depreciation), ranked within industry. *Variants:* citation-weighted with point-in-time citations; claims-weighted; KPSS value / R&D capital.
- **Horizon.** 12 m; turnover under 1%.
- **Overlap.** `rx_sim_rd_mom12_1`, FN10.
- **Evidence.** Hirshleifer, Hsu & Li (2013), "Innovative efficiency and stock returns", JFE [V].
- **Conviction 2.5; novelty medium-high.**

#### PT2 · `patent_grant_low_attn` — valuable grants that nobody noticed
- **Thesis.** Each Tuesday's grants are public at once, and the KPSS value measures the market's reaction in that week. For firms with little news coverage or a busy news week, the reaction is incomplete and continues.
- **Persistence and risk.** The KPSS value is itself the grant-week return, so the signal is close to "return in a week with a grant and no other news" and has to be separated from plain momentum or reversal by a matched control. The drift result is a working paper.
- **Data.** `patents/weekly` (grants, claims, `xi`, `xi_known`); Jev article counts and AT1 for attention.
- **Construction.** Sum of grant values over the last 4 weeks / market cap, times (1 - rank of news count and abnormal views in those weeks); positive sign. *Variants:* claims-weighted counts in place of value (no return in the signal); unusually large weekly grant count against the firm's 2-year norm.
- **Horizon.** 1-3 m.
- **Overlap.** Short-term momentum and reversal: test against a control of equal-return weeks without grants.
- **Evidence.** Kogan, Papanikolaou, Seru & Stoffman (2017), "Technological innovation, resource allocation, and growth", QJE [V]; Chemmanur, Li, Tseng & Wang (2019), working paper on post-grant drift and media attention [V via summary].
- **Conviction 2.5; novelty high.**

#### PT3 · `peer_patent_threat` — a rival's valuable grant
- **Thesis.** KPSS show that a firm's value falls when competitors innovate (creative destruction). If the rival's grant is priced into the rival at once but into its product-market peers slowly, the peers drift down.
- **Persistence and risk.** A second-order effect of a noisy measure. The relationship toolkit already propagates peers' returns, which will include most of this.
- **Data.** `patents/weekly` values; `tnic3` links.
- **Construction.** -(similarity-weighted sum of peers' grant values over 4 weeks) / own market cap, net of `rx_sim_*` return propagation. *Variants:* peers' grant counts only; own grants minus peers' grants (relative innovation flow).
- **Horizon.** 1-3 m.
- **Overlap.** `rx_sim_*` (high); `rx_sim_rd_mom12_1`.
- **Evidence.** KPSS (2017) [V] for the mechanism at annual frequency; the drift is [C].
- **Conviction 2; novelty medium-high.**

#### PT4 · `rd_ability_patent` — firms whose R&D reliably produces patents
- **Thesis.** The market cannot tell good R&D from wasted R&D and prices both on spending. A firm whose past R&D turned into granted, cited patents (or into sales, FN10) has shown ability; when it raises R&D, the rise is worth more than the same rise at a firm with no record.
- **Persistence and risk.** Slow; needs 6-8 years of history per firm, so the usable sample starts around 2014.
- **Data.** `rnd` by year; `patent_firms` grants by application year where available, else grant year lagged 2-3 years.
- **Construction.** Ability = slope of patent output (or sales growth) on lagged R&D over the firm's history; signal = ability rank x R&D / sales, top ability tercile long against low-ability high spenders. *Variants:* R&D increase events (over 15% year on year) by ability; with PT1.
- **Horizon.** 12 m.
- **Overlap.** FN10, PT1, `rx_sim_rd_mom12_1`.
- **Evidence.** Cohen, Diether & Malloy (2013), "Misvaluing innovation", RFS [V]: about 11% a year between high-ability and low-ability heavy spenders.
- **Conviction 3; novelty medium-high.**

---

### GV. Government contracts, lobbying and politics

#### GV1 · `dod_award_surprise` — contract awards against the firm's run rate
- **Thesis.** The Pentagon announces awards above a threshold each afternoon at 5 p.m. For prime contractors the stream is steady and expected; an unusually large award relative to the firm's trailing run rate and market value is news, released after the close with no company press release for most.
- **Persistence and risk.** The published event study finds a positive day-0 reaction and a negative drift afterwards in the post-2001 sample, so the follow-through sign is not settled; IDIQ ceilings overstate real money and multiple-award contracts are split equally in the data. In-sample there are tens of thousands of awards but few that are large relative to a prime's value.
- **Data.** `alt/gov/dod_contracts` (`amount_share`, `known` = next session).
- **Construction.** Award value over the last 5 sessions / market cap, minus the firm's trailing 252-session weekly average; winsorised; sign set in-sample (prior: positive for mid-caps, zero for primes). *Variants:* single-award contracts only; exclude modifications and ceilings where the text says so (LLM typing, section 5); smaller contractors (rank above 300) only.
- **Horizon.** 2-20 d.
- **Overlap.** None.
- **Evidence.** Palkar, Larson & Larson (2012) on DoD contract announcements [V]: positive on day 0, negative over the following 60 days after 2001.
- **Conviction 2.5; novelty high.**

#### GV2 · `gov_obligation_growth` — federal obligations as a revenue nowcast
- **Thesis.** Contract obligations are the government committing money; for firms with a large federal share of sales, obligation growth leads reported revenue by one or two quarters. The data are public but messy (parent names, 90-day defence delay), which is why they are slow to be used.
- **Persistence and risk.** Dollar values in the bulk files are current corrected figures, not as first published: a mild look-ahead in amounts, not in dates. Defence obligations are known 90 days late, so the nowcast lead shrinks for the largest group.
- **Data.** `usaspending_actions` and `usaspending_quarterly()` (obligation, `dod`, `known`); `revenue_ttm`.
- **Construction.** Obligations known over the last 126 sessions / the same window a year earlier, for firms where obligations exceed 10% of revenue; rank within that group. *Variants:* civilian agencies only (5-day lag); de-obligations (negative actions) as a separate negative signal; use as a predictor of `revenue_sue` (EA16).
- **Horizon.** 1-6 m.
- **Overlap.** GV1, EA16.
- **Evidence.** [C] at the firm level.
- **Conviction 3; novelty high.**

#### GV3 · `gov_dependency` — exposure to government demand
- **Thesis.** Firms that sell to the government have steadier demand and, in the published work, earn higher returns than their risk explains; the premium varies with the party in power and the budget cycle.
- **Persistence and risk.** A slow characteristic with a clear macro driver (budget deals, sequestration in 2013, election outcomes): closer to a conditional style than an alpha.
- **Data.** Obligations / revenue from `usaspending_quarterly()`; the major-customer note where the government is named; budget and election dates.
- **Construction.** rank(obligations / revenue), held as a level. *Variants:* long only in the year after a budget agreement raises caps; change in dependency; defence against civilian split.
- **Horizon.** 12 m.
- **Overlap.** Sector (aerospace and defence, IT services): neutralise.
- **Evidence.** Parajuli & Pontiff (2023), on government sales dependency and returns, RAPS [V]; Belo, Gala & Li (2013), "Government spending, political cycles, and the cross section of stock returns", JFE [V].
- **Conviction 2; novelty medium-high.**

#### GV4 · `lobbying_shift` — a change in what the firm lobbies on
- **Thesis.** Lobbying spend is a quarterly, itemised disclosure of what management fears or wants from Washington. Level effects are documented (lobbying intensity goes with higher later performance). The change is the news: a firm that starts lobbying on a new issue code, or doubles spending, has seen a regulatory threat or opportunity before it reaches investors.
- **Persistence and risk.** Whether a new issue is a threat or an opportunity is not in the code; the free-text description needs an LLM pass (section 5). Reports arrive 20 days after quarter end.
- **Data.** `alt/gov/lobbying` (`amount`, `issue_codes`, `issues` text, `known`); `lobbying.quarterly()` for amendments.
- **Construction.** (a) Spend / market cap, four-quarter change; (b) new issue codes not used in the last 8 quarters; sign from the LLM typing (defensive = negative, offensive = positive). *Variants:* first-ever lobbying registration; spend spikes in the tax, trade and health codes only.
- **Horizon.** 3-6 m.
- **Overlap.** NW8, TX11.
- **Evidence.** Chen, Parsley & Yang (2015), "Corporate lobbying and firm performance", JBFA [V]; Borisov, Goldman & Gupta (2016), RFS [V], on the value of lobbying when it is constrained.
- **Conviction 2.5; novelty high.**

#### GV5 · `congress_cluster` — clustered purchases by members of Congress
- **Thesis.** Members may trade on what they learn in committee. Recent studies find no outperformance for members on average, and large gains only for those in leadership positions. A defensible signal is therefore narrow: several members, or a committee chair with jurisdiction, buying the same name within a reporting window.
- **Persistence and risk.** Reports arrive about four weeks after the trade, amounts are ranges, and the sample starts around 2014 with survivorship in old Senate data. **Legal notice: 5 U.S.C. app. 105(c) bars commercial use of these reports other than news; private research only, and legal review before any other use.**
- **Data.** `alt/gov/congress_trades` (`known` = session after the report was filed).
- **Construction.** Net number of distinct members buying over the last 60 sessions, counted at the report date; double weight for leadership. *Variants:* purchases only; exclude spouse accounts or keep them separately; names where the member's committee has jurisdiction (needs a committee table: wish list).
- **Horizon.** 1-3 m.
- **Overlap.** GV4.
- **Evidence.** Belmont, Sacerdote, Sehgal & Van Hoek (2022), "Do senators and house members beat the stock market?" [V]: no; Eggers & Hainmueller (2013) [V]: no; Wei & Zhou (2025), "Captain gains" [V]: leaders outperform by a wide margin after taking office.
- **Conviction 1.5; novelty high.**


---

## 4. Interactions and conditioning

These are not new signals. Each takes a signal above (or one in the library) and names the state in which it should be stronger, with the reason. Every interaction counts as a trial, so they are listed in the order I would test them. All are conjecture unless a source is given.

**Where the event edges live**

1. **Drop the 100 largest names from every event sleeve.** The insider purchase edge is 37.8 bp overall and -0.4 bp in the top 100 [L]; the activist day-0 move was only in names ranked 300 and beyond [L]. Apply to IN1-IN13, EV1-EV2, CA7-CA10, HC and GV events. A size-rank weight (zero for rank 1-100, rising to one at 300) is one parameter shared by all of them, not one per alpha.
2. **Short side first for news and analyst signals.** Jev shorts earn 23.5 bp against 3.6 bp for longs, and upgrades lose where downgrades pay [L]. Test NW1, NW4, AN1, AN2 and TX6 as short-only against the symmetric version.
3. **Events after a fall.** Insider purchases after a 2-sigma five-day drop earn 56.6 bp on day 0 [L]. The same conditioning should help CA2 (buybacks announced after a fall), IN12 and IN8. It also means every insider signal must be reported net of `rev_5d`.

**Earnings drift**

4. **Drift x attention.** EA1, `ea_return`, EA11 and TX6 times low attention: releases on days with many other releases (Hirshleifer, Lim & Teoh 2009 [M]), low abnormal Wikipedia views before the release (AT2), low analyst coverage (AN3's article-based count). The Friday effect of DellaVigna & Pollet (2009) is disputed in later work [M], so use the busy-day count, not the weekday.
5. **Drift x concurrent 10-Q.** When the 10-Q arrives with the release (EA10), the cash-flow statement is public at once, so EA15 has nothing left to add and EA1 should drift less. When the 10-Q comes weeks later, EA15 is a second event. Split both signals by the gap in days.
6. **Surprise x quality of the beat.** EA1 down-weighted when the beat came from a lower tax rate (FN4 variant), a reserve release (FN8), a jump in receivables (FN7), a large gap between street and GAAP EPS (EA13) or a one-cent margin (EA14). A single "beat quality" score from those five is more robust than five separate conditioners.
7. **Surprise x reporting opacity.** Surprises from firms with high FB6 opacity, recent FB4 revisions or FB1 late filing should be trusted less on the upside and more on the downside.
8. **Surprise x 52-week high.** Good news near the high is under-reacted to because holders anchor on the high (George, Hwang & Li 2018 [M]); the price side belongs to the other agent, the surprise side to EA1.
9. **Seasonality x streak.** EA4 (seasonally large quarter) times EA6 (the firm has beaten in this same fiscal quarter in past years).

**Reversal and news**

10. **Reversal x materiality** is NW2. The extension is to condition the library's best reversal alphas (`rx_news_rev1_nonews` and the peer-spread set) on the firm's own Jev materiality and 8-K flags, not just on article presence: the intraday version improved when both were used [L].
11. **Reversal x pending event.** Do not fade a move in the 5 sessions before a scheduled release (EA8), during an open tender or merger (`merger_communication` events), or within 3 sessions of an insider cluster. These are the cases where "no news" is wrong because the news is private or imminent.
12. **Attention x retail flow.** AT1 spikes that coincide with the other agent's retail order imbalance are the Barber-Odean case and should reverse; spikes without retail buying are closer to information demand.

**Insiders and capital allocation**

13. **Insider buys x short interest.** Purchases in heavily shorted names set informed insiders against informed shorts; if insiders win, the squeeze adds to the drift. Short interest starts in 2017-12, so only two in-sample years: note and defer.
14. **Insider buys x buyback** is IN13. Extend to **insider sales x offering**: a shelf or at-the-market programme (CA8) accompanied by non-plan insider sales is management and the firm selling together.
15. **Insider silence x earnings.** If the silence effect is concentrated at the next announcements, as I recall from Hong & Li [M], hold IN3 through the next release and exit after it.
16. **Offering risk x run-up x readout.** CA9 names that have just had a positive trial readout (HC4) or a 30% run-up issue within weeks; this is the highest-probability subset.
17. **Buyback x funding.** CA1 and CA2 split by CA13: repurchases paid from free cash flow against repurchases paid from new debt.

**Text and filings**

18. **Text change x direction.** TX1 and TX2 are unsigned change measures. Sign them with the change in negative-word share, the LLM topic typing (TX11) or the concurrent earnings surprise: a large text change with a positive surprise is a different object from one with a miss.
19. **Redaction x short interest or insider selling.** FB8 (confidential treatment) as a conditioner: bad news is easier to hide behind redactions, so IN6 and the other agent's short-interest signals should be stronger in redacting firms.
20. **Comment letters x insider sales.** FB7 release dates with non-plan sales in the 30 sessions before (Dechow, Lawrence & Ryans 2016 [V]).
21. **Late filer x leverage.** FB1 times FN12: a firm filing later than usual with debt due inside a year.

**Cross-firm**

22. **Supplier insider selling x customer news.** A customer's negative Jev news, plus non-plan selling at the supplier before the supplier's own release, is the supplier's insiders reading the same news faster than its shareholders. Uses the customer links already built.
23. **Activist-target lookalike.** A classifier trained on names that received a 13D (cheap against peers, cash-rich, under-earning, low insider ownership, a governance vote lost in EV8) gives a slow "could be targeted" score. The day-0 13D move is not tradable in large names [L], but the pre-13D accumulation period carries returns (Collin-Dufresne & Fos 2015 [V]).
24. **Geography x analyst coverage.** SG1 and SG2 among firms whose analysts cover few other multinationals should be slower to price (Huang 2015 reports stronger effects with lower attention [V]).
25. **Regime switches.** FN12, CA13 and FN15 scaled by the change in credit spreads; GV3 by the budget cycle; SG2 by the absolute size of the currency move (nothing happens in quiet currency years).

## 5. LLM feature ideas (Jev)

Jev already scores news and 8-Ks at roughly $0.00002-0.00006 per unit and accepts custom questions. Each row below gives the question, the text it reads and the signal expected. None was run. Three rules apply to all of them: keep the existing anonymisation (company names, tickers and dates masked) so that the model cannot use what it remembers about outcomes; ask for a small fixed set of labels or a number, never free text; and score the whole history once with a frozen prompt, since every prompt revision is a trial.

**On news already cached (re-read of existing Benzinga units; the article text itself must never be quoted in reports)**

| # | question | input | expected signal | used by |
|---|---|---|---|---|
| L1 | Is this a rumour of a transaction? Does it name a source, a counterparty and a price? (three yes/no answers) | articles in the rumours and M&A channels | Rumours with none of the three fade; with all three they hold | NW6 |
| L2 | Does this report a short seller's allegation? Is the allegation new, and is it about accounting, product or valuation? | short-seller channel articles | New accounting allegations drift down; valuation opinions revert | NW7 |
| L3 | Is a government body investigating or suing? Which one, at what stage (inquiry, subpoena, charge, settlement), and is it new? | legal channel articles | New, early-stage government actions drift down; settlements end the drift | NW8, EV1 |
| L4 | Is the main driver demand, price, cost, currency, or a one-off? | earnings and guidance articles | Demand-driven beats drift; cost and one-off beats fade | EA1, EA17, TX6 |
| L5 | Does the article say why the analyst changed the rating: valuation after a price move, or a change in fundamentals? | upgrade and downgrade channel articles | Fundamental downgrades drift; valuation calls do not | AN1 |
| L6 | Does the stated price target, rating and firm match a prior article within 30 days (a repeat)? | price-target channel articles | Removes stale repeats before AN2 and NW3 | AN2, NW3 |

**On earnings releases (8-K exhibit 99; text on disk)**

| # | question | input | expected signal | used by |
|---|---|---|---|---|
| L7 | List each named metric in the headline and highlights with its value and period. | first 600 words of the release, this year and last | Metrics that disappear were deteriorating | TX7 |
| L8 | Does the release give forward guidance? For which metrics and periods? Was guidance given last quarter? | outlook section | A firm that stops guiding, or drops a metric, is short | TX10, NW9 |
| L9 | On a scale of -2 to 2, how does management describe expected capital spending, hiring and buybacks for the next year? | outlook and liquidity paragraphs | High planned capex is negative (Jha et al. 2024 [V]); a buyback plan with a stated amount is positive | TX9, CA2 |
| L10 | Does the release include a full cash-flow statement? A balance sheet? | tables in the exhibit | Splits EA15 into "already public" and "new at the 10-Q" | EA10, EA15 |
| L11 | Which items does management exclude from its adjusted figure, and has each been excluded in at least 3 of the last 4 quarters? | reconciliation table | Recurring "non-recurring" exclusions are negative | EA13 |
| L12 | Does the opening paragraph lead with the headline GAAP figure, an adjusted figure, or a non-financial achievement? | first paragraph | Leading with something other than the result marks a weak quarter | TX5, TX8 |

**On 8-K items and other filings**

| # | question | input | expected signal | used by |
|---|---|---|---|---|
| L13 | Is the departure effective immediately? Is a successor named? Is a reason given (retirement, other position, none)? Is there a consulting or severance agreement? | item 5.02 text | Immediate, no successor, no reason: negative for 60 sessions | EV2, EV3 |
| L14 | What kind of agreement is this (credit facility, amendment or waiver, acquisition, licence, supply, settlement, executive contract)? Is it with a named counterparty? | item 1.01 and 2.03 text | Waivers and amendments under stress are negative; licences and supply deals with a larger named partner positive | EV1, CA7 |
| L15 | For each new risk-factor paragraph: is it specific to this firm, does it refer to an event that has already happened, and what is the topic? | paragraphs in Item 1A with no close match in last year's filing | Firm-specific, already-happened additions are negative | TX1, TX11 |
| L16 | In two labels: what was added to and removed from the business description? (new product line, new geography, new competitor named, exit) | changed sentences in Item 1 | Named new competitors negative; a new line is a link-change flag for the relationship alphas | TX14, FN14 |
| L17 | How many employees does the firm report, and as of what date? | Item 1 human-capital paragraph | Employee growth against sales growth (no XBRL tag exists for this in our data) | TX13 |
| L18 | What does the SEC staff question (revenue recognition, non-GAAP measures, segments, impairment, other), and did the firm agree to change its disclosure? | comment-letter and response text (UPLOAD, CORRESP) | Revenue and impairment topics with an agreed change are negative | FB7 |
| L19 | On what date was the trading plan adopted? Does the footnote say it was amended or terminated? | Form 4 footnotes with plan language | Days from adoption to first sale; single-trade plans | IN7 |
| L20 | Which business segment labels map to which industry (from a fixed list of about 70)? | segment member names with the firm's one-line description | Industry weights for segment-level momentum | SG4, SG1 (region labels to countries) |

**On alternative data**

| # | question | input | expected signal | used by |
|---|---|---|---|---|
| L21 | Classify the stated reason for stopping: efficacy or futility, safety, enrolment, funding or business decision, sponsor change, other. | `why_stopped` field (one or two sentences) | Efficacy and safety stops are negative; business decisions about zero | HC2 |
| L22 | Is the firm lobbying to stop or soften a rule that would cost it (defensive), or to win spending or a favourable rule (offensive)? | LD-2 issue description for newly added issue codes | Defensive additions negative, offensive positive | GV4 |
| L23 | Is this award new work, an option exercise or modification of an existing contract, or a ceiling shared among several firms? | DoD award paragraph | Only new single-award work counts in the surprise | GV1 |

Rough cost: the largest job is L7-L12 on about 100k releases through 2019 with a 600-1,500 word input, which at the upper unit cost is a few tens of dollars; the rest are each a few dollars. The quoted unit costs are for short news units, so long inputs should be priced by tokens before running.

## 6. Data wish list

Nothing in section 3 depends on these. Costs are rough and from memory of public price lists: confirm before buying.

| data | what it would add | source | rough cost |
|---|---|---|---|
| EDGAR server log files | Who downloads which filing and when: attention to 10-K and Form 4 filings, co-search peer links (Lee, Ma & Wang 2015 [V]), and a download-surge signal (Li & Sun 2022 [V], 80 bp a month) | SEC, public files. Set 1 covers 2003-01 to 2017-06 and set 2 covers 2020-05 on; mid-2017 to mid-2020 was never released | free; about 1 TB raw for set 1 |
| Patent classes and citation links | Technology-proximity links between firms, originality and "explore against exploit" measures (Fitzgerald et al. 2021 [V]), technology momentum (Lee, Sun, Wang & Zhang 2019 [S]) | PatentsView bulk tables (CPC, citations) | free |
| FDA decision calendar (PDUFA dates, advisory committees) | Run-up and exit rules around known decision dates; makes HC1 and HC4 precise | vendor calendars (BioPharmCatalyst and similar), or parsing company press releases | about $300-1,000 a year, or an LLM pass over news already held |
| ClinicalTrials.gov record history | Dated changes to completion dates, enrolment and endpoints (HC3's best variant) | the registry's history pages, which cannot be bulk-scripted; the AACT monthly archives go back to about 2017 [M] | free (AACT); earlier history not available in bulk |
| Earnings-call transcripts | Evasiveness, analyst tone, question avoidance, the "moving targets" idea on the call itself | vendors (FactSet, S&P, Finnhub); some free aggregators with restrictive terms | $1k-20k a year depending on source |
| Point-in-time earnings calendar | Scheduled dates as announced, and changes to them (EA7 would use the announced date and not a forecast) | Wall Street Horizon; Nasdaq's calendar archive is partial | $5k+ a year |
| Analyst estimate history | Revisions and dispersion as they stood each day; the Benzinga consensus held here is a single edited snapshot | I/B/E/S (academic), Zacks, Estimize | $1k-25k a year |
| Short interest before 2017-12 | In-sample tests for interactions 13 and 19 | exchange files via vendors | $1-5k one-off |
| Congressional votes and committee membership | "Legislating stock prices" (Cohen, Diether & Malloy 2013 [V], over 90 bp a month) and committee jurisdiction for GV5 | Voteview, Congress.gov, the unitedstates project on GitHub | free |
| Merger terms | Cash against stock, premium, expected close: cleaner EV10 and a merger-arbitrage spread | parse item 1.01 exhibits and S-4s with the LLM, or a vendor | LLM pass: tens of dollars |
| Form 144 before 2023 | Planned insider sales before they happen | paper filings before electronic filing became mandatory; not obtainable in bulk | not available |
| Input-output tables | Industry-level customer and supplier weights for firms without disclosed customers | BEA | free |
| Option prices | Implied-volatility conditioning for event sleeves | vendors (ORATS, OptionMetrics) | $1-10k a year |
| Product-level web attention | Wikipedia views for product and brand pages, mapped to owners (AT3) | Wikimedia dumps already held; needs a product-to-company map from Wikidata | free; build time only |

**Gaps in the data already held** (found while checking feasibility):

- `fundamentals.parquet` builds 38 items and `fsds/statement_values.parquet` keeps 45 tags. The FN and CA themes need 30-40 more tags that sit in raw company facts and are not yet extracted.
- No employee counts: `EntityNumberOfEmployees` appeared in none of 250 sampled CIKs before 2020, so TX13 needs the Item 1 text.
- The Benzinga consensus is a current snapshot with `last_updated`, not a history; EA1 should be checked against `sec_eps` and the 8-K date for edits made after the fact. There is no history of scheduled announcement dates.
- Analyst price targets parsed from news are uneven by year (8,647 events in 2012 against 302 in 2017 in the intraday test [L]), so AN2 and AN4 need a coverage check per year.
- Comment letters (UPLOAD, CORRESP) are in the filing index but their public release dates are not the filing dates; the release date has to be rebuilt from EDGAR's dissemination date.
- Remaining performance obligations exist only from 2018; short interest only from 2017-12; trial status changes are dated by last update.
- Geographic and segment member labels are free text; no mapping to countries, currencies or industries exists yet (SG1, SG2, SG4).
- Trading-plan adoption dates are only in Form 4 footnote text in the raw insider data sets.
- Patent data have no classes and no citation links.

## 7. Considered and set aside

Listed so they are not proposed again without new evidence. None is dropped for cost.

- **Late-filing notices (NT 10-K, NT 10-Q) as an event.** About 19 a year in the universe, priced before the open, and the price rebounds over 5 sessions [L]. Kept only as one input to EV1.
- **Burying bad news in the timing of an 8-K** (Friday evening, holiday eve). Killed in the intraday round [L]; Segal & Segal (2016) find no after-hours inattention [V].
- **Overnight 8-K scored by Jev, traded at the open.** Killed [L]: the open already has it.
- **Buying offerings on day one for underwriter support, and offering reversal.** Killed [L].
- **Lock-up expiry and IPO effects.** Real (Field & Hanka 2001 [V]) but new listings need a year of history to enter the universe, so the events fall outside it.
- **Dividend month and pay-date reinvestment.** `div_month` is -0.26 in-sample and the pay-date effect decayed from 21.9 to 3.5 bp [L].
- **Reverse splits, ticker and name changes, exchange switches.** Too few events in a top-1000 universe.
- **Unconditional buyback, SEO and dividend-initiation drift.** Gone in post-2003 samples [V]; only conditional versions are listed (CA2, CA7, CA11).
- **Full-document 10-K similarity.** Large-cap replications are weak [S]; replaced by section-level and LLM-typed versions (TX1, TX2, TX11).
- **Second insider buying after a first.** 11.8 bp against 37.8 bp for the base event [L]; cluster counts add little beyond the first purchase.
