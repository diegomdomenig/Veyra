# r2_pm33_hi52_recency__px

Recency of the 252-session price-only closing high (dividends removed), as of t-6.

Family PM, catalogue idea PM33; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=10)** | **0.43** |
| Sharpe, gross, unsmoothed | 0.39 |
| Sharpe, gross, after momentum and reversal (h=10 / h0) | 0.32 / 0.20 |
| Sharpe, gross, returns clipped at ±30% (h=10 / h0) | 0.42 / 0.39 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -34% / 12% / 16% |
| rank IC (1 session ahead), mean | 0.0070 |
| IC information ratio, annualised | 1.29 |
| IC t-stat (Newey-West, 10 lags) | 4.15 |
| years with positive IC | 90% |
| share of names scored exactly 0 (sparse above 50%) | 2% |
| event IC (scored names only), mean / t-stat | 0.0069 / 4.24 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.30 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.41 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.25 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.23 |
| Sharpe, net, traded one session later | 0.26 |
| Sharpe, net of the cost model ($100M) | 0.10 |
| annual return, net of 5 bps | 0.87% |
| daily turnover | 2.5% |
| cost-model cost a year | 0.84% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.86% / 0.58% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.89.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.43 | 0.25 |
| best-gross half-life | 10 | 60 |
| Sharpe, gross, unsmoothed | 0.39 | 0.21 |
| residual Sharpe after momentum and reversal | 0.32 | 0.46 |
| Sharpe, gross, returns clipped at ±30% | 0.42 | 0.29 |
| rank IC x 100 | 0.70 | 0.90 |
| IC t-stat | 4.15 | 4.16 |
| P&L t-stat, gross, unsmoothed | 1.30 | 0.67 |
| Sharpe, gross, best-net half-life | 0.41 | 0.25 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.25 | 0.13 |
| best-net half-life | 60 | 60 |
| style R² | 0.86 | 0.84 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=10) | 0.43 | **0.32** | 0.70 | -0.03 | 0.91 |
| unsmoothed (h0) | 0.39 | 0.20 | 0.66 | -0.04 | 0.87 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.01 | -0.12 | 0.13 | 0.01 | -0.04 | -0.03 | 0.89 | -0.03 | 0.42 | 0.18 | -0.38 | -0.37 | -0.26 | -0.27 | 0.28 | 0.86 | -0.26 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.01 | 0.39 | 0.02% | 0.97% | 7.7% |
| 2 | 0.14 | 0.41 | 0.45% | 0.61% | 4.8% |
| 5 | 0.20 | 0.43 | 0.65% | 0.49% | 3.9% |
| 10 | 0.23 | 0.43 | 0.77% | 0.42% | 3.3% |
| 20 | 0.23 | 0.41 | 0.78% | 0.37% | 2.9% |
| 40 | 0.22 | 0.39 | 0.77% | 0.33% | 2.6% |
| 60 | 0.25 | 0.41 | 0.87% | 0.32% | 2.5% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.70 | 0.70 | 0.69 | 0.70 | 0.71 | 0.72 | 0.73 | 0.75 | 0.75 | 0.73 | 0.73 | 0.75 | 0.75 | 0.75 | 0.76 | 0.76 | 0.75 | 0.74 | 0.74 | 0.73 |

## By year

Sharpe gross / net at the best-gross half-life (h=10), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.48 | 0.56 | 0.29 | 0.35 | -0.12 | 0.58 | 0.35 |
| 2013 | 0.64 | 0.44 | 0.10 | 0.77 | -0.10 | 0.51 | 0.27 |
| 2014 | 0.43 | 0.22 | -0.10 | 0.50 | -0.11 | 0.06 | -0.20 |
| 2015 | 1.76 | 1.65 | 1.47 | 1.58 | 1.28 | 1.59 | 1.44 |
| 2016 | -0.17 | -1.19 | -1.44 | -1.09 | -1.56 | -1.46 | -1.63 |
| 2017 | 0.61 | 0.83 | 0.58 | 0.54 | 0.04 | 1.28 | 1.09 |
| 2018 | 0.90 | 0.85 | 0.63 | 0.87 | 0.48 | 0.55 | 0.38 |
| 2019 | 0.38 | -0.20 | -0.38 | -0.25 | -0.59 | -0.35 | -0.49 |
| 2020 | 0.78 | 0.27 | 0.15 | 0.19 | -0.00 | 0.56 | 0.45 |
| 2021 | 1.17 | 1.00 | 0.80 | 0.82 | 0.39 | 0.74 | 0.60 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=10), gross Sharpe 0.43

- Top 1% of name-days: -34% of the gross P&L (12% of the absolute contributions); top 10 names: 16%.
- Returns clipped at ±30%: gross Sharpe 0.42 (return a year 1.39% against 1.44%).
- Against the market: long side 0.98% a year (Sharpe 0.51), short side 0.47% (Sharpe 0.30; positive = its names lagged the market); long share 68%. Raw: long 8.84%, short -7.40%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 15% | 0.22% | 0.20 | 0.34 |
| mid | 59% | 0.85% | 0.59 | 0.34 |
| high | 26% | 0.37% | 0.25 | 0.32 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| AXSM@2015-11-19 | AXSM | 0.037% | 2.6% | 695 |
| AEGR@2010-10-22 | AEGR | 0.032% | 2.2% | 817 |
| BLUE@2013-06-19 | BLUE | 0.028% | 1.9% | 1868 |
| OSTK@2004-01-02 | OSTK | 0.027% | 1.9% | 2181 |
| TGTX@2013-05-30 | TGTX | 0.027% | 1.9% | 1579 |
| TROX@2012-06-18 | TROX | 0.027% | 1.8% | 1658 |
| ARIA@2004-01-02 |  | 0.026% | 1.8% | 1257 |
| ACAD@2004-05-27 | ACAD | 0.025% | 1.8% | 2245 |
| VRX@2004-01-02 | BHC | -0.025% | -1.7% | 2517 |
| IMMU@2004-01-02 |  | 0.024% | 1.7% | 926 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00117 | 199.7% | 0.2332% | 1.6% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | 0.00092 | 172.2% | 0.1577% | 1.1% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00079 | 193.5% | -0.1521% | -1.1% |  |
| 2012-01-09 | INHX@2004-06-04 | INHX | 0.00098 | 140.1% | 0.1375% | 1.0% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00053 | 230.9% | -0.1234% | -0.9% |  |
| 2019-12-16 | AXSM@2015-11-19 | AXSM | 0.00161 | 70.5% | 0.1136% | 0.8% |  |
| 2020-09-14 | IMMU@2004-01-02 | IMMU | 0.00107 | 98.0% | 0.1051% | 0.7% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | -0.00080 | 130.0% | -0.1035% | -0.7% |  |
| 2020-12-09 | ITEK@2015-02-18 | RCKT | 0.00113 | 83.4% | 0.0939% | 0.7% |  |
| 2019-06-05 | IFRX@2017-11-08 | IFRX | 0.00097 | -91.8% | -0.0891% | -0.6% | yes |

### Book at the unsmoothed (h=0), gross Sharpe 0.39

- Top 1% of name-days: -44% of the gross P&L (12% of the absolute contributions); top 10 names: 13%.
- Returns clipped at ±30%: gross Sharpe 0.39 (return a year 1.22% against 1.24%).
- Against the market: long side 0.82% a year (Sharpe 0.43), short side 0.43% (Sharpe 0.28; positive = its names lagged the market); long share 66%. Raw: long 8.69%, short -7.44%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 16% | 0.20% | 0.19 | 0.34 |
| mid | 61% | 0.76% | 0.55 | 0.34 |
| high | 22% | 0.28% | 0.19 | 0.32 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| AXSM@2015-11-19 | AXSM | 0.035% | 2.8% | 695 |
| AEGR@2010-10-22 | AEGR | 0.029% | 2.3% | 817 |
| TWST@2018-10-31 | TWST | 0.027% | 2.1% | 464 |
| BLUE@2013-06-19 | BLUE | 0.026% | 2.1% | 1868 |
| ITCI@2014-01-31 | ITCI | -0.026% | -2.1% | 1595 |
| SODA@2010-11-03 |  | 0.025% | 2.0% | 1750 |
| TROX@2012-06-18 | TROX | 0.025% | 2.0% | 1658 |
| ATRO@2004-01-02 | ATRO | -0.024% | -1.9% | 1890 |
| CSIQ@2006-11-09 | CSIQ | 0.024% | 1.9% | 2142 |
| TUP@2004-01-02 | TUP | 0.023% | 1.9% | 2368 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00107 | 199.7% | 0.2142% | 1.7% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | 0.00095 | 172.2% | 0.1642% | 1.3% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00082 | 193.5% | -0.1579% | -1.3% |  |
| 2012-01-09 | INHX@2004-06-04 | INHX | 0.00092 | 140.1% | 0.1294% | 1.0% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | -0.00095 | 130.0% | -0.1233% | -1.0% |  |
| 2019-12-16 | AXSM@2015-11-19 | AXSM | 0.00164 | 70.5% | 0.1156% | 0.9% |  |
| 2017-08-30 | OTIC@2014-08-13 | OTIC | 0.00138 | -82.8% | -0.1141% | -0.9% | yes |
| 2017-03-20 | ESPR@2013-06-26 | ESPR | 0.00144 | 74.1% | 0.1065% | 0.9% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00046 | 230.9% | -0.1063% | -0.9% |  |
| 2020-09-14 | IMMU@2004-01-02 | IMMU | 0.00106 | 98.0% | 0.1041% | 0.8% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.62 | 0.62 | 0.89 |

## Trials

Trials in this window, every evaluation counted: **26,896**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
