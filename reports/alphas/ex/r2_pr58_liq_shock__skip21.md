# r2_pr58_liq_shock__skip21

LIQU as of 21 sessions earlier (skips the first month after the shock).

Family PX-R, catalogue idea PR58; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=10)** | **0.59** |
| Sharpe, gross, unsmoothed | 0.52 |
| Sharpe, gross, after momentum and reversal (h=10 / h0) | 0.68 / 0.51 |
| Sharpe, gross, returns clipped at ±30% (h=10 / h0) | 0.55 / 0.49 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -5% / 12% / 18% |
| rank IC (1 session ahead), mean | 0.0052 |
| IC information ratio, annualised | 1.24 |
| IC t-stat (Newey-West, 10 lags) | 3.85 |
| years with positive IC | 90% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0052 / 3.85 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.63 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.52 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.35 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.31 |
| Sharpe, net, traded one session later | 0.36 |
| Sharpe, net of the cost model ($100M) | 0.16 |
| annual return, net of 5 bps | 1.27% |
| daily turnover | 3.1% |
| cost-model cost a year | 1.07% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.26% / 0.69% |
| beta to the equal-weighted market | -0.02 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.89.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.59 | 0.50 |
| best-gross half-life | 10 | 10 |
| Sharpe, gross, unsmoothed | 0.52 | 0.41 |
| residual Sharpe after momentum and reversal | 0.68 | 0.97 |
| Sharpe, gross, returns clipped at ±30% | 0.55 | 0.49 |
| rank IC x 100 | 0.52 | 0.65 |
| IC t-stat | 3.85 | 3.81 |
| P&L t-stat, gross, unsmoothed | 1.63 | 1.32 |
| Sharpe, gross, best-net half-life | 0.52 | 0.47 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.35 | 0.30 |
| best-net half-life | 60 | 20 |
| style R² | 0.83 | 0.80 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=10) | 0.59 | **0.68** | 0.62 | -0.04 | 0.82 |
| unsmoothed (h0) | 0.52 | 0.51 | 0.54 | -0.05 | 0.76 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.08 | -0.16 | 0.26 | -0.00 | -0.04 | 0.12 | 0.85 | -0.01 | 0.41 | 0.16 | -0.38 | -0.40 | -0.33 | -0.32 | 0.32 | 0.83 | 0.26 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.32 | 0.52 | -0.89% | 2.09% | 16.6% |
| 2 | 0.09 | 0.55 | 0.25% | 1.05% | 8.4% |
| 5 | 0.23 | 0.59 | 0.69% | 0.79% | 6.3% |
| 10 | 0.31 | 0.59 | 0.97% | 0.63% | 5.0% |
| 20 | 0.34 | 0.57 | 1.13% | 0.50% | 4.0% |
| 40 | 0.34 | 0.53 | 1.21% | 0.42% | 3.3% |
| 60 | 0.35 | 0.52 | 1.27% | 0.39% | 3.1% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.52 | 0.51 | 0.51 | 0.52 | 0.51 | 0.54 | 0.53 | 0.54 | 0.54 | 0.56 | 0.55 | 0.58 | 0.56 | 0.58 | 0.59 | 0.59 | 0.60 | 0.61 | 0.62 | 0.62 |

## By year

Sharpe gross / net at the best-gross half-life (h=10), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.36 | 0.27 | -0.11 | -0.37 | -1.42 | 0.47 | 0.23 |
| 2013 | 0.36 | 0.69 | 0.15 | 0.36 | -1.32 | 0.89 | 0.59 |
| 2014 | 0.38 | 0.27 | -0.33 | 0.70 | -1.07 | 0.62 | 0.29 |
| 2015 | 1.23 | 1.39 | 1.14 | 1.31 | 0.56 | 1.40 | 1.24 |
| 2016 | -0.21 | -1.36 | -1.68 | -1.10 | -2.02 | -1.50 | -1.68 |
| 2017 | 0.52 | 1.45 | 1.01 | 1.12 | -0.23 | 1.48 | 1.22 |
| 2018 | 0.57 | 1.28 | 0.92 | 1.20 | 0.06 | 0.43 | 0.22 |
| 2019 | 0.05 | -0.38 | -0.62 | -0.51 | -1.22 | 0.00 | -0.15 |
| 2020 | 0.97 | 0.91 | 0.75 | 0.98 | 0.57 | 0.91 | 0.81 |
| 2021 | 0.96 | 1.92 | 1.58 | 1.84 | 0.77 | 1.02 | 0.82 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=10), gross Sharpe 0.59

- Top 1% of name-days: -5% of the gross P&L (12% of the absolute contributions); top 10 names: 18%.
- Returns clipped at ±30%: gross Sharpe 0.55 (return a year 1.71% against 1.85%).
- Against the market: long side 1.22% a year (Sharpe 0.67), short side 0.68% (Sharpe 0.46; positive = its names lagged the market); long share 64%. Raw: long 9.05%, short -7.20%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -21% | -0.38% | -0.25 | 0.35 |
| mid | 59% | 1.10% | 0.74 | 0.34 |
| high | 61% | 1.13% | 0.98 | 0.31 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| STRP@2013-08-01 |  | 0.058% | 3.1% | 565 |
| PENN@2004-01-02 | PENN | 0.047% | 2.5% | 2517 |
| GME@2004-01-02 | GME | 0.042% | 2.3% | 2285 |
| TSLA@2010-06-29 | TSLA | 0.041% | 2.2% | 2517 |
| CVNA@2017-04-28 | CVNA | 0.038% | 2.1% | 903 |
| AXSM@2015-11-19 | AXSM | 0.036% | 2.0% | 695 |
| TDOC@2015-07-01 | TDOC | 0.033% | 1.8% | 1342 |
| TGTX@2013-05-30 | TGTX | 0.033% | 1.8% | 1579 |
| CHGG@2013-11-13 | CHGG | 0.030% | 1.6% | 1133 |
| MGNX@2013-10-10 | MGNX | -0.030% | -1.6% | 1742 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00157 | 199.7% | 0.3135% | 1.7% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | 0.00152 | 151.2% | 0.2301% | 1.2% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | -0.00145 | 130.0% | -0.1891% | -1.0% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | 0.00097 | 193.5% | 0.1882% | 1.0% |  |
| 2012-01-09 | INHX@2004-06-04 | INHX | 0.00119 | 140.1% | 0.1671% | 0.9% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00072 | 230.9% | -0.1661% | -0.9% |  |
| 2021-06-02 | KOSS@2004-01-02 | KOSS | 0.00237 | 68.6% | 0.1629% | 0.9% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | 0.00143 | 95.2% | 0.1360% | 0.7% |  |
| 2019-08-05 | ALLK@2018-07-19 | ALLK | 0.00115 | 110.5% | 0.1271% | 0.7% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00085 | 145.0% | 0.1229% | 0.7% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.52

- Top 1% of name-days: -22% of the gross P&L (12% of the absolute contributions); top 10 names: 21%.
- Returns clipped at ±30%: gross Sharpe 0.49 (return a year 1.36% against 1.45%).
- Against the market: long side 0.86% a year (Sharpe 0.54), short side 0.64% (Sharpe 0.47; positive = its names lagged the market); long share 57%. Raw: long 8.70%, short -7.24%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -19% | -0.27% | -0.19 | 0.34 |
| mid | 53% | 0.77% | 0.55 | 0.34 |
| high | 66% | 0.95% | 0.93 | 0.32 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| STRP@2013-08-01 |  | 0.049% | 3.4% | 565 |
| GME@2004-01-02 | GME | 0.036% | 2.5% | 2285 |
| PENN@2004-01-02 | PENN | 0.033% | 2.2% | 2517 |
| TSLA@2010-06-29 | TSLA | 0.030% | 2.1% | 2517 |
| CVNA@2017-04-28 | CVNA | 0.029% | 2.0% | 903 |
| AXSM@2015-11-19 | AXSM | 0.027% | 1.9% | 695 |
| TGTX@2013-05-30 | TGTX | 0.026% | 1.8% | 1579 |
| ENPH@2012-03-30 | ENPH | 0.026% | 1.8% | 989 |
| CD@2004-01-02 | CAR | 0.026% | 1.8% | 2517 |
| TDOC@2015-07-01 | TDOC | 0.026% | 1.8% | 1342 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00128 | 199.7% | 0.2548% | 1.8% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | 0.00132 | 151.2% | 0.2003% | 1.4% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00078 | 230.9% | -0.1800% | -1.2% |  |
| 2012-01-09 | INHX@2004-06-04 | INHX | 0.00101 | 140.1% | 0.1418% | 1.0% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00081 | 171.6% | -0.1383% | -1.0% |  |
| 2021-06-02 | KOSS@2004-01-02 | KOSS | 0.00200 | 68.6% | 0.1371% | 0.9% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | -0.00104 | 130.0% | -0.1355% | -0.9% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | -0.00073 | 168.1% | -0.1223% | -0.8% |  |
| 2019-02-25 | ONCE@2015-01-30 | ONCE | -0.00097 | 120.1% | -0.1167% | -0.8% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00039 | 295.4% | 0.1159% | 0.8% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.37 | 0.49 | 0.65 |

## Trials

Trials in this window, every evaluation counted: **36,948**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
