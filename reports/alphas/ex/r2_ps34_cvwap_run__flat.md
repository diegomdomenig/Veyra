# r2_ps34_cvwap_run__flat

Minus the plain sum of c over the 5 newest full days (no decay weights).

Family PS, catalogue idea PS34; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=2)** | **1.19** |
| Sharpe, gross, unsmoothed | 1.18 |
| Sharpe, gross, after momentum and reversal (h=2 / h0) | 0.94 / 0.92 |
| Sharpe, gross, returns clipped at ±30% (h=2 / h0) | 1.22 / 1.22 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 62% / 12% / -1% |
| rank IC (1 session ahead), mean | 0.0006 |
| IC information ratio, annualised | 0.19 |
| IC t-stat (Newey-West, 10 lags) | 0.54 |
| years with positive IC | 60% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0006 / 0.54 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.91 |
| best-net smoothing half-life (sessions) | 10 |
| Sharpe, gross, best-net half-life | 0.92 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.07 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.67 |
| Sharpe, net, traded one session later | -0.26 |
| Sharpe, net of the cost model ($100M) | -1.38 |
| annual return, net of 5 bps | -0.16% |
| daily turnover | 16.1% |
| cost-model cost a year | 5.07% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.35% / 0.79% |
| beta to the equal-weighted market | 0.03 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.89.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.19 | 1.01 |
| best-gross half-life | 2 | 2 |
| Sharpe, gross, unsmoothed | 1.18 | 0.95 |
| residual Sharpe after momentum and reversal | 0.94 | 0.79 |
| Sharpe, gross, returns clipped at ±30% | 1.22 | 1.03 |
| rank IC x 100 | 0.06 | 0.14 |
| IC t-stat | 0.54 | 0.96 |
| P&L t-stat, gross, unsmoothed | 2.91 | 2.50 |
| Sharpe, gross, best-net half-life | 0.92 | 0.73 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.07 | 0.06 |
| best-net half-life | 10 | 10 |
| style R² | 0.45 | 0.50 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=2) | 1.19 | **0.94** | -0.02 | 0.46 | 0.57 |
| unsmoothed (h0) | 1.18 | 0.92 | -0.01 | 0.48 | 0.60 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.27 | 0.27 | 0.04 | -0.10 | 0.05 | 0.29 | -0.21 | -0.54 | -0.09 | -0.19 | 0.12 | 0.23 | 0.18 | 0.17 | -0.02 | 0.45 | -0.97 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -2.07 | 1.18 | -4.76% | 7.24% | 57.4% |
| 2 | -0.67 | 1.19 | -1.51% | 3.95% | 31.4% |
| 5 | -0.23 | 1.10 | -0.53% | 2.77% | 22.0% |
| 10 | -0.07 | 0.92 | -0.16% | 2.03% | 16.1% |
| 20 | -0.07 | 0.64 | -0.17% | 1.47% | 11.7% |
| 40 | -0.15 | 0.36 | -0.38% | 1.08% | 8.5% |
| 60 | -0.18 | 0.25 | -0.50% | 0.91% | 7.2% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.06 | 0.14 | 0.07 | 0.01 | -0.02 | -0.06 | -0.07 | 0.06 | 0.07 | 0.11 | 0.18 | 0.10 | 0.05 | 0.04 | 0.00 | -0.06 | -0.18 | -0.17 | -0.22 | -0.22 |

## By year

Sharpe gross / net at the best-gross half-life (h=2), unsmoothed (h0) and at the best-net half-life (h=10).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.09 | 0.59 | -2.47 | 1.33 | -4.04 | 1.44 | -0.09 |
| 2013 | 0.27 | 1.75 | -2.01 | 2.64 | -3.96 | 0.64 | -1.25 |
| 2014 | -0.08 | 1.22 | -1.16 | 0.09 | -4.20 | 0.53 | -0.77 |
| 2015 | 0.20 | 1.23 | -0.92 | 1.74 | -2.22 | -0.02 | -1.08 |
| 2016 | -0.27 | 0.37 | -2.11 | 0.42 | -3.67 | 0.29 | -1.02 |
| 2017 | 0.24 | 1.01 | -1.75 | 1.29 | -3.76 | 0.57 | -0.77 |
| 2018 | -0.12 | -0.13 | -3.09 | 0.23 | -4.89 | -0.24 | -1.55 |
| 2019 | -0.34 | 0.99 | -1.52 | -0.38 | -5.20 | 2.03 | 0.87 |
| 2020 | 0.50 | 1.89 | 0.99 | 2.38 | 0.87 | 1.33 | 0.82 |
| 2021 | 0.09 | 2.55 | 0.93 | 1.71 | -1.18 | 2.30 | 1.40 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=2), gross Sharpe 1.19

- Top 1% of name-days: 62% of the gross P&L (12% of the absolute contributions); top 10 names: -1%.
- Returns clipped at ±30%: gross Sharpe 1.22 (return a year 2.68% against 2.70%).
- Against the market: long side 1.66% a year (Sharpe 1.31), short side 1.04% (Sharpe 0.93; positive = its names lagged the market); long share 62%. Raw: long 9.53%, short -6.84%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 26% | 0.69% | 0.62 | 0.34 |
| mid | 44% | 1.18% | 1.11 | 0.34 |
| high | 31% | 0.82% | 0.79 | 0.32 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| AVII@2004-01-02 | SRPT | -0.043% | -1.6% | 2328 |
| PBYI@2012-10-19 | PBYI | -0.038% | -1.4% | 1951 |
| CZR@2012-02-08 |  | -0.036% | -1.3% | 1823 |
| AXSM@2015-11-19 | AXSM | -0.035% | -1.3% | 695 |
| WRLD@2004-01-02 | WRLD | 0.035% | 1.3% | 2517 |
| SIG@2004-11-16 | SIG | 0.030% | 1.1% | 2517 |
| TGI@2004-01-02 | TGI | 0.029% | 1.1% | 2517 |
| PCR@2004-01-02 | TPC | 0.029% | 1.1% | 2517 |
| ONCE@2015-01-30 |  | -0.029% | -1.1% | 982 |
| SPWRA@2008-09-30 | SPWR | 0.027% | 1.0% | 2331 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00132 | 171.6% | 0.2266% | 0.8% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | -0.00108 | 199.7% | -0.2164% | -0.8% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | 0.00110 | 170.8% | 0.1876% | 0.7% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00063 | 295.4% | -0.1870% | -0.7% |  |
| 2021-07-26 | DNJR@2018-03-20 | BTBT | 0.00143 | 109.7% | 0.1565% | 0.6% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | 0.00089 | 168.1% | 0.1501% | 0.6% |  |
| 2019-02-25 | ONCE@2015-01-30 | ONCE | -0.00124 | 120.1% | -0.1490% | -0.6% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00063 | 230.9% | 0.1448% | 0.5% |  |
| 2016-12-20 | FRED@2004-01-02 | FRED | -0.00173 | 81.1% | -0.1401% | -0.5% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | -0.00143 | 95.2% | -0.1360% | -0.5% |  |

### Book at the unsmoothed (h=0), gross Sharpe 1.18

- Top 1% of name-days: 61% of the gross P&L (12% of the absolute contributions); top 10 names: 3%.
- Returns clipped at ±30%: gross Sharpe 1.22 (return a year 2.72% against 2.72%).
- Against the market: long side 1.65% a year (Sharpe 1.28), short side 1.08% (Sharpe 0.94; positive = its names lagged the market); long share 61%. Raw: long 9.53%, short -6.81%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 31% | 0.84% | 0.76 | 0.34 |
| mid | 45% | 1.23% | 1.13 | 0.34 |
| high | 24% | 0.65% | 0.65 | 0.32 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| CZR@2012-02-08 |  | -0.039% | -1.4% | 1819 |
| PBYI@2012-10-19 | PBYI | -0.037% | -1.4% | 1951 |
| AVII@2004-01-02 | SRPT | -0.036% | -1.3% | 2327 |
| PCR@2004-01-02 | TPC | 0.035% | 1.3% | 2517 |
| WATT@2014-03-28 | WATT | 0.027% | 1.0% | 669 |
| HOLI@2008-08-01 | HOLI | 0.026% | 0.9% | 2390 |
| BAS@2005-12-09 | BAS | 0.025% | 0.9% | 1383 |
| WRLD@2004-01-02 | WRLD | 0.025% | 0.9% | 2517 |
| ECPG@2004-01-02 | ECPG | 0.025% | 0.9% | 2517 |
| ITMN@2004-01-02 |  | 0.024% | 0.9% | 690 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00089 | 281.1% | -0.2499% | -0.9% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00092 | 230.9% | 0.2128% | 0.8% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | -0.00099 | 199.7% | -0.1971% | -0.7% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00063 | 295.4% | -0.1857% | -0.7% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00099 | 171.6% | 0.1706% | 0.6% |  |
| 2021-07-26 | DNJR@2018-03-20 | BTBT | 0.00137 | 109.7% | 0.1506% | 0.6% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | -0.00155 | 95.2% | -0.1480% | -0.5% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | 0.00085 | 170.8% | 0.1450% | 0.5% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | -0.00105 | 130.4% | -0.1372% | -0.5% |  |
| 2021-01-29 | GME@2004-01-02 | GME | -0.00199 | 67.9% | -0.1353% | -0.5% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.15 | 0.19 | 0.12 |

## Trials

Trials in this window, every evaluation counted: **82,007**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
