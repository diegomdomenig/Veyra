# r2_pa60_ll_dimson_multilag__ctrl_l1_1530_cl

Control: the 15:30 lag-1 term of the cluster aggregate alone.

Family PX-A, catalogue idea PA60; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=10)** | **0.90** |
| Sharpe, gross, unsmoothed | 0.22 |
| Sharpe, gross, after momentum and reversal (h=10 / h0) | 0.90 / 0.17 |
| Sharpe, gross, returns clipped at ±30% (h=10 / h0) | 1.04 / 0.28 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 43% / 14% / 1% |
| rank IC (1 session ahead), mean | 0.0006 |
| IC information ratio, annualised | 0.38 |
| IC t-stat (Newey-West, 10 lags) | 1.17 |
| years with positive IC | 60% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0006 / 1.17 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.74 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.53 |
| Sharpe, net of 5 bps/side, best-net half-life | -1.30 |
| Sharpe, net of 5 bps/side, best-gross half-life | -3.78 |
| Sharpe, net, traded one session later | -1.61 |
| Sharpe, net of the cost model ($100M) | -4.49 |
| annual return, net of 5 bps | -1.80% |
| daily turnover | 18.2% |
| cost-model cost a year | 6.73% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.62% / 0.10% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 94% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.97.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.90 | 0.79 |
| best-gross half-life | 10 | 10 |
| Sharpe, gross, unsmoothed | 0.22 | 0.38 |
| residual Sharpe after momentum and reversal | 0.90 | 0.84 |
| Sharpe, gross, returns clipped at ±30% | 1.04 | 0.92 |
| rank IC x 100 | 0.06 | 0.08 |
| IC t-stat | 1.17 | 1.48 |
| P&L t-stat, gross, unsmoothed | 0.74 | 1.24 |
| Sharpe, gross, best-net half-life | 0.53 | 0.42 |
| Sharpe, net of 5 bps/side, best-net half-life | -1.30 | -1.35 |
| best-net half-life | 60 | 60 |
| style R² | 0.01 | 0.01 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=10) | 0.90 | **0.90** | 0.00 | 0.00 | 0.00 |
| unsmoothed (h0) | 0.22 | 0.17 | -0.00 | 0.02 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.02 | -0.03 | 0.01 | -0.02 | -0.00 | 0.03 | 0.07 | -0.00 | 0.02 | 0.02 | -0.05 | -0.06 | -0.01 | -0.06 | 0.01 | 0.01 | -1.35 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -16.33 | 0.22 | -15.85% | 15.81% | 125.5% |
| 2 | -9.07 | 0.74 | -9.74% | 10.28% | 81.6% |
| 5 | -5.65 | 0.89 | -6.30% | 7.04% | 55.9% |
| 10 | -3.78 | 0.90 | -4.34% | 5.13% | 40.7% |
| 20 | -2.45 | 0.82 | -2.94% | 3.68% | 29.2% |
| 40 | -1.66 | 0.60 | -2.16% | 2.69% | 21.4% |
| 60 | -1.30 | 0.53 | -1.80% | 2.29% | 18.2% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.06 | 0.10 | 0.04 | 0.01 | -0.01 | 0.02 | -0.03 | 0.06 | 0.07 | 0.05 | -0.04 | 0.05 | 0.05 | 0.00 | 0.06 | 0.04 | 0.12 | 0.10 | -0.06 | -0.00 |

## By year

Sharpe gross / net at the best-gross half-life (h=10), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.16 | 0.76 | -5.00 | 0.60 | -18.78 | 1.41 | -1.00 |
| 2013 | -0.19 | 2.28 | -3.99 | 0.07 | -21.30 | 1.91 | -0.68 |
| 2014 | 0.19 | 0.94 | -3.46 | -0.62 | -19.90 | -0.52 | -1.82 |
| 2015 | -0.12 | 1.03 | -3.77 | 0.76 | -15.71 | 0.60 | -1.35 |
| 2016 | -0.00 | 0.03 | -4.42 | 0.42 | -16.07 | 0.90 | -0.77 |
| 2017 | 0.15 | -0.64 | -5.86 | 0.23 | -17.25 | -0.64 | -2.68 |
| 2018 | 0.33 | 2.39 | -3.53 | 1.84 | -17.29 | 1.60 | -0.70 |
| 2019 | -0.19 | 0.03 | -4.79 | -1.79 | -19.66 | 1.20 | -0.89 |
| 2020 | 0.01 | 1.65 | -1.65 | 0.12 | -11.08 | 0.56 | -0.94 |
| 2021 | 0.23 | 0.83 | -3.48 | 0.61 | -14.46 | -0.36 | -2.07 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=10), gross Sharpe 0.90

- Top 1% of name-days: 43% of the gross P&L (14% of the absolute contributions); top 10 names: 1%.
- Returns clipped at ±30%: gross Sharpe 1.04 (return a year 1.12% against 1.04%).
- Against the market: long side 0.73% a year (Sharpe 0.87), short side 0.29% (Sharpe 0.34; positive = its names lagged the market); long share 72%. Raw: long 8.61%, short -7.58%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 72% | 0.74% | 0.93 | 0.33 |
| mid | 12% | 0.13% | 0.17 | 0.33 |
| high | 16% | 0.17% | 0.25 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| PBYI@2012-10-19 | PBYI | -0.084% | -8.1% | 1811 |
| CVT@2013-08-09 |  | 0.037% | 3.5% | 114 |
| SFIX@2017-11-17 | SFIX | 0.034% | 3.3% | 664 |
| TCK@2006-06-29 | TECK | -0.033% | -3.2% | 2429 |
| PTLA@2013-05-22 | PTLA | -0.030% | -2.9% | 1261 |
| AKN@2004-11-24 | AKRX | -0.030% | -2.9% | 1732 |
| NABI@2004-01-02 | VXRT | 0.029% | 2.8% | 174 |
| ARVN@2018-09-27 | ARVN | 0.029% | 2.8% | 339 |
| QURE@2014-02-05 | QURE | 0.029% | 2.8% | 1031 |
| ENPH@2012-03-30 | ENPH | 0.029% | 2.8% | 712 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00260 | 295.4% | -0.7686% | -7.4% |  |
| 2016-04-18 | CVT@2013-08-09 | CVT | 0.00592 | 65.4% | 0.3874% | 3.7% |  |
| 2021-04-27 | NABI@2004-01-02 | VXRT | 0.00726 | 37.5% | 0.2721% | 2.6% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | -0.00149 | 168.1% | -0.2504% | -2.4% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | -0.00176 | 130.0% | -0.2288% | -2.2% |  |
| 2017-03-16 | MCRB@2015-06-26 | MCRB | 0.00522 | 37.1% | 0.1936% | 1.9% |  |
| 2019-06-06 | LJPC@2004-01-02 | LJPC | -0.00204 | 92.5% | -0.1884% | -1.8% |  |
| 2021-11-18 | DRNA@2014-01-30 | DRNA | -0.00220 | 78.7% | -0.1729% | -1.7% |  |
| 2020-11-05 | TLRY@2018-07-19 | TLRY | 0.00569 | 30.3% | 0.1725% | 1.7% |  |
| 2020-12-14 | ARVN@2018-09-27 | ARVN | 0.00169 | 95.1% | 0.1609% | 1.6% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.22

- Top 1% of name-days: -33% of the gross P&L (11% of the absolute contributions); top 10 names: 51%.
- Returns clipped at ±30%: gross Sharpe 0.28 (return a year 0.26% against 0.21%).
- Against the market: long side 0.16% a year (Sharpe 0.24), short side 0.05% (Sharpe 0.08; positive = its names lagged the market); long share 75%. Raw: long 8.04%, short -7.83%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 118% | 0.25% | 0.38 | 0.33 |
| mid | 14% | 0.03% | 0.05 | 0.33 |
| high | -32% | -0.07% | -0.11 | 0.34 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| RDFN@2017-07-28 | RDFN | 0.031% | 14.6% | 682 |
| DXC@2017-04-03 | DXC | 0.028% | 13.2% | 809 |
| OMER@2009-10-08 | OMER | 0.027% | 12.9% | 1546 |
| NPTN@2011-02-02 | NPTN | -0.026% | -12.3% | 960 |
| RRGB@2004-01-02 | RRGB | 0.026% | 12.1% | 2517 |
| PBYI@2012-10-19 | PBYI | -0.025% | -11.9% | 1711 |
| TGH@2007-10-10 | TGH | -0.024% | -11.5% | 2517 |
| NSI@2004-05-11 | NTRI | 0.024% | 11.4% | 1738 |
| IHP@2004-01-02 | DIN | 0.024% | 11.4% | 2517 |
| CLDR@2017-04-28 | CLDR | 0.024% | 11.3% | 653 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00083 | 295.4% | -0.2449% | -11.6% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | -0.00118 | 168.1% | -0.1985% | -9.4% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | 0.00067 | 193.5% | 0.1287% | 6.1% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | 0.00105 | 119.6% | 0.1254% | 5.9% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | -0.00071 | 172.2% | -0.1231% | -5.8% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00051 | 230.9% | -0.1180% | -5.6% |  |
| 2020-12-14 | ARVN@2018-09-27 | ARVN | 0.00114 | 95.1% | 0.1084% | 5.1% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | -0.00060 | 170.8% | -0.1027% | -4.9% |  |
| 2016-09-16 | NVAX@2004-01-02 | NVAX | 0.00121 | -84.5% | -0.1019% | -4.8% | yes |
| 2021-10-08 | CCXI@2012-02-08 | CCXI | -0.00104 | 96.0% | -0.0997% | -4.7% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.05 | 0.08 | 0.01 |

## Trials

Trials in this window, every evaluation counted: **90,876**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
