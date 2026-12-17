# r2_ps3_rev_open_to_open__v2o_rank_held

__v2o_rank with the gap leg only where the gap held or extended to 15:30 (rank 0 where it began to fill): __gap_held showed faded gaps carry nothing.

Family PS, catalogue idea PS3; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=2)** | **1.17** |
| Sharpe, gross, unsmoothed | 0.95 |
| Sharpe, gross, after momentum and reversal (h=2 / h0) | 1.01 / 0.66 |
| Sharpe, gross, returns clipped at ±30% (h=2 / h0) | 1.22 / 1.00 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 61% / 13% / -1% |
| rank IC (1 session ahead), mean | 0.0038 |
| IC information ratio, annualised | 1.12 |
| IC t-stat (Newey-West, 10 lags) | 3.15 |
| years with positive IC | 80% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0038 / 3.15 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.99 |
| best-net smoothing half-life (sessions) | 20 |
| Sharpe, gross, best-net half-life | 0.61 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.28 |
| Sharpe, net of 5 bps/side, best-gross half-life | -1.50 |
| Sharpe, net, traded one session later | -0.50 |
| Sharpe, net of the cost model ($100M) | -1.65 |
| annual return, net of 5 bps | -0.99% |
| daily turnover | 23.5% |
| cost-model cost a year | 7.88% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.30% / 0.93% |
| beta to the equal-weighted market | 0.06 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.92.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.17 | 0.79 |
| best-gross half-life | 2 | 2 |
| Sharpe, gross, unsmoothed | 0.95 | 0.39 |
| residual Sharpe after momentum and reversal | 1.01 | 0.46 |
| Sharpe, gross, returns clipped at ±30% | 1.22 | 0.82 |
| rank IC x 100 | 0.38 | 0.40 |
| IC t-stat | 3.15 | 2.50 |
| P&L t-stat, gross, unsmoothed | 2.99 | 1.44 |
| Sharpe, gross, best-net half-life | 0.61 | 0.47 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.28 | -0.20 |
| best-net half-life | 20 | 20 |
| style R² | 0.70 | 0.68 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=2) | 1.17 | **1.01** | -0.05 | 0.73 | 0.67 |
| unsmoothed (h0) | 0.95 | 0.66 | 0.01 | 0.35 | 0.24 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.31 | 0.33 | 0.03 | -0.11 | 0.06 | 0.22 | -0.48 | -0.60 | -0.21 | -0.28 | 0.20 | 0.32 | 0.22 | 0.11 | -0.14 | 0.70 | -1.47 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -4.93 | 0.95 | -13.15% | 15.44% | 122.5% |
| 2 | -1.50 | 1.17 | -5.06% | 8.76% | 69.5% |
| 5 | -0.68 | 1.06 | -2.39% | 5.85% | 46.5% |
| 10 | -0.36 | 0.90 | -1.27% | 4.18% | 33.2% |
| 20 | -0.28 | 0.61 | -0.99% | 2.96% | 23.5% |
| 40 | -0.29 | 0.32 | -1.12% | 2.11% | 16.8% |
| 60 | -0.32 | 0.19 | -1.27% | 1.76% | 14.0% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.38 | 0.06 | 0.07 | -0.07 | -0.21 | 0.02 | -0.14 | -0.03 | -0.16 | -0.22 | 0.05 | 0.05 | 0.07 | 0.05 | -0.11 | -0.08 | -0.08 | 0.08 | -0.09 | -0.07 |

## By year

Sharpe gross / net at the best-gross half-life (h=2), unsmoothed (h0) and at the best-net half-life (h=20).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.25 | 2.18 | -3.14 | 1.13 | -9.19 | 1.64 | 0.23 |
| 2013 | 0.27 | 2.27 | -4.04 | 1.49 | -10.74 | 0.93 | -0.81 |
| 2014 | 0.30 | 0.11 | -3.85 | -0.31 | -8.49 | -0.35 | -1.59 |
| 2015 | 0.96 | 2.14 | -1.56 | 2.17 | -5.41 | -0.26 | -1.13 |
| 2016 | 0.67 | 1.41 | -2.67 | 2.35 | -5.28 | 1.11 | -0.36 |
| 2017 | 0.81 | 0.89 | -4.11 | 1.67 | -8.37 | 0.33 | -0.96 |
| 2018 | 0.39 | 1.62 | -2.99 | 1.95 | -7.73 | 0.12 | -1.15 |
| 2019 | -0.35 | -0.36 | -4.58 | -1.04 | -9.71 | 1.59 | 0.32 |
| 2020 | 0.57 | 2.17 | 1.04 | 1.25 | -1.38 | 0.97 | 0.55 |
| 2021 | -0.06 | 0.62 | -1.67 | 0.51 | -4.30 | 0.81 | -0.05 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=2), gross Sharpe 1.17

- Top 1% of name-days: 61% of the gross P&L (13% of the absolute contributions); top 10 names: -1%.
- Returns clipped at ±30%: gross Sharpe 1.22 (return a year 3.94% against 3.94%).
- Against the market: long side 2.10% a year (Sharpe 1.16), short side 1.84% (Sharpe 1.11; positive = its names lagged the market); long share 53%. Raw: long 9.95%, short -6.01%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 36% | 1.41% | 1.10 | 0.34 |
| mid | 38% | 1.50% | 1.06 | 0.34 |
| high | 26% | 1.04% | 0.75 | 0.32 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| AVII@2004-01-02 | SRPT | -0.044% | -1.1% | 2328 |
| GME@2004-01-02 | GME | -0.036% | -0.9% | 2285 |
| IPOA@2017-09-29 | SPCE | -0.034% | -0.9% | 545 |
| ZAGG@2009-11-10 | ZAGG | 0.033% | 0.8% | 1087 |
| INSM@2004-01-02 | INSM | 0.032% | 0.8% | 2055 |
| THC@2004-01-02 | THC | 0.029% | 0.7% | 2472 |
| RAD@2004-01-02 | RAD | -0.029% | -0.7% | 1488 |
| CD@2004-01-02 | CAR | -0.029% | -0.7% | 2517 |
| GIII@2004-01-02 | GIII | 0.029% | 0.7% | 2517 |
| LCI@2004-01-02 | LCI | 0.028% | 0.7% | 1639 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00190 | 171.6% | 0.3266% | 0.8% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | -0.00151 | 199.7% | -0.3025% | -0.8% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | 0.00151 | 119.6% | 0.1811% | 0.5% |  |
| 2019-08-05 | ALLK@2018-07-19 | ALLK | 0.00156 | 110.5% | 0.1729% | 0.4% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | -0.00157 | 95.2% | -0.1496% | -0.4% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00099 | 145.0% | 0.1429% | 0.4% |  |
| 2014-01-09 | ICPT@2004-01-02 | ICPT | -0.00049 | 281.1% | -0.1374% | -0.3% |  |
| 2019-02-25 | ONCE@2015-01-30 | ONCE | -0.00113 | 120.1% | -0.1353% | -0.3% |  |
| 2019-03-18 | DERM@2014-10-03 | DERM | 0.00158 | 84.4% | 0.1332% | 0.3% |  |
| 2020-03-19 | GES@2004-01-02 | GES | 0.00100 | 124.5% | 0.1250% | 0.3% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.95

- Top 1% of name-days: 35% of the gross P&L (12% of the absolute contributions); top 10 names: 4%.
- Returns clipped at ±30%: gross Sharpe 1.00 (return a year 2.53% against 2.54%).
- Against the market: long side 1.11% a year (Sharpe 0.78), short side 1.43% (Sharpe 1.07; positive = its names lagged the market); long share 44%. Raw: long 8.96%, short -6.42%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 45% | 1.14% | 1.04 | 0.34 |
| mid | 36% | 0.92% | 0.74 | 0.34 |
| high | 19% | 0.48% | 0.44 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| RAD@2004-01-02 | RAD | -0.036% | -1.4% | 1488 |
| GIII@2004-01-02 | GIII | 0.032% | 1.3% | 2517 |
| GME@2004-01-02 | GME | -0.030% | -1.2% | 2285 |
| THC@2004-01-02 | THC | 0.027% | 1.1% | 2472 |
| IRBT@2005-11-09 | IRBT | 0.027% | 1.1% | 2517 |
| WATT@2014-03-28 | WATT | 0.027% | 1.1% | 669 |
| KRYS@2017-09-20 | KRYS | 0.026% | 1.0% | 588 |
| GBX@2004-01-02 | GBX | 0.026% | 1.0% | 2517 |
| MBI@2004-01-02 | MBI | -0.026% | -1.0% | 2517 |
| ZAGG@2009-11-10 | ZAGG | 0.025% | 1.0% | 1087 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2004-01-02 | ICPT | -0.00113 | 281.1% | -0.3174% | -1.3% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00101 | 230.9% | -0.2328% | -0.9% |  |
| 2020-03-19 | GES@2004-01-02 | GES | 0.00135 | 124.5% | 0.1678% | 0.7% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | 0.00093 | 168.1% | 0.1570% | 0.6% |  |
| 2021-08-23 | TRIL@2014-12-19 | TRIL | 0.00079 | 188.8% | 0.1490% | 0.6% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | 0.00072 | 193.5% | 0.1387% | 0.5% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00095 | 145.0% | 0.1379% | 0.5% |  |
| 2021-02-24 | GME@2004-01-02 | GME | -0.00125 | 103.9% | -0.1295% | -0.5% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | 0.00100 | 119.6% | 0.1202% | 0.5% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00069 | 171.6% | 0.1177% | 0.5% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.22 | 0.31 | 0.57 |

## Trials

Trials in this window, every evaluation counted: **1,402**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
