# r2_sh77_short_constraint_index__top10

SH77: a short-constraint index CI = mean of the available xz components (fd_42(0.05%) persistent fails; ln(fm_126 + 0.001%) fails level; 1(frun_42 >= 5) rebuilt threshold status; max(-M_21(a), 0) * 1(fd_42 > 0) shorting fell while fails present; a young-stock flag (< 252 sessions since the first bar); from 2018 ln(sir + 0.001)); raw = -CI; SEC fails files and FINRA short interest used from their known session; tail book: -1 for the top tenth of CI each day, 0 for the rest (rank: two groups).

Family SH, catalogue idea SH77; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.58** |
| Sharpe, gross, unsmoothed | 0.24 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.59 / 0.20 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.67 / 0.32 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -181% / 19% / -34% |
| rank IC (1 session ahead), mean | -0.0027 |
| IC information ratio, annualised | -0.45 |
| IC t-stat (Newey-West, 10 lags) | -1.52 |
| years with positive IC | 30% |
| share of names scored exactly 0 (sparse above 50%) | 90% |
| event IC (scored names only), mean / t-stat | -0.0224 / -7.50 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.69 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.58 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.36 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.36 |
| Sharpe, net, traded one session later | 0.34 |
| Sharpe, net of the cost model ($100M) | 0.03 |
| annual return, net of 5 bps | 1.11% |
| daily turnover | 3.3% |
| cost-model cost a year | 1.43% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.62% / 1.14% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 94% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.77.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.58 | 0.29 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | 0.24 | 0.13 |
| residual Sharpe after momentum and reversal | 0.59 | 0.44 |
| Sharpe, gross, returns clipped at ±30% | 0.67 | 0.41 |
| rank IC x 100 | -0.27 | 0.12 |
| IC t-stat | -1.52 | 1.06 |
| P&L t-stat, gross, unsmoothed | 0.69 | 0.36 |
| Sharpe, gross, best-net half-life | 0.58 | 0.29 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.36 | 0.19 |
| best-net half-life | 60 | 60 |
| style R² | 0.51 | 0.76 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.58 | **0.59** | -0.03 | -0.00 | 0.00 |
| unsmoothed (h0) | 0.24 | 0.20 | -0.01 | 0.05 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.05 | -0.01 | -0.40 | 0.02 | 0.13 | -0.61 | -0.05 | -0.05 | 0.05 | 0.15 | 0.04 | 0.12 | 0.26 | 0.09 | -0.14 | 0.51 | 0.37 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.40 | 0.24 | -1.09% | 1.51% | 12.0% |
| 2 | -0.17 | 0.26 | -0.47% | 0.94% | 7.5% |
| 5 | -0.05 | 0.29 | -0.14% | 0.73% | 5.8% |
| 10 | 0.09 | 0.38 | 0.27% | 0.60% | 4.8% |
| 20 | 0.25 | 0.50 | 0.75% | 0.50% | 4.0% |
| 40 | 0.33 | 0.56 | 1.03% | 0.44% | 3.5% |
| 60 | 0.36 | 0.58 | 1.11% | 0.42% | 3.3% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.27 | -0.26 | -0.31 | -0.29 | -0.28 | -0.31 | -0.33 | -0.29 | -0.27 | -0.28 | -0.29 | -0.29 | -0.28 | -0.31 | -0.31 | -0.34 | -0.32 | -0.34 | -0.32 | -0.33 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.24 | 1.60 | 1.33 | 1.79 | 0.91 | 1.60 | 1.33 |
| 2013 | -0.50 | -0.05 | -0.33 | -0.56 | -1.46 | -0.05 | -0.33 |
| 2014 | -0.40 | 2.89 | 2.61 | 2.67 | 1.72 | 2.89 | 2.61 |
| 2015 | -0.94 | 2.15 | 1.87 | 1.44 | 0.58 | 2.15 | 1.87 |
| 2016 | 0.41 | 1.79 | 1.54 | 1.36 | 0.57 | 1.79 | 1.54 |
| 2017 | -0.33 | 0.04 | -0.22 | -0.51 | -1.25 | 0.04 | -0.22 |
| 2018 | 0.01 | -0.35 | -0.64 | 0.54 | -0.22 | -0.35 | -0.64 |
| 2019 | -0.30 | 0.61 | 0.33 | 0.49 | -0.25 | 0.61 | 0.33 |
| 2020 | 0.06 | -1.79 | -1.97 | -2.27 | -2.72 | -1.79 | -1.97 |
| 2021 | -0.45 | 0.89 | 0.76 | 0.07 | -0.27 | 0.89 | 0.76 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.58

- Top 1% of name-days: -181% of the gross P&L (19% of the absolute contributions); top 10 names: -34%.
- Returns clipped at ±30%: gross Sharpe 0.67 (return a year 2.00% against 1.78%).
- Against the market: long side 0.62% a year (Sharpe 0.33), short side 1.14% (Sharpe 0.32; positive = its names lagged the market); long share 35%. Raw: long 8.48%, short -6.70%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 150% | 2.68% | 0.99 | 0.36 |
| mid | 6% | 0.11% | 0.06 | 0.35 |
| high | -56% | -1.00% | -0.58 | 0.29 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| TSLA@2010-06-29 | TSLA | -0.182% | -10.2% | 2517 |
| STRP@2013-08-01 |  | -0.108% | -6.1% | 565 |
| AVII@2004-01-02 | SRPT | -0.096% | -5.4% | 2328 |
| X@2004-01-02 | X | -0.086% | -4.8% | 2517 |
| GPRO@2014-06-26 | GPRO | 0.077% | 4.3% | 1244 |
| ESPR@2013-06-26 | ESPR | 0.075% | 4.2% | 1762 |
| SPWRA@2008-09-30 | SPWR | -0.073% | -4.1% | 2331 |
| Z@2011-07-20 | Z | -0.072% | -4.0% | 2391 |
| SZI@2004-05-12 | XPO | -0.071% | -4.0% | 2370 |
| TDOC@2015-07-01 | TDOC | -0.071% | -4.0% | 1342 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00336 | 171.6% | -0.5767% | -3.2% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | -0.00277 | 151.2% | -0.4184% | -2.4% |  |
| 2014-01-09 | ICPT@2012-10-11 | ICPT | 0.00143 | 281.1% | 0.4016% | 2.3% |  |
| 2019-08-05 | ALLK@2018-07-19 | ALLK | -0.00322 | 110.5% | -0.3560% | -2.0% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | -0.00207 | 168.1% | -0.3486% | -2.0% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | -0.00170 | 199.7% | -0.3401% | -1.9% |  |
| 2012-01-09 | INHX@2004-06-04 | INHX | 0.00209 | 140.1% | 0.2929% | 1.6% |  |
| 2020-03-19 | GES@2004-01-02 | GES | -0.00229 | 124.5% | -0.2853% | -1.6% |  |
| 2015-09-16 | ITCI@2014-01-31 | ITCI | -0.00327 | 86.9% | -0.2844% | -1.6% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | -0.00204 | 130.0% | -0.2651% | -1.5% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.24

- Top 1% of name-days: -689% of the gross P&L (19% of the absolute contributions); top 10 names: -125%.
- Returns clipped at ±30%: gross Sharpe 0.32 (return a year 0.83% against 0.67%).
- Against the market: long side 0.38% a year (Sharpe 0.18), short side 0.27% (Sharpe 0.08; positive = its names lagged the market); long share 59%. Raw: long 8.25%, short -7.58%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 317% | 2.12% | 0.87 | 0.34 |
| mid | -35% | -0.23% | -0.15 | 0.37 |
| high | -183% | -1.22% | -0.71 | 0.29 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| TSLA@2010-06-29 | TSLA | -0.134% | -20.0% | 2517 |
| AVII@2004-01-02 | SRPT | -0.091% | -13.6% | 2328 |
| ITCI@2014-01-31 | ITCI | -0.087% | -13.0% | 1595 |
| SPWRA@2008-09-30 | SPWR | -0.086% | -12.9% | 2331 |
| W@2014-10-02 | W | -0.083% | -12.4% | 1574 |
| STRP@2013-08-01 |  | -0.075% | -11.3% | 565 |
| X@2004-01-02 | X | -0.074% | -11.1% | 2517 |
| NTLA@2016-05-06 | NTLA | -0.074% | -11.1% | 1048 |
| NVAX@2004-01-02 | NVAX | -0.066% | -9.9% | 985 |
| TTD@2016-09-21 | TTD | -0.065% | -9.8% | 1070 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00245 | 193.5% | -0.4738% | -7.1% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00270 | 171.6% | -0.4625% | -6.9% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00121 | 295.4% | 0.3569% | 5.4% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | -0.00202 | 168.1% | -0.3392% | -5.1% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | -0.00208 | 151.2% | -0.3141% | -4.7% |  |
| 2020-03-19 | GES@2004-01-02 | GES | -0.00244 | 124.5% | -0.3038% | -4.6% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | -0.00232 | 130.0% | -0.3019% | -4.5% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | -0.00147 | 199.7% | -0.2929% | -4.4% |  |
| 2019-08-05 | ALLK@2018-07-19 | ALLK | -0.00237 | 110.5% | -0.2615% | -3.9% |  |
| 2014-01-09 | ICPT@2012-10-11 | ICPT | 0.00090 | 281.1% | 0.2523% | 3.8% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.15 | -0.12 | -0.28 |

## Trials

Trials in this window, every evaluation counted: **76,918**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
