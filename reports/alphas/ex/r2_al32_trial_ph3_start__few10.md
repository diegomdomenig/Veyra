# r2_al32_trial_ph3_start__few10

AL32: new Phase 3 (incl. Phase 2/3) programmes from lead-sponsor interventional trial registrations (first posting, known the session after); registrations of one company within 10 sessions count once; E_drug (company level) scores 0 without a live programme; only companies with at most 10 Phase 3 trials known in the previous 756 sessions, x = 1 / (1 + n), held 63 sessions.

Family AL, catalogue idea AL32; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.47** |
| Sharpe, gross, unsmoothed | 0.27 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.50 / 0.30 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.58 / 0.46 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 251% / 17% / 176% |
| rank IC (1 session ahead), mean | 0.0102 |
| IC information ratio, annualised | 0.98 |
| IC t-stat (Newey-West, 10 lags) | 3.35 |
| years with positive IC | 90% |
| share of names scored exactly 0 (sparse above 50%) | 93% |
| event IC (scored names only), mean / t-stat | 0.0045 / 0.64 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.84 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.47 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.36 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.36 |
| Sharpe, net, traded one session later | 0.39 |
| Sharpe, net of the cost model ($100M) | 0.01 |
| annual return, net of 5 bps | 2.20% |
| daily turnover | 3.5% |
| cost-model cost a year | 2.58% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 3.47% / -0.56% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 9% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.96.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.47 | 0.46 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | 0.27 | 0.25 |
| residual Sharpe after momentum and reversal | 0.50 | 0.46 |
| Sharpe, gross, returns clipped at ±30% | 0.58 | 0.55 |
| rank IC x 100 | 1.02 | 0.86 |
| IC t-stat | 3.35 | 2.91 |
| P&L t-stat, gross, unsmoothed | 0.84 | 0.80 |
| Sharpe, gross, best-net half-life | 0.47 | 0.46 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.36 | 0.36 |
| best-net half-life | 60 | 60 |
| style R² | 0.03 | 0.05 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.47 | **0.50** | 0.02 | -0.06 | 0.00 |
| unsmoothed (h0) | 0.27 | 0.30 | 0.02 | -0.10 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.02 | 0.00 | 0.01 | 0.02 | -0.02 | 0.05 | 0.01 | 0.08 | 0.06 | -0.02 | -0.07 | -0.07 | 0.02 | -0.08 | 0.05 | 0.03 | 0.39 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.11 | 0.27 | 0.83% | 0.88% | 7.0% |
| 2 | 0.14 | 0.26 | 0.99% | 0.68% | 5.4% |
| 5 | 0.13 | 0.25 | 0.95% | 0.61% | 4.8% |
| 10 | 0.23 | 0.35 | 1.62% | 0.56% | 4.5% |
| 20 | 0.29 | 0.41 | 1.93% | 0.51% | 4.0% |
| 40 | 0.34 | 0.45 | 2.11% | 0.46% | 3.7% |
| 60 | 0.36 | 0.47 | 2.20% | 0.44% | 3.5% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 1.02 | 0.98 | 1.03 | 1.06 | 1.05 | 0.94 | 0.94 | 0.88 | 0.87 | 0.90 | 0.82 | 0.77 | 0.87 | 0.86 | 0.88 | 0.91 | 0.96 | 0.91 | 0.97 | 0.98 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 1.35 | 0.53 | 0.42 | 0.95 | 0.76 | 0.53 | 0.42 |
| 2013 | 0.87 | 1.08 | 0.97 | 1.53 | 1.37 | 1.08 | 0.97 |
| 2014 | -0.58 | -0.30 | -0.41 | -0.21 | -0.37 | -0.30 | -0.41 |
| 2015 | 0.60 | 2.00 | 1.87 | 0.38 | 0.18 | 2.00 | 1.87 |
| 2016 | 1.52 | -0.62 | -0.75 | -1.30 | -1.45 | -0.62 | -0.75 |
| 2017 | 0.93 | -1.11 | -1.23 | -0.55 | -0.68 | -1.11 | -1.23 |
| 2018 | 1.06 | 1.46 | 1.33 | 0.32 | 0.14 | 1.46 | 1.33 |
| 2019 | 1.52 | 0.83 | 0.71 | 1.07 | 0.94 | 0.83 | 0.71 |
| 2020 | 1.06 | -0.06 | -0.16 | -0.11 | -0.26 | -0.06 | -0.16 |
| 2021 | 1.69 | 1.03 | 0.94 | 0.78 | 0.65 | 1.03 | 0.94 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.47

- Top 1% of name-days: 251% of the gross P&L (17% of the absolute contributions); top 10 names: 176%.
- Returns clipped at ±30%: gross Sharpe 0.58 (return a year 3.15% against 2.89%).
- Against the market: long side 3.47% a year (Sharpe 0.34), short side -0.56% (Sharpe -0.06; positive = its names lagged the market); long share 119%. Raw: long 11.32%, short -8.43%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 11% | 0.32% | 0.08 | 0.29 |
| mid | 34% | 0.99% | 0.23 | 0.34 |
| high | 55% | 1.59% | 0.49 | 0.37 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| AXSM@2015-11-19 | AXSM | 0.838% | 29.0% | 695 |
| PCYC@2004-01-02 |  | 0.613% | 21.2% | 857 |
| REGN@2004-01-02 | REGN | 0.603% | 20.8% | 2517 |
| WPI@2004-01-02 |  | 0.563% | 19.4% | 2116 |
| BTAI@2018-03-08 | BTAI | 0.519% | 17.9% | 442 |
| ALXN@2004-01-02 |  | 0.484% | 16.7% | 2411 |
| ESPR@2013-06-26 | ESPR | 0.420% | 14.5% | 1762 |
| INSY@2013-05-02 | INSY | 0.356% | 12.3% | 1176 |
| SRNE@2013-10-25 | SRNE | 0.355% | 12.3% | 885 |
| TSRO@2012-06-28 |  | 0.338% | 11.7% | 1407 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-12-16 | AXSM@2015-11-19 | AXSM | 0.03854 | 70.5% | 2.7192% | 9.4% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.01103 | 230.9% | 2.5478% | 8.8% |  |
| 2013-04-19 | VRTX@2004-01-02 | VRTX | 0.03954 | 61.9% | 2.4478% | 8.5% |  |
| 2015-09-16 | ITCI@2014-01-31 | ITCI | 0.02806 | 86.9% | 2.4375% | 8.4% |  |
| 2016-09-29 | ITCI@2014-01-31 | ITCI | 0.03464 | -63.6% | -2.2029% | -7.6% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00727 | 295.4% | -2.1470% | -7.4% |  |
| 2012-04-19 | HGSI@2004-01-02 | HGSI | 0.02118 | 97.6% | 2.0679% | 7.2% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | -0.00884 | 199.7% | -1.7659% | -6.1% |  |
| 2017-10-18 | SPPI@2004-01-02 | SPPI | 0.04667 | 36.0% | 1.6817% | 5.8% |  |
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00586 | 281.1% | -1.6482% | -5.7% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.27

- Top 1% of name-days: 403% of the gross P&L (22% of the absolute contributions); top 10 names: 206%.
- Returns clipped at ±30%: gross Sharpe 0.46 (return a year 3.04% against 1.96%).
- Against the market: long side 2.91% a year (Sharpe 0.26), short side -0.95% (Sharpe -0.11; positive = its names lagged the market); long share 149%. Raw: long 10.99%, short -9.03%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -8% | -0.15% | -0.03 | 0.29 |
| mid | 21% | 0.41% | 0.08 | 0.34 |
| high | 87% | 1.70% | 0.44 | 0.35 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| PCYC@2004-01-02 |  | 0.912% | 46.6% | 824 |
| ESPR@2013-06-26 | ESPR | 0.770% | 39.3% | 1762 |
| WPI@2004-01-02 |  | 0.665% | 34.0% | 2083 |
| AXSM@2015-11-19 | AXSM | 0.622% | 31.7% | 695 |
| REGN@2004-01-02 | REGN | 0.562% | 28.7% | 2484 |
| ALKS@2004-01-02 | ALKS | 0.518% | 26.4% | 2484 |
| ITCI@2014-01-31 | ITCI | -0.482% | -24.6% | 1595 |
| AKBA@2014-03-20 | AKBA | 0.467% | 23.8% | 168 |
| SNTA@2007-02-06 | MDGL | -0.462% | -23.6% | 1302 |
| ALXN@2004-01-02 |  | 0.454% | 23.2% | 2378 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2016-09-29 | ITCI@2014-01-31 | ITCI | 0.06379 | -63.6% | -4.0562% | -20.7% |  |
| 2019-10-10 | RARX@2016-10-26 | RARX | 0.03939 | 101.1% | 3.9821% | 20.4% |  |
| 2013-04-19 | VRTX@2004-01-02 | VRTX | 0.04951 | 61.9% | 3.0651% | 15.7% |  |
| 2019-09-09 | ACAD@2004-05-27 | ACAD | 0.04002 | 63.2% | 2.5309% | 12.9% |  |
| 2021-11-05 | DCPH@2017-09-28 | DCPH | 0.03161 | -75.5% | -2.3865% | -12.2% |  |
| 2017-03-20 | ESPR@2013-06-26 | ESPR | 0.03179 | 74.1% | 2.3568% | 12.1% |  |
| 2014-01-13 | ALNY@2004-05-28 | ALNY | 0.05518 | 40.9% | 2.2560% | 11.5% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00755 | 295.4% | -2.2299% | -11.4% |  |
| 2014-01-30 | ALXN@2004-01-02 | ALXN | 0.10502 | 21.1% | 2.2201% | 11.4% |  |
| 2019-12-16 | AXSM@2015-11-19 | AXSM | 0.02999 | 70.5% | 2.1156% | 10.8% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 1.02 | 0.85 | 0.94 |

## Trials

Trials in this window, every evaluation counted: **78,402**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
