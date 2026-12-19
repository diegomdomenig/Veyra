# r2_al32_trial_ph3_start__h21

AL32: new Phase 3 (incl. Phase 2/3) programmes from lead-sponsor interventional trial registrations (first posting, known the session after); registrations of one company within 10 sessions count once; E_drug (company level) scores 0 without a live programme; x = 1 / (1 + n), held 21 sessions.

Family AL, catalogue idea AL32; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.46** |
| Sharpe, gross, unsmoothed | 0.01 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.55 / 0.05 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.64 / 0.09 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 165% / 13% / 231% |
| rank IC (1 session ahead), mean | 0.0007 |
| IC information ratio, annualised | 0.10 |
| IC t-stat (Newey-West, 10 lags) | 0.35 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 94% |
| event IC (scored names only), mean / t-stat | -0.0028 / -0.32 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.04 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.46 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.31 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.31 |
| Sharpe, net, traded one session later | 0.33 |
| Sharpe, net of the cost model ($100M) | 0.02 |
| annual return, net of 5 bps | 1.29% |
| daily turnover | 3.0% |
| cost-model cost a year | 1.59% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 2.13% / -0.21% |
| beta to the equal-weighted market | -0.02 |
| universe coverage | 9% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.51.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.46 | 0.08 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | 0.01 | -0.18 |
| residual Sharpe after momentum and reversal | 0.55 | 0.24 |
| Sharpe, gross, returns clipped at ±30% | 0.64 | 0.27 |
| rank IC x 100 | 0.07 | 1.21 |
| IC t-stat | 0.35 | 3.27 |
| P&L t-stat, gross, unsmoothed | 0.04 | -0.57 |
| Sharpe, gross, best-net half-life | 0.46 | 0.08 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.31 | 0.01 |
| best-net half-life | 60 | 60 |
| style R² | 0.06 | 0.57 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.46 | **0.55** | -0.06 | -0.10 | 0.01 |
| unsmoothed (h0) | 0.01 | 0.05 | -0.06 | -0.03 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.08 | -0.07 | -0.08 | -0.07 | 0.16 | -0.07 | -0.07 | 0.11 | -0.04 | -0.03 | -0.01 | 0.00 | 0.04 | -0.01 | -0.06 | 0.06 | 0.47 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.28 | 0.01 | -1.66% | 1.48% | 11.7% |
| 2 | -0.14 | 0.08 | -0.77% | 1.00% | 7.9% |
| 5 | -0.08 | 0.11 | -0.45% | 0.80% | 6.4% |
| 10 | 0.01 | 0.19 | 0.06% | 0.65% | 5.2% |
| 20 | 0.15 | 0.32 | 0.68% | 0.52% | 4.1% |
| 40 | 0.26 | 0.42 | 1.12% | 0.42% | 3.3% |
| 60 | 0.31 | 0.46 | 1.29% | 0.38% | 3.0% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.07 | 0.10 | 0.11 | 0.08 | 0.12 | 0.09 | 0.14 | 0.07 | 0.00 | 0.03 | -0.02 | -0.05 | -0.02 | -0.08 | -0.03 | -0.08 | -0.03 | -0.09 | -0.12 | -0.13 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.42 | 0.52 | 0.36 | 0.91 | 0.50 | 0.52 | 0.36 |
| 2013 | -0.12 | 0.84 | 0.68 | 1.48 | 1.13 | 0.84 | 0.68 |
| 2014 | -0.62 | -0.13 | -0.27 | 0.37 | 0.01 | -0.13 | -0.27 |
| 2015 | -1.07 | 0.17 | -0.03 | -1.70 | -2.06 | 0.17 | -0.03 |
| 2016 | 1.31 | -0.01 | -0.18 | -0.98 | -1.26 | -0.01 | -0.18 |
| 2017 | -0.72 | -1.17 | -1.33 | -1.23 | -1.53 | -1.17 | -1.33 |
| 2018 | 0.72 | 2.15 | 2.00 | 0.67 | 0.38 | 2.15 | 2.00 |
| 2019 | 1.01 | 1.58 | 1.45 | 1.14 | 0.89 | 1.58 | 1.45 |
| 2020 | -0.51 | -0.96 | -1.09 | -0.21 | -0.47 | -0.96 | -1.09 |
| 2021 | 0.25 | 1.27 | 1.13 | -0.17 | -0.40 | 1.27 | 1.13 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.46

- Top 1% of name-days: 165% of the gross P&L (13% of the absolute contributions); top 10 names: 231%.
- Returns clipped at ±30%: gross Sharpe 0.64 (return a year 2.47% against 1.92%).
- Against the market: long side 2.13% a year (Sharpe 0.31), short side -0.21% (Sharpe -0.03; positive = its names lagged the market); long share 111%. Raw: long 10.00%, short -8.07%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 53% | 1.03% | 0.34 | 0.20 |
| mid | 12% | 0.23% | 0.08 | 0.22 |
| high | 35% | 0.66% | 0.22 | 0.58 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| AXSM@2015-11-19 | AXSM | 0.734% | 38.2% | 695 |
| LLY@2004-01-02 | LLY | 0.667% | 34.7% | 2517 |
| GILD@2004-01-02 | GILD | 0.517% | 26.9% | 2517 |
| ABBVw@2012-12-10 | ABBV | 0.453% | 23.5% | 2035 |
| PFE@2004-01-02 | PFE | 0.441% | 22.9% | 2517 |
| AMGN@2004-01-02 | AMGN | 0.397% | 20.6% | 2517 |
| MED@2004-01-02 | MED | 0.348% | 18.1% | 1738 |
| MRK@2004-01-02 | MRK | 0.299% | 15.6% | 2517 |
| JNJ@2004-01-02 | JNJ | 0.298% | 15.5% | 2517 |
| ESPR@2013-06-26 | ESPR | 0.296% | 15.4% | 1762 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-12-16 | AXSM@2015-11-19 | AXSM | 0.03450 | 70.5% | 2.4336% | 12.7% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00649 | 295.4% | -1.9160% | -10.0% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00697 | 230.9% | 1.6084% | 8.4% |  |
| 2018-08-07 | ASTM@2004-01-02 | VCEL | 0.05955 | 25.0% | 1.4886% | 7.7% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | -0.00681 | 199.7% | -1.3603% | -7.1% |  |
| 2017-03-20 | ESPR@2013-06-26 | ESPR | 0.01572 | 74.1% | 1.1658% | 6.1% |  |
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00394 | 281.1% | -1.1084% | -5.8% |  |
| 2018-08-29 | ZYNE@2015-08-05 | ZYNE | 0.05517 | 17.6% | 0.9736% | 5.1% |  |
| 2020-05-05 | AKBA@2014-03-20 | AKBA | 0.02523 | 38.0% | 0.9584% | 5.0% |  |
| 2016-02-08 | BCRX@2004-01-02 | BCRX | 0.01315 | -71.0% | -0.9341% | -4.9% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.01

- Top 1% of name-days: 3283% of the gross P&L (21% of the absolute contributions); top 10 names: 1366%.
- Returns clipped at ±30%: gross Sharpe 0.09 (return a year 0.46% against 0.07%).
- Against the market: long side -0.45% a year (Sharpe -0.05), short side 0.49% (Sharpe 0.07; positive = its names lagged the market); long share -1186%. Raw: long 7.42%, short -7.35%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 1484% | 1.03% | 0.28 | 0.17 |
| mid | -1202% | -0.84% | -0.22 | 0.22 |
| high | -182% | -0.13% | -0.03 | 0.61 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ABBVw@2012-12-10 | ABBV | 0.505% | 726.0% | 2035 |
| ACAD@2004-05-27 | ACAD | -0.501% | -721.3% | 2245 |
| REGN@2004-01-02 | REGN | 0.440% | 633.0% | 2517 |
| LLY@2004-01-02 | LLY | 0.404% | 581.5% | 2517 |
| RARX@2016-10-26 |  | 0.387% | 557.3% | 274 |
| AXSM@2015-11-19 | AXSM | 0.345% | 496.6% | 695 |
| ALNY@2004-05-28 | ALNY | -0.333% | -479.1% | 2517 |
| MRK@2004-01-02 | MRK | 0.323% | 464.3% | 2517 |
| MDXG@2013-04-25 | MDXG | -0.314% | -451.7% | 964 |
| MRNA@2018-12-07 | MRNA | -0.306% | -440.1% | 525 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-10-10 | RARX@2016-10-26 | RARX | 0.03824 | 101.1% | 3.8659% | 556.9% |  |
| 2021-12-22 | ALLK@2018-07-19 | ALLK | 0.03756 | -89.9% | -3.3756% | -486.3% | yes |
| 2019-12-16 | AXSM@2015-11-19 | AXSM | 0.04077 | 70.5% | 2.8761% | 414.3% |  |
| 2013-04-19 | VRTX@2004-01-02 | VRTX | 0.04362 | 61.9% | 2.7003% | 389.0% |  |
| 2017-03-20 | ESPR@2013-06-26 | ESPR | 0.03383 | 74.1% | 2.5086% | 361.4% |  |
| 2016-02-08 | BCRX@2004-01-02 | BCRX | 0.03432 | -71.0% | -2.4368% | -351.0% |  |
| 2021-07-19 | CYTK@2004-04-29 | CYTK | 0.05327 | 40.4% | 2.1524% | 310.1% |  |
| 2021-06-07 | BIIB@2004-01-02 | BIIB | 0.05110 | 38.3% | 1.9594% | 282.2% |  |
| 2016-03-15 | VRX@2004-01-02 | VRX | 0.03525 | -51.5% | -1.8141% | -261.3% |  |
| 2018-02-20 | MDXG@2013-04-25 | MDXG | 0.04503 | -39.5% | -1.7799% | -256.4% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.22 | 0.89 | 0.40 |

## Trials

Trials in this window, every evaluation counted: **78,598**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
