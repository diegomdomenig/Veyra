# r2_pa15_ou_expected_drift__1530

PA15 with X_last moved to 15:30 of t (the partial day's e^pca on the same loadings); fit through t-1.

Family PX-A, catalogue idea PA15; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=10)** | **1.31** |
| Sharpe, gross, unsmoothed | 1.25 |
| Sharpe, gross, after momentum and reversal (h=10 / h0) | 1.05 / 0.92 |
| Sharpe, gross, returns clipped at ±30% (h=10 / h0) | 1.37 / 1.33 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 39% / 12% / 8% |
| rank IC (1 session ahead), mean | 0.0038 |
| IC information ratio, annualised | 1.59 |
| IC t-stat (Newey-West, 10 lags) | 4.15 |
| years with positive IC | 100% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0038 / 4.15 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 3.11 |
| best-net smoothing half-life (sessions) | 40 |
| Sharpe, gross, best-net half-life | 1.10 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.45 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.43 |
| Sharpe, net, traded one session later | 0.35 |
| Sharpe, net of the cost model ($100M) | -0.21 |
| annual return, net of 5 bps | 0.66% |
| daily turnover | 5.6% |
| cost-model cost a year | 1.68% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.98% / 0.63% |
| beta to the equal-weighted market | 0.02 |
| universe coverage | 91% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.95.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.31 | 1.03 |
| best-gross half-life | 10 | 40 |
| Sharpe, gross, unsmoothed | 1.25 | 1.02 |
| residual Sharpe after momentum and reversal | 1.05 | 0.89 |
| Sharpe, gross, returns clipped at ±30% | 1.37 | 1.06 |
| rank IC x 100 | 0.38 | 0.37 |
| IC t-stat | 4.15 | 3.99 |
| P&L t-stat, gross, unsmoothed | 3.11 | 2.73 |
| Sharpe, gross, best-net half-life | 1.10 | 1.00 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.45 | 0.47 |
| best-net half-life | 40 | 60 |
| style R² | 0.23 | 0.28 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=10) | 1.31 | **1.05** | 0.00 | 0.21 | 0.26 |
| unsmoothed (h0) | 1.25 | 0.92 | 0.05 | 0.36 | 0.46 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.22 | 0.24 | 0.04 | -0.07 | 0.03 | 0.27 | -0.13 | -0.32 | 0.07 | -0.26 | 0.05 | 0.09 | 0.06 | 0.01 | 0.00 | 0.23 | -0.00 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.75 | 1.25 | -3.52% | 5.78% | 45.9% |
| 2 | -0.17 | 1.21 | -0.30% | 2.21% | 17.5% |
| 5 | 0.18 | 1.24 | 0.28% | 1.45% | 11.5% |
| 10 | 0.43 | 1.31 | 0.66% | 1.11% | 8.8% |
| 20 | 0.44 | 1.19 | 0.65% | 0.88% | 6.9% |
| 40 | 0.45 | 1.10 | 0.66% | 0.71% | 5.6% |
| 60 | 0.42 | 1.02 | 0.63% | 0.63% | 5.0% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.38 | 0.23 | 0.20 | 0.26 | 0.21 | 0.16 | 0.20 | 0.17 | 0.16 | 0.14 | 0.12 | 0.15 | 0.08 | 0.07 | 0.06 | 0.05 | 0.11 | 0.08 | 0.05 | 0.05 |

## By year

Sharpe gross / net at the best-gross half-life (h=10), unsmoothed (h0) and at the best-net half-life (h=40).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.26 | 2.86 | 1.54 | 2.01 | -3.93 | 2.46 | 1.61 |
| 2013 | 0.10 | 0.09 | -1.51 | 0.65 | -5.57 | 0.85 | -0.25 |
| 2014 | 0.44 | 2.25 | 0.96 | 1.40 | -3.67 | 1.92 | 1.05 |
| 2015 | 0.51 | 0.93 | -0.22 | 1.53 | -3.67 | 0.24 | -0.57 |
| 2016 | 0.52 | 1.98 | 0.90 | 1.34 | -2.90 | 1.95 | 1.16 |
| 2017 | 0.24 | -0.97 | -2.24 | -0.29 | -5.87 | -0.33 | -1.25 |
| 2018 | 0.20 | 0.93 | -0.34 | 1.76 | -3.48 | 0.23 | -0.64 |
| 2019 | 0.33 | 0.20 | -0.96 | 0.64 | -3.72 | 0.66 | -0.13 |
| 2020 | 0.61 | 1.84 | 1.43 | 2.19 | 0.88 | 1.20 | 0.87 |
| 2021 | 0.57 | 3.06 | 2.13 | 1.56 | -0.83 | 2.34 | 1.68 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=10), gross Sharpe 1.31

- Top 1% of name-days: 39% of the gross P&L (12% of the absolute contributions); top 10 names: 8%.
- Returns clipped at ±30%: gross Sharpe 1.37 (return a year 2.06% against 2.02%).
- Against the market: long side 1.11% a year (Sharpe 1.36), short side 0.90% (Sharpe 1.05; positive = its names lagged the market); long share 55%. Raw: long 8.99%, short -6.97%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 22% | 0.44% | 0.59 | 0.33 |
| mid | 50% | 1.01% | 1.26 | 0.34 |
| high | 28% | 0.57% | 0.75 | 0.34 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| TGI@2004-01-02 | TGI | 0.030% | 1.5% | 2517 |
| ASPS@2009-08-10 | ASPS | 0.030% | 1.5% | 2134 |
| LL@2007-11-09 | LL | 0.028% | 1.4% | 2075 |
| STMP@2004-01-02 | STMP | 0.027% | 1.3% | 2417 |
| CD@2004-01-02 | CAR | 0.026% | 1.3% | 2517 |
| HP@2004-01-02 | HP | 0.026% | 1.3% | 2517 |
| CIR@2004-01-02 | CIR | -0.026% | -1.3% | 2447 |
| CLB@2004-01-02 | CLB | -0.026% | -1.3% | 2517 |
| BGC@2004-01-02 | BGC | 0.025% | 1.2% | 1524 |
| NVAX@2004-01-02 | NVAX | 0.024% | 1.2% | 741 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-07-26 | DNJR@2018-03-20 | BTBT | -0.00178 | 109.7% | -0.1957% | -1.0% |  |
| 2020-03-19 | GES@2004-01-02 | GES | 0.00138 | 124.5% | 0.1722% | 0.9% |  |
| 2019-02-25 | ONCE@2015-01-30 | ONCE | -0.00099 | 120.1% | -0.1192% | -0.6% |  |
| 2021-11-29 | KRYS@2017-09-20 | KRYS | 0.00097 | 121.7% | 0.1176% | 0.6% |  |
| 2020-04-06 | IMMU@2004-01-02 | IMMU | 0.00106 | 99.8% | 0.1061% | 0.5% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00034 | 295.4% | 0.1015% | 0.5% |  |
| 2017-12-07 | SAGE@2014-07-18 | SAGE | -0.00136 | 70.0% | -0.0954% | -0.5% |  |
| 2019-12-03 | BOLD@2016-07-20 | BOLD | 0.00090 | 106.0% | 0.0952% | 0.5% |  |
| 2019-08-01 | TCB@2004-01-02 | TCF | -0.00099 | 92.6% | -0.0915% | -0.5% |  |
| 2015-07-27 | RJET@2004-05-27 | RJET | -0.00164 | -55.6% | 0.0914% | 0.5% |  |

### Book at the unsmoothed (h=0), gross Sharpe 1.25

- Top 1% of name-days: 36% of the gross P&L (11% of the absolute contributions); top 10 names: 5%.
- Returns clipped at ±30%: gross Sharpe 1.33 (return a year 2.62% against 2.51%).
- Against the market: long side 1.04% a year (Sharpe 0.99), short side 1.47% (Sharpe 1.34; positive = its names lagged the market); long share 41%. Raw: long 8.92%, short -6.41%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 41% | 1.02% | 1.19 | 0.33 |
| mid | 39% | 0.97% | 0.92 | 0.34 |
| high | 21% | 0.52% | 0.63 | 0.34 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| UCO@2004-01-02 | AROC | 0.033% | 1.3% | 1852 |
| CAKE@2004-01-02 | CAKE | 0.029% | 1.2% | 2479 |
| LE@2014-04-07 | LE | 0.028% | 1.1% | 1538 |
| MSTR@2004-01-02 | MSTR | 0.028% | 1.1% | 2398 |
| ZAGG@2009-11-10 | ZAGG | 0.027% | 1.1% | 957 |
| WNC@2004-01-02 | WNC | 0.026% | 1.0% | 2373 |
| PCR@2004-01-02 | TPC | 0.025% | 1.0% | 2420 |
| DOMO@2018-06-29 | DOMO | -0.025% | -1.0% | 549 |
| BLUE@2013-06-19 | BLUE | -0.024% | -1.0% | 1717 |
| CLB@2004-01-02 | CLB | -0.024% | -1.0% | 2406 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00112 | 145.0% | 0.1621% | 0.6% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | -0.00107 | 130.4% | -0.1389% | -0.6% |  |
| 2013-07-15 | LEAP@2005-06-29 | LEAP | 0.00115 | 112.4% | 0.1295% | 0.5% |  |
| 2020-04-06 | IMMU@2004-01-02 | IMMU | 0.00128 | 99.8% | 0.1273% | 0.5% |  |
| 2021-11-29 | KRYS@2017-09-20 | KRYS | 0.00102 | 121.7% | 0.1247% | 0.5% |  |
| 2021-07-26 | DNJR@2018-03-20 | BTBT | -0.00110 | 109.7% | -0.1210% | -0.5% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | -0.00079 | 151.2% | -0.1198% | -0.5% |  |
| 2020-12-14 | ARVN@2018-09-27 | ARVN | -0.00110 | 95.1% | -0.1042% | -0.4% |  |
| 2016-01-29 | GGC@2004-01-02 | AXLL | -0.00117 | 83.0% | -0.0972% | -0.4% |  |
| 2014-09-15 | AVN@2004-01-02 | AVNR | -0.00113 | 85.3% | -0.0961% | -0.4% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.38 | 0.41 | 0.34 |

## Trials

Trials in this window, every evaluation counted: **28,212**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
