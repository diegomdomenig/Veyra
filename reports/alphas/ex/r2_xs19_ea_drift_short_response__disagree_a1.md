# r2_xs19_ea_drift_short_response__disagree_a1

As __disagree with AS = the release session's abnormal short ratio only (trade date a), entry at a+1.

Family XS, catalogue idea XS19; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.68** |
| Sharpe, gross, unsmoothed | 0.48 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.55 / 0.30 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.71 / 0.47 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -11% / 18% / 7% |
| rank IC (1 session ahead), mean | 0.0021 |
| IC information ratio, annualised | 1.23 |
| IC t-stat (Newey-West, 10 lags) | 3.61 |
| years with positive IC | 100% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0058 / 3.63 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.51 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.68 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.44 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.44 |
| Sharpe, net, traded one session later | 0.44 |
| Sharpe, net of the cost model ($100M) | 0.23 |
| annual return, net of 5 bps | 1.17% |
| daily turnover | 3.0% |
| cost-model cost a year | 0.94% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.80% / -0.02% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.93.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.68 | 0.48 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | 0.48 | 0.46 |
| residual Sharpe after momentum and reversal | 0.55 | 0.53 |
| Sharpe, gross, returns clipped at ±30% | 0.71 | 0.50 |
| rank IC x 100 | 0.21 | 0.22 |
| IC t-stat | 3.61 | 3.38 |
| P&L t-stat, gross, unsmoothed | 1.51 | 1.43 |
| Sharpe, gross, best-net half-life | 0.68 | 0.48 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.44 | 0.30 |
| best-net half-life | 60 | 60 |
| style R² | 0.64 | 0.69 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.68 | **0.55** | 0.41 | 0.02 | 0.49 |
| unsmoothed (h0) | 0.48 | 0.30 | 0.36 | 0.04 | 0.20 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.03 | -0.11 | 0.22 | 0.06 | -0.06 | 0.09 | 0.64 | -0.05 | 0.47 | 0.05 | -0.41 | -0.40 | -0.26 | -0.31 | 0.50 | 0.64 | 0.31 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.43 | 0.48 | -1.59% | 3.08% | 24.5% |
| 2 | -0.15 | 0.48 | -0.50% | 1.89% | 15.0% |
| 5 | 0.01 | 0.50 | 0.03% | 1.23% | 9.7% |
| 10 | 0.19 | 0.57 | 0.53% | 0.80% | 6.4% |
| 20 | 0.32 | 0.62 | 0.86% | 0.57% | 4.5% |
| 40 | 0.40 | 0.65 | 1.05% | 0.43% | 3.4% |
| 60 | 0.44 | 0.68 | 1.17% | 0.38% | 3.0% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.21 | 0.20 | 0.20 | 0.21 | 0.20 | 0.22 | 0.22 | 0.18 | 0.17 | 0.19 | 0.15 | 0.13 | 0.13 | 0.11 | 0.09 | 0.08 | 0.09 | 0.10 | 0.10 | 0.11 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.15 | 1.03 | 0.70 | 0.90 | -0.29 | 1.03 | 0.70 |
| 2013 | 0.01 | -1.12 | -1.53 | -0.30 | -1.65 | -1.12 | -1.53 |
| 2014 | 0.07 | 2.50 | 2.07 | -0.32 | -1.59 | 2.50 | 2.07 |
| 2015 | 0.24 | 1.57 | 1.31 | 0.98 | 0.03 | 1.57 | 1.31 |
| 2016 | 0.16 | -1.25 | -1.49 | -1.91 | -2.91 | -1.25 | -1.49 |
| 2017 | 0.48 | 1.30 | 1.00 | 2.73 | 1.69 | 1.30 | 1.00 |
| 2018 | 0.39 | 1.54 | 1.27 | 0.82 | -0.26 | 1.54 | 1.27 |
| 2019 | 0.01 | -0.33 | -0.60 | -1.28 | -2.24 | -0.33 | -0.60 |
| 2020 | 0.04 | 1.41 | 1.26 | 1.05 | 0.47 | 1.41 | 1.26 |
| 2021 | 0.52 | 0.44 | 0.25 | 1.24 | 0.56 | 0.44 | 0.25 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.68

- Top 1% of name-days: -11% of the gross P&L (18% of the absolute contributions); top 10 names: 7%.
- Returns clipped at ±30%: gross Sharpe 0.71 (return a year 1.84% against 1.80%).
- Against the market: long side 1.80% a year (Sharpe 0.85), short side -0.02% (Sharpe -0.02; positive = its names lagged the market); long share 101%. Raw: long 9.68%, short -7.88%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 23% | 0.42% | 0.38 | 0.29 |
| mid | 58% | 1.04% | 0.74 | 0.34 |
| high | 19% | 0.34% | 0.24 | 0.36 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | -0.162% | -9.0% | 2258 |
| EXPI@2018-05-21 | EXPI | 0.065% | 3.6% | 287 |
| RCPT@2013-05-09 |  | 0.064% | 3.6% | 329 |
| GPS@2004-01-02 | GPS | -0.064% | -3.6% | 2517 |
| AMHC@2004-01-02 | TVTY | -0.063% | -3.5% | 2374 |
| VEEV@2013-10-16 | VEEV | 0.060% | 3.4% | 1596 |
| FLGT@2016-09-29 | FLGT | 0.058% | 3.2% | 354 |
| SGRY@2015-10-01 | SGRY | 0.057% | 3.2% | 460 |
| DXCM@2005-04-14 | DXCM | 0.056% | 3.1% | 2431 |
| HUBS@2014-10-09 | HUBS | 0.054% | 3.0% | 1548 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-01-27 | GME@2004-01-02 | GME | -0.00352 | 134.8% | -0.4752% | -2.6% |  |
| 2020-09-14 | IMMU@2004-01-02 | IMMU | 0.00427 | 98.0% | 0.4183% | 2.3% |  |
| 2014-09-15 | AVN@2004-01-02 | AVNR | 0.00399 | 85.3% | 0.3404% | 1.9% |  |
| 2021-01-26 | GME@2004-01-02 | GME | -0.00356 | 92.7% | -0.3298% | -1.8% |  |
| 2020-04-17 | SGRY@2015-10-01 | SGRY | 0.00686 | 47.5% | 0.3256% | 1.8% |  |
| 2014-06-10 | RCPT@2013-05-09 | RCPT | 0.00870 | 36.8% | 0.3202% | 1.8% |  |
| 2020-04-08 | SGRY@2015-10-01 | SGRY | 0.00769 | 39.1% | 0.3008% | 1.7% |  |
| 2020-11-06 | VTUS@2010-12-17 | ASMB | 0.00411 | -69.4% | -0.2849% | -1.6% |  |
| 2021-04-22 | OCGN@2019-09-30 | OCGN | -0.00660 | 42.9% | -0.2833% | -1.6% |  |
| 2021-02-24 | GME@2004-01-02 | GME | -0.00252 | 103.9% | -0.2622% | -1.5% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.48

- Top 1% of name-days: -12% of the gross P&L (22% of the absolute contributions); top 10 names: 20%.
- Returns clipped at ±30%: gross Sharpe 0.47 (return a year 1.69% against 1.74%).
- Against the market: long side 2.13% a year (Sharpe 0.61), short side -0.40% (Sharpe -0.14; positive = its names lagged the market); long share 123%. Raw: long 10.02%, short -8.27%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 72% | 1.26% | 0.61 | 0.28 |
| mid | 14% | 0.24% | 0.10 | 0.33 |
| high | 14% | 0.24% | 0.11 | 0.39 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| PRGS@2004-01-02 | PRGS | -0.278% | -16.0% | 750 |
| ADBE@2004-01-02 | ADBE | 0.224% | 12.9% | 789 |
| JBL@2004-01-02 | JBL | 0.195% | 11.2% | 549 |
| UNFI@2004-01-02 | UNFI | 0.183% | 10.5% | 395 |
| RHAT@2004-01-02 | RHT | 0.165% | 9.5% | 450 |
| CIEN@2004-01-02 | CIEN | -0.154% | -8.8% | 340 |
| ACIA@2016-05-13 | ACIA | 0.148% | 8.5% | 210 |
| AA@2016-11-01 | AA | 0.145% | 8.3% | 233 |
| RAD@2004-01-02 | RAD | -0.142% | -8.2% | 312 |
| CVM@2004-01-02 | CVM | -0.142% | -8.1% | 137 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-01-14 | ACIA@2016-05-13 | ACIA | 0.04713 | 31.5% | 1.4824% | 8.5% |  |
| 2020-09-14 | IMMU@2004-01-02 | IMMU | 0.01079 | 98.0% | 1.0570% | 6.1% |  |
| 2021-01-27 | CVM@2004-01-02 | CVM | -0.01319 | 72.5% | -0.9566% | -5.5% |  |
| 2019-07-10 | SGH@2017-05-24 | SGH | -0.03566 | 24.8% | -0.8849% | -5.1% |  |
| 2018-10-12 | SGH@2017-05-24 | SGH | 0.10439 | 8.2% | 0.8524% | 4.9% |  |
| 2019-10-10 | BBBY@2004-01-02 | BBBY | -0.03686 | 21.6% | -0.7954% | -4.6% |  |
| 2015-07-21 | UNFI@2004-01-02 | UNFI | -0.04170 | -16.8% | 0.6994% | 4.0% |  |
| 2021-10-07 | BBBY@2004-01-02 | BBBY | -0.08773 | 7.5% | -0.6571% | -3.8% |  |
| 2018-10-09 | SGH@2017-05-24 | SGH | 0.08055 | -8.1% | -0.6505% | -3.7% |  |
| 2017-10-19 | ADBE@2004-01-02 | ADBE | 0.05294 | 12.2% | 0.6481% | 3.7% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.19 | 0.27 | 0.19 |

## Trials

Trials in this window, every evaluation counted: **35,828**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
