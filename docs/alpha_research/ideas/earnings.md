# Alpha ideas: earnings calendar and estimates (EA)

*Ideation agent EA, 2026-12-16. Written before any data was seen, with no knowledge from 2024 on. First pass: 148 ideas. Second pass: 80 theses and 18 conditioners survive; the 50 removed or merged are listed at the end.*

## Counts of surviving theses

| Type | Days | Weeks | 1-3 months | 3-12 months | Total |
|---|---|---|---|---|---|
| Momentum and drift | 1 | 5 | 19 | 2 | 27 |
| Reversal and overreaction | 4 | 3 | 6 | 1 | 14 |
| Event-driven | 4 | 11 | 10 | 1 | 26 |
| Relative value | 0 | 0 | 2 | 0 | 2 |
| Risk premia and quality | 2 | 1 | 0 | 8 | 11 |
| **Total** | **11** | **20** | **37** | **12** | **80** |

Conditioners (18) are listed separately after the theses. Priorities of the theses: 7 A, 46 B, 27 C.

## Shared definitions

Every thesis below refers to these. An implementer should build them once.

**S0. Row convention.** The score in row *t* is traded at the close of session *t*. It may use daily bars through *t*−1 and any event whose known session is ≤ *t*. A quantity that contains the return of session *k* is first usable in row *k*+1. Where a thesis uses the open of session *t* (known by 15:30), it says so.

**S1. Release table `REL`.** From `clean/benzinga/earnings.parquet`: rows with `security_id` not null, an actual EPS or actual revenue, `fiscal_period` in Q1-Q4, `date` ≤ 2023-12-31. The known session **`a`** of a release is:
- `known_best`, if the release is from 2015 on and its time is known;
- otherwise the `known` of an 8-K item 2.02 (`filings.announcements()`, joined through the security's CIKs against the current filing index, not the table's `sec_*` columns, so that the smaller half is covered) accepted within one calendar day of `date`, if there is one;
- otherwise Benzinga's `known`.

Drop rows where `a` is before `date` or more than 3 sessions after it. Keep one row per security × `fiscal_year` × `fiscal_period` (the earliest `a`). A security's *history* at time *t* is its rows with `a` ≤ *t* (share classes of one company share a history through `cik`). Never read `date_status`, `importance`, `notes`, `last_updated`, or any row whose `date` is after *t*.

**S2. SEC-only releases `SECREL`.** The `earnings_ann` rows of `fundamentals.parquet` (one per 8-K item 2.02) with their `known`. The *regular* release of a quarter is the latest 2.02 after the period end and before the 10-Q or 10-K.

**S3. Returns and volume.**
- `ar[t]` = `ret[t]` minus the equal-weighted mean `ret[t]` of universe members in the same `sic2` (at least 8 names; else all members).
- `σ63[t]` = standard deviation of `ar` over *t*−63 … *t*−1.
- `EAR1` = `ar[a]` (the first reaction session, whether the release came before the open of `a` or after the previous close). `EAR2` = `ar[a] + ar[a+1]`. `EAR3` = `ar[a−1] + ar[a] + ar[a+1]`.
- `dv63[t]` = mean dollar volume over *t*−63 … *t*−1.

**S4. Surprises**, per release. `P` = `close[a−1]`, as traded (the same share basis as the `_raw` EPS columns).
- `D` = `actual_eps_raw − estimated_eps_raw` (dollars). `BEAT` = sign(`D`), 0 if |`D`| < 0.005.
- `SP` = `D / P`, clipped to ±0.10.
- `SZ` = `SP` / max(std of the security's previous 8 `SP` (at least 4), 0.0005), clipped to ±6. With fewer than 4 previous values, divide by the median of that std over all releases in the trailing 252 sessions.
- `RS` = `actual_revenue / estimated_revenue − 1` (needs estimated revenue > 0), clipped to ±0.5. `RZ` = `RS` / max(std of the previous 8 `RS` (at least 4), 0.002), clipped to ±6; same fallback.
- `GE` = `(actual_eps_raw − previous_eps_raw) / P`, clipped to ±0.2: year-on-year EPS change on the street basis. `GR` = `actual_revenue / previous_revenue − 1`, clipped to [−0.9, 3].
- `SRW` = `GE` / max(std of the previous 8 `GE` (at least 4), 0.001), clipped to ±6: a seasonal-random-walk surprise on the street basis, known at `a` for every firm.
- `XGE` = `(estimated_eps_raw − previous_eps_raw) / P` and `XGR` = `estimated_revenue / previous_revenue − 1`: the growth the consensus expected for the quarter just reported.
- `SUE`, `RSUE` = the fundamentals items `eps_sue`, `revenue_sue` of the linked quarter (card section 3), usable from their `avail`.
- "z over the trailing year" = standardise across all releases with `a` in the trailing 252 sessions (excluding the future), winsorised at ±3.

**S5. From an event to a daily score.** A value *x* is placed at a start row *s*.
- `HOLD(x, s, H)`: the score is *x* in rows *s* … *s*+*H*−1.
- `DECAY(x, s, H)`: the score is *x*·(1 − (*t*−*s*)/*H*) in the same rows.
- A new event for the same security replaces the old one. Names with no live event have score 0 (no position). Before neutralisation, scores are standardised across the names with a live event that day; on days with fewer than 30 live names the score is 0 for all.
- "Carried daily" means the latest value is held until the next release (at most 100 sessions), so that almost every name has a score.

**S6. Expected release date.** For a security and its next unreported fiscal quarter *q*:
- `X` = the first session on or after (the `date` of the same `fiscal_period` one year earlier + 364 days).
- `X2` = (period end of *q*, taken as last year's same-quarter period end plus 12 months, from the XBRL link) + the median, over the last 3 years, of (release date − period end) for the same `fiscal_period` (at least 2 values; else `X`).
- `REG` = std, over the last 8 quarters, of (release date − previous year's same-quarter date − 364 days). A *regular reporter* has `REG` ≤ 4 days.
- **Pre-release window `W(k)`:** rows *t* with `X` − *k* ≤ *t* ≤ `X` + 10 for which no release of *q* is known by 15:30 of *t*. Because the window stays open until the release is known, the position held in the last such row earns the first reaction session, for releases before the open and after the close alike. A release known more than 10 sessions before `X` cancels the window. Only releases known by *t* may cancel it.

**S7. Release-day history per security**, from releases with `a` < *t*:
- `BEATRATE_n` = (beats − misses) / *n* over the last *n* releases with a consensus;
- `ANNVOL_n` = mean |`EAR1`| over the last *n* releases; `ANNSD` = square root of the mean of `EAR2`² over the last 8 releases (at least 4; else 2·`σ63`);
- `JR` = `ANNVOL_8 / σ63`: the size of earnings-day moves relative to ordinary days.

**S8. Consensus caveat.** The stored consensus and actuals are the latest version of each record; 61-75% of 2012-2014 records were edited more than 180 days after the release. Every thesis that uses a consensus should be read separately for 2013-2014 and 2015 on, and should be doubted if it works only before 2015. 2012 is partial.

**S9. Peers already reported, `PEERS(w)`.** For a release with known session `a` (or a row *t*): the releases of other securities in the same `sic2` with known session in the previous *w* sessions, at least 5; else all releases in that window.

---

## A. Which surprise, and how to scale it (after the release)

#### EA1 · `ea_surp_firmz` — consensus surprise scaled by the firm's own surprise history
- **Thesis:** A two-cent beat is news for a firm that always lands on consensus and noise for one whose surprises swing widely. Scaling by the firm's own surprise volatility measures how unusual the news is, and investors under-react to unusual news.
- **Origin:** adapted from Foster, Olsen & Shevlin (1984) and Livnat & Mendenhall (2006), from memory: the SUE scaling applied to consensus surprises.
- **Type · horizon:** drift · 1-3 months
- **Inputs:** `actual_eps_raw`, `estimated_eps_raw`, known at `a` (S8 caveat); `close[a−1]`.
- **Construction:** `SZ` (S4) at row `a`; `DECAY(SZ, a, 42)`.
- **Variants:** (a) `DECAY` 42; (b) `HOLD` 21; (c) `HOLD` 63; (d) sign(`SZ`)·min(|`SZ`|, 2), because the tails hold one-offs and data errors; (e) std over 12 quarters. Expect (d) with `DECAY` 42 strongest.
- **Predictions:** positive. Stronger in ranks 1,001-2,000 and for firms with no revenue consensus. Doubt it if the old price-scaled `SP` beats `SZ` in both sub-periods, or if it works only in 2013-2014.
- **Closest known factor / old idea:** post-earnings drift; old `dx_ea_cons_surprise` (price-scaled, clipped). The scaling is by the firm's own history.
- **Priority:** A. The cleanest improvement on a known effect, and the smaller half is untested.

#### EA2 · `ea_surp_in_surprise` — the surprise minus the firm's usual surprise
- **Thesis:** Investors know which firms always beat; the stored consensus doesn't. The real news is the surprise minus the firm's usual surprise. A habitual five-cent beater that beats by one cent has disappointed.
- **Origin:** new (related to the expectations-management literature, e.g. Bartov, Givoly & Hayn 2002, from memory).
- **Type · horizon:** drift · 1-3 months
- **Inputs:** as EA1, plus the security's previous releases.
- **Construction:** `U` = `SP` − median of the security's previous 8 `SP` (at least 4; else the median `SP` of all releases in the trailing 252 sessions). `UZ` = `U` / max(std of the previous 8 `SP`, 0.0005), clipped to ±6. `DECAY(UZ, a, 42)`.
- **Variants:** expected beat as the median of 4 / 8 / 12 quarters; mean instead of median; exponentially weighted mean (half-life 4 quarters). Expect the 8-quarter median strongest.
- **Predictions:** positive. The gain over EA1 should come from firms whose past mean `SZ` is above 1 in absolute value. The key test is the subset where `SP` > 0 and `U` < 0: returns should follow `U`. Doubt it if they follow `SP`.
- **Closest known factor / old idea:** post-earnings drift; old `dx_ea_streak` multiplied the surprise by the streak, this subtracts the expected beat.
- **Priority:** A. A simple correction for a bias that the data can't otherwise show (no whisper numbers, no revisions).

#### EA3 · `ea_surp_peer_relative` — surprise relative to peers that already reported
- **Thesis:** A beat in a quarter when every peer beats says less about the firm than a beat when peers miss. Prices learn the common part from the first reporters; the firm-specific part is processed more slowly.
- **Origin:** new.
- **Type · horizon:** relative value · 1-3 months
- **Inputs:** `SZ` of the firm and of `PEERS(30)` (S9), all known by `a`.
- **Construction:** `REL` = `SZ` − median(`SZ` of `PEERS(30)`). `DECAY(REL, a, 42)`. Industry neutralisation of the portfolio does not do this: the adjustment is to the peers' *surprises*, among those already out.
- **Variants:** peer window 15 / 30 / 63 sessions; percentile rank within the peers instead of the difference; the same with `RZ`. Expect the 30-session EPS rank strongest.
- **Predictions:** positive. The gain over EA1 should be larger for firms that report late in the season. Doubt it if the peer median (the common part) carries as much drift as `REL`.
- **Closest known factor / old idea:** post-earnings drift, industry-adjusted.
- **Priority:** B. Sound, but the gain over EA1 may be small.

#### EA4 · `ea_rev_surp_z` — revenue surprise scaled by the firm's own history
- **Thesis:** Revenue is harder to manage than EPS and its surprises persist longer. Investors under-react to the revenue surprise separately from the EPS surprise.
- **Origin:** Jegadeesh & Livnat (2006), "Revenue surprises and stock returns" (from memory); here against the consensus and scaled by own history.
- **Type · horizon:** drift · 1-3 months
- **Inputs:** `actual_revenue`, `estimated_revenue`, known at `a`.
- **Construction:** `RZ` (S4) at row `a`; `DECAY(RZ, a, 42)`.
- **Variants:** (a) `RZ`; (b) `RS` in percent; (c) the residual of `RZ` on `SZ` in a cross-sectional regression over the trailing year's releases; (d) `HOLD` 63; (e) excluding banks and insurers (`sic2` 60-64), where revenue is ill-defined. Expect (a) without financials strongest.
- **Predictions:** positive. Stronger for fast-growing and loss-making firms. Doubt it if the residual (c) has no drift.
- **Closest known factor / old idea:** post-earnings drift; old `dx_ea_rev_eps_concord` used only the sign agreement of the two surprises.
- **Priority:** A. Revenue surprise was never tested alone in the old library.

#### EA5 · `ea_surp_rev_margin_split` — revenue-driven against margin-driven EPS surprise
- **Thesis:** An EPS surprise comes from more revenue than expected or from a wider margin than expected. The revenue part reflects demand and persists; the margin part includes cost timing, tax and one-offs and persists less. The first-day reaction treats them alike.
- **Origin:** adapted from Ertimur, Livnat & Martikainen (2003), from memory; the decomposition from consensus fields is new.
- **Type · horizon:** drift · 1-3 months
- **Inputs:** actual and estimated EPS and revenue, known at `a`.
- **Construction:** only where actual and estimated EPS are both positive and both revenues are positive.
  - `REVPART` = `actual_eps_raw`·(1 − `estimated_revenue`/`actual_revenue`) / `P`: the surprise at the actual margin due to extra revenue.
  - `MARPART` = (`actual_eps_raw`·`estimated_revenue`/`actual_revenue` − `estimated_eps_raw`) / `P`: the surprise at constant revenue.
  - They sum to `SP`. Clip each to ±0.1, then z over the trailing year.
  - Score = z(`REVPART`) + 0.25·z(`MARPART`); `DECAY(·, a, 42)`. Loss firms are left out (score 0).
- **Variants:** weights (1, 0.25), (1, 0), (1, −0.5), and `MARPART` alone. Expect (1, 0.25) strongest.
- **Predictions:** the drift per unit of z is larger for `REVPART` than for `MARPART`; `MARPART` may reverse at 3-6 months. Doubt it if `MARPART` alone drifts more.
- **Closest known factor / old idea:** post-earnings drift; old `dx_ea_rev_eps_concord` (sign-based, 0.13). This is continuous and in EPS units.
- **Priority:** A. A new construction for a question the brief asks directly.

#### EA6 · `ea_surp_by_firm_type` — weight the surprise investors should watch
- **Thesis:** For young, loss-making, fast-growing firms the revenue number tells more about value; for mature profitable firms EPS does. A composite that weights each firm's more relevant surprise should drift more than an equal-weight one.
- **Origin:** adapted from Ertimur et al. (2003) and Kama (2009), from memory.
- **Type · horizon:** drift · 1-3 months
- **Inputs:** `SZ`, `RZ`, and the last 4 releases' `GR` and actual EPS, known at `a`.
- **Construction:** `G` = mean `GR` over the last 4 releases; `LOSS` = share of the last 4 actual EPS below 0. `w` = 0.75 if `G` is in the top third of the trailing year's releases or `LOSS` ≥ 0.5; 0.25 if `G` is in the bottom third and `LOSS` = 0; else 0.5. Score = `w`·`RZ` + (1 − `w`)·`SZ`; `DECAY(·, a, 42)`.
- **Variants:** as above; a continuous `w` = percentile rank of `G`; reversed weights (the surprise investors watch less). Expect the stated weights strongest.
- **Predictions:** positive and above the equal-weight composite. Doubt the story if the reversed weights do better: then drift sits in the neglected number, which is still usable.
- **Closest known factor / old idea:** post-earnings drift.
- **Priority:** B. The direction of the weighting is uncertain; both are cheap to test.

#### EA7 · `ea_cons_srw_composite` — consensus surprise and seasonal surprise together
- **Thesis:** The consensus surprise and the seasonal-random-walk surprise both drift, and they capture different investors' mistakes: those who follow analysts and those who compare with last year. A release that surprises on both is stronger news.
- **Origin:** Livnat & Mendenhall (2006), from memory.
- **Type · horizon:** drift · 1-3 months
- **Inputs:** `SZ`, `SRW`, `RZ` (all Benzinga, at `a`); `eps_sue` for the GAAP variant (at its `avail`).
- **Construction:** score = z(`SZ`) + z(`SRW`), z over the trailing year; `DECAY(·, a, 42)`.
- **Variants:** street `SRW` (above); XBRL `eps_sue` in its place (start at the later of `a` and its `avail`); three-way with z(`RZ`); `HOLD` 63. Expect the three-way strongest.
- **Predictions:** positive; the composite beats each part. Doubt it if `SRW` adds nothing once `SZ` is in, which is plausible in large caps.
- **Closest known factor / old idea:** post-earnings drift in both classic forms. New: a street-basis seasonal surprise from `previous_eps_raw`, known at the release for every firm.
- **Priority:** B.

#### EA8 · `ea_lowered_bar_beat` — a beat while earnings fall, a miss while they grow
- **Thesis:** A beat of consensus while EPS falls year on year is usually a beat of a bar that analysts were walked down to. The headline gets a positive reaction that the business doesn't support. A miss with strong growth is the mirror case: an over-raised bar in a business still growing.
- **Origin:** new (related to Matsumoto 2002 and Richardson, Teoh & Wysocki 2004, from memory).
- **Type · horizon:** reversal · 1-3 months
- **Inputs:** `BEAT`, `SRW`, `GR`, known at `a`.
- **Construction:** `LB` = −1 if `BEAT` = +1 and `SRW` ≤ −0.5; +1 if `BEAT` = −1 and `SRW` ≥ +0.5; else 0. Score = `LB`·min(|`SRW`|, 3); `HOLD(·, a, 42)`.
- **Variants:** `SRW` threshold 0 / 0.5 / 1; also require revenue growth on the same side as `SRW`; require a first-day reaction in the direction of the headline (`EAR1`·`BEAT` > 0, start `a`+1); `HOLD` 21 / 63. Expect the reaction-gated version strongest.
- **Predictions:** lowered-bar beats underperform their industry; raised-bar misses outperform. Doubt it if lowered-bar beats drift up like other beats.
- **Closest known factor / old idea:** post-earnings drift, with the opposite sign on this subset.
- **Priority:** B.

#### EA9 · `ea_just_miss` — missing by a cent or two
- **Thesis:** Firms have many ways to find a cent. A miss by one or two cents means reserves, cost timing and guidance had already been used up, so a small miss carries worse news than its size.
- **Origin:** adapted from Degeorge, Patel & Zeckhauser (1999) and Bhojraj, Hribar, Picconi & McInnis (2009), from memory.
- **Type · horizon:** event · 1-3 months
- **Inputs:** `D`, `estimated_eps_raw`, `BEATRATE_8`, known at `a`.
- **Construction:** `JM` = −1 if −0.03 ≤ `D` ≤ −0.01 (rounded to cents) and |`estimated_eps_raw`| ≥ 0.10; else 0. `HOLD(JM, a, 42)`. The signal is short-only; the neutralisation supplies the other side.
- **Variants:** −1 cent only; −1 to −3 cents; in `SZ` units (−0.5 ≤ `SZ` < 0); habitual beaters only (`BEATRATE_8` ≥ 0.5); `HOLD` 21 / 63. Expect habitual beaters strongest.
- **Predictions:** negative, and more negative per cent missed than larger misses. Stronger for firms with high expected growth (`XGR`). Doubt it if just-misses return the same as just-beats.
- **Closest known factor / old idea:** post-earnings drift; old `dx_penny_beat_quality` (small beats with high accruals). This is the miss side, without accruals.
- **Priority:** B.

#### EA10 · `ea_serial_penny_beater` — beating by a cent, quarter after quarter
- **Thesis:** A firm that beats by zero or one cent every quarter is managing earnings or expectations to the cent. That borrows from the future, and over a year or more the cushion runs out.
- **Origin:** adapted from Bhojraj et al. (2009), "Making sense of cents" (from memory).
- **Type · horizon:** risk premium · 3-12 months
- **Inputs:** `D` and the estimate over the last 8 releases.
- **Construction:** `PB` = share of the last 8 releases (at least 6 with a consensus and |estimate| ≥ 0.10) with 0 ≤ `D` ≤ 0.01. Score = −`PB`, carried daily (S5), updated at each `a`.
- **Variants:** 8 / 12 releases; `D` ≤ 0.02; an indicator `PB` ≥ 0.5; in `SZ` units (0 ≤ `SZ` ≤ 0.25).
- **Predictions:** negative and slow. The other reading is that these are stable, well-guided firms (a quality trait, positive sign). Doubt the thesis if the sign is positive in both sub-periods; then keep it as a quality measure.
- **Closest known factor / old idea:** quality and earnings management; old `dx_penny_beat_quality` (one quarter, with accruals, −0.02).
- **Priority:** C. The story cuts both ways.

#### EA11 · `ea_zero_cross` — the first profit after losses, the first loss after profits
- **Thesis:** Moving from loss to profit, or back, is a categorical change. It changes which screens and mandates can hold the stock, and the price adjusts to the new investor base over weeks, beyond the size of the surprise.
- **Origin:** adapted from Hayn (1995) and Balakrishnan, Bartov & Faurel (2010), from memory.
- **Type · horizon:** event · 1-3 months
- **Inputs:** `actual_eps_raw` and `estimated_eps_raw` of this and earlier releases, known at `a`.
- **Construction:** `ZC` = +1 if actual EPS > 0 and each of the previous 4 was below 0; −1 if actual EPS < 0 and each of the previous 4 was above 0; else 0. `HOLD(ZC, a, 63)`.
- **Variants:** previous 2 / 4 / 8 releases; require that the consensus expected the other side of zero; scale by |`SZ`|; `HOLD` 42 / 126. Expect the unexpected crossing strongest.
- **Predictions:** positive after a first profit, negative after a first loss; stronger in the smaller half. Doubt it if first profits are followed by negative returns (then the turn was priced in the run-up).
- **Closest known factor / old idea:** post-earnings drift; profitability.
- **Priority:** B.

#### EA12 · `ea_good_bad_asym` — good news persists more than bad news
- **Thesis:** Conservative accounting takes bad news at once (write-offs) and good news gradually. Bad-news surprises are therefore more transitory than good-news ones, and surprises of loss firms are the least persistent. Investors treat them alike, so the drift should be larger after good news at profitable firms.
- **Origin:** Narayanamoorthy (2006), from memory.
- **Type · horizon:** drift · 1-3 months
- **Inputs:** `SZ`, `actual_eps_raw`, known at `a`.
- **Construction:** weight `W` = 1.0 if `SZ` > 0 and actual EPS > 0; 0.5 if exactly one of the two holds; 0.25 if neither. Score = `W`·`SZ`; `DECAY(·, a, 42)`.
- **Variants:** the weights above; a loss-only discount (0.4 for loss firms); a bad-news-only discount (0.5); weights fitted each month by regressing the completed 42-session `ar` on `SZ` within the four cells over the previous 3 years.
- **Predictions:** positive, with a better return per unit of turnover than EA1. Doubt it if the bad-news side drifts more (the short-sale-constraint story); then flip the weights.
- **Closest known factor / old idea:** post-earnings drift.
- **Priority:** B.

#### EA13 · `ea_street_accel` — acceleration of street EPS and revenue growth
- **Thesis:** Investors anchor on the growth rate. A change in the growth rate is under-reacted to. Benzinga's year-ago figures give growth on the basis investors watch, on the release day.
- **Origin:** adapted from He & Narayanamoorthy (2020), "Earnings acceleration and stock returns" (from memory).
- **Type · horizon:** drift · 1-3 months
- **Inputs:** `GE`, `GR` of this release and the previous quarter's release, known at `a`.
- **Construction:** `ACC_E` = `GE` − `GE` of the previous quarter, divided by max(std of the previous 8 `ACC_E` (at least 4), 0.001). `ACC_R` = `GR` − previous `GR`, divided by max(std of its previous 8 values, 0.01). Both clipped to ±6. Score = z(`ACC_E`) + z(`ACC_R`); `DECAY(·, a, 42)`.
- **Variants:** EPS only; revenue only; both; growth against the mean of the previous two quarters' growth; `HOLD` 63. Expect revenue only strongest (less noise).
- **Predictions:** positive; stronger for growth firms. Doubt it if acceleration adds nothing over the level `SRW`.
- **Closest known factor / old idea:** SUE; the old code's `accel_panel` (GAAP net income over market cap, at the 10-Q). This is street-basis, includes revenue, and is known at the release.
- **Priority:** B.

#### EA14 · `ea_torpedo` — a miss by a stock priced for growth
- **Thesis:** Stocks that carry high growth expectations fall hardest on a miss, and the repricing of long-run growth takes weeks as growth-mandated holders leave.
- **Origin:** Skinner & Sloan (2002), the earnings torpedo (from memory).
- **Type · horizon:** event · 1-3 months
- **Inputs:** `XGR` over the last 4 releases, `SZ`, `RZ`, known at `a`.
- **Construction:** `HG` = percentile rank (0-1), among the trailing year's releases, of the mean `XGR` over the last 4 releases. `TORP` = −`HG` if `SZ` < −0.5, else 0. `HOLD(TORP, a, 42)`.
- **Variants:** growth measured by `XGR` / realised `GR` / `XGE`; miss threshold 0 / −0.5 / −1; also require `RZ` < 0; two-sided (add +0.5·(1 − `HG`) when `SZ` > 0.5: a beat by a low-expectation firm).
- **Predictions:** negative for high-growth misses, beyond what `SZ` alone predicts. Doubt it if high-growth misses rebound within a month; then the signal is a 1-4 week reversal.
- **Closest known factor / old idea:** post-earnings drift × growth.
- **Priority:** B.

#### EA15 · `ea_expected_growth_level` — the consensus's own growth expectations are too extreme
- **Thesis:** Analysts extrapolate. Firms for which the consensus has expected very high growth disappoint over the following year, and those with very low expectations recover.
- **Origin:** adapted from La Porta (1996) and Bordalo, Gennaioli, La Porta & Shleifer (2019), from memory. The forward consensus is not available point in time, so this uses the growth the consensus expected for the quarters already reported.
- **Type · horizon:** risk premium · 3-12 months
- **Inputs:** `XGR`, `XGE`, `GR` over the last 4 releases.
- **Construction:** `XG4` = mean `XGR` over the last 4 releases (at least 3). Score = −percentile rank of `XG4` across live names, carried daily.
- **Variants:** revenue (`XGR`) or EPS (`XGE`); expectation minus delivery (`XG4` − mean `GR`); 4 / 8 releases.
- **Predictions:** negative; stronger in the smaller half. Doubt it if high-expectation names keep outperforming, as growth did in much of 2012-2021.
- **Closest known factor / old idea:** value against growth; the long-term-growth anomaly. Likely to load on value; it adds a consensus-based, quarterly measure.
- **Priority:** C. Close to a known style.

#### EA16 · `ea_surp_persistence_weight` — more drift where surprises really persist
- **Thesis:** Drift exists because investors underestimate how much of a surprise carries into later quarters. It should be largest where surprises are most persistent: firms with stable earnings.
- **Origin:** adapted from Cao & Narayanamoorthy (2012), from memory.
- **Type · horizon:** drift · 1-3 months
- **Inputs:** `SZ`; `GE` and `SP` of the last 8-12 releases.
- **Construction:** `EV` = std of the last 8 `GE` (at least 6). `LOWEV` = 1 − percentile rank of `EV` among the trailing year's releases. Score = `SZ`·(0.5 + `LOWEV`); `DECAY(·, a, 42)`.
- **Variants:** weight by `LOWEV`; weight by the firm's own lag-1 autocorrelation of `SP` over 12 releases, shrunk halfway to the pooled value; both; `HOLD` 63.
- **Predictions:** positive, with a steeper slope in the low-volatility half. Doubt it if high-volatility firms drift more; then limits to arbitrage dominate and the weight should flip.
- **Closest known factor / old idea:** post-earnings drift.
- **Priority:** B.

#### EA17 · `ea_share_gain` — growing faster than peers that reported the same quarter
- **Thesis:** Revenue growing faster than the peers' revenue for the same quarter means a gain in share. That is firm-specific and persistent, while industry-wide growth is priced quickly.
- **Origin:** new.
- **Type · horizon:** relative value · 1-3 months
- **Inputs:** `GR` of the firm and of `PEERS(63)`, known at `a`.
- **Construction:** `SG` = `GR` − median(`GR` of `PEERS(63)`), clipped to ±1, z over the trailing year. `DECAY(SG, a, 63)`.
- **Variants:** one quarter; mean of the last 2 quarters' `SG`; the change in `SG` from the previous quarter; peers weighted by revenue. Expect one quarter strongest at this horizon.
- **Predictions:** positive; stronger in industries with similar businesses (retail, restaurants, software) than in mixed codes. Doubt it if `SG` has no effect once `RZ` is controlled (analysts already expected the gain).
- **Closest known factor / old idea:** sales growth, which usually has a negative long-horizon sign. This is peer-relative, short-horizon and dated at the release.
- **Priority:** B.

#### EA18 · `ea_cum_surprise_4q` — a year of surprises added up
- **Thesis:** A year of cumulated surprises summarises a slow re-rating of the firm's earnings power. Single-quarter drift signals are not held long enough to capture it.
- **Origin:** adapted from Chan, Jegadeesh & Lakonishok (1996), from memory.
- **Type · horizon:** drift · 3-12 months
- **Inputs:** `SZ`, `RZ` of the last 4-8 releases.
- **Construction:** `CS` = sum over the last 4 releases of clip(`SZ`, ±3) with weights (1, 0.75, 0.5, 0.25), newest first (at least 3 releases). Carried daily.
- **Variants:** EPS; revenue; both added; 4 / 8 quarters; equal weights. Expect both, with decaying weights, strongest.
- **Predictions:** positive over 3-6 months. Doubt it if nothing is left after removing 12-month price momentum.
- **Closest known factor / old idea:** momentum, earnings momentum; old `dx_ea_streak` (sign count times the latest surprise).
- **Priority:** B.

## B. Expectations and how firms manage them

#### EA19 · `ea_streak_break` — the first miss after a run of beats
- **Thesis:** The first miss after a long run of beats tells holders that the expectations machine has broken. Investors who owned the stock for its reliability sell over weeks. The first beat after a run of misses marks a turn that sceptics take time to accept.
- **Origin:** adapted from Myers, Myers & Skinner (2007) and Barth, Elliott & Finn (1999), from memory.
- **Type · horizon:** event · 1-3 months
- **Inputs:** `BEAT` of this and earlier releases, known at `a`.
- **Construction:** `K` = number of consecutive earlier releases with the same non-zero `BEAT`, ending at the previous release. `BRK` = −min(`K`, 8)/8 if this release is a miss after `K` ≥ 4 beats; +min(`K`, 8)/8 if it is a beat after `K` ≥ 3 misses; else 0. `HOLD(BRK, a, 42)`.
- **Variants:** `K` ≥ 4 / 6 / 8; breaks in revenue beats; multiply by min(|`SZ`|, 3); `HOLD` 21 / 63. Expect `K` ≥ 6 with the `SZ` weight strongest.
- **Predictions:** negative after a broken beat streak, by more than a same-sized miss without a streak; positive after a broken miss streak. Stronger for firms with high `XGR`. Doubt it if broken streaks rebound within a month.
- **Closest known factor / old idea:** old `dx_ea_streak` traded the continuation of streaks. This trades the break.
- **Priority:** A. The brief asks for it, and the old streak result (0.60) suggests the history matters.

#### EA20 · `ea_beat_rate_pre` — habitual beaters before the release
- **Thesis:** Firms that beat almost every quarter will probably beat again. If the market discounted that fully, habitual beaters would earn nothing extra at the release. The evidence on the premium for meeting expectations says it doesn't.
- **Origin:** adapted from Kasznik & McNichols (2002) and Bartov, Givoly & Hayn (2002), from memory.
- **Type · horizon:** event · weeks
- **Inputs:** `BEATRATE_8` from earlier releases; the window `W(5)` (S6).
- **Construction:** score = `BEATRATE_8` (at least 6 releases) in the rows of `W(5)`; 0 elsewhere.
- **Variants:** window `W(10)` / `W(5)` / `W(2)`; history of 8 / 12 releases; the mean `SZ` of the last 8 instead; regular reporters only. Expect `W(5)` with regular reporters strongest.
- **Predictions:** positive, concentrated in the reaction session; stronger in the smaller half. Doubt it if habitual beaters earn nothing extra, or if the sign is negative among the 300 most liquid names.
- **Closest known factor / old idea:** the announcement premium (old `dx_ea_premium_pred`, unconditional, 0.17).
- **Priority:** B.

#### EA21 · `ea_consensus_bias_slow` — a consensus that is always too low
- **Thesis:** A consensus that is persistently too low marks a firm the sell side systematically underestimates: conservative guidance, or a business that is hard to model. Prices that lean on the consensus are then too low between releases as well.
- **Origin:** new.
- **Type · horizon:** risk premium · 3-12 months
- **Inputs:** `SP` of the last 12 releases.
- **Construction:** `BIAS` = mean of clip(`SP`, ±0.02) over the last 12 releases (at least 8), divided by their std (floor 0.0005). Score = `BIAS`, carried daily.
- **Variants:** 8 / 12 / 16 releases; revenue (`RS`); evaluated only outside release windows (rows not in `W(5)` and not within 2 sessions after `a`), to separate it from EA20.
- **Predictions:** positive, small and slow. Doubt it as a separate idea if all of the return comes inside release windows; then it is EA20.
- **Closest known factor / old idea:** quality; the meet-or-beat premium.
- **Priority:** C.

#### EA22 · `ea_predictable_earnings` — firms whose results land near the consensus
- **Thesis:** Firms whose results land close to the consensus are easy to value. Investors who like uncertainty overpay for firms with wild surprises. Predictable earners should earn more per unit of risk.
- **Origin:** adapted from Diether, Malloy & Scherbina (2002) and Dichev & Tang (2009), from memory. Realised forecast-error volatility stands in for analyst dispersion, which we lack.
- **Type · horizon:** risk premium · 3-12 months
- **Inputs:** `SP`, `RS` of the last 8 releases; 252-session return volatility for the residual variant.
- **Construction:** `UNC` = std of the last 8 `SP` (at least 6). Score = −percentile rank of `UNC` across live names, carried daily.
- **Variants:** EPS; revenue (std of `RS`); mean absolute surprise; the residual of the `UNC` rank on the rank of 252-session volatility. Expect the residual version most useful, since the portfolio is already volatility-neutral.
- **Predictions:** positive for predictable firms; smaller but still positive after volatility is removed. Doubt it if nothing remains.
- **Closest known factor / old idea:** low volatility; the dispersion anomaly; quality.
- **Priority:** B.

#### EA23 · `ea_beat_cushion_trend` — beats that shrink quarter by quarter
- **Thesis:** Before a streak breaks, the cushion thins: each beat is smaller than the last as the firm runs out of room. The trend in the size of the surprise forecasts the next surprise.
- **Origin:** new.
- **Type · horizon:** drift · 1-3 months
- **Inputs:** `SZ` of the last 6 releases, known at `a`.
- **Construction:** `TR` = OLS slope of `SZ` on the release index over the last 6 releases (at least 5), z over the trailing year. `DECAY(TR, a, 63)`, so that it is held through the next release.
- **Variants:** 4 / 6 / 8 releases; the trend in `RZ`; only when all releases in the window are beats; live only in `W(5)` of the next release.
- **Predictions:** positive (rising surprises outperform). Doubt it if mean reversion dominates, so that a falling trend predicts a better next surprise.
- **Closest known factor / old idea:** EA2 and EA18; this is the trend, not the level.
- **Priority:** C.

#### EA24 · `ea_surp_carry_next_window` — last quarter's surprise, held only into the next release
- **Thesis:** Much of the drift after earnings is earned in the few days around the next release, when investors learn that last quarter's surprise persisted. Holding last quarter's surprise only in the next expected window collects that part with a fraction of the holding time.
- **Origin:** Bernard & Thomas (1990), from memory; applied to consensus surprises and predicted dates.
- **Type · horizon:** event · days
- **Inputs:** `SZ` of the latest release; the window `W(3)` of the next quarter.
- **Construction:** score = `SZ` of the most recent release, in the rows of `W(3)` for the next quarter; 0 elsewhere.
- **Variants:** `SZ` / `SRW` / `RZ` / `UZ` of EA2; `W(1)` / `W(3)` / `W(10)`; halve the score when the last release was fiscal Q4 (Rangan & Sloan 1998: persistence is lower across fiscal years). Expect `UZ` in `W(3)` strongest.
- **Predictions:** positive, with a return per day held far above EA1's; stronger in the smaller half. Doubt it if the sign is negative in the most liquid names (Milian 2015 found a reversal in optioned stocks).
- **Closest known factor / old idea:** post-earnings drift; old `dx_ea_premium_pred` (unsigned).
- **Priority:** A. It concentrates a known effect where the literature says it is paid.

#### EA25 · `ea_tough_comp_lag4` — a blowout quarter a year ago
- **Thesis:** A blowout quarter a year ago is a tough comparison. Investors who extrapolate build it into this year's bar, so the release a year later disappoints.
- **Origin:** Bernard & Thomas (1990), the lag-4 reversal (from memory). Related to old `dx_ea_seasonality` (Chang, Hartzmark, Solomon & Soltes 2017, checked), with a different construction.
- **Type · horizon:** reversal · days
- **Inputs:** `SRW` of the same fiscal quarter one year earlier; `W(3)`.
- **Construction:** `C4` = `SRW` of the same `fiscal_period` one year earlier. Score = −`C4` in the rows of `W(3)`.
- **Variants:** `SRW` / `eps_sue` / standardised `GR`; only |`C4`| ≥ 1.5; `C4` minus the mean `SRW` of the three quarters since.
- **Predictions:** negative relation between `C4` and the release return. Probably near zero in well-covered large caps, where analysts adjust for the comparison; stronger where there is no consensus. Doubt it if the relation is positive.
- **Closest known factor / old idea:** seasonal SUE reversal.
- **Priority:** C.

#### EA26 · `ea_beat_model_pre` — a model of who will beat
- **Thesis:** Whether a firm beats is partly predictable from public facts: its own record, peers that have reported, the comparison quarter, the run-up. If the stored consensus ignores them, the price may too.
- **Origin:** adapted from So (2013), "A new approach to predicting analyst forecast errors" (from memory).
- **Type · horizon:** event · weeks
- **Inputs:** features known 6 sessions before `X`: `BEATRATE_8`, the last `SZ` and `RZ`, the mean `SZ` of the last 8, the last `EAR2`/`ANNSD`, the median `SZ` of `PEERS(30)` (0 if fewer than 3), `C4` (EA25), fiscal-quarter dummies, log price.
- **Construction:** at each month start, fit a pooled logistic regression of 1[`BEAT` = +1] on the releases whose known session falls in the previous 756 sessions. For each pending quarter compute the fitted probability. Score = the probability minus its mean across live names, in the rows of `W(5)`.
- **Variants:** target `BEAT`; target `SZ` (ridge regression); target `EAR2` (predict the reaction itself); `W(10)`. Expect the `BEAT` target most stable.
- **Predictions:** positive. Doubt it if the model predicts surprises but not returns (then the market already knows).
- **Closest known factor / old idea:** EA20, EA24; old `dx_ea_nowcast_links`.
- **Priority:** B.

#### EA27 · `ea_unpredicted_surprise` — only the part of the surprise nobody could have predicted
- **Thesis:** Split the realised surprise into the part EA26's features predicted and the rest. If the market knew the predictable part, only the rest should move the price and drift.
- **Origin:** new.
- **Type · horizon:** drift · 1-3 months
- **Inputs:** `SZ` at `a`; the ridge prediction of `SZ` from EA26's features (fitted on past releases only).
- **Construction:** `UNP` = `SZ` − predicted `SZ`, z over the trailing year. `DECAY(UNP, a, 42)`.
- **Variants:** `UNP`; the predicted part alone after the release; both with separate weights.
- **Predictions:** `UNP` drifts more per unit than `SZ`; the predicted part has little drift after the release. Doubt it if the predicted part drifts as much.
- **Closest known factor / old idea:** post-earnings drift; EA2 is the one-feature version.
- **Priority:** B.

#### EA28 · `ea_growth_string` — unbroken strings of growing earnings
- **Thesis:** An unbroken string of year-on-year EPS growth earns a valuation premium that builds with its length: the market pays for reliability gradually. (The break is EA19.)
- **Origin:** Barth, Elliott & Finn (1999), from memory.
- **Type · horizon:** risk premium · 3-12 months
- **Inputs:** `actual_eps_raw`, `previous_eps_raw`, revenue equivalents, over past releases.
- **Construction:** `L` = number of consecutive releases, up to the latest, with `actual_eps_raw` > `previous_eps_raw` (cap 12). Score = `L`/12, carried daily; names with at least 4 releases.
- **Variants:** EPS; revenue; both; cap 8 / 12 / 20; require growth of at least 5%.
- **Predictions:** positive and slow; likely to load on momentum and profitability. Doubt it if long strings underperform outside the break events.
- **Closest known factor / old idea:** quality; earnings momentum.
- **Priority:** C.

#### EA29 · `ea_street_ep` — earnings yield on street numbers, updated at the release
- **Thesis:** Earnings yield on street numbers, updated on the release day, is a timelier measure of value than GAAP earnings yield dated by the 10-Q, and it is the number investors price on.
- **Origin:** adapted from the earnings-yield effect (Basu 1977), from memory.
- **Type · horizon:** risk premium · 3-12 months
- **Inputs:** `actual_eps_raw` of the last 4 releases; the panel's `split` factors; `close[t−1]`.
- **Construction:** `E4` = sum of the last 4 quarterly `actual_eps_raw`, each brought to the share basis of *t*−1 with the `split` factors since its release (needs 4 consecutive quarters). `EP` = `E4` / `close[t−1]`. Score = percentile rank of `EP` within `sic2`, daily.
- **Variants:** street `EP`; street minus GAAP `EP`; `EP` on the consensus of the reported quarters (sum of `estimated_eps_raw`); the change in `E4`/price at the latest release.
- **Predictions:** positive and slow. Doubt it as a separate idea if it is no different from the fundamentals cluster's GAAP earnings yield.
- **Closest known factor / old idea:** value. It adds the street basis and release-day timing.
- **Priority:** C.

## C. The reaction against the news

#### EA30 · `ea_reaction_z` — a reaction that is large for this stock's earnings days
- **Thesis:** The market's reaction summarises everything in the release: numbers, guidance and the call. A reaction that is large by the standard of this stock's own earnings days marks real news, and it drifts.
- **Origin:** Brandt, Kishore, Santa-Clara & Venkatachalam (2008), "Earnings announcements are full of surprises" (checked: the working paper exists; details from memory). Scaling by the firm's own release-day history is new.
- **Type · horizon:** drift · 1-3 months
- **Inputs:** `EAR2`, `ANNSD` (S7), from daily bars.
- **Construction:** `RZN` = `EAR2` / max(`ANNSD`, 0.01), clipped to ±4. `DECAY(RZN, a+2, 42)`.
- **Variants:** `EAR1` from `a`+1; `EAR2` from `a`+2; `EAR3`; scaled by `σ63` instead; `HOLD` 21 / 63. Expect `EAR2` scaled by own history strongest.
- **Predictions:** positive; stronger in the smaller half. In large caps the first 3 days may reverse. Doubt it if the sign is negative at every horizon.
- **Closest known factor / old idea:** post-earnings drift in its return form; old `dx_ea_resid_reaction` took the residual to the surprise.
- **Priority:** B.

#### EA31 · `ea_react_surp_disagree` — the stock falls on a beat
- **Thesis:** When a stock falls on a beat, the market saw something the headline numbers don't show: guidance, or the quality of the beat. The reaction is right, and the headline anchors slower investors, so the drift follows the reaction.
- **Origin:** adapted from Kishore, Brandt, Santa-Clara & Venkatachalam (2008), from memory.
- **Type · horizon:** drift · 1-3 months
- **Inputs:** `EAR1`, `σ63[a]`, `SZ`, `RZ`.
- **Construction:** `DIS` = sign(`EAR1`) if sign(`EAR1`) ≠ sign(`SZ`), |`EAR1`| ≥ 1.5·`σ63[a]` and |`SZ`| ≥ 0.5; else 0. Score = `DIS`·min(|`EAR1`|/`σ63[a]`, 5); `HOLD(·, a+1, 42)`.
- **Variants:** require `SZ` and `RZ` to agree with each other and disagree with the reaction; reaction threshold 1 / 1.5 / 2; `EAR2` from `a`+2. Expect the two-surprise version strongest.
- **Predictions:** returns follow the reaction, and the drift per unit of reaction is larger than when surprise and reaction agree. Doubt it if returns follow the surprise.
- **Closest known factor / old idea:** old `dx_ea_resid_reaction` (regression residual, 0.95). This is its sharpest subset; expect high overlap.
- **Priority:** B.

#### EA32 · `ea_own_erc_resid` — a reaction smaller than this stock usually gives
- **Thesis:** Each stock has its own usual response to a unit of surprise. A reaction smaller than that implies the release was under-reacted to, and the shortfall is made up over the following weeks.
- **Origin:** new (earnings response coefficients: Kormendi & Lipe 1987, from memory).
- **Type · horizon:** drift · weeks
- **Inputs:** `EAR2` and `SZ` of this and the previous 12 releases.
- **Construction:** `b_i` = Σ(`EAR2`·`SZ`) / Σ(`SZ`²) over the security's previous 12 releases (at least 8). `b` = 0.5·`b_i` + 0.5·`b_pool`, where `b_pool` is the same ratio over all releases completed in the trailing 756 sessions. `GAP` = (`b`·`SZ` − `EAR2`) / `σ63[a]`. `HOLD(GAP, a+2, 21)`.
- **Variants:** `b` per firm / per `sic2` / per size half; `SZ` and `RZ` jointly; `HOLD` 10 / 21 / 42.
- **Predictions:** positive (the shortfall is made up). This is the opposite sign to the old residual-reaction result, where the residual drifted in its own direction. If the sign is negative here, the residual is information (EA30, EA31) and this thesis is dead.
- **Closest known factor / old idea:** old `dx_ea_resid_reaction`, with the opposite prediction and a firm-specific coefficient.
- **Priority:** C. It contradicts an old result but settles the question cheaply.

#### EA33 · `ea_gap_vs_session` — does the regular session extend the opening gap or fade it?
- **Thesis:** The opening gap after a release is set in thin trading by fast traders. The regular session is when slower money votes. A gap that the session extends shows broad agreement and drifts on; a gap the session fades was an over-reaction.
- **Origin:** new for daily bars (old `dx_ea_reaction_split` used intraday windows).
- **Type · horizon:** drift · weeks
- **Inputs:** `r_on[a]`, `r_id[a]` and their `sic2` means; `σ63[a]`; `open[a]` for variant (d).
- **Construction:** `g` = `r_on[a]` minus its `sic2` mean; `s` = `r_id[a]` minus its `sic2` mean. `EXT` = sign(`g`)·`s`/`σ63[a]`. Score = sign(`g`)·clip(1 + `EXT`, 0, 3)·min(|`g`|/`σ63[a]`, 5), for |`g`| ≥ `σ63[a]`; `HOLD(·, a+1, 10)`.
- **Variants:** (a) as above; (b) the session part only, `s`/`σ63[a]`; (c) fades only: −sign(`g`) when the session reversed more than half the gap, `HOLD` 5; (d) at row `a` itself, using the open of `a` (known by 15:30): `SZ` where |`g`| < 0.5·`σ63[a]`, i.e. a large surprise with almost no gap. Expect (a) strongest.
- **Predictions:** extended gaps continue for 1-3 weeks; faded gaps keep fading for a few days. Stronger for after-close releases, which have the longer thin session. Doubt it if the session part adds nothing to `EAR1`.
- **Closest known factor / old idea:** old `dx_ea_reaction_split` (0.73 best, 0.40 median, intraday data, top 1,000).
- **Priority:** B.

#### EA34 · `ea_day2_and_close_loc` — news that takes two days to price
- **Thesis:** When the first day closes at the extreme of its range and the second day moves the same way, slow investors are still trading and the drift has further to run.
- **Origin:** new.
- **Type · horizon:** drift · weeks
- **Inputs:** `high[a]`, `low[a]`, `close[a]` (within one session); `ar[a]`, `ar[a+1]`; `σ63[a]`.
- **Construction:** `CL` = (`close[a]` − `low[a]`) / (`high[a]` − `low[a]`). `CLdir` = `CL` if `EAR1` > 0, else 1 − `CL`. `D2dir` = clip(sign(`EAR1`)·`ar[a+1]`/`σ63[a]`, −2, 2). For |`EAR1`| ≥ `σ63[a]`: score = sign(`EAR1`)·(`CLdir` − 0.5 + 0.5·`D2dir`); `HOLD(·, a+2, 15)`.
- **Variants:** close location only (from `a`+1); day 2 only; both; `HOLD` 5 / 15 / 30.
- **Predictions:** positive in the direction of the reaction. Doubt it if day-2 continuation predicts reversal (exhaustion).
- **Closest known factor / old idea:** post-earnings drift; EA30.
- **Priority:** B.

#### EA35 · `ea_abvol_premium` — unusually heavy volume at the release
- **Thesis:** Unusually heavy volume at a release puts the stock on more investors' screens, and it shows disagreement being worked out. Both raise demand over the following weeks, whatever the direction of the news.
- **Origin:** Gervais, Kaniel & Mingelgrin (2001); Garfinkel & Sokobin (2006); Lerman, Livnat & Mendenhall (2010); all from memory.
- **Type · horizon:** event · 1-3 months
- **Inputs:** `dv` around `a` and around the security's previous 8 releases.
- **Construction:** `AV` = log( mean(`dv[a]`, `dv[a+1]`) / median(`dv[a−63 … a−6]`) ), minus the security's mean of the same quantity over its previous 8 releases (at least 4): volume is always high at earnings, so only the unusual part counts. z over the trailing year; `HOLD(·, a+2, 42)`.
- **Variants:** without the own-history adjustment; day `a` only, from `a`+1; `HOLD` 21 / 63. Expect the adjusted version strongest.
- **Predictions:** positive, whatever the sign of the news; stronger in the smaller half. Doubt it if heavy-volume releases underperform (attention-driven overpricing), which is plausible in 2020-2021.
- **Closest known factor / old idea:** the high-volume return premium.
- **Priority:** B.

#### EA36 · `ea_move_per_volume` — a big move on modest volume
- **Thesis:** A big move on modest volume means few shares changed hands at the new price: most holders haven't acted yet and the move is incomplete. A big move on huge volume was contested and settled.
- **Origin:** new.
- **Type · horizon:** drift · weeks
- **Inputs:** `EAR1`, `σ63[a]`, and day-`a` abnormal volume adjusted for the firm's own release-day history (as EA35, day `a` only).
- **Construction:** `LOWV` = 1 − percentile rank of the adjusted day-`a` volume among the trailing year's releases. Score = (`EAR1`/`σ63[a]`)·`LOWV`, clipped to ±5; `HOLD(·, a+1, 15)`.
- **Variants:** the product; low-volume third only; `EAR2` from `a`+2; `HOLD` 5 / 15 / 42.
- **Predictions:** positive: low-volume reactions drift more. Doubt it if high-volume reactions drift more; then volume measures information, as in EA35.
- **Closest known factor / old idea:** post-earnings drift × attention.
- **Priority:** B.

#### EA37 · `ea_contrast_effect` — judged against yesterday's reporters
- **Thesis:** Investors judge today's earnings against yesterday's. After a day of large positive surprises from prominent firms, today's reporters look worse than they are and their reaction is biased down. The error corrects over the following weeks.
- **Origin:** Hartzmark & Shue (2018), "A tough act to follow" (from memory).
- **Type · horizon:** reversal · 1-3 months
- **Inputs:** `SZ` and `dv63` of the releases with known session `a`−1 by securities ranked 1-500; the set of releases with known session `a`.
- **Construction:** `Y` = `dv63`-weighted mean of clip(`SZ`, ±3) over the releases with known session `a`−1 by securities in ranks 1-500 (at least 5; else 0). Every release with known session `a` gets `CE` = `Y`. `HOLD(CE, a, 42)`. All of one day's reporters share a score; the variation is between the cohorts of different days.
- **Variants:** `Y` from ranks 1-500 or from all; `Y` from the previous day's `EAR1`; `HOLD` 21 / 42 / 63; same-`sic2` large reporters excluded from `Y` (to separate contrast from information transfer). Expect the excluded-industry version cleanest.
- **Predictions:** positive in `Y`, strongest in the peak weeks of the season. Doubt it if the sign is negative; then it is peer news or market mood carrying over.
- **Closest known factor / old idea:** none in the old library.
- **Priority:** B.

#### EA38 · `ea_extreme_react_bounce` — an extreme move the numbers don't explain
- **Thesis:** The most extreme earnings-day moves in small, retail-heavy names overshoot as stops and attention traders pile in. Part is given back within days.
- **Origin:** new.
- **Type · horizon:** reversal · days
- **Inputs:** `EAR1`, `σ63[a]`, `SZ`, `RZ`.
- **Construction:** `BN` = −sign(`EAR1`) if |`EAR1`| ≥ 4·`σ63[a]`, |`SZ`| < 1 and |`RZ`| < 1 (a missing surprise counts as below 1); else 0. `HOLD(BN, a+1, 3)`.
- **Variants:** threshold 3 / 4 / 5; any surprise; ranks 1,001-2,000 only; `HOLD` 2 / 3 / 5.
- **Predictions:** a partial bounce against the reaction for 1-5 days in the smaller half. This conflicts with the old residual-reaction drift at one month, so doubt it if there is no bounce even at 5 standard deviations.
- **Closest known factor / old idea:** short-term reversal, on event days.
- **Priority:** C.

#### EA39 · `ea_runup_vs_surprise` — a surprise against the run-up
- **Thesis:** The run-up before a release shows how investors were positioned. A surprise against the run-up catches them on the wrong side and forces them to unwind over days. A surprise with the run-up was partly expected.
- **Origin:** new.
- **Type · horizon:** reversal · weeks
- **Inputs:** `ar[a−10 … a−1]`, `σ63[a]`, `SZ`.
- **Construction:** `RU` = Σ `ar[a−10 … a−1]` / (`σ63[a]`·√10). Score = clip(`SZ`, ±3)·(1 − 0.5·sign(`SZ`)·clip(`RU`, −2, 2)): up to twice the weight when the run-up opposed the surprise, zero when it strongly agreed. `HOLD(·, a, 15)`.
- **Variants:** run-up over 5 / 10 / 21 sessions; opposed cases only; the reaction in place of the surprise (`EAR1` against the run-up, from `a`+1).
- **Predictions:** positive; opposed cases drift more. Doubt it if agreeing cases drift more (confirmation).
- **Closest known factor / old idea:** old `dx_ea_winner_runup` (before the release, unsigned). This is after the release and signed by the surprise.
- **Priority:** B.

#### EA40 · `ea_failed_reaction` — a jump on a beat that is given back within two weeks
- **Thesis:** When a stock gives back its whole earnings-day jump within two weeks despite a genuine beat, someone better informed is selling into the demand. The failure is itself news.
- **Origin:** new.
- **Type · horizon:** reversal · weeks
- **Inputs:** `EAR1`, `σ63[a]`, `SZ`, `ar[a … a+10]`.
- **Construction:** for releases with |`EAR1`| ≥ 2·`σ63[a]` and sign(`SZ`) = sign(`EAR1`): let *f* be the first row in `a`+3 … `a`+10 at which Σ `ar[a … f−1]` has the opposite sign to `EAR1`. `FR` = −sign(`EAR1`); `HOLD(FR, f, 15)`.
- **Variants:** a full round trip or 75% of it; with or without the surprise condition; `HOLD` 10 / 15 / 30.
- **Predictions:** the stock continues in the direction of the retrace. If it instead returns to the direction of the surprise, the signal is a second entry for the drift; either result is usable. Doubt it only if there is nothing in either direction.
- **Closest known factor / old idea:** short-term reversal; post-earnings drift.
- **Priority:** C.

#### EA41 · `ea_friday_drift` — a surprise that lands at the end of the week
- **Thesis:** A release that reaches investors at the end of the week gets less attention. The first reaction is muted and the drift is larger.
- **Origin:** DellaVigna & Pollet (2009), from memory; disputed by Michaely, Rubin & Vedrashko (2016).
- **Type · horizon:** drift · 1-3 months
- **Inputs:** `date`, `time`, `SZ`.
- **Construction:** `FRI` = 1 if the release came before or during Friday's session, or after Friday's close. Score = `SZ`·`FRI`; `DECAY(·, a, 42)`. Compare its slope with EA1's.
- **Variants:** all Friday releases; after Friday's close only; the session before a market holiday; the last two weeks of August and December.
- **Predictions:** positive, with a larger slope than EA1. About 5% of releases, so noisy. Doubt it if the slope is no larger than on other days.
- **Closest known factor / old idea:** post-earnings drift × attention; old `dx_ea_return_busy`.
- **Priority:** C.

#### EA42 · `ea_attention_share` — a small reporter on a day of giants
- **Thesis:** On a crowded day, attention goes to the largest and most-traded reporters. A small reporter that shares the day with giants, above all giants from its own industry, is processed last.
- **Origin:** adapted from Hirshleifer, Lim & Teoh (2009) and Frederickson & Zolotoy (2016), from memory.
- **Type · horizon:** drift · 1-3 months
- **Inputs:** the set of releases with known session `a`; their `dv63` and `sic2`; `SZ`.
- **Construction:** `ATT` = the firm's `dv63` / the sum of `dv63` over all releases with known session `a`. `LOWATT` = percentile rank of −`ATT` among the trailing year's releases. Score = `SZ`·`LOWATT`; `DECAY(·, a, 63)`.
- **Variants:** the share (above); add 0.25·min(number of same-`sic2` reporters that day with larger `dv63`, 4) to `LOWATT`; `EAR1` in place of `SZ` (from `a`+1); within each size half only.
- **Predictions:** positive, with a larger slope at a low share. Doubt it if a low share only stands in for size; the within-half variant tests that.
- **Closest known factor / old idea:** old `dx_ea_return_busy` (the count of same-day releases, 0.72). This weights by who else reports.
- **Priority:** B.

#### EA43 · `ea_odd_hour_release` — released later in the evening than usual
- **Thesis:** Firms choose the minute. A release much later in the evening than the firm's habit is a way to bury bad news, and whatever the news, fewer people are watching.
- **Origin:** adapted from deHaan, Shevlin & Thornock (2015) and Doyle & Magilke (2009), from memory.
- **Type · horizon:** event · weeks
- **Inputs:** from 2015: the New York time of the release (Benzinga `time`, or the 8-K `accepted` where the time is unknown) and of the firm's previous 8 releases.
- **Construction:** `H` = median release time of the previous 8 releases. `LATE` = 1 if the time is 17:30 or later and at least 60 minutes after `H`. Score = −`LATE`; `HOLD(·, a, 10)`.
- **Variants:** 60 / 120 minutes after habit; an absolute cut-off (after 18:00); before 06:00; the drift version `SZ`·`LATE` with `DECAY` 42.
- **Predictions:** negative for 1-2 weeks, and a larger drift per unit of `SZ`. Doubt it if the events come from a handful of firms.
- **Closest known factor / old idea:** none in the old library.
- **Priority:** C.

#### EA44 · `ea_10q_day_reaction` — the reaction to the 10-Q when it comes after the release
- **Thesis:** A 10-Q that arrives days after the release carries the cash-flow statement, the footnotes and the updated risks. The few investors who read it move the price that day; the rest follow.
- **Origin:** adapted from Li & Ramesh (2009) and You & Zhang (2009), from memory.
- **Type · horizon:** event · weeks
- **Inputs:** `filings.parquet`: the 10-Q or 10-K `accepted` time, turned into a known session *r* by the 15:30 rule; `ar`; `σ63`.
- **Construction:** for quarters whose filing has *r* ≥ `a` + 2: `QR` = `ar[r] + ar[r+1]`. Score = `QR`/`σ63[r]` if |`QR`| ≥ 1.5·√2·`σ63[r]`, else 0; `HOLD(·, r+2, 15)`.
- **Variants:** threshold 1 / 1.5 / 2; only when `QR` has the opposite sign to `EAR2` (the filing undid the release); 10-K and 10-Q separately. Expect the opposite-sign version most informative.
- **Predictions:** returns continue in the direction of `QR`; stronger for 10-Ks and for longer gaps. Doubt it if the move reverses (liquidity noise).
- **Closest known factor / old idea:** old `dx_cfo_surprise_late10q` (0.92) used the cash-flow number. This uses the market's reaction to the filing.
- **Priority:** B.

## D. What the beat is made of (with statement data)

Each thesis here needs items from the fundamentals card. Unless an item is release-dated (`eps_q`, `revenue_q`, `net_income_q`), it is usable only from the 10-Q's `avail`. The start row *v* is the later of `a` and the latest `avail` of the inputs. "q−4" is the same quarter a year earlier.

#### EA45 · `ea_tax_driven_beat` — a beat that came from a lower tax rate
- **Thesis:** A beat that comes from a lower tax rate than a year ago does not repeat. Investors price the headline.
- **Origin:** adapted from Dhaliwal, Gleason & Mills (2004), from memory.
- **Type · horizon:** reversal · 1-3 months
- **Inputs:** `tax_expense_q`, `pretax_income_q` (10-Q `avail`), `shares_wavg`, `SP`, `BEAT`.
- **Construction:** where pretax income is positive in q and q−4: `ETR` = tax / pretax, clipped to [0, 0.6]. `TAXHELP` = (`ETR`(q−4) − `ETR`(q))·`pretax_income_q` / `shares_wavg` / `P`. For `BEAT` = +1 and `TAXHELP` > 0: `TD` = min(`TAXHELP` / max(`SP`, 0.0005), 2); else 0. Score = −`TD`; `HOLD(·, v, 42)`.
- **Variants:** the tax rate against a year ago or against the mean of the previous 4 quarters; beats only, or also misses that happened despite a tax help (score −1); `HOLD` 63.
- **Predictions:** negative for tax-driven beats. Doubt it if they drift up like other beats.
- **Closest known factor / old idea:** earnings quality; post-earnings drift with the opposite sign on this subset.
- **Priority:** B.

#### EA46 · `ea_sharecount_driven` — EPS growth from a shrinking share count
- **Thesis:** EPS growth that comes from a smaller share count is financial engineering, not better operations. A beat with flat net income is a low-quality beat. The opposite reading is that buybacks signal undervaluation.
- **Origin:** new.
- **Type · horizon:** reversal · 1-3 months
- **Inputs:** `eps_q`, `net_income_q` (release-dated), `shares_wavg` (10-Q `avail`), split factors.
- **Construction:** `gSH` = `shares_wavg`(q)/`shares_wavg`(q−4) − 1, split-adjusted; drop if |`gSH`| > 0.3. `gEPS` = (`eps_q` − `eps_q`(q−4)) / |`eps_q`(q−4)|. Where `gEPS` > 0 and `gSH` < 0: `SHARE` = clip(−`gSH` / max(`gEPS`, 0.01), 0, 1). Score = −`SHARE` for `BEAT` = +1; `HOLD(·, v, 42)`.
- **Variants:** beats only; all releases with positive EPS growth; only `gSH` ≤ −2%.
- **Predictions:** negative. Doubt it if the sign is positive; then the buyback effect dominates and the idea belongs to the fundamentals cluster.
- **Closest known factor / old idea:** net share issuance (the opposite sign is expected here, on this subset).
- **Priority:** C.

#### EA47 · `ea_operating_backed` — a surprise that shows in operating income
- **Thesis:** A surprise that shows in operating income will recur. One that arises below the operating line (other income, tax, minorities) will not.
- **Origin:** new (persistence of earnings components: Lipe 1986; Fairfield, Sweeney & Yohn 1996; from memory).
- **Type · horizon:** drift · 1-3 months
- **Inputs:** `op_income_q` (10-Q `avail`), `SZ`.
- **Construction:** `OPS` = (`op_income_q` − `op_income_q`(q−4)) / std of its previous 8 seasonal differences (at least 4), clipped to ±6. Score = z(`SZ`) + z(`OPS`); `DECAY(·, v, 42)`.
- **Variants:** `OPS` alone; the composite; the disagreement only (−1 when `SZ` ≥ 1 and `OPS` ≤ −0.5; +1 for the mirror case).
- **Predictions:** positive; the composite beats `SZ` alone; in the disagreement subset returns follow `OPS`. Doubt it if `OPS` adds nothing after `SZ`.
- **Closest known factor / old idea:** the old code's gross-margin and cash-flow surprises. This is the operating-income line, read against the consensus surprise.
- **Priority:** B.

#### EA48 · `ea_rev_beat_receivables` — a revenue beat booked into receivables, or hidden in deferred revenue
- **Thesis:** A revenue beat that sits in receivables (sales pulled forward, looser terms) borrows from next quarter. Rising deferred revenue means billings were stronger than revenue shows, even on a revenue miss.
- **Origin:** adapted from the accruals literature (Sloan 1996) and from practitioners' billings analysis, from memory.
- **Type · horizon:** reversal · 1-3 months
- **Inputs:** `receivables`, `deferred_rev_cur`, `revenue_q` (10-Q `avail`); `RZ`.
- **Construction:** `DSO` = `receivables` / `revenue_q`. `dDSO` = `DSO`(q) − `DSO`(q−4), divided by the std of its previous 8 values (at least 4). `BILL` = `revenue_q` + (`deferred_rev_cur`(q) − `deferred_rev_cur`(q−1)); `BX` = `BILL`(q)/`BILL`(q−4) − `revenue_q`(q)/`revenue_q`(q−4), z over the trailing year. Score = clip(`RZ`, ±3) − 0.5·clip(`dDSO`, ±3)·1[`RZ` > 0] + 0.5·`BX` (a missing term is 0); `HOLD(·, v, 42)`.
- **Variants:** the receivables term only; the deferred-revenue term only; both; revenue beats only.
- **Predictions:** revenue beats with a jump in `DSO` drift less or reverse; excess billings growth predicts positive returns. Stronger in software (`sic2` 73) and technology hardware. Doubt it if `dDSO` has no effect.
- **Closest known factor / old idea:** accruals. The fundamentals cluster may propose `DSO` changes alone; here they qualify the revenue surprise.
- **Priority:** B.

#### EA49 · `ea_expense_cut_beat` — a small beat made by cutting R&D or SG&A
- **Thesis:** Beating by cutting R&D or SG&A while sales grow is real earnings management. It lifts this quarter and costs future growth.
- **Origin:** adapted from Roychowdhury (2006) and Bhojraj et al. (2009), from memory.
- **Type · horizon:** reversal · 3-12 months
- **Inputs:** `rnd_q`, `sga_q`, `revenue_q`, `shares_wavg` (10-Q `avail`); `D`.
- **Construction:** for 0 ≤ `D` ≤ 0.03: `CUT` = (`rnd_q` + `sga_q`)/`revenue_q` in q minus the same in q−4 (a missing R&D is 0). `CUTPS` = −`CUT`·`revenue_q` / `shares_wavg`. Flag = 1 if `CUTPS` ≥ `D` and revenue grew year on year. Score = −Flag; `HOLD(·, v, 126)`.
- **Variants:** R&D only; SG&A only; both; any size of beat; `HOLD` 63 / 126 / 252.
- **Predictions:** negative and slow. Doubt it if cost-cutters outperform; then efficiency is the story.
- **Closest known factor / old idea:** old `dx_penny_beat_quality` (accruals, −0.02). This uses discretionary expenses.
- **Priority:** C.

#### EA50 · `ea_exclusion_innovation` — a jump in what the street number leaves out
- **Thesis:** The level of non-GAAP exclusions is a habit of the firm. A jump in exclusions in the quarter of a beat means the beat was made by calling costs one-off.
- **Origin:** adapted from Doyle, Lundholm & Soliman (2003), from memory.
- **Type · horizon:** reversal · 1-3 months
- **Inputs:** `actual_eps_raw`, the linked GAAP `eps_q` (usually release-dated), `P`; `eps_method` from 2020.
- **Construction:** `EXC` = (`actual_eps_raw` − GAAP `eps_q`) / `P`, with the old share-basis filter (drop when the two have the same sign, both exceed 5 cents, and differ by more than 5×). `dEXC` = `EXC` − mean of the previous 4 `EXC` (at least 3). Score = −z(`dEXC`) where `BEAT` = +1 and `D`/`P` ≤ `dEXC` (the beat is smaller than the jump); else 0. `HOLD(·, v, 63)`. From 2020, only where `eps_method` is adj.
- **Variants:** with the gate; without it (all releases); against the same quarter a year earlier (seasonal exclusions).
- **Predictions:** negative. Doubt it if jumps in exclusions are followed by positive returns (a genuine one-off, see EA52).
- **Closest known factor / old idea:** old `dx_nongaap_gap` (the mean level over several releases, 0.40). This is the innovation, tied to the beat.
- **Priority:** B.

#### EA51 · `ea_nongaap_loss_flip` — a street profit on a GAAP loss
- **Thesis:** Firms that report a street profit on a GAAP loss quarter after quarter are valued on numbers that leave out real costs, mostly stock pay. The gap is paid for later by dilution.
- **Origin:** adapted from Bhattacharya, Black, Christensen & Larson (2003) and Leung & Veenman (2018), from memory. The second argues the opposite sign.
- **Type · horizon:** risk premium · 3-12 months
- **Inputs:** `actual_eps_raw` and the linked GAAP `eps_q` of the last 4 releases.
- **Construction:** `FLIP` = share of the last 4 releases with `actual_eps_raw` > 0 and GAAP `eps_q` < 0. Score = −`FLIP`, carried daily, updated at *v*.
- **Variants:** 4 / 8 releases; the first flip as an event (`HOLD` 63); scaled by `EXC` of EA50.
- **Predictions:** negative and slow. The sign is uncertain. Doubt it if positive in both sub-periods.
- **Closest known factor / old idea:** old `dx_nongaap_gap`; profitability.
- **Priority:** C.

#### EA52 · `ea_kitchen_sink` — restructuring or impairment filed with the release
- **Thesis:** A quarter in which a restructuring or impairment item is filed with the release is often a deliberate clearing of the decks. Costs are pulled forward and the bar is reset, which makes later quarters easier to beat.
- **Origin:** adapted from the big-bath literature (Elliott & Shaw 1988), from memory.
- **Type · horizon:** event · 3-12 months
- **Inputs:** 8-K `items` of the release filing and of other 8-Ks of the CIK accepted within one day: 2.05 (exit and restructuring costs), 2.06 (material impairments).
- **Construction:** `KS` = 1 if item 2.05 or 2.06 is present. Score = +`KS` in rows `a`+21 … `a`+252 (the first month is skipped, since the bad news may still drift).
- **Variants:** 2.05 / 2.06 / either; skip 0 / 21 / 63 sessions; require `SZ` < 0; the first month alone with score −`KS`.
- **Predictions:** negative in the first month, positive in months 2-12. Doubt it if restructurers keep underperforming for the year.
- **Closest known factor / old idea:** none in the old library. The filings cluster may propose 2.05 and 2.06 alone; this is their coincidence with the release.
- **Priority:** C.

## E. Timing of the release

#### EA53 · `ea_early_late_release` — reported earlier or later than usual
- **Thesis:** Firms report good news early and delay bad news. Part of that shows in the surprise. Lateness also signals what the numbers don't: a messy close, a dispute with the auditor, a problem being negotiated. That part is priced slowly.
- **Origin:** Chambers & Penman (1984) and Bagnoli, Kross & Watts (2002), from memory. Johnson & So (2018, checked) use the scheduling notice, which we lack; this uses the realised date.
- **Type · horizon:** event · 1-3 months
- **Inputs:** the release `date`, `X2`, `REG` (S6), `SZ`.
- **Construction:** for securities with `REG` ≤ 5: `DEV` = release `date` − the calendar date of `X2`, in days, clipped to ±15, set to 0 if |`DEV`| ≤ 2. Score = −`DEV`/5; `HOLD(·, a, 42)`.
- **Variants:** `X` or `X2`; ignore shifts that keep the weekday (multiples of 7 days, ±1); delays of 5 days or more only; the residual of the score on `SZ` and `EAR1` over the trailing year's releases (start `a`+1). Expect the residual version to show what timing adds.
- **Predictions:** early is positive, late is negative, beyond the surprise; stronger in the smaller half and for delays over a week. Doubt it if lateness has no effect once `SZ` and `EAR1` are controlled.
- **Closest known factor / old idea:** old `dx_ea_overdue` (before the release only, 0.28).
- **Priority:** B.

#### EA54 · `ea_overdue_z` — silent past the usual date, for firms that are normally punctual
- **Thesis:** Silence past the usual date is bad news in waiting, but only for firms that are normally punctual. Scaling the delay by the firm's own regularity separates a real delay from calendar noise.
- **Origin:** adapted from old `dx_ea_overdue` and Givoly & Palmon (1982), from memory.
- **Type · horizon:** event · weeks
- **Inputs:** `X2`, `REG`; releases known by *t*.
- **Construction:** for a pending quarter at row *t* after `X2` with no release known: `OD` = (*t* − `X2`, in calendar days) / max(`REG`, 1.5). Score = −min(`OD`, 6) while `OD` ≥ 2; it ends when the release is known or 30 sessions after `X2`.
- **Variants:** `X` or `X2`; threshold 2 / 3 / 4; regular reporters only (`REG` ≤ 3); end when an NT filing appears (EA58 takes over).
- **Predictions:** negative while overdue, and a negative reaction when the release comes. Doubt it if the average is zero even for regular reporters, as the old median variant was.
- **Closest known factor / old idea:** old `dx_ea_overdue` (a fixed lag in sessions, no scaling; best 0.28, median −0.01).
- **Priority:** C.

#### EA55 · `ea_report_speed` — firms that report quickly
- **Thesis:** Firms that close their books and report quickly have simple, well-controlled operations. Slow reporters are complex or opaque. Speed is a quality trait that is priced slowly.
- **Origin:** adapted from Sengupta (2004), from memory.
- **Type · horizon:** risk premium · 3-12 months
- **Inputs:** release dates and the linked fiscal period ends of the last 8 releases.
- **Construction:** `LAG` = median, over the last 8 releases excluding fiscal Q4, of (release date − period end) in days. Score = −percentile rank of `LAG` within the size half, carried daily.
- **Variants:** the level; the change in `LAG` against the previous 8 quarters (getting faster); Q4 only. Expect the change more informative than the level.
- **Predictions:** fast is positive, small, and related to size and quality. Doubt it if nothing remains after size neutralisation.
- **Closest known factor / old idea:** quality.
- **Priority:** C.

#### EA56 · `ea_habit_break` — a change of slot: from before the open to after the close, or to a Friday
- **Thesis:** A firm that has always reported before the open and now reports after the close, or moves to a Friday, has chosen who is watching. Moves toward low-attention slots precede bad news and a slower reaction.
- **Origin:** adapted from deHaan, Shevlin & Thornock (2015) and Michaely, Rubin & Vedrashko (2014), from memory.
- **Type · horizon:** event · weeks
- **Inputs:** from 2015: `time` and weekday of this and the previous 8 releases.
- **Construction:** slot = before the open or after the close. Habit = the same slot in at least 7 of the previous 8 releases. `SW` = 1 if this release breaks the habit by moving to after the close, or moves to a Friday or the session before a holiday from a habit of other days. Score = −`SW`; `HOLD(·, a, 15)`.
- **Variants:** slot switch only; weekday switch only; either; any switch in either direction; the drift version `SZ`·`SW`.
- **Predictions:** negative. Doubt it if switches are scheduling noise; expect it to be weak.
- **Closest known factor / old idea:** none in the old library.
- **Priority:** C.

#### EA57 · `ea_preannounce_reaction` — an item 2.02 filed well before the usual date
- **Thesis:** An item 2.02 8-K filed well before the usual date is a pre-announcement. The market under-reacts to it: the full results, the call and the analysts' catch-up come only at the regular release, and the same news is priced a second time.
- **Origin:** adapted from Skinner (1994), Kasznik & Lev (1995) and Tucker (2007), from memory. The sign comes from the reaction, since we have no text.
- **Type · horizon:** event · weeks
- **Inputs:** `filings.announcements()` (`accepted`, `known`); `X2`; the period end of *q*; `ar`; `σ63`.
- **Construction:** a pre-announcement is a 2.02 8-K with known session *p* such that *p* ≤ `X2` − 8 sessions, *p* is later than 20 days before the period end of *q*, and no Benzinga release of *q* lies within one day of it. `PR` = (`ar[p] + ar[p+1]`) / (`σ63[p]`·√2), clipped to ±5. Score = `PR` from row *p*+2 until 2 sessions after the regular release is known (at most 40 sessions).
- **Variants:** all; |`PR`| ≥ 1.5 only; negative only (warnings); end at `X2` − 1 or hold through the release; exclude filings that also carry item 7.01. Expect holding through the release strongest.
- **Predictions:** returns continue in the direction of `PR` through the regular release; stronger for warnings in the smaller half. Doubt it if the release-day return is opposite to `PR` (relief).
- **Closest known factor / old idea:** post-earnings drift; none in the old library.
- **Priority:** B.

#### EA58 · `ea_nt_filing` — a notice of late filing
- **Thesis:** A notice of late filing admits that the firm can't close its books on time. The causes (weak controls, restatements, disputes with the auditor, going-concern talks) unfold over months, and holders with mandate limits sell gradually.
- **Origin:** Bartov, DeFond & Konchitchki on untimely filings; Feldman, Rosenfeld, Lazar, Livnat & Segal on NT 10-K reactions; both from memory.
- **Type · horizon:** event · 1-3 months
- **Inputs:** `filings.parquet`: forms NT 10-Q and NT 10-K with `accepted` (15:30 rule), and the later 10-Q or 10-K.
- **Construction:** score = −1 from the notice's known session *n*; `HOLD(·, n, 63)`. If the late report is filed within the grace period (5 calendar days for a 10-Q, 15 for a 10-K), the score becomes −0.5 from then; if the grace period ends without it, −1.5 from then.
- **Variants:** NT 10-K / NT 10-Q / both; the first notice in 3 years or a repeat; `HOLD` 21 / 63 / 126; a relief leg of +1 for 10 sessions after the late report arrives. Expect first notices on a 10-K strongest.
- **Predictions:** negative; stronger for first notices and in the smaller half. Few events in the universe, so noisy. Doubt it if notice filers rebound once the report is in.
- **Closest known factor / old idea:** none in the old library. The filings cluster may also propose it; it is on this card.
- **Priority:** B.

#### EA59 · `ea_10q_gap_abnormal` — the 10-Q takes much longer than usual after the release
- **Thesis:** A firm that normally files its 10-Q within two days of the release and this time takes two weeks has something in the filing still being argued over.
- **Origin:** new.
- **Type · horizon:** event · weeks
- **Inputs:** release dates; 10-Q and 10-K `filed` dates of this and the previous 6 same-form quarters.
- **Construction:** `GAP` = filing date − release date, in days. Habit = median `GAP` of the previous 6 same-form quarters (at least 4); `MAD` = their median absolute deviation. From the first row *t* where (*t* − release date) > habit + max(5, 2·`MAD`) and the filing is not yet in: score = −1, until 5 sessions after the filing arrives (at most 30 sessions).
- **Variants:** delays only; early filings too (+1 for 15 sessions when the filing comes 5 or more days before habit); threshold 5 / 10 days.
- **Predictions:** negative for abnormal delays. Doubt it if there is no effect; expect few events.
- **Closest known factor / old idea:** old `dx_ea_concurrent_filing` used the level (a same-day filing). This is a break from the firm's own habit.
- **Priority:** C.

#### EA60 · `ea_silent_filer_sue` — firms that issue no earnings release
- **Thesis:** Some firms issue no earnings release. Their results reach the market only in the 10-Q, which few read on the day. Their earnings surprises should spread more slowly than anyone else's.
- **Origin:** new.
- **Type · horizon:** drift · 1-3 months
- **Inputs:** `eps_sue`, `revenue_sue` with their `avail` (the 10-Q); the absence of a 2.02 8-K and of a Benzinga record.
- **Construction:** quarters with no 2.02 8-K between the period end and the 10-Q or 10-K, and no Benzinga record within 3 days of that filing. Score = clip(`eps_sue`, ±4) + clip(`revenue_sue`, ±4) at the `avail` session *v*; `DECAY(·, v, 63)`.
- **Variants:** EPS only; both; `DECAY` 42 / 63 / 126; habitual silent filers only (at least 3 of the last 4 quarters).
- **Predictions:** positive, with a larger and longer drift per unit of SUE than for firms with releases; concentrated in the smaller half. Doubt it if the slope is no steeper.
- **Closest known factor / old idea:** post-earnings drift (seasonal SUE), on a neglected subset.
- **Priority:** B.

#### EA61 · `ea_guidance_flag_reaction` — the unexplained reaction when item 7.01 comes with the release
- **Thesis:** An item 7.01 filed with the release usually means guidance or a presentation. The reaction then reflects forward-looking news that the surprise can't measure, and forward-looking news is under-reacted to.
- **Origin:** new use of 8-K items; guidance drift per Anilowski, Feng & Skinner (2007), from memory.
- **Type · horizon:** drift · 1-3 months
- **Inputs:** 8-K `items`; `EAR2`, `σ63[a]`, `SZ`, `RZ`.
- **Construction:** `G701` = 1 if the 2.02 filing lists 7.01, or another 8-K of the CIK with 7.01 is accepted within one day. `RES` = `EAR2`/`σ63[a]` − *b*·`SZ` − *c*·`RZ`, with pooled *b*, *c* fitted on the releases completed in the trailing 504 sessions. Score = `RES`·(0.5 + `G701`); `HOLD(·, a+2, 42)`.
- **Variants:** the 7.01 weight; 7.01 releases only; a "stops guiding" event: −1 for 42 sessions at the first release without 7.01 after at least 6 of the previous 8 had it; a "starts guiding" event with +1.
- **Predictions:** the residual drifts more when 7.01 is present; firms that stop co-filing 7.01 underperform. Doubt it if there is no difference.
- **Closest known factor / old idea:** old `dx_ea_resid_reaction`, with the item as a weight.
- **Priority:** B.

#### EA62 · `ea_officer_change_with_earnings` — a departure announced with the results
- **Thesis:** Announcing the departure of a chief executive or finance chief inside the earnings release buries it. Departures timed with results are more often forced, and the uncertainty lingers.
- **Origin:** new.
- **Type · horizon:** event · 1-3 months
- **Inputs:** 8-K `items`: 5.02 in the release filing or in another 8-K of the CIK accepted within one day; `SZ`.
- **Construction:** `OC` = 1 if item 5.02 is present. Score = −`OC`·(1 + 1[`SZ` < 0]); `HOLD(·, a, 42)`.
- **Variants:** all; with a miss only; with a negative `EAR1` only (start `a`+1).
- **Predictions:** negative; stronger with a miss. About 3% of releases. Doubt it if the sign is positive (the market welcomes a change after a bad run). Item 5.02 also covers routine board changes, which adds noise.
- **Closest known factor / old idea:** none in the old library.
- **Priority:** C.

#### EA63 · `ea_other_events_with_earnings` — item 8.01 with the release
- **Thesis:** An item 8.01 with a release usually announces a buyback, a dividend change or a strategic step. Bundled with earnings, it gets less attention than it would alone.
- **Origin:** new.
- **Type · horizon:** event · weeks
- **Inputs:** 8-K `items`: 8.01 with the release; `RES` of EA61.
- **Construction:** `OE` = 1 if item 8.01 is present. Score = `OE`·sign(`RES`)·min(|`RES`|, 3); `HOLD(·, a+2, 21)`.
- **Variants:** unsigned (+`OE`, on the view that most such items are capital returns); signed by `RES`; `HOLD` 10 / 21 / 42.
- **Predictions:** a small positive unsigned effect; the signed version drifts with `RES`. Doubt it throughout: the contents of 8.01 are mixed.
- **Closest known factor / old idea:** old `dx_ea_resid_reaction`.
- **Priority:** C.

#### EA64 · `ea_release_amended` — an amended earnings release
- **Thesis:** An 8-K/A that amends an earnings release corrects an error in reported results. Errors in a release point to weak controls.
- **Origin:** new.
- **Type · horizon:** event · weeks
- **Inputs:** `filings.parquet`: form 8-K/A with item 2.02, `accepted`.
- **Construction:** an 8-K/A with item 2.02 accepted within 60 days after an original 2.02 of the same CIK. Score = −1 from its known session *m*; `HOLD(·, m, 21)`.
- **Variants:** within 10 / 60 days; `HOLD` 10 / 21 / 63.
- **Predictions:** negative. About 100 events a year across all companies, so very sparse. Doubt it: many amendments only add exhibits.
- **Closest known factor / old idea:** none.
- **Priority:** C.

#### EA65 · `ea_season_order_premium` — the first reporters in an industry
- **Thesis:** The first reporters in an industry carry news about everyone else. Holding them through the release bears systematic risk and earns a higher premium; late reporters' news is mostly known.
- **Origin:** Savor & Wilson (2016), "Earnings announcements and systematic risk" (checked).
- **Type · horizon:** risk premium · weeks
- **Inputs:** `X2` of all `sic2` members for the coming season; releases known by *t*.
- **Construction:** `ORD` = the percentile (0 = first) of the firm's `X2` among the `X2` of its `sic2` members for the same calendar quarter. Score = 0.5 − `ORD` in the rows of `W(2)`.
- **Variants:** order within `sic2`; within the universe; 0.5 minus the `dv63`-weighted share of the `sic2` that has actually reported by *t* (the uncertainty still open). Expect the last strongest.
- **Predictions:** positive for early reporters; small per event. Doubt it if late reporters earn the same.
- **Closest known factor / old idea:** old `dx_ea_premium_pred` (unconditional, 0.17).
- **Priority:** B.

## F. Before the release

#### EA66 · `ea_premium_volume_conc` — the premium where earnings days draw the most volume
- **Thesis:** The announcement premium comes from attention: the release pulls in buyers who never short. It should be largest in stocks whose earnings days have drawn the most extra volume.
- **Origin:** Frazzini & Lamont (2007), from memory; reviewed in Hartzmark & Solomon (2018, checked).
- **Type · horizon:** risk premium · days
- **Inputs:** `dv` around the previous 8 releases; `W(3)`.
- **Construction:** `VC` = mean, over the last 8 releases, of (`dv[a] + dv[a+1]`) / Σ `dv[a−40 … a+22]`. Score = percentile rank of `VC` − 0.5, in the rows of `W(3)`.
- **Variants:** 8 / 12 / 16 releases; `W(5)` / `W(3)` / `W(1)`; extend the hold to 5 sessions after the release is known.
- **Predictions:** positive. Doubt it if flat, as the unconditional premium was (0.17).
- **Closest known factor / old idea:** old `dx_ea_premium_pred`.
- **Priority:** B.

#### EA67 · `ea_premium_ann_vol` — the premium where earnings days are the big days
- **Thesis:** Holding through a release bears a jump risk that can't be diversified in a busy season. Stocks whose earnings-day moves are large relative to their ordinary days should earn more in the window.
- **Origin:** Barth & So (2014) and Barber, De George, Lehavy & Trueman (2013), from memory.
- **Type · horizon:** risk premium · days
- **Inputs:** `JR` (S7); `W(3)`.
- **Construction:** score = percentile rank of `JR` − 0.5, in the rows of `W(3)`.
- **Variants:** the ratio `JR`; the level `ANNVOL_8`; the level `σ63`.
- **Predictions:** positive. If negative, lottery pricing dominates (EA72). Doubt it if zero.
- **Closest known factor / old idea:** old `dx_ea_premium_pred`; idiosyncratic volatility.
- **Priority:** B.

#### EA68 · `ea_ann_return_persistence` — firms that keep pleasing, or keep disappointing
- **Thesis:** Some firms repeatedly please or disappoint at their releases, through their guidance style or their investor base. The average reaction over recent releases predicts the next.
- **Origin:** adapted from Bernard & Thomas (1990) and Chan, Jegadeesh & Lakonishok (1996), from memory. Milian (2015) finds the opposite in optioned stocks.
- **Type · horizon:** event · days
- **Inputs:** `EAR2`/`ANNSD` of the last 4 releases; `W(3)`.
- **Construction:** `AR4` = mean of `EAR2`/`ANNSD` over the last 4 releases (at least 3). Score = `AR4` in the rows of `W(3)`.
- **Variants:** the last 1 / 4 / 8 releases; excluding the latest (to separate it from EA24); ranks 1,001-2,000 only.
- **Predictions:** positive in the smaller half; possibly negative in ranks 1-300. Doubt it if negative everywhere.
- **Closest known factor / old idea:** EA24 uses the surprise; this uses the reaction.
- **Priority:** B.

#### EA69 · `ea_ann_return_same_quarter` — the same fiscal quarter's reaction in earlier years
- **Thesis:** Reaction patterns repeat by fiscal quarter. A firm whose fourth-quarter report, with its annual guidance, has disappointed three years running has a habit (cautious first guidance, seasonal comparisons) that investors forget each year.
- **Origin:** adapted from Heston & Sadka (2008), from memory, and Chang, Hartzmark, Solomon & Soltes (2017, checked).
- **Type · horizon:** event · days
- **Inputs:** `EAR2`/`ANNSD` by `fiscal_period` over the previous 3-5 years; `W(3)`.
- **Construction:** `SQ` = mean of `EAR2`/`ANNSD` over the same `fiscal_period` in the previous 5 years (at least 3) minus the mean over the other quarters of those years. Score = `SQ` in the rows of `W(3)`.
- **Variants:** 3 / 5 years; Q4 only; without subtracting the other quarters.
- **Predictions:** positive. Doubt it if zero; three to five observations per firm make it noisy.
- **Closest known factor / old idea:** old `dx_ea_seasonality` (the level of earnings by quarter, 0.17). This uses reactions.
- **Priority:** C.

#### EA70 · `ea_calm_before` — unusually low volume before the release
- **Thesis:** Holders with bad news who can't easily short just stop buying. Unusually low volume before a release warns of a negative surprise.
- **Origin:** Akbas (2016), "The calm before the storm" (from memory).
- **Type · horizon:** event · days
- **Inputs:** `dv` over *t*−63 … *t*−1; the same statistic before the previous 4 releases; `W(1)`.
- **Construction:** `PV` = log( mean `dv[t−5 … t−1]` / mean `dv[t−63 … t−11]` ), minus the security's mean of the same statistic measured at the last pre-release row of its previous 4 releases. Score = `PV`, standardised across live names, in the rows of `W(1)`.
- **Variants:** 5 / 10 sessions; without the own-history adjustment; the low-volume third only.
- **Predictions:** positive (low volume, then a negative release return); stronger where shorting is costly, so in the smaller half. Doubt it if zero or reversed.
- **Closest known factor / old idea:** the high-volume return premium, before the event.
- **Priority:** B.

#### EA71 · `ea_runup_reversal_into_release` — reversal in the last days before a regular date
- **Thesis:** Market makers don't want to carry inventory into a release, so price pressure in the days before it is larger than usual and reverses at or just after it.
- **Origin:** So & Wang (2014), "News-driven return reversals" (checked).
- **Type · horizon:** reversal · days
- **Inputs:** `ar[t−3 … t−1]`, `σ63[t]`, `JR`, `REG`; `W(2)`.
- **Construction:** for regular reporters (`REG` ≤ 4): `RV` = −Σ `ar[t−3 … t−1]` / `σ63[t]`. Score = `RV`·(0.5 + percentile rank of `JR`), in the rows of `W(2)`.
- **Variants:** lookback 1 / 3 / 5 sessions; all reporters; without the `JR` weight; `W(1)`. Expect 3 sessions with the `JR` weight strongest.
- **Predictions:** positive, and several times the off-event reversal per unit; stronger in the smaller half. Doubt it if it is no larger than plain reversal.
- **Closest known factor / old idea:** old `dx_rev_pending_mask` (1.64). New: only the last days before a regular date, weighted by the expected jump.
- **Priority:** A. A sharper version of the strongest old idea in this area.

#### EA72 · `ea_lottery_into_earnings` — lottery tickets before the release
- **Thesis:** Before a release, speculators buy the stocks that have jumped on earlier releases, as lottery tickets. The demand overprices them into the event, and they underperform through it and after.
- **Origin:** Liu, Wang, Yu & Zhao (2020), "Time-varying demand for lottery" (from memory).
- **Type · horizon:** reversal · weeks
- **Inputs:** `EAR1` of the last 8 releases; `X`; releases known by *t*.
- **Construction:** `LOT` = the largest `EAR1` of the last 8 releases (at least 4); `R` = its percentile rank − 0.5. Leg (i): +`R` in rows `X` − 10 … `X` − 2 (ride the demand). Leg (ii): −`R` from row `X` − 1 until 5 sessions after the release is known (S6 rules).
- **Variants:** the largest `EAR1`; the skewness of `EAR1` over 12 releases; `ANNVOL_8`; each leg alone; leg (ii) only after a positive run-up over `X` − 10 … `X` − 2.
- **Predictions:** leg (i) positive, leg (ii) negative; stronger for low-priced, volatile names and in 2020-2021. Doubt it if leg (ii) is positive; then the risk premium of EA67 dominates.
- **Closest known factor / old idea:** the MAX effect, timed by the release; old `dx_ea_winner_runup`.
- **Priority:** B.

#### EA73 · `ea_cycle_phase` — where the stock is in its earnings cycle
- **Thesis:** Expected returns vary with the position in the earnings cycle: optimism builds after a release and deflates into the next one as estimates are walked down, apart from the premium right at the release.
- **Origin:** Linnainmaa & Zhang, "The earnings announcement return cycle" (from memory; the direction is to be confirmed by the test).
- **Type · horizon:** event · weeks
- **Inputs:** the latest `a`; `X`.
- **Construction:** score = +1 in rows `a`+2 … `a`+15; −1 in rows `X` − 25 … `X` − 6; 0 elsewhere.
- **Variants:** after-window 2-15 / 2-25; before-window `X` − 25 … `X` − 6 or `X` − 15 … `X` − 6; scaled by `BEATRATE_8` (firms that walk estimates down).
- **Predictions:** as signed; small. It is mostly a conditioner. Doubt it if the pattern is flat.
- **Closest known factor / old idea:** the announcement premium.
- **Priority:** C.

#### EA74 · `ea_peer_nowcast` — peers that reported first
- **Thesis:** Peers that have reported this season reveal the industry's conditions. Analysts and prices update the firms still to report only in part.
- **Origin:** Foster (1981) and Ramnath (2002), from memory. Old `dx_ea_nowcast_links` used link graphs.
- **Type · horizon:** drift · weeks
- **Inputs:** `SZ` of peers with known session in *t*−30 … *t*; `SRW` histories for co-movement peers; the firm's `X`.
- **Construction:** for a firm that hasn't reported this quarter: `NC` = mean `SZ` of the `PEERS(30)` that have reported the same calendar quarter (at least 3). Score = `NC` from the first row with 3 such peers until the firm's own release is known (at most `X` + 10).
- **Variants:** `sic2` peers; co-movement peers (the 10 securities whose `SRW` has the highest correlation with the firm's over the previous 20 quarters, at least 12 in common, weights = correlation); peers' `EAR1` in place of `SZ`; peers' `RZ`. Expect co-movement peers strongest.
- **Predictions:** positive until and including the firm's own reaction; stronger in the smaller half and for late reporters. Doubt it if the drift before the release is positive but the own reaction is negative; that is EA75.
- **Closest known factor / old idea:** old `dx_ea_nowcast_links` (0.55) and the `rx_event_*` spillovers. This uses industry codes and earnings co-movement only.
- **Priority:** B.

#### EA75 · `ea_peer_overreaction_fade` — fade the response to peers' releases at the firm's own
- **Thesis:** The prices of late reporters over-respond on the days their early peers report. The excess is corrected when the firm's own numbers come out.
- **Origin:** Thomas & Zhang (2008), "Overreaction to intra-industry information transfers?" (from memory).
- **Type · horizon:** reversal · days
- **Inputs:** the reaction sessions of same-`sic2` firms with larger `dv63` this season; the firm's `ar` on those sessions; `W(2)`.
- **Construction:** for a firm that hasn't reported: `PRESP` = Σ of its `ar[d]` over the sessions *d* ≤ *t*−1 this season that were the first reaction session of a same-`sic2` firm with larger `dv63`, divided by `σ63[t]`·√(number of such sessions). Score = −`PRESP` in the rows of `W(2)`.
- **Variants:** peers = larger `sic2` firms / the 3 largest / co-movement peers (EA74); only sessions where the peer's |`EAR1`| ≥ 2·`σ63`.
- **Predictions:** negative relation between `PRESP` and the own release return. Doubt it if positive; then the response was information (EA74).
- **Closest known factor / old idea:** short-term reversal; none in the old library.
- **Priority:** B.

#### EA76 · `ea_bellwether_followers` — small firms after the industry leader reports
- **Thesis:** When the industry leader reports, smaller firms in the industry that haven't reported adjust with a delay of a day or more.
- **Origin:** adapted from Hou (2007), from memory.
- **Type · horizon:** drift · days
- **Inputs:** the leader's `EAR1` and `σ63`; the follower's `ar[a]`, `σ63`; the 126-session correlation of the two `ar` series.
- **Construction:** a leader is one of the 3 largest `sic2` members by `dv63` and in ranks 1-300. On its first reaction session `a`: `B` = `EAR1`/`σ63[a]`, used only if |`B`| ≥ 2. For each same-`sic2` firm in ranks 501-2,000 that hasn't reported this quarter: `β` = max(correlation of its `ar` with the leader's over the previous 126 sessions, 0). Score = `B`·`β` − `ar[a]`/`σ63[a]` (the expected response minus the response already made); `HOLD(·, a+1, 3)`.
- **Variants:** `B`·`β` alone; the shortfall (above); co-movement peers in place of `sic2`; `HOLD` 1 / 3 / 5; followers that have already reported as well.
- **Predictions:** positive for 1-3 days; stronger in the smaller half. Doubt it if there is no lead-lag at a daily frequency after 2012.
- **Closest known factor / old idea:** the old `rx_event_*` spillovers (link graphs). This uses size leaders within the industry code.
- **Priority:** B.

## G. In calendar time

#### EA77 · `ea_momentum_split` — momentum earned on earnings days, and the rest
- **Thesis:** The part of twelve-month momentum earned on earnings days reflects fundamentals and persists. The part earned between releases reflects sentiment and flows, and it is the part that crashes and reverses.
- **Origin:** adapted from Chan, Jegadeesh & Lakonishok (1996) and Novy-Marx (2015), "Fundamentally, momentum is fundamental momentum" (from memory).
- **Type · horizon:** drift · 3-12 months
- **Inputs:** `EAR3` of the releases in the last 252 sessions; `ar` over the same span.
- **Construction:** `ANN12` = Σ `EAR3` over the releases with `a` in *t*−252 … *t*−2 (at least 3). `NON12` = Σ `ar[t−252 … t−21]` − `ANN12`. Score = z(`ANN12`) − 0.5·z(`NON12`) across names, daily.
- **Variants:** `ANN12` alone; `ANN12` − `NON12`; the last 8 releases; the window `EAR2`, `EAR3` or `a`−1 … `a`+3. Expect `ANN12` alone the cleanest.
- **Predictions:** the earnings-day part is positive over 3-12 months; the rest is weak or negative once the first is controlled. Doubt it if `NON12` predicts as well as `ANN12`.
- **Closest known factor / old idea:** momentum. It separates the part tied to releases.
- **Priority:** B.

#### EA78 · `ea_neglected_sue` — seasonal surprise where no consensus exists
- **Thesis:** A firm with no consensus has no analyst telling investors whether the quarter was good. The only benchmark is last year, and the surprise against it is absorbed slowly.
- **Origin:** new (drift by analyst coverage: Bhushan 1994, from memory).
- **Type · horizon:** drift · 1-3 months
- **Inputs:** `eps_sue`, `revenue_sue` (release-dated, else 10-Q `avail`); the absence of `estimated_eps_raw` in this and the previous 4 releases.
- **Construction:** `NEG` = 1 if this release has an actual but no EPS estimate (or has only a `SECREL` row) and none of the previous 4 releases had one. Score = [clip(`eps_sue`, ±4) + clip(`revenue_sue`, ±4)]·`NEG` at *v*; `DECAY(·, v, 63)`.
- **Variants:** no EPS consensus; an EPS consensus but no revenue consensus (use `revenue_sue` only); `DECAY` 42 / 63 / 126.
- **Predictions:** positive, with a steeper slope than the same SUE for covered firms; concentrated in the smaller half. The presence of a consensus may have been filled in later (S8). Doubt it if the slope is no steeper.
- **Closest known factor / old idea:** post-earnings drift, by coverage.
- **Priority:** B.

#### EA79 · `ea_coverage_change` — a consensus appears, or disappears
- **Thesis:** The first release with a consensus after several without marks the start of analyst coverage: more attention and more buyers. Losing the consensus marks neglect.
- **Origin:** adapted from Irvine (2003) on initiations and Kelly & Ljungqvist (2012) on coverage loss, from memory.
- **Type · horizon:** event · 1-3 months
- **Inputs:** the presence of `estimated_eps_raw` in this and the previous 4 releases.
- **Construction:** +1 at `a` if an estimate is present and was absent in each of the previous 4 releases; −1 if absent and present in each of the previous 4. `HOLD(·, a, 63)`.
- **Variants:** EPS consensus; revenue consensus; from 2015 only.
- **Predictions:** positive for a start, negative for a loss. Coverage began some time before the release, so part is priced. Doubt it strongly if the result comes only from before 2015, where records were filled in later.
- **Closest known factor / old idea:** analyst coverage; the analyst-actions cluster has the dated events.
- **Priority:** C.

#### EA80 · `ea_first_release` — a new listing's first releases
- **Thesis:** A newly listed firm's first releases are its first hard numbers against the promises made at the offering. With few analysts, a short history and a lock-up overhang, the reactions are large and incompletely priced.
- **Origin:** new.
- **Type · horizon:** event · 1-3 months
- **Inputs:** the count of 2.02 8-Ks of the CIK so far; the security's first bar date; `EAR1`, `σ63[a]`.
- **Construction:** `FIRST` = 1 if this is one of the first 3 item 2.02 8-Ks of the CIK and the security's first bar is less than 400 sessions before `a`. Score = (`EAR1`/`σ63[a]`)·`FIRST`, clipped to ±5; `HOLD(·, a+1, 42)`.
- **Variants:** the first 1 / 2 / 4 releases; `SZ` in place of the reaction (at `a`).
- **Predictions:** returns continue in the direction of the reaction, more steeply than for seasoned firms. Few such names pass the universe's volume rule. Doubt it if the reaction reverses.
- **Closest known factor / old idea:** post-earnings drift; the IPO literature.
- **Priority:** C.

---

## Conditioners

These are not expected to predict returns alone. Each is a daily value per stock (or per day, where stated) for a later model to interact with other signals. All use the shared definitions.

#### EAC1 · `c_days_to_expected` — how close the next release is
- **Idea:** Liquidity providers pull back, uncertainty rises and attention builds as a release approaches.
- **Origin:** So & Wang (2014, checked); old `dx_rev_pending_mask`.
- **Inputs:** `X`, `X2`, `REG`; releases known by *t*.
- **Construction:** `DTE` = sessions from *t* to `X2` (negative when overdue), capped at ±40; set to 40 once the quarter's release is known, until the next quarter's `X2` is within 40. Also `DTE`/max(`REG`, 1) as a confidence-scaled version.
- **Variants:** `X` / `X2`; a step (within 3, 5, 10 sessions); the scaled version.
- **Strengthens / weakens:** strengthens short-term reversal, and price-pressure and order-flow signals, just before the date. Weakens slow signals (value, quality), whose positions bear jump risk for no extra expected return. Momentum may strengthen (drift is paid at the release).
- **Priority:** A. The strongest old result in the area was this interaction.

#### EAC2 · `c_days_since_release` — how stale the last hard information is
- **Idea:** Just after a release, prices are anchored by fresh numbers; late in the quarter they move on softer information.
- **Origin:** new.
- **Inputs:** the latest `a`.
- **Construction:** `DSR` = *t* − latest `a`, capped at 80; missing if no release in 120 sessions.
- **Variants:** the level; a step (0-5, 6-20, 21+); `DSR` relative to the firm's usual gap between releases.
- **Strengthens / weakens:** reversal should work better when information is stale (moves are more likely noise); news- and analyst-driven signals better when fresh; fundamentals-based value and quality signals better just after their inputs update.
- **Priority:** B.

#### EAC3 · `c_season_share_reported` — how far the earnings season has run
- **Idea:** The season is a market state: attention is scarce at its peak, and stock-specific news dominates returns.
- **Origin:** Hirshleifer, Lim & Teoh (2009), from memory.
- **Inputs:** all releases known by *t*; `dv63`.
- **Construction:** per day: the number of releases with known session in *t*−4 … *t*, divided by the number of universe members (season intensity); and the `dv63`-weighted share of members that have reported the current calendar quarter's results.
- **Variants:** intensity over 1 / 5 / 10 sessions; equal- or volume-weighted share.
- **Strengthens / weakens:** peak intensity should strengthen drift signals (inattention) and weaken cross-stock lead-lag and factor-timing signals; pairs and statistical-arbitrage spreads are less reliable at the peak, since spreads open on real news.
- **Priority:** B.

#### EAC4 · `c_season_surprise_state` — the average and the spread of surprises so far
- **Idea:** A season of broad beats or misses, or of widely spread surprises, tells how much macro news earnings carry this quarter.
- **Origin:** adapted from Kothari, Lewellen & Warner (2006), from memory.
- **Inputs:** `SZ`, `RZ` of releases known in *t*−30 … *t*.
- **Construction:** per day: the mean, the cross-sectional std, and the share positive of `SZ` over releases known in the last 30 sessions (at least 50); the same per `sic2` (at least 5).
- **Variants:** universe / `sic2`; EPS / revenue; 15 / 30 sessions.
- **Strengthens / weakens:** a high spread marks a stock-picker's market: stronger for firm-specific signals, weaker for industry and style signals. An industry-wide miss weakens the information in one member's miss (EA3).
- **Priority:** B.

#### EAC5 · `c_industry_share_reported` — how much of the industry has reported
- **Idea:** Once most peers have reported, a firm's own release carries less industry news and less uncertainty.
- **Origin:** Savor & Wilson (2016, checked).
- **Inputs:** releases known by *t* per `sic2`; `dv63`.
- **Construction:** for each stock: the `dv63`-weighted share of its `sic2` members (excluding itself) that have reported the current calendar quarter.
- **Variants:** equal- or volume-weighted; `sic2` or co-movement peers (EA74).
- **Strengthens / weakens:** a low share strengthens pre-release premium signals (EA65-EA67) and peer-transfer signals (EA74-EA76); a high share strengthens the peer-relative surprise (EA3, EA17).
- **Priority:** B.

#### EAC6 · `c_earnings_info_share` — how much of the stock's year happens on earnings days
- **Idea:** For some stocks most of the year's price discovery is at four releases; for others it is continuous (macro-driven, commodity-driven, deal-driven).
- **Origin:** adapted from Ball & Shivakumar (2008), from memory.
- **Inputs:** `ar` over the last 504 sessions; the release sessions in it.
- **Construction:** Σ `ar[a]`² + `ar[a+1]`² over the releases in the last 504 sessions, divided by Σ `ar`² over all 504 sessions (at least 6 releases).
- **Variants:** 252 / 504 / 756 sessions; one or two sessions per release.
- **Strengthens / weakens:** a high share strengthens every earnings-based signal and weakens macro- and factor-based ones; between releases, reversal should be stronger in high-share names (little real news arrives).
- **Priority:** B.

#### EAC7 · `c_expected_jump` — how large the next release move should be
- **Idea:** The expected size of the release move sets the risk of holding through it.
- **Origin:** Barth & So (2014), from memory.
- **Inputs:** `ANNVOL_8`, `JR` (S7).
- **Construction:** `ANNVOL_8` and `JR`, carried daily.
- **Variants:** 4 / 8 / 12 releases; the level or the ratio to `σ63`.
- **Strengthens / weakens:** scales any pre-release signal (EA20, EA24, EA71); a high value weakens slow signals inside the window. Useful for sizing as well.
- **Priority:** B.

#### EAC8 · `c_coverage_flags` — whether a consensus exists
- **Idea:** A stock with no EPS consensus, or with an EPS consensus but no revenue consensus, is neglected by the sell side.
- **Origin:** Bhushan (1994), from memory.
- **Inputs:** the presence of `estimated_eps_raw` and `estimated_revenue` in the last 4 releases (S8: may be filled in later).
- **Construction:** the share of the last 4 releases with an EPS estimate; the same for revenue; 0 if no Benzinga record at all.
- **Variants:** EPS / revenue / either; 4 / 8 releases.
- **Strengthens / weakens:** neglect strengthens drift, slow-information and fundamental signals; weakens analyst-driven signals (none exist).
- **Priority:** B.

#### EAC9 · `c_release_slot` — before the open, after the close, and the weekday
- **Idea:** The time of the release sets how long the market has to digest it before the first full session.
- **Origin:** Berkman & Truong (2009) and Michaely, Rubin & Vedrashko (2014), from memory.
- **Inputs:** `time`, `date` (from 2015; the 8-K `accepted` before).
- **Construction:** at each release and carried for 42 sessions: slot (before the open, during the session, after the close), weekday, and minutes after 16:00 for after-close releases.
- **Variants:** slot only; slot × weekday; the firm's habitual slot.
- **Strengthens / weakens:** conditions every post-release signal: for after-close releases, more of the reaction is in the opening gap, so the 15:30 entry is later in the reaction than for pre-open releases.
- **Priority:** C.

#### EAC10 · `c_busy_day` — how crowded the release day was
- **Idea:** Attention is spread thin on days with many releases.
- **Origin:** Hirshleifer, Lim & Teoh (2009), from memory; old `dx_ea_return_busy`.
- **Inputs:** the releases with known session `a`; their `dv63` and `sic2`.
- **Construction:** at each release and carried for 63 sessions: the count of releases that session; the firm's `ATT` share (EA42); the count from the same `sic2`.
- **Variants:** count / share / same-industry count.
- **Strengthens / weakens:** a crowded day strengthens drift signals from that release and weakens first-day reaction signals (the reaction is less complete).
- **Priority:** B.

#### EAC11 · `c_date_regularity` — how predictable the firm's release date is
- **Idea:** A firm with an erratic calendar is harder to trade around, and may be less disciplined.
- **Origin:** new.
- **Inputs:** `REG` (S6).
- **Construction:** `REG`, carried daily.
- **Variants:** over 8 / 12 quarters; in days or as a rank.
- **Strengthens / weakens:** a low value strengthens every signal built on expected dates (EA20, EA24, EA54, EA65-EA72); a high value marks where those windows are noise.
- **Priority:** B.

#### EAC12 · `c_fiscal_quarter` — which fiscal quarter was reported
- **Idea:** The fourth quarter is audited, comes with annual guidance, carries year-end true-ups, and its statements arrive weeks later. Its surprises persist less across the fiscal-year boundary.
- **Origin:** Rangan & Sloan (1998), from memory.
- **Inputs:** `fiscal_period`; the month of the fiscal year end.
- **Construction:** dummies for the latest release's fiscal quarter, carried until the next; a flag for a non-December fiscal year (the firm reports off-season).
- **Variants:** Q4 against the rest; all four; the off-season flag.
- **Strengthens / weakens:** Q4 should weaken surprise-carry signals (EA24) and strengthen reaction-based ones (guidance dominates); off-season reporters get more attention per release, which should weaken drift.
- **Priority:** C.

#### EAC13 · `c_eps_method` — whether the consensus is on GAAP or adjusted EPS (from 2020)
- **Idea:** Firms followed on GAAP EPS have simpler earnings; those followed on adjusted EPS have a gap the firm controls.
- **Origin:** Bradshaw & Sloan (2002), from memory.
- **Inputs:** `eps_method` (53% filled in 2020, nearly all from 2021).
- **Construction:** 1 if the latest release's `eps_method` is adj, 0 if gaap, missing otherwise; carried until the next release.
- **Variants:** the flag; the flag × the size of the gap `EXC` (EA50).
- **Strengthens / weakens:** adj should weaken the information in a small beat (EA9, EA10) and strengthen quality-of-beat signals (EA50). Only four years of data, so weak evidence.
- **Priority:** C.

#### EAC14 · `c_volume_persistence` — how long volume stays high after the release
- **Idea:** Volume that stays elevated for days shows that investors are still disagreeing or still arriving.
- **Origin:** adapted from Bamber, Barron & Stober (1997), from memory.
- **Inputs:** `dv` in `a`+2 … `a`+6 against the 63-session median before the release.
- **Construction:** log( mean `dv[a+2 … a+6]` / median `dv[a−63 … a−6]` ), usable from row `a`+7, carried for 42 sessions.
- **Variants:** days 2-6 / 2-11; relative to the release-day spike.
- **Strengthens / weakens:** persistence should strengthen drift signals from that release and weaken reversal.
- **Priority:** C.

#### EAC15 · `c_peer_sensitivity` — how much the stock moves on its peers' earnings days
- **Idea:** A stock that moves a lot when peers report is priced off peer news, and has less left to learn at its own release.
- **Origin:** adapted from Patton & Verardo (2012), from memory.
- **Inputs:** the stock's `ar` on the first reaction sessions of larger same-`sic2` firms over the last 504 sessions.
- **Construction:** the mean of |`ar`|/`σ63` on those sessions divided by its mean on all other sessions (at least 10 peer sessions).
- **Variants:** unsigned (above); a signed regression slope on the peer's `EAR1`.
- **Strengthens / weakens:** a high value strengthens peer-transfer signals (EA74-EA76) and weakens the stock's own surprise drift.
- **Priority:** C.

#### EAC16 · `c_surprise_uncertainty` — how widely the firm's surprises swing
- **Idea:** A wide history of surprises marks a firm whose earnings are hard to forecast.
- **Origin:** Zhang (2006) on information uncertainty, from memory.
- **Inputs:** `SP`, `RS` of the last 8 releases.
- **Construction:** `UNC` of EA22 (std of the last 8 `SP`), and the same for `RS`, carried daily.
- **Variants:** EPS / revenue; std or mean absolute value.
- **Strengthens / weakens:** high uncertainty should strengthen momentum and drift (slower updating) and weaken value signals (the anchor is unreliable).
- **Priority:** B.

#### EAC17 · `c_release_to_10q_gap` — how long after the release the full statements come
- **Idea:** When the 10-Q comes with the release, everything is known at once; when it comes weeks later, the release is a partial disclosure.
- **Origin:** old `dx_ea_concurrent_filing`; Arif, Marshall, Schroeder & Yohn (2019), from memory.
- **Inputs:** release dates and 10-Q or 10-K `filed` dates.
- **Construction:** the firm's median gap in days over the previous 6 same-form quarters (usable before the filing), and the realised gap of the latest quarter once the filing is in.
- **Variants:** habit / realised; a same-day flag.
- **Strengthens / weakens:** a long gap strengthens statement-based signals dated at the 10-Q (EA45-EA50) and weakens surprise drift from the release day alone.
- **Priority:** C.

#### EAC18 · `c_preannouncer` — firms that pre-announce
- **Idea:** A firm that often pre-announces leaves less to learn at the regular release.
- **Origin:** adapted from Tucker (2007), from memory.
- **Inputs:** the pre-announcements of EA57 over the last 12 quarters.
- **Construction:** the share of the last 12 quarters with a pre-announcement, carried daily; and a flag that the pending quarter has one.
- **Variants:** 8 / 12 quarters; the flag only.
- **Strengthens / weakens:** weakens pre-release premium signals and surprise drift for the quarter; strengthens EA57.
- **Priority:** C.

## Cross-source ideas

These need data from another card. One line each, for the cross-source agent.

1. **Analyst actions after the release.** The surprise and reaction drift more when no analyst changes a rating or target within 3 sessions of the release (nobody has told investors what to think); an analyst change against the surprise marks the reaction-against-surprise cases of EA31 with a date.
2. **A dated consensus.** Price-target and rating changes in the 20 sessions before `X` stand in for the estimate revisions we lack: a walk-down before a beat marks EA8's lowered bar directly.
3. **Short selling.** Short-volume share and short interest going into `W(5)`: EA70's "calm before" should be strongest where short interest is already high or borrow is tight; shorts covering after a beat lengthen the drift.
4. **Insider trades.** Insider buying in the open window after a miss, or selling after a beat, against EA1 and EA19; a break in routine selling before the release (old `dx_insider_silence_thru_ea`) combined with EA54's overdue signal.
5. **13F ownership.** Drift by holder type: stocks held by short-horizon institutions react fully on day one and can overshoot (EA38); stocks held by passive and retail holders drift (EA1, EA4).
6. **News.** The count of news items on the release day as a direct attention measure for EA42; a release with no news story at all in the smaller half; guidance words in headlines to sign EA61 without the reaction.
7. **Filing text.** The exhibit 99 text of the 2.02 8-K: guidance numbers against the previous guidance, the length of the release, and the share of the release given to non-GAAP reconciliation, to improve EA50 and EA61. The text of pre-announcements to sign EA57.
8. **Economic links.** Customers', suppliers' and product-market peers' surprises in place of `sic2` in EA74-EA76 (the old spillover ideas were the strongest pure-earnings family, 1.17).
9. **Intraday bars.** The first 30 minutes after an after-close release and the opening auction, to split EA33's gap into the headline and the call; the 15:30-16:00 move on the day before the release for EA71.
10. **Macro calendar.** Releases that land on FOMC, payrolls or CPI days: Hirshleifer & Sheng (2022) find macro news raises attention to earnings, the opposite of the busy-day effect; test both readings against EA42.
11. **Wikipedia page views.** Abnormal views in `W(5)` as retail attention for EA66 and EA72.
12. **Fundamentals, segments.** Segment revenue in the 10-Q against the release: a revenue beat that comes from the smallest or lowest-margin segment is weaker news (extends EA5).
13. **Corporate actions.** Dividend increases, splits and buyback authorisations announced with the release (dated 8-K items or the dividend table) to sign EA63.
14. **Options, if ever added.** The implied move against `ANNVOL_8` would price EA67 and EA72 directly.

## Open questions and data we lack

**Unclear or possibly wrong on the card and brief**
- **What moment the stored consensus refers to.** The card says the consensus is the latest version. It doesn't say whether Benzinga freezes the estimate at the release or keeps editing it afterwards. If post-release edits can change `estimated_eps`, every surprise before 2015 is suspect, and S8 is the only guard. A sample of records downloaded twice, some months apart, would settle it.
- **Share basis of `previous_eps_raw`.** The card says it is in the share basis of the release date. If a split fell between the two quarters, was the year-ago figure restated by the company (as it would be in the press release) or taken from the year-ago record? EA13, EA25 and EA28 depend on it.
- **Fiscal period end.** The Benzinga table has no period-end date, so `X2`, EA55 and EA57 need the XBRL link (card section 3). For firms without an XBRL match the period end is unknown; the implementer needs a fallback (the fiscal-year-end month and `fiscal_period`).
- **Coverage flags.** Whether the presence of a consensus in old records is as of the release or was filled in later (EA78, EA79, EAC8).
- **The brief's "small beats of a cent or two"** and the old `dx_penny_beat_quality` both need EPS rounded to the cent. The `_raw` columns may carry more decimals after the split adjustment; the rounding rule should be stated.
- **Pre-announcements.** The card says item 2.02 also covers pre-announcements but gives no count. EA57 and EAC18 assume there are enough of them (a few hundred a year in the universe) to test.
- **2012.** With 55-66% coverage and a third of consensus, histories of 8 releases only fill from 2014-2015. Most theses here have their first clean year in 2015; this should be said when results are read.

**Data that would make this cluster much stronger**
- A point-in-time consensus: daily snapshots or revisions, the number of estimates, the high and low. This would allow revision momentum, dispersion, and the walk-down before the release.
- A point-in-time calendar: the date each release date was announced or changed. Johnson & So (2018) show the scheduling notice itself predicts the surprise; we can only use the realised date.
- Guidance: issued ranges against the consensus, from the 8-K exhibit or a vendor.
- The consensus for the *next* quarter and year as of each date (forward growth and valuation).
- Conference-call times, to separate the headline from the call.
- Whether the EPS is GAAP or adjusted before 2020.
- After-hours prices for the release minute (the intraday track has some).
- The meaning of `importance` and `notes`, and whether they are set before the release; if they are, both are candidates.

## Removed or merged in the second pass

**Merged into a surviving thesis as a variant (22)**
1. Sign-only or capped surprise → EA1.
2. Rank of the surprise within the season; industry-demeaned surprise → EA3.
3. Revenue-beat streaks and cumulated revenue surprises → EA18.
4. Year-on-year change in the reporting lag → EA53.
5. Early-only and late-only release signals → EA53.
6. Weekday switch and holiday-eve releases → EA41, EA56.
7. Two item 2.02 filings in one quarter → EA57.
8. Late-season stragglers; the share of uncertainty resolved → EA65.
9. First reporter in the industry → EA65.
10. Blowout a year ago and the lag-4 reversal, proposed separately → EA25.
11. Drift concentrated at the next release → EA24.
12. Sum of the last four release reactions → EA77.
13. Peers by surprise co-movement; reported against unreported firms within an industry → EA74.
14. Stocks that react more to misses than to beats; skew of release returns → EA72.
15. A gap smaller than the surprise implies, at 15:30 → EA33 (d).
16. Consensus-expected margin expansion → EA14, EA15.
17. A beat with a negative cash-flow surprise → EA47 and old `dx_cfo_surprise_late10q`.
18. EPS beat with revenue miss as categories → EA5.
19. Items 2.05 and 2.06 as separate theses → EA52.
20. NT 10-Q and NT 10-K as separate theses; the cured notice → EA58.
21. Day-2 continuation and close location as separate theses → EA34.
22. Raw and history-adjusted release volume → EA35.

**Removed: look-ahead that can't be fixed (10)**
23. Scheduled date against expected date (Johnson & So): no point-in-time calendar.
24. When a date was confirmed (`date_status`): stored as of the download.
25. The notice period before the release (Boulland & Dessaint 2017): same reason.
26. Consensus revisions and the walk-down before the release: no history.
27. Forward growth or valuation on the next quarter's consensus: future records are as of the download.
28. Benzinga's `importance` score: undocumented, latest version.
29. Presence or content of `notes`: latest version; licence.
30. Records edited soon after the release (`updated_after_days`): only the last edit is stored.
31. Year-ago figure recast (`previous_eps` against last year's actual): latest version, and split noise.
32. Coverage start confirmed by later quarters: needs the future.

**Removed: the data can't support it (6)**
33. Analyst dispersion and analyst count.
34. Releases during the session: under 1% of events.
35. The implied move or volatility crush: no options data.
36. Firm-specific drift propensity estimated per firm: four events a year.
37. `eps_method` as a direct signal: four years only (kept as EAC13).
38. Minutes between the press release and the 8-K: no story beyond filing habit.

**Removed: exact repeats of old ideas (8)**
39. Price-scaled consensus surprise (`dx_ea_cons_surprise`); it stays as the benchmark for EA1-EA7.
40. EPS streak continuation (`dx_ea_streak`).
41. Surprise near the 52-week high (`dx_ea_surprise_high`).
42. Drift with a concurrent 10-Q (`dx_ea_concurrent_filing`; kept as EAC17).
43. Count of same-day releases (`dx_ea_return_busy`; kept as EAC10, new construction in EA42).
44. Unconditional announcement premium (`dx_ea_premium_pred`).
45. Past winners around earnings (`dx_ea_winner_runup`).
46. Earnings seasonality by level (`dx_ea_seasonality`).

**Removed: not an alpha for this cluster (4)**
47. Average surprise of the season as a market-timing signal: not cross-sectional (kept as EAC4).
48. Industry-level earnings momentum: removed by the industry neutralisation (the within-industry part is EA74).
49. Gap support and resistance after the release: a price pattern, for the price cluster.
50. Closing positions before a release: a risk rule, not a signal.
