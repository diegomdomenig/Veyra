# r2_ps31_ats_signed_move__1530_k1

Day t only: z(close t-1 -> 15:30) x clip(tsz of the 09:30-15:30 trade size against the same window on t-63 .. t-1, +-1.5).

Family PS, catalogue idea PS31; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=2)** | **0.93** |
| Sharpe, gross, unsmoothed | 0.92 |
| Sharpe, gross, after momentum and reversal (h=2 / h0) | 0.94 / 0.94 |
| Sharpe, gross, returns clipped at ±30% (h=2 / h0) | 0.79 / 0.85 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 102% / 13% / 17% |
| rank IC (1 session ahead), mean | 0.0005 |
| IC information ratio, annualised | 0.32 |
| IC t-stat (Newey-West, 10 lags) | 0.95 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0005 / 0.96 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.81 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.34 |
| Sharpe, net of 5 bps/side, best-net half-life | -1.08 |
| Sharpe, net of 5 bps/side, best-gross half-life | -6.64 |
| Sharpe, net, traded one session later | -1.22 |
| Sharpe, net of the cost model ($100M) | -3.63 |
| annual return, net of 5 bps | -1.89% |
| daily turnover | 17.6% |
| cost-model cost a year | 6.79% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.38% / 0.20% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 97% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.82.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.93 | 0.95 |
| best-gross half-life | 2 | 0 |
| Sharpe, gross, unsmoothed | 0.92 | 0.95 |
| residual Sharpe after momentum and reversal | 0.94 | 0.95 |
| Sharpe, gross, returns clipped at ±30% | 0.79 | 0.89 |
| rank IC x 100 | 0.05 | 0.05 |
| IC t-stat | 0.95 | 0.85 |
| P&L t-stat, gross, unsmoothed | 2.81 | 3.00 |
| Sharpe, gross, best-net half-life | 0.34 | 0.16 |
| Sharpe, net of 5 bps/side, best-net half-life | -1.08 | -0.71 |
| best-net half-life | 60 | 60 |
| style R² | 0.27 | 0.57 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=2) | 0.93 | **0.94** | 0.01 | -0.01 | 0.00 |
| unsmoothed (h0) | 0.92 | 0.94 | -0.01 | -0.00 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.07 | 0.07 | 0.39 | -0.05 | -0.06 | 0.25 | 0.28 | -0.11 | 0.10 | 0.03 | -0.17 | -0.08 | -0.23 | -0.10 | 0.20 | 0.27 | -1.41 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -13.18 | 0.92 | -15.72% | 16.56% | 131.4% |
| 2 | -6.64 | 0.93 | -8.95% | 9.96% | 79.0% |
| 5 | -4.33 | 0.78 | -5.95% | 6.77% | 53.7% |
| 10 | -3.07 | 0.64 | -4.27% | 4.91% | 39.0% |
| 20 | -2.09 | 0.50 | -3.07% | 3.55% | 28.1% |
| 40 | -1.37 | 0.39 | -2.23% | 2.61% | 20.7% |
| 60 | -1.08 | 0.34 | -1.89% | 2.22% | 17.6% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.05 | 0.01 | -0.07 | -0.03 | -0.05 | 0.02 | -0.02 | -0.02 | -0.01 | -0.06 | -0.00 | -0.03 | -0.01 | -0.01 | -0.04 | -0.05 | -0.03 | 0.04 | 0.04 | -0.01 |

## By year

Sharpe gross / net at the best-gross half-life (h=2), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.05 | 0.33 | -10.34 | 1.63 | -16.60 | -1.53 | -3.47 |
| 2013 | -0.14 | 0.78 | -9.33 | 0.01 | -18.03 | -0.40 | -2.30 |
| 2014 | -0.24 | -0.80 | -10.12 | -0.34 | -16.95 | -1.29 | -2.91 |
| 2015 | -0.09 | 0.47 | -7.93 | 0.22 | -15.28 | -0.39 | -1.90 |
| 2016 | -0.22 | 1.05 | -7.33 | -0.15 | -16.01 | 0.85 | -0.74 |
| 2017 | 0.28 | 2.93 | -7.81 | 2.22 | -16.33 | 1.49 | -0.24 |
| 2018 | 0.45 | 3.38 | -6.01 | 4.68 | -12.68 | 1.12 | -0.48 |
| 2019 | 0.07 | 0.26 | -9.05 | 0.98 | -16.02 | 0.26 | -1.47 |
| 2020 | -0.23 | 0.10 | -4.43 | -1.31 | -10.06 | 1.04 | 0.11 |
| 2021 | 0.55 | 1.85 | -3.51 | 2.93 | -7.49 | 1.02 | 0.04 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=2), gross Sharpe 0.93

- Top 1% of name-days: 102% of the gross P&L (13% of the absolute contributions); top 10 names: 17%.
- Returns clipped at ±30%: gross Sharpe 0.79 (return a year 0.99% against 1.26%).
- Against the market: long side 0.67% a year (Sharpe 0.72), short side 0.59% (Sharpe 0.84; positive = its names lagged the market); long share 53%. Raw: long 8.54%, short -7.28%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 60% | 0.75% | 0.90 | 0.34 |
| mid | 19% | 0.23% | 0.28 | 0.34 |
| high | 22% | 0.27% | 0.41 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | 0.043% | 3.4% | 2215 |
| TSLA@2010-06-29 | TSLA | 0.042% | 3.4% | 2517 |
| RETA@2016-05-26 | RETA | 0.039% | 3.1% | 803 |
| UNT@2004-01-02 | UNT | -0.037% | -3.0% | 1929 |
| WLL@2004-01-02 | WLL | 0.035% | 2.8% | 2063 |
| PBYI@2012-10-19 | PBYI | 0.034% | 2.7% | 1937 |
| ECYT@2011-02-04 |  | 0.032% | 2.5% | 913 |
| LCI@2004-01-02 | LCI | 0.031% | 2.4% | 1569 |
| GTT@2013-06-17 | GTT | 0.030% | 2.4% | 784 |
| AMHC@2004-01-02 | TVTY | -0.030% | -2.4% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-03-19 | PVAC@2016-12-28 | PVAC | 0.00207 | 146.0% | 0.3023% | 2.4% |  |
| 2020-03-19 | GES@2004-01-02 | GES | 0.00149 | 124.5% | 0.1849% | 1.5% |  |
| 2021-01-27 | GME@2004-01-02 | GME | 0.00130 | 134.8% | 0.1753% | 1.4% |  |
| 2020-03-19 | DSW@2005-06-29 | DBI | 0.00180 | 85.2% | 0.1533% | 1.2% |  |
| 2020-04-06 | IMMU@2004-01-02 | IMMU | -0.00150 | 99.8% | -0.1494% | -1.2% |  |
| 2015-01-20 | FXCM@2010-12-02 | FXCM | -0.00166 | -87.3% | 0.1447% | 1.2% | yes |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00049 | 295.4% | 0.1440% | 1.1% |  |
| 2021-07-26 | DNJR@2018-03-20 | BTBT | 0.00129 | 109.7% | 0.1418% | 1.1% |  |
| 2019-08-01 | TCB@2004-01-02 | TCF | -0.00136 | 92.6% | -0.1261% | -1.0% |  |
| 2013-07-15 | LEAP@2005-06-29 | LEAP | 0.00111 | 112.4% | 0.1251% | 1.0% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.92

- Top 1% of name-days: 69% of the gross P&L (12% of the absolute contributions); top 10 names: -1%.
- Returns clipped at ±30%: gross Sharpe 0.85 (return a year 0.95% against 1.09%).
- Against the market: long side 0.47% a year (Sharpe 0.60), short side 0.62% (Sharpe 0.89; positive = its names lagged the market); long share 43%. Raw: long 8.35%, short -7.26%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 75% | 0.82% | 1.08 | 0.34 |
| mid | 15% | 0.16% | 0.21 | 0.34 |
| high | 10% | 0.11% | 0.19 | 0.32 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| UIS@2004-01-02 | UIS | 0.036% | 3.2% | 2517 |
| CLB@2004-01-02 | CLB | -0.035% | -3.2% | 2517 |
| AMHC@2004-01-02 | TVTY | -0.031% | -2.9% | 2517 |
| OVAS@2013-04-30 | OVAS | -0.031% | -2.8% | 428 |
| VC@2011-01-10 | VC | -0.031% | -2.8% | 2481 |
| ECYT@2011-02-04 |  | 0.030% | 2.8% | 909 |
| LCI@2004-01-02 | LCI | 0.030% | 2.8% | 1569 |
| TSLA@2010-06-29 | TSLA | 0.029% | 2.6% | 2517 |
| UNT@2004-01-02 | UNT | -0.028% | -2.6% | 1929 |
| BZH@2004-01-02 | BZH | 0.026% | 2.4% | 2272 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-03-19 | PVAC@2016-12-28 | PVAC | 0.00128 | 146.0% | 0.1866% | 1.7% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00072 | 230.9% | -0.1651% | -1.5% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | 0.00093 | 151.2% | 0.1409% | 1.3% |  |
| 2020-03-19 | GES@2004-01-02 | GES | 0.00111 | 124.5% | 0.1387% | 1.3% |  |
| 2013-07-15 | LEAP@2005-06-29 | LEAP | 0.00101 | 112.4% | 0.1139% | 1.0% |  |
| 2016-06-29 | TSRO@2012-06-28 | TSRO | 0.00103 | 108.0% | 0.1109% | 1.0% |  |
| 2013-11-12 | VNDA@2006-04-12 | VNDA | -0.00110 | 95.9% | -0.1056% | -1.0% |  |
| 2021-07-26 | DNJR@2018-03-20 | BTBT | 0.00096 | 109.7% | 0.1048% | 1.0% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.00080 | 130.4% | 0.1038% | 0.9% |  |
| 2020-04-06 | IMMU@2004-01-02 | IMMU | -0.00100 | 99.8% | -0.1003% | -0.9% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.30 | -0.02 | -0.16 |

## Trials

Trials in this window, every evaluation counted: **29,010**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
