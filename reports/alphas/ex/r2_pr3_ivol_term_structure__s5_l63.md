# r2_pr3_ivol_term_structure__s5_l63

Minus ln(iv_5 / iv_63 before it): a short volatility burst.

Family PX-R, catalogue idea PR3; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.19** |
| Sharpe, gross, unsmoothed | 0.13 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.18 / 0.14 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.18 / 0.28 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 20% / 15% / 89% |
| rank IC (1 session ahead), mean | 0.0017 |
| IC information ratio, annualised | 1.00 |
| IC t-stat (Newey-West, 10 lags) | 2.89 |
| years with positive IC | 80% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0017 / 2.89 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.44 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.19 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.52 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.52 |
| Sharpe, net, traded one session later | -0.51 |
| Sharpe, net of the cost model ($100M) | -1.49 |
| annual return, net of 5 bps | -0.87% |
| daily turnover | 7.5% |
| cost-model cost a year | 2.58% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.67% / -0.29% |
| beta to the equal-weighted market | -0.03 |
| universe coverage | 90% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.60.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.19 | 0.04 |
| best-gross half-life | 60 | 0 |
| Sharpe, gross, unsmoothed | 0.13 | 0.04 |
| residual Sharpe after momentum and reversal | 0.18 | -0.02 |
| Sharpe, gross, returns clipped at ±30% | 0.18 | 0.13 |
| rank IC x 100 | 0.17 | 0.07 |
| IC t-stat | 2.89 | 1.01 |
| P&L t-stat, gross, unsmoothed | 0.44 | 0.12 |
| Sharpe, gross, best-net half-life | 0.19 | -0.08 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.52 | -0.61 |
| best-net half-life | 60 | 60 |
| style R² | 0.19 | 0.40 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.19 | **0.18** | 0.05 | -0.02 | 0.02 |
| unsmoothed (h0) | 0.13 | 0.14 | 0.01 | -0.01 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.33 | -0.34 | -0.18 | 0.02 | 0.02 | -0.06 | 0.11 | 0.05 | 0.01 | 0.04 | -0.02 | -0.12 | 0.06 | -0.06 | -0.07 | 0.19 | -0.44 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -5.13 | 0.13 | -6.40% | 6.31% | 50.1% |
| 2 | -2.85 | 0.11 | -3.83% | 3.73% | 29.6% |
| 5 | -1.94 | 0.06 | -2.76% | 2.60% | 20.6% |
| 10 | -1.35 | 0.09 | -2.03% | 1.91% | 15.1% |
| 20 | -0.93 | 0.13 | -1.45% | 1.41% | 11.2% |
| 40 | -0.62 | 0.19 | -1.01% | 1.08% | 8.5% |
| 60 | -0.52 | 0.19 | -0.87% | 0.94% | 7.5% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.17 | 0.11 | 0.07 | 0.07 | 0.09 | 0.10 | 0.06 | 0.00 | 0.05 | 0.04 | -0.01 | 0.02 | 0.03 | 0.02 | 0.02 | 0.02 | -0.00 | 0.03 | 0.03 | 0.06 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.21 | 0.61 | -0.31 | 0.84 | -5.89 | 0.61 | -0.31 |
| 2013 | 0.53 | -0.74 | -1.82 | 0.99 | -6.91 | -0.74 | -1.82 |
| 2014 | 0.48 | 0.97 | 0.21 | 1.25 | -4.70 | 0.97 | 0.21 |
| 2015 | 0.12 | 2.41 | 1.75 | 0.55 | -4.89 | 2.41 | 1.75 |
| 2016 | 0.19 | -0.66 | -1.34 | -0.50 | -5.83 | -0.66 | -1.34 |
| 2017 | 0.37 | -0.32 | -1.24 | 0.85 | -5.08 | -0.32 | -1.24 |
| 2018 | -0.21 | 0.67 | -0.03 | -0.68 | -6.45 | 0.67 | -0.03 |
| 2019 | -0.20 | -0.93 | -1.70 | -1.04 | -6.88 | -0.93 | -1.70 |
| 2020 | 0.22 | -0.14 | -0.68 | 0.38 | -3.32 | -0.14 | -0.68 |
| 2021 | 0.02 | -0.16 | -0.78 | -0.66 | -4.68 | -0.16 | -0.78 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.19

- Top 1% of name-days: 20% of the gross P&L (15% of the absolute contributions); top 10 names: 89%.
- Returns clipped at ±30%: gross Sharpe 0.18 (return a year 0.29% against 0.32%).
- Against the market: long side 0.67% a year (Sharpe 0.60), short side -0.29% (Sharpe -0.27; positive = its names lagged the market); long share 175%. Raw: long 8.49%, short -8.16%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -117% | -0.38% | -0.38 | 0.34 |
| mid | 147% | 0.48% | 0.47 | 0.34 |
| high | 70% | 0.23% | 0.24 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| AMC@2013-12-18 | AMC | 0.094% | 29.0% | 1440 |
| RCPT@2013-05-09 |  | 0.045% | 14.0% | 286 |
| GPRO@2014-06-26 | GPRO | 0.043% | 13.2% | 1193 |
| NVCR@2015-10-02 | NVCR | -0.043% | -13.2% | 1062 |
| ACAD@2004-05-27 | ACAD | 0.041% | 12.6% | 2194 |
| TTD@2016-09-21 | TTD | 0.037% | 11.5% | 1019 |
| AMKR@2004-01-02 | AMKR | 0.037% | 11.3% | 1912 |
| ICPT@2012-10-11 | ICPT | -0.036% | -11.2% | 1963 |
| STRP@2013-08-01 |  | 0.036% | 11.1% | 514 |
| IMMU@2004-01-02 |  | 0.036% | 11.0% | 875 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-08-15 | PVTL@2018-04-20 | PVTL | 0.00393 | 68.7% | 0.2700% | 8.3% |  |
| 2015-10-16 | ZFGN@2014-06-19 | ZFGN | -0.00505 | -50.7% | 0.2561% | 7.9% |  |
| 2020-09-14 | IMMU@2004-01-02 | IMMU | 0.00246 | 98.0% | 0.2408% | 7.4% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00080 | 295.4% | -0.2356% | -7.3% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | 0.00230 | 95.2% | 0.2188% | 6.7% |  |
| 2021-11-29 | KRYS@2017-09-20 | KRYS | -0.00174 | 121.7% | -0.2120% | -6.5% |  |
| 2015-09-17 | AERI@2013-10-25 | AERI | 0.00306 | 67.1% | 0.2051% | 6.3% |  |
| 2021-04-26 | MVIS@2004-01-02 | MVIS | 0.00415 | 47.1% | 0.1955% | 6.0% |  |
| 2015-06-16 | AERI@2013-10-25 | AERI | 0.00371 | 50.0% | 0.1856% | 5.7% |  |
| 2020-09-08 | CRBP@2015-04-16 | CRBP | -0.00230 | -75.9% | 0.1746% | 5.4% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.13

- Top 1% of name-days: -537% of the gross P&L (12% of the absolute contributions); top 10 names: -136%.
- Returns clipped at ±30%: gross Sharpe 0.28 (return a year 0.33% against 0.16%).
- Against the market: long side 0.22% a year (Sharpe 0.31), short side -0.05% (Sharpe -0.06; positive = its names lagged the market); long share 132%. Raw: long 8.09%, short -7.93%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -67% | -0.11% | -0.14 | 0.33 |
| mid | 91% | 0.15% | 0.20 | 0.33 |
| high | 77% | 0.13% | 0.19 | 0.34 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| OSTK@2004-01-02 | OSTK | -0.032% | -19.3% | 2181 |
| SGMS@2004-01-02 | SGMS | -0.030% | -18.4% | 2517 |
| OMI@2004-01-02 | OMI | 0.030% | 18.2% | 2367 |
| MWK@2019-06-12 | ATER | -0.029% | -17.6% | 118 |
| CLB@2004-01-02 | CLB | -0.028% | -17.1% | 2517 |
| RUBI@2014-04-02 | MGNI | -0.028% | -16.8% | 893 |
| CIR@2004-01-02 | CIR | -0.028% | -16.8% | 2454 |
| FOLD@2007-05-31 | FOLD | -0.027% | -16.4% | 1732 |
| ADNT@2016-10-31 | ADNT | -0.026% | -16.0% | 997 |
| PLCE@2004-01-02 | PLCE | -0.026% | -15.9% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00104 | 295.4% | -0.3058% | -18.6% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | -0.00128 | 172.2% | -0.2203% | -13.4% |  |
| 2021-11-29 | KRYS@2017-09-20 | KRYS | -0.00129 | 121.7% | -0.1575% | -9.6% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | 0.00090 | 170.8% | 0.1531% | 9.3% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | -0.00085 | 168.1% | -0.1423% | -8.6% |  |
| 2020-04-06 | IMMU@2004-01-02 | IMMU | -0.00129 | 99.8% | -0.1291% | -7.8% |  |
| 2021-10-08 | CCXI@2012-02-08 | CCXI | -0.00133 | 96.0% | -0.1279% | -7.8% |  |
| 2021-01-27 | GME@2004-01-02 | GME | -0.00090 | 134.8% | -0.1219% | -7.4% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | 0.00083 | 146.0% | 0.1211% | 7.4% |  |
| 2019-01-24 | PCG@2004-01-02 | PCG | -0.00160 | 74.6% | -0.1193% | -7.2% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.23 | 0.08 | 0.18 |

## Trials

Trials in this window, every evaluation counted: **6,680**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
