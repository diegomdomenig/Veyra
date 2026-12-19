# r2_fc32_cash_confirmation__tr_h20

__tr held 20 sessions from the release.

Family FU-C, catalogue idea FC32; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=5)** | **0.46** |
| Sharpe, gross, unsmoothed | 0.44 |
| Sharpe, gross, after momentum and reversal (h=5 / h0) | 0.32 / 0.32 |
| Sharpe, gross, returns clipped at ±30% (h=5 / h0) | 0.49 / 0.45 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -96% / 21% / -1% |
| rank IC (1 session ahead), mean | 0.0039 |
| IC information ratio, annualised | 2.05 |
| IC t-stat (Newey-West, 10 lags) | 5.85 |
| years with positive IC | 90% |
| share of names scored exactly 0 (sparse above 50%) | 2% |
| event IC (scored names only), mean / t-stat | 0.0081 / 5.17 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.40 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.24 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.10 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.30 |
| Sharpe, net, traded one session later | -0.13 |
| Sharpe, net of the cost model ($100M) | -0.41 |
| annual return, net of 5 bps | -0.19% |
| daily turnover | 3.1% |
| cost-model cost a year | 0.98% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.86% / -0.41% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 99% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.91.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.46 | 0.49 |
| best-gross half-life | 5 | 0 |
| Sharpe, gross, unsmoothed | 0.44 | 0.49 |
| residual Sharpe after momentum and reversal | 0.32 | 0.55 |
| Sharpe, gross, returns clipped at ±30% | 0.49 | 0.50 |
| rank IC x 100 | 0.39 | 0.45 |
| IC t-stat | 5.85 | 5.96 |
| P&L t-stat, gross, unsmoothed | 1.40 | 1.56 |
| Sharpe, gross, best-net half-life | 0.24 | 0.10 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.10 | -0.16 |
| best-net half-life | 60 | 60 |
| style R² | 0.55 | 0.67 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=5) | 0.46 | **0.32** | 0.28 | -0.02 | 0.38 |
| unsmoothed (h0) | 0.44 | 0.32 | 0.26 | -0.00 | 0.14 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.09 | -0.22 | -0.01 | 0.02 | -0.01 | -0.07 | 0.63 | -0.01 | 0.18 | 0.22 | -0.24 | -0.27 | 0.01 | -0.14 | 0.33 | 0.55 | -0.57 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.79 | 0.44 | -2.51% | 3.65% | 28.9% |
| 2 | -0.59 | 0.32 | -1.59% | 2.19% | 17.4% |
| 5 | -0.30 | 0.46 | -0.62% | 1.32% | 10.5% |
| 10 | -0.21 | 0.38 | -0.37% | 0.81% | 6.4% |
| 20 | -0.18 | 0.27 | -0.32% | 0.56% | 4.4% |
| 40 | -0.13 | 0.23 | -0.25% | 0.43% | 3.4% |
| 60 | -0.10 | 0.24 | -0.19% | 0.39% | 3.1% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.39 | 0.30 | 0.29 | 0.30 | 0.25 | 0.27 | 0.27 | 0.30 | 0.28 | 0.25 | 0.27 | 0.25 | 0.24 | 0.26 | 0.26 | 0.23 | 0.24 | 0.25 | 0.27 | 0.23 |

## By year

Sharpe gross / net at the best-gross half-life (h=5), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.39 | 0.91 | -0.15 | 0.22 | -1.51 | 0.55 | 0.13 |
| 2013 | 0.55 | -0.87 | -2.05 | 1.16 | -0.47 | -0.90 | -1.46 |
| 2014 | 0.20 | 0.69 | -0.61 | 0.35 | -1.56 | 0.90 | 0.29 |
| 2015 | 0.89 | 2.11 | 1.24 | 2.47 | 1.03 | 1.54 | 1.20 |
| 2016 | 0.28 | -0.48 | -1.38 | 0.01 | -1.48 | -0.63 | -0.97 |
| 2017 | 0.93 | 1.93 | 0.96 | 2.04 | 0.72 | 0.95 | 0.57 |
| 2018 | 0.30 | 0.04 | -1.00 | -0.58 | -2.00 | -0.11 | -0.55 |
| 2019 | 0.26 | -0.10 | -1.00 | 0.46 | -0.68 | -0.96 | -1.36 |
| 2020 | -0.29 | -0.64 | -1.03 | -1.27 | -1.99 | -0.73 | -0.94 |
| 2021 | 0.42 | 2.16 | 1.52 | 1.25 | 0.15 | 2.30 | 2.00 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=5), gross Sharpe 0.46

- Top 1% of name-days: -96% of the gross P&L (21% of the absolute contributions); top 10 names: -1%.
- Returns clipped at ±30%: gross Sharpe 0.49 (return a year 0.97% against 0.95%).
- Against the market: long side 1.20% a year (Sharpe 0.69), short side -0.27% (Sharpe -0.15; positive = its names lagged the market); long share 129%. Raw: long 9.08%, short -8.13%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 50% | 0.47% | 0.43 | 0.31 |
| mid | -2% | -0.02% | -0.02 | 0.33 |
| high | 52% | 0.49% | 0.43 | 0.36 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| AVAV@2007-01-23 | AVAV | -0.089% | -9.4% | 2345 |
| RHAT@2004-01-02 |  | 0.075% | 8.0% | 1907 |
| FRED@2004-01-02 | FRED | 0.063% | 6.6% | 1052 |
| GME@2004-01-02 | GME | 0.063% | 6.6% | 2259 |
| FIZ@2004-01-02 | FIZZ | -0.061% | -6.5% | 1022 |
| PAY@2005-04-29 |  | -0.059% | -6.2% | 1635 |
| MU@2004-01-02 | MU | -0.057% | -6.0% | 2517 |
| AA@2016-11-01 | AA | 0.054% | 5.7% | 933 |
| SI@2019-11-07 | SI | 0.052% | 5.5% | 232 |
| ZS@2018-03-16 | ZS | -0.047% | -5.0% | 653 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-01-27 | CVM@2004-01-02 | CVM | -0.01064 | 72.5% | -0.7716% | -8.2% |  |
| 2020-01-21 | CVM@2004-01-02 | CVM | 0.02029 | 22.9% | 0.4652% | 4.9% |  |
| 2013-10-09 | MW@2004-01-02 | MW | -0.01603 | 27.8% | -0.4452% | -4.7% |  |
| 2019-10-10 | ADTN@2004-01-02 | ADTN | 0.01880 | -19.2% | -0.3618% | -3.8% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | -0.00232 | 151.2% | -0.3501% | -3.7% |  |
| 2020-01-13 | CVM@2004-01-02 | CVM | 0.01507 | 20.1% | 0.3022% | 3.2% |  |
| 2017-06-29 | FRED@2004-01-02 | FRED | -0.01315 | -22.8% | 0.2999% | 3.2% |  |
| 2018-01-25 | CAMP@2004-01-02 | CAMP | 0.02557 | 10.0% | 0.2550% | 2.7% |  |
| 2015-01-07 | AMBA@2012-10-10 | AMBA | 0.01757 | 13.5% | 0.2365% | 2.5% |  |
| 2020-04-27 | PVH@2004-01-02 | PVH | -0.01505 | 15.2% | -0.2285% | -2.4% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.44

- Top 1% of name-days: -49% of the gross P&L (23% of the absolute contributions); top 10 names: 1%.
- Returns clipped at ±30%: gross Sharpe 0.45 (return a year 1.41% against 1.39%).
- Against the market: long side 0.26% a year (Sharpe 0.09), short side 1.11% (Sharpe 0.39; positive = its names lagged the market); long share 19%. Raw: long 8.23%, short -6.84%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 63% | 0.88% | 0.44 | 0.30 |
| mid | 1% | 0.02% | 0.01 | 0.32 |
| high | 36% | 0.49% | 0.28 | 0.37 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| SFIX@2017-11-17 | SFIX | -0.244% | -17.6% | 251 |
| RHAT@2004-01-02 |  | 0.192% | 13.9% | 604 |
| JBL@2004-01-02 | JBL | 0.167% | 12.0% | 790 |
| ADXS@2013-10-17 | ADXS | 0.151% | 10.9% | 214 |
| URBN@2004-01-02 | URBN | -0.149% | -10.8% | 750 |
| LAKE@2004-01-02 | LAKE | 0.149% | 10.7% | 147 |
| MU@2004-01-02 | MU | -0.147% | -10.6% | 784 |
| MDB@2017-10-19 | MDB | -0.109% | -7.9% | 257 |
| REVG@2017-01-27 | REVG | -0.103% | -7.4% | 179 |
| TPNL@2018-08-10 | PAYS | 0.102% | 7.4% | 80 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-10-10 | ADTN@2004-01-02 | ADTN | 0.07879 | -19.2% | -1.5165% | -11.0% |  |
| 2020-01-13 | CVM@2004-01-02 | CVM | 0.05688 | 20.1% | 1.1404% | 8.2% |  |
| 2013-10-09 | MW@2004-01-02 | MW | -0.03114 | 27.8% | -0.8651% | -6.2% |  |
| 2021-01-14 | ACIA@2016-05-13 | ACIA | 0.02697 | 31.5% | 0.8484% | 6.1% |  |
| 2017-06-29 | FRED@2004-01-02 | FRED | -0.03654 | -22.8% | 0.8334% | 6.0% |  |
| 2017-06-26 | FRED@2004-01-02 | FRED | -0.03355 | 23.0% | -0.7725% | -5.6% |  |
| 2020-06-26 | BLI@2004-01-02 | BIG | 0.02641 | 27.1% | 0.7169% | 5.2% |  |
| 2020-04-06 | PVH@2004-01-02 | PVH | -0.02310 | 28.1% | -0.6499% | -4.7% |  |
| 2018-10-10 | PI@2016-07-21 | PI | -0.07181 | -8.8% | 0.6297% | 4.5% |  |
| 2020-07-08 | NNVC@2013-09-25 | NNVC | -0.02320 | 25.9% | -0.6000% | -4.3% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.30 | 0.26 | 0.58 |

## Trials

Trials in this window, every evaluation counted: **78,969**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
