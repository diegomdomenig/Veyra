# r2_pm33_hi52_recency__lh

Recency of the 252-session intraday high (logp + ln(high/close)), as of t-6.

Family PM, catalogue idea PM33; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=10)** | **0.39** |
| Sharpe, gross, unsmoothed | 0.36 |
| Sharpe, gross, after momentum and reversal (h=10 / h0) | 0.22 / 0.12 |
| Sharpe, gross, returns clipped at ±30% (h=10 / h0) | 0.38 / 0.35 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -33% / 12% / 18% |
| rank IC (1 session ahead), mean | 0.0069 |
| IC information ratio, annualised | 1.29 |
| IC t-stat (Newey-West, 10 lags) | 4.08 |
| years with positive IC | 90% |
| share of names scored exactly 0 (sparse above 50%) | 2% |
| event IC (scored names only), mean / t-stat | 0.0067 / 4.08 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.18 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.37 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.21 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.19 |
| Sharpe, net, traded one session later | 0.22 |
| Sharpe, net of the cost model ($100M) | 0.06 |
| annual return, net of 5 bps | 0.73% |
| daily turnover | 2.5% |
| cost-model cost a year | 0.85% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.83% / 0.46% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.88.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.39 | 0.22 |
| best-gross half-life | 10 | 10 |
| Sharpe, gross, unsmoothed | 0.36 | 0.18 |
| residual Sharpe after momentum and reversal | 0.22 | 0.42 |
| Sharpe, gross, returns clipped at ±30% | 0.38 | 0.24 |
| rank IC x 100 | 0.69 | 0.92 |
| IC t-stat | 4.08 | 4.13 |
| P&L t-stat, gross, unsmoothed | 1.18 | 0.58 |
| Sharpe, gross, best-net half-life | 0.37 | 0.22 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.21 | 0.10 |
| best-net half-life | 60 | 60 |
| style R² | 0.86 | 0.85 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=10) | 0.39 | **0.22** | 0.70 | -0.03 | 0.91 |
| unsmoothed (h0) | 0.36 | 0.12 | 0.65 | -0.04 | 0.87 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.00 | -0.12 | 0.13 | 0.01 | -0.03 | -0.03 | 0.89 | -0.02 | 0.41 | 0.18 | -0.36 | -0.37 | -0.26 | -0.27 | 0.28 | 0.86 | -0.32 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.03 | 0.36 | -0.10% | 0.99% | 7.8% |
| 2 | 0.10 | 0.37 | 0.30% | 0.62% | 4.9% |
| 5 | 0.15 | 0.38 | 0.50% | 0.50% | 4.0% |
| 10 | 0.19 | 0.39 | 0.63% | 0.43% | 3.4% |
| 20 | 0.19 | 0.38 | 0.66% | 0.37% | 3.0% |
| 40 | 0.18 | 0.35 | 0.64% | 0.34% | 2.7% |
| 60 | 0.21 | 0.37 | 0.73% | 0.32% | 2.5% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.69 | 0.69 | 0.68 | 0.68 | 0.70 | 0.71 | 0.72 | 0.72 | 0.72 | 0.72 | 0.73 | 0.74 | 0.73 | 0.73 | 0.74 | 0.74 | 0.74 | 0.73 | 0.73 | 0.73 |

## By year

Sharpe gross / net at the best-gross half-life (h=10), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.53 | 0.60 | 0.32 | 0.40 | -0.07 | 0.60 | 0.37 |
| 2013 | 0.58 | 0.15 | -0.20 | 0.51 | -0.41 | 0.29 | 0.04 |
| 2014 | 0.45 | 0.16 | -0.17 | 0.36 | -0.27 | 0.03 | -0.23 |
| 2015 | 1.78 | 1.71 | 1.53 | 1.68 | 1.37 | 1.61 | 1.46 |
| 2016 | -0.13 | -1.11 | -1.35 | -1.01 | -1.49 | -1.37 | -1.55 |
| 2017 | 0.55 | 0.77 | 0.52 | 0.52 | 0.02 | 1.18 | 0.99 |
| 2018 | 0.87 | 0.80 | 0.58 | 0.84 | 0.46 | 0.53 | 0.36 |
| 2019 | 0.30 | -0.33 | -0.51 | -0.40 | -0.74 | -0.35 | -0.50 |
| 2020 | 0.84 | 0.21 | 0.08 | 0.20 | -0.00 | 0.43 | 0.31 |
| 2021 | 1.14 | 1.01 | 0.81 | 0.69 | 0.26 | 0.74 | 0.59 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=10), gross Sharpe 0.39

- Top 1% of name-days: -33% of the gross P&L (12% of the absolute contributions); top 10 names: 18%.
- Returns clipped at ±30%: gross Sharpe 0.38 (return a year 1.26% against 1.31%).
- Against the market: long side 0.95% a year (Sharpe 0.50), short side 0.37% (Sharpe 0.23; positive = its names lagged the market); long share 72%. Raw: long 8.81%, short -7.50%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 10% | 0.13% | 0.12 | 0.34 |
| mid | 63% | 0.83% | 0.57 | 0.34 |
| high | 26% | 0.35% | 0.23 | 0.32 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| AXSM@2015-11-19 | AXSM | 0.038% | 2.9% | 695 |
| BLUE@2013-06-19 | BLUE | 0.031% | 2.3% | 1868 |
| AEGR@2010-10-22 | AEGR | 0.031% | 2.3% | 817 |
| OSTK@2004-01-02 | OSTK | 0.030% | 2.3% | 2181 |
| GPAC@2015-10-29 | PRPL | 0.028% | 2.1% | 442 |
| ARIA@2004-01-02 |  | 0.027% | 2.1% | 1257 |
| TROX@2012-06-18 | TROX | 0.027% | 2.0% | 1658 |
| TGTX@2013-05-30 | TGTX | 0.026% | 2.0% | 1579 |
| IMMU@2004-01-02 |  | 0.026% | 2.0% | 926 |
| MGNX@2013-10-10 | MGNX | -0.026% | -2.0% | 1742 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00090 | 199.7% | 0.1803% | 1.4% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | 0.00103 | 172.2% | 0.1777% | 1.4% |  |
| 2012-01-09 | INHX@2004-06-04 | INHX | 0.00104 | 140.1% | 0.1454% | 1.1% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00072 | 193.5% | -0.1394% | -1.1% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00055 | 230.9% | -0.1261% | -1.0% |  |
| 2019-12-16 | AXSM@2015-11-19 | AXSM | 0.00165 | 70.5% | 0.1165% | 0.9% |  |
| 2020-09-14 | IMMU@2004-01-02 | IMMU | 0.00114 | 98.0% | 0.1113% | 0.9% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | -0.00080 | 130.0% | -0.1034% | -0.8% |  |
| 2020-03-19 | GES@2004-01-02 | GES | 0.00077 | 124.5% | 0.0952% | 0.7% |  |
| 2019-06-05 | IFRX@2017-11-08 | IFRX | 0.00101 | -91.8% | -0.0924% | -0.7% | yes |

### Book at the unsmoothed (h=0), gross Sharpe 0.36

- Top 1% of name-days: -46% of the gross P&L (12% of the absolute contributions); top 10 names: 20%.
- Returns clipped at ±30%: gross Sharpe 0.35 (return a year 1.10% against 1.13%).
- Against the market: long side 0.76% a year (Sharpe 0.40), short side 0.38% (Sharpe 0.25; positive = its names lagged the market); long share 67%. Raw: long 8.63%, short -7.49%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 14% | 0.16% | 0.14 | 0.34 |
| mid | 62% | 0.70% | 0.51 | 0.34 |
| high | 24% | 0.27% | 0.19 | 0.32 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| AXSM@2015-11-19 | AXSM | 0.037% | 3.2% | 695 |
| OSTK@2004-01-02 | OSTK | 0.033% | 2.9% | 2181 |
| AEGR@2010-10-22 | AEGR | 0.028% | 2.5% | 817 |
| GPAC@2015-10-29 | PRPL | 0.027% | 2.4% | 442 |
| BLUE@2013-06-19 | BLUE | 0.027% | 2.4% | 1868 |
| TROX@2012-06-18 | TROX | 0.026% | 2.3% | 1658 |
| IMMU@2004-01-02 |  | 0.025% | 2.2% | 926 |
| CCw@2015-06-19 | CC | 0.024% | 2.1% | 1385 |
| FLGT@2016-09-29 | FLGT | 0.024% | 2.1% | 442 |
| VRX@2004-01-02 | BHC | -0.023% | -2.1% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | 0.00107 | 172.2% | 0.1837% | 1.6% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00082 | 199.7% | 0.1641% | 1.5% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00081 | 193.5% | -0.1562% | -1.4% |  |
| 2012-01-09 | INHX@2004-06-04 | INHX | 0.00097 | 140.1% | 0.1359% | 1.2% |  |
| 2017-08-30 | OTIC@2014-08-13 | OTIC | 0.00146 | -82.8% | -0.1209% | -1.1% | yes |
| 2019-12-16 | AXSM@2015-11-19 | AXSM | 0.00168 | 70.5% | 0.1187% | 1.1% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | -0.00089 | 130.0% | -0.1153% | -1.0% |  |
| 2020-09-14 | IMMU@2004-01-02 | IMMU | 0.00118 | 98.0% | 0.1151% | 1.0% |  |
| 2017-03-20 | ESPR@2013-06-26 | ESPR | 0.00151 | 74.1% | 0.1120% | 1.0% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00045 | 230.9% | -0.1031% | -0.9% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.60 | 0.61 | 0.91 |

## Trials

Trials in this window, every evaluation counted: **26,812**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
