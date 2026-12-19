# r2_fc32_cash_confirmation__tr_ctrl_h20

__tr_ctrl held 20 sessions from the release.

Family FU-C, catalogue idea FC32; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=5)** | **0.44** |
| Sharpe, gross, unsmoothed | 0.37 |
| Sharpe, gross, after momentum and reversal (h=5 / h0) | 0.29 / 0.25 |
| Sharpe, gross, returns clipped at ±30% (h=5 / h0) | 0.45 / 0.38 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -102% / 21% / -15% |
| rank IC (1 session ahead), mean | 0.0036 |
| IC information ratio, annualised | 1.90 |
| IC t-stat (Newey-West, 10 lags) | 5.40 |
| years with positive IC | 90% |
| share of names scored exactly 0 (sparse above 50%) | 2% |
| event IC (scored names only), mean / t-stat | 0.0074 / 4.69 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.18 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.18 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.16 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.34 |
| Sharpe, net, traded one session later | -0.19 |
| Sharpe, net of the cost model ($100M) | -0.47 |
| annual return, net of 5 bps | -0.30% |
| daily turnover | 3.1% |
| cost-model cost a year | 0.97% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.81% / -0.48% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 99% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.90.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.44 | 0.46 |
| best-gross half-life | 5 | 0 |
| Sharpe, gross, unsmoothed | 0.37 | 0.46 |
| residual Sharpe after momentum and reversal | 0.29 | 0.52 |
| Sharpe, gross, returns clipped at ±30% | 0.45 | 0.47 |
| rank IC x 100 | 0.36 | 0.45 |
| IC t-stat | 5.40 | 5.96 |
| P&L t-stat, gross, unsmoothed | 1.18 | 1.45 |
| Sharpe, gross, best-net half-life | 0.18 | 0.05 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.16 | -0.20 |
| best-net half-life | 60 | 60 |
| style R² | 0.54 | 0.67 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=5) | 0.44 | **0.29** | 0.27 | -0.02 | 0.37 |
| unsmoothed (h0) | 0.37 | 0.25 | 0.26 | -0.00 | 0.14 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.09 | -0.22 | -0.01 | 0.02 | -0.01 | -0.07 | 0.62 | -0.01 | 0.18 | 0.22 | -0.24 | -0.27 | 0.01 | -0.13 | 0.32 | 0.54 | -0.67 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.85 | 0.37 | -2.68% | 3.60% | 28.6% |
| 2 | -0.62 | 0.29 | -1.65% | 2.17% | 17.2% |
| 5 | -0.34 | 0.44 | -0.68% | 1.31% | 10.4% |
| 10 | -0.25 | 0.34 | -0.45% | 0.81% | 6.4% |
| 20 | -0.24 | 0.22 | -0.42% | 0.55% | 4.4% |
| 40 | -0.20 | 0.17 | -0.36% | 0.43% | 3.4% |
| 60 | -0.16 | 0.18 | -0.30% | 0.39% | 3.1% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.36 | 0.29 | 0.28 | 0.28 | 0.24 | 0.27 | 0.26 | 0.28 | 0.26 | 0.23 | 0.25 | 0.23 | 0.23 | 0.24 | 0.22 | 0.22 | 0.22 | 0.25 | 0.24 | 0.22 |

## By year

Sharpe gross / net at the best-gross half-life (h=5), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.35 | 0.79 | -0.28 | -0.01 | -1.71 | 0.50 | 0.07 |
| 2013 | 0.53 | -0.98 | -2.19 | 1.29 | -0.41 | -1.15 | -1.72 |
| 2014 | 0.22 | 0.58 | -0.75 | 0.02 | -1.88 | 0.76 | 0.13 |
| 2015 | 0.86 | 2.11 | 1.22 | 2.56 | 1.10 | 1.55 | 1.20 |
| 2016 | 0.27 | -0.55 | -1.47 | -0.13 | -1.62 | -0.65 | -0.99 |
| 2017 | 0.89 | 2.12 | 1.13 | 2.10 | 0.79 | 0.92 | 0.53 |
| 2018 | 0.20 | -0.30 | -1.35 | -0.85 | -2.29 | -0.53 | -0.98 |
| 2019 | 0.19 | 0.02 | -0.88 | 0.41 | -0.74 | -0.90 | -1.31 |
| 2020 | -0.32 | -0.60 | -1.00 | -1.23 | -1.95 | -0.61 | -0.82 |
| 2021 | 0.45 | 2.10 | 1.46 | 1.11 | 0.02 | 2.11 | 1.80 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=5), gross Sharpe 0.44

- Top 1% of name-days: -102% of the gross P&L (21% of the absolute contributions); top 10 names: -15%.
- Returns clipped at ±30%: gross Sharpe 0.45 (return a year 0.89% against 0.88%).
- Against the market: long side 1.21% a year (Sharpe 0.70), short side -0.35% (Sharpe -0.20; positive = its names lagged the market); long share 140%. Raw: long 9.09%, short -8.21%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 52% | 0.46% | 0.42 | 0.31 |
| mid | -2% | -0.02% | -0.02 | 0.33 |
| high | 50% | 0.44% | 0.40 | 0.36 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| AVAV@2007-01-23 | AVAV | -0.113% | -12.8% | 2345 |
| RHAT@2004-01-02 |  | 0.085% | 9.6% | 1907 |
| GME@2004-01-02 | GME | 0.072% | 8.2% | 2259 |
| PAY@2005-04-29 |  | -0.065% | -7.4% | 1635 |
| FRED@2004-01-02 | FRED | 0.063% | 7.2% | 1052 |
| MU@2004-01-02 | MU | -0.062% | -7.0% | 2517 |
| NVAX@2004-01-02 | NVAX | -0.057% | -6.5% | 900 |
| SFIX@2017-11-17 | SFIX | -0.056% | -6.3% | 770 |
| SI@2019-11-07 | SI | 0.054% | 6.1% | 232 |
| FIZ@2004-01-02 | FIZZ | -0.054% | -6.1% | 1022 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-01-27 | CVM@2004-01-02 | CVM | -0.01048 | 72.5% | -0.7602% | -8.6% |  |
| 2020-01-21 | CVM@2004-01-02 | CVM | 0.02023 | 22.9% | 0.4638% | 5.3% |  |
| 2013-10-09 | MW@2004-01-02 | MW | -0.01448 | 27.8% | -0.4022% | -4.6% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | -0.00244 | 151.2% | -0.3684% | -4.2% |  |
| 2019-10-10 | ADTN@2004-01-02 | ADTN | 0.01854 | -19.2% | -0.3569% | -4.0% |  |
| 2020-01-13 | CVM@2004-01-02 | CVM | 0.01485 | 20.1% | 0.2979% | 3.4% |  |
| 2017-06-29 | FRED@2004-01-02 | FRED | -0.01237 | -22.8% | 0.2821% | 3.2% |  |
| 2021-01-13 | GME@2004-01-02 | GME | 0.00438 | 57.4% | 0.2512% | 2.8% |  |
| 2015-01-07 | AMBA@2012-10-10 | AMBA | 0.01788 | 13.5% | 0.2407% | 2.7% |  |
| 2019-08-01 | TCB@2004-01-02 | TCF | 0.00246 | 92.6% | 0.2281% | 2.6% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.37

- Top 1% of name-days: -52% of the gross P&L (23% of the absolute contributions); top 10 names: -3%.
- Returns clipped at ±30%: gross Sharpe 0.38 (return a year 1.18% against 1.17%).
- Against the market: long side 0.17% a year (Sharpe 0.06), short side 0.97% (Sharpe 0.35; positive = its names lagged the market); long share 15%. Raw: long 8.14%, short -6.98%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 66% | 0.77% | 0.39 | 0.30 |
| mid | 6% | 0.07% | 0.04 | 0.32 |
| high | 28% | 0.32% | 0.18 | 0.37 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| SFIX@2017-11-17 | SFIX | -0.261% | -22.4% | 251 |
| RHAT@2004-01-02 |  | 0.203% | 17.5% | 604 |
| MU@2004-01-02 | MU | -0.177% | -15.2% | 784 |
| JBL@2004-01-02 | JBL | 0.160% | 13.7% | 790 |
| URBN@2004-01-02 | URBN | -0.151% | -13.0% | 750 |
| ADXS@2013-10-17 | ADXS | 0.148% | 12.7% | 214 |
| LAKE@2004-01-02 | LAKE | 0.145% | 12.4% | 147 |
| WGO@2004-01-02 | WGO | 0.129% | 11.0% | 639 |
| MDB@2017-10-19 | MDB | -0.114% | -9.8% | 257 |
| ADTN@2004-01-02 | ADTN | -0.110% | -9.5% | 799 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-10-10 | ADTN@2004-01-02 | ADTN | 0.07658 | -19.2% | -1.4741% | -12.7% |  |
| 2020-01-13 | CVM@2004-01-02 | CVM | 0.05869 | 20.1% | 1.1768% | 10.1% |  |
| 2021-01-14 | ACIA@2016-05-13 | ACIA | 0.03056 | 31.5% | 0.9612% | 8.3% |  |
| 2017-06-29 | FRED@2004-01-02 | FRED | -0.03335 | -22.8% | 0.7607% | 6.5% |  |
| 2020-06-26 | BLI@2004-01-02 | BIG | 0.02719 | 27.1% | 0.7383% | 6.3% |  |
| 2017-06-26 | FRED@2004-01-02 | FRED | -0.03145 | 23.0% | -0.7242% | -6.2% |  |
| 2013-10-09 | MW@2004-01-02 | MW | -0.02512 | 27.8% | -0.6978% | -6.0% |  |
| 2020-04-06 | PVH@2004-01-02 | PVH | -0.02289 | 28.1% | -0.6442% | -5.5% |  |
| 2020-07-08 | NNVC@2013-09-25 | NNVC | -0.02291 | 25.9% | -0.5926% | -5.1% |  |
| 2018-10-10 | PI@2016-07-21 | PI | -0.06576 | -8.8% | 0.5766% | 5.0% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.26 | 0.26 | 0.53 |

## Trials

Trials in this window, every evaluation counted: **79,025**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
