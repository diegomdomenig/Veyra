# r2_pr58_liq_shock__xpr

LIQU after removing the 21-session return and sum of |r| (a shock in volume).

Family PX-R, catalogue idea PR58; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=10)** | **0.58** |
| Sharpe, gross, unsmoothed | 0.49 |
| Sharpe, gross, after momentum and reversal (h=10 / h0) | 0.54 / 0.19 |
| Sharpe, gross, returns clipped at ±30% (h=10 / h0) | 0.54 / 0.46 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -8% / 12% / 20% |
| rank IC (1 session ahead), mean | 0.0036 |
| IC information ratio, annualised | 0.87 |
| IC t-stat (Newey-West, 10 lags) | 2.70 |
| years with positive IC | 80% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0036 / 2.70 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.44 |
| best-net smoothing half-life (sessions) | 20 |
| Sharpe, gross, best-net half-life | 0.57 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.33 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.28 |
| Sharpe, net, traded one session later | 0.34 |
| Sharpe, net of the cost model ($100M) | 0.08 |
| annual return, net of 5 bps | 1.03% |
| daily turnover | 4.0% |
| cost-model cost a year | 1.27% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.85% / 0.98% |
| beta to the equal-weighted market | -0.03 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.95.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.58 | 0.64 |
| best-gross half-life | 10 | 10 |
| Sharpe, gross, unsmoothed | 0.49 | 0.54 |
| residual Sharpe after momentum and reversal | 0.54 | 0.84 |
| Sharpe, gross, returns clipped at ±30% | 0.54 | 0.59 |
| rank IC x 100 | 0.36 | 0.31 |
| IC t-stat | 2.70 | 2.28 |
| P&L t-stat, gross, unsmoothed | 1.44 | 1.64 |
| Sharpe, gross, best-net half-life | 0.57 | 0.61 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.33 | 0.40 |
| best-net half-life | 20 | 20 |
| style R² | 0.80 | 0.80 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=10) | 0.58 | **0.54** | 0.57 | -0.02 | 0.76 |
| unsmoothed (h0) | 0.49 | 0.19 | 0.51 | 0.07 | 0.68 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.16 | -0.21 | 0.21 | 0.01 | -0.06 | 0.13 | 0.81 | 0.02 | 0.30 | 0.28 | -0.34 | -0.35 | -0.30 | -0.28 | 0.27 | 0.80 | 0.25 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.33 | 0.49 | -0.95% | 2.10% | 16.6% |
| 2 | 0.06 | 0.53 | 0.17% | 1.07% | 8.5% |
| 5 | 0.18 | 0.55 | 0.52% | 0.80% | 6.3% |
| 10 | 0.28 | 0.58 | 0.83% | 0.64% | 5.0% |
| 20 | 0.33 | 0.57 | 1.03% | 0.51% | 4.0% |
| 40 | 0.32 | 0.52 | 1.07% | 0.42% | 3.3% |
| 60 | 0.31 | 0.50 | 1.10% | 0.39% | 3.1% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.36 | 0.39 | 0.39 | 0.42 | 0.42 | 0.40 | 0.39 | 0.43 | 0.45 | 0.45 | 0.46 | 0.46 | 0.46 | 0.46 | 0.48 | 0.49 | 0.50 | 0.50 | 0.50 | 0.50 |

## By year

Sharpe gross / net at the best-gross half-life (h=10), unsmoothed (h0) and at the best-net half-life (h=20).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.20 | -0.26 | -0.64 | -0.25 | -1.25 | -0.12 | -0.42 |
| 2013 | 0.10 | -0.18 | -0.73 | -0.31 | -1.96 | 0.13 | -0.29 |
| 2014 | 0.58 | 0.73 | 0.15 | 1.12 | -0.51 | 0.63 | 0.17 |
| 2015 | 0.95 | 1.35 | 1.08 | 1.06 | 0.28 | 1.38 | 1.16 |
| 2016 | -0.40 | -1.22 | -1.55 | -1.26 | -2.20 | -1.35 | -1.61 |
| 2017 | 0.27 | 1.39 | 0.97 | 1.33 | 0.09 | 1.39 | 1.05 |
| 2018 | 0.31 | 0.70 | 0.33 | 0.44 | -0.70 | 0.73 | 0.44 |
| 2019 | -0.30 | -0.52 | -0.77 | -0.80 | -1.51 | -0.42 | -0.62 |
| 2020 | 1.06 | 1.24 | 1.08 | 1.30 | 0.85 | 1.19 | 1.05 |
| 2021 | 0.86 | 2.45 | 2.05 | 2.06 | 0.92 | 2.09 | 1.77 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=10), gross Sharpe 0.58

- Top 1% of name-days: -8% of the gross P&L (12% of the absolute contributions); top 10 names: 20%.
- Returns clipped at ±30%: gross Sharpe 0.54 (return a year 1.60% against 1.71%).
- Against the market: long side 0.74% a year (Sharpe 0.44), short side 1.02% (Sharpe 0.64; positive = its names lagged the market); long share 42%. Raw: long 8.57%, short -6.86%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -14% | -0.24% | -0.15 | 0.35 |
| mid | 49% | 0.84% | 0.58 | 0.34 |
| high | 65% | 1.11% | 1.03 | 0.31 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | 0.047% | 2.7% | 2285 |
| STRP@2013-08-01 |  | 0.043% | 2.5% | 565 |
| TSLA@2010-06-29 | TSLA | 0.037% | 2.2% | 2517 |
| TGTX@2013-05-30 | TGTX | 0.034% | 2.0% | 1579 |
| AXSM@2015-11-19 | AXSM | 0.033% | 1.9% | 695 |
| TDOC@2015-07-01 | TDOC | 0.030% | 1.7% | 1342 |
| CVNA@2017-04-28 | CVNA | 0.030% | 1.7% | 903 |
| COUP@2016-10-06 | COUP | 0.029% | 1.7% | 1070 |
| OMI@2004-01-02 | OMI | 0.028% | 1.7% | 2367 |
| MAXR@2017-10-10 | MAXR | 0.028% | 1.6% | 756 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00098 | 199.7% | 0.1964% | 1.1% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | -0.00110 | 168.1% | -0.1857% | -1.1% |  |
| 2012-01-09 | INHX@2004-06-04 | INHX | 0.00117 | 140.1% | 0.1634% | 1.0% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | 0.00106 | 151.2% | 0.1605% | 0.9% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | 0.00071 | 193.5% | 0.1381% | 0.8% |  |
| 2019-02-25 | ONCE@2015-01-30 | ONCE | -0.00109 | 120.1% | -0.1312% | -0.8% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | 0.00075 | 172.2% | 0.1290% | 0.8% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | 0.00129 | 95.2% | 0.1232% | 0.7% |  |
| 2019-08-05 | ALLK@2018-07-19 | ALLK | 0.00107 | 110.5% | 0.1178% | 0.7% |  |
| 2019-12-09 | ARQL@2004-01-02 | ARQL | 0.00108 | 103.9% | 0.1119% | 0.7% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.49

- Top 1% of name-days: -8% of the gross P&L (12% of the absolute contributions); top 10 names: 5%.
- Returns clipped at ±30%: gross Sharpe 0.46 (return a year 1.30% against 1.40%).
- Against the market: long side 0.27% a year (Sharpe 0.18), short side 1.16% (Sharpe 0.68; positive = its names lagged the market); long share 19%. Raw: long 8.12%, short -6.73%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -14% | -0.20% | -0.13 | 0.35 |
| mid | 50% | 0.70% | 0.54 | 0.34 |
| high | 64% | 0.89% | 0.86 | 0.32 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | 0.047% | 3.3% | 2285 |
| STRP@2013-08-01 |  | 0.031% | 2.2% | 565 |
| MAXR@2017-10-10 | MAXR | 0.030% | 2.2% | 756 |
| CLB@2004-01-02 | CLB | -0.028% | -2.0% | 2517 |
| RDUS@2014-06-06 | RDUS | -0.028% | -2.0% | 1660 |
| MDRX@2004-01-02 | MDRX | -0.028% | -2.0% | 2517 |
| AMC@2013-12-18 | AMC | 0.026% | 1.9% | 1491 |
| NKTR@2004-01-02 | NKTR | -0.026% | -1.8% | 2517 |
| TSLA@2010-06-29 | TSLA | 0.025% | 1.8% | 2517 |
| COUP@2016-10-06 | COUP | 0.025% | 1.8% | 1070 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00103 | 171.6% | -0.1766% | -1.3% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00083 | 199.7% | 0.1648% | 1.2% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | 0.00084 | 193.5% | 0.1623% | 1.2% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | -0.00093 | 168.1% | -0.1555% | -1.1% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | 0.00102 | 151.2% | 0.1542% | 1.1% |  |
| 2012-01-09 | INHX@2004-06-04 | INHX | 0.00094 | 140.1% | 0.1312% | 0.9% |  |
| 2021-11-29 | KRYS@2017-09-20 | KRYS | 0.00102 | 121.7% | 0.1239% | 0.9% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | 0.00071 | 172.2% | 0.1224% | 0.9% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | 0.00123 | 95.2% | 0.1170% | 0.8% |  |
| 2019-12-03 | BOLD@2016-07-20 | BOLD | -0.00107 | 106.0% | -0.1134% | -0.8% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.34 | 0.24 | 0.51 |

## Trials

Trials in this window, every evaluation counted: **36,388**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
