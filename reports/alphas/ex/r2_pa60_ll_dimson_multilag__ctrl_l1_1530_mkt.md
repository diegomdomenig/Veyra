# r2_pa60_ll_dimson_multilag__ctrl_l1_1530_mkt

Control: the 15:30 lag-1 term (industry + cluster), market + style.

Family PX-A, catalogue idea PA60; neutralisation: market+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=2)** | **0.93** |
| Sharpe, gross, unsmoothed | 0.90 |
| Sharpe, gross, after momentum and reversal (h=2 / h0) | 1.05 / 0.99 |
| Sharpe, gross, returns clipped at ±30% (h=2 / h0) | 1.02 / 0.92 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 45% / 13% / 2% |
| rank IC (1 session ahead), mean | 0.0026 |
| IC information ratio, annualised | 0.82 |
| IC t-stat (Newey-West, 10 lags) | 2.60 |
| years with positive IC | 70% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0026 / 2.60 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.98 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | -0.13 |
| Sharpe, net of 5 bps/side, best-net half-life | -1.25 |
| Sharpe, net of 5 bps/side, best-gross half-life | -4.25 |
| Sharpe, net, traded one session later | -1.44 |
| Sharpe, net of the cost model ($100M) | -3.18 |
| annual return, net of 5 bps | -2.65% |
| daily turnover | 16.9% |
| cost-model cost a year | 6.17% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.78% / -1.06% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 86% |

## Two neutralisations

Headline: **market+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: market. Correlation of their daily gross P&L: 0.93.

| metric | **market+style** (headline) | market |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.93 | 0.95 |
| best-gross half-life | 2 | 0 |
| Sharpe, gross, unsmoothed | 0.90 | 0.95 |
| residual Sharpe after momentum and reversal | 1.05 | 1.02 |
| Sharpe, gross, returns clipped at ±30% | 1.02 | 1.00 |
| rank IC x 100 | 0.26 | 0.32 |
| IC t-stat | 2.60 | 2.88 |
| P&L t-stat, gross, unsmoothed | 2.98 | 3.18 |
| Sharpe, gross, best-net half-life | -0.13 | -0.24 |
| Sharpe, net of 5 bps/side, best-net half-life | -1.25 | -1.28 |
| best-net half-life | 60 | 60 |
| style R² | 0.03 | 0.02 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (market+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=2) | 0.93 | **1.05** | -0.02 | -0.05 | 0.02 |
| unsmoothed (h0) | 0.90 | 0.99 | -0.03 | -0.03 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.04 | -0.05 | -0.03 | 0.02 | -0.02 | -0.08 | 0.07 | 0.09 | -0.00 | 0.01 | -0.03 | -0.04 | -0.03 | 0.03 | 0.01 | 0.03 | -1.13 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -7.84 | 0.90 | -14.55% | 15.95% | 126.6% |
| 2 | -4.25 | 0.93 | -8.58% | 10.21% | 81.0% |
| 5 | -2.79 | 0.69 | -5.76% | 6.93% | 55.0% |
| 10 | -2.11 | 0.39 | -4.43% | 5.00% | 39.7% |
| 20 | -1.67 | 0.13 | -3.52% | 3.54% | 28.1% |
| 40 | -1.39 | -0.07 | -2.93% | 2.54% | 20.2% |
| 60 | -1.25 | -0.13 | -2.65% | 2.13% | 16.9% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.26 | 0.15 | 0.05 | 0.07 | -0.03 | 0.02 | -0.00 | -0.00 | 0.01 | -0.03 | -0.02 | 0.06 | 0.07 | 0.08 | -0.04 | 0.13 | 0.09 | -0.06 | 0.07 | -0.24 |

## By year

Sharpe gross / net at the best-gross half-life (h=2), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.43 | 1.17 | -5.86 | 1.39 | -10.63 | 1.28 | -0.08 |
| 2013 | -0.22 | 0.04 | -7.39 | -0.43 | -14.19 | 2.76 | 0.99 |
| 2014 | 0.65 | 0.94 | -6.40 | 1.50 | -11.38 | -2.74 | -3.85 |
| 2015 | 0.02 | 0.75 | -5.43 | 0.72 | -9.32 | -0.31 | -1.47 |
| 2016 | 0.34 | 0.55 | -3.71 | 0.55 | -7.93 | -0.40 | -1.43 |
| 2017 | -0.07 | 0.19 | -6.55 | -0.40 | -11.39 | 0.60 | -0.61 |
| 2018 | 0.66 | 2.18 | -4.96 | 2.35 | -8.84 | 0.53 | -1.05 |
| 2019 | -0.11 | 0.26 | -6.22 | -0.49 | -12.42 | 1.61 | 0.39 |
| 2020 | 0.49 | 1.86 | -0.90 | 1.66 | -2.66 | -0.82 | -1.54 |
| 2021 | 0.40 | 1.04 | -4.48 | 1.58 | -7.85 | -1.57 | -2.68 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=2), gross Sharpe 0.93

- Top 1% of name-days: 45% of the gross P&L (13% of the absolute contributions); top 10 names: 2%.
- Returns clipped at ±30%: gross Sharpe 1.02 (return a year 1.99% against 1.88%).
- Against the market: long side 1.35% a year (Sharpe 1.03), short side 0.52% (Sharpe 0.40; positive = its names lagged the market); long share 72%. Raw: long 9.23%, short -7.35%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 54% | 1.03% | 1.05 | 0.33 |
| mid | 28% | 0.52% | 0.54 | 0.33 |
| high | 18% | 0.34% | 0.37 | 0.35 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| PBYI@2012-10-19 | PBYI | -0.043% | -2.3% | 1731 |
| OFG@2004-01-02 | OFG | 0.028% | 1.5% | 2483 |
| ARVN@2018-09-27 | ARVN | 0.028% | 1.5% | 339 |
| PCG@2004-01-02 | PCG | -0.028% | -1.5% | 2445 |
| AMBC@2013-05-01 | AMBC | 0.028% | 1.5% | 1799 |
| EBIX@2004-01-02 | EBIX | -0.027% | -1.4% | 2500 |
| LE@2014-04-07 | LE | 0.026% | 1.4% | 1564 |
| CCXI@2012-02-08 | CCXI | -0.026% | -1.4% | 348 |
| VPRT@2005-09-30 | CMPR | 0.026% | 1.4% | 2500 |
| MTG@2004-01-02 | MTG | 0.025% | 1.4% | 2049 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00128 | 295.4% | -0.3794% | -2.0% |  |
| 2016-04-18 | CVT@2013-08-09 | CVT | 0.00266 | 65.4% | 0.1739% | 0.9% |  |
| 2020-12-14 | ARVN@2018-09-27 | ARVN | 0.00180 | 95.1% | 0.1710% | 0.9% |  |
| 2021-10-08 | CCXI@2012-02-08 | CCXI | -0.00177 | 96.0% | -0.1701% | -0.9% |  |
| 2021-11-18 | DRNA@2014-01-30 | DRNA | -0.00198 | 78.7% | -0.1562% | -0.8% |  |
| 2016-01-29 | GGC@2004-01-02 | AXLL | -0.00146 | 83.0% | -0.1215% | -0.6% |  |
| 2019-09-09 | ACAD@2004-05-27 | ACAD | 0.00186 | 63.2% | 0.1175% | 0.6% |  |
| 2016-11-02 | ADPT@2014-06-25 | ADPT | 0.00171 | -68.0% | -0.1163% | -0.6% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | -0.00066 | 172.2% | -0.1144% | -0.6% |  |
| 2014-01-07 | NBIX@2004-01-02 | NBIX | 0.00120 | 89.7% | 0.1078% | 0.6% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.90

- Top 1% of name-days: 39% of the gross P&L (11% of the absolute contributions); top 10 names: 4%.
- Returns clipped at ±30%: gross Sharpe 0.92 (return a year 1.67% against 1.65%).
- Against the market: long side 1.07% a year (Sharpe 0.88), short side 0.59% (Sharpe 0.52; positive = its names lagged the market); long share 64%. Raw: long 8.95%, short -7.29%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 60% | 0.99% | 1.10 | 0.33 |
| mid | 24% | 0.40% | 0.46 | 0.33 |
| high | 16% | 0.27% | 0.32 | 0.35 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| STL@2004-01-02 | STL | 0.030% | 1.8% | 1459 |
| CHGO@2004-01-02 | BJRI | 0.028% | 1.7% | 2517 |
| HZNP@2011-07-28 | HZNP | 0.027% | 1.6% | 1833 |
| REGI@2012-01-19 | REGI | -0.027% | -1.6% | 1964 |
| BAS@2005-12-09 | BAS | 0.026% | 1.6% | 1251 |
| ARWR@2004-09-03 | ARWR | -0.025% | -1.5% | 1115 |
| PTEN@2004-01-02 | PTEN | -0.025% | -1.5% | 2075 |
| BPOP@2004-01-02 | BPOP | 0.025% | 1.5% | 2259 |
| TLRY@2018-07-19 | TLRY | -0.024% | -1.4% | 450 |
| SNHY@2004-01-02 | HLIO | 0.024% | 1.4% | 2475 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00061 | 295.4% | -0.1815% | -1.1% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | -0.00090 | 168.1% | -0.1511% | -0.9% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | -0.00081 | 170.8% | -0.1386% | -0.8% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | 0.00099 | 130.0% | 0.1292% | 0.8% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00048 | 230.9% | 0.1104% | 0.7% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | 0.00090 | 119.6% | 0.1072% | 0.6% |  |
| 2021-10-08 | CCXI@2012-02-08 | CCXI | -0.00104 | 96.0% | -0.0995% | -0.6% |  |
| 2020-12-14 | ARVN@2018-09-27 | ARVN | 0.00105 | 95.1% | 0.0994% | 0.6% |  |
| 2014-01-07 | NBIX@2004-01-02 | NBIX | 0.00108 | 89.7% | 0.0973% | 0.6% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | 0.00050 | 193.5% | 0.0970% | 0.6% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.23 | 0.23 | 0.29 |

## Trials

Trials in this window, every evaluation counted: **90,932**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
