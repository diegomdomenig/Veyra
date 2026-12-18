# dx_hf_crowding_unwind

Crowding unwind: minus fast-active (high-turnover, <= 500 positions) 13F holdings over 21-session dollar volume x holders' negative 10-session book-return z, on high-VIX sessions only [w=10, rank].

Family D, catalogue idea O12; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.57** |
| Sharpe, gross, unsmoothed | 0.36 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.64 / 0.68 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.59 / 0.39 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 50% / 14% / -4% |
| rank IC (1 session ahead), mean | 0.0014 |
| IC information ratio, annualised | 0.33 |
| IC t-stat (Newey-West, 10 lags) | 0.58 |
| years with positive IC | 40% |
| share of names scored exactly 0 (sparse above 50%) | 79% |
| event IC (scored names only), mean / t-stat | 0.0071 / 2.15 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.04 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.57 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.30 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.30 |
| Sharpe, net, traded one session later | 0.26 |
| Sharpe, net of the cost model ($100M) | -0.11 |
| annual return, net of 5 bps | 0.54% |
| daily turnover | 2.8% |
| cost-model cost a year | 1.10% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.52% / 0.52% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 53% |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.57 | **0.64** | 0.12 | -0.09 | 0.12 |
| unsmoothed (h0) | 0.36 | 0.68 | -0.02 | -0.14 | 0.12 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.15 | -0.18 | 0.01 | 0.05 | -0.10 | 0.06 | 0.23 | 0.20 | 0.01 | 0.18 | -0.10 | -0.14 | -0.08 | -0.10 | 0.02 | 0.15 | 0.40 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.88 | 0.36 | -1.40% | 1.90% | 15.1% |
| 2 | -0.44 | 0.12 | -0.91% | 1.03% | 8.1% |
| 5 | -0.31 | 0.15 | -0.64% | 0.80% | 6.3% |
| 10 | -0.23 | 0.16 | -0.47% | 0.65% | 5.1% |
| 20 | -0.02 | 0.31 | -0.04% | 0.51% | 4.0% |
| 40 | 0.21 | 0.49 | 0.40% | 0.40% | 3.1% |
| 60 | 0.30 | 0.57 | 0.54% | 0.35% | 2.8% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.14 | -0.02 | 0.07 | 0.15 | 0.17 | 0.08 | -0.04 | -0.24 | -0.04 | -0.03 | 0.31 | 0.42 | 0.51 | 0.47 | 0.36 | 0.16 | 0.13 | -0.05 | -0.21 | -0.24 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | nan | n/a | n/a | n/a | n/a | n/a | n/a |
| 2013 | nan | n/a | n/a | n/a | n/a | n/a | n/a |
| 2014 | nan | n/a | n/a | n/a | n/a | n/a | n/a |
| 2015 | nan | n/a | n/a | n/a | n/a | n/a | n/a |
| 2016 | 0.36 | 0.92 | 0.49 | 1.46 | -0.43 | 0.92 | 0.49 |
| 2017 | -0.43 | -1.42 | -1.94 | -0.04 | -2.17 | -1.42 | -1.94 |
| 2018 | 0.12 | 1.07 | 0.52 | 0.38 | -2.89 | 1.07 | 0.52 |
| 2019 | 0.64 | -0.65 | -1.10 | 1.12 | -1.51 | -0.65 | -1.10 |
| 2020 | 0.04 | 1.85 | 1.60 | 0.34 | -1.01 | 1.85 | 1.60 |
| 2021 | -0.29 | 1.08 | 0.81 | 0.59 | -0.38 | 1.08 | 0.81 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.57

- Top 1% of name-days: 50% of the gross P&L (14% of the absolute contributions); top 10 names: -4%.
- Returns clipped at ±30%: gross Sharpe 0.59 (return a year 1.04% against 1.03%).
- Against the market: long side 0.52% a year (Sharpe 0.58), short side 0.52% (Sharpe 0.39; positive = its names lagged the market); long share 50%. Raw: long 5.69%, short -4.66%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -53% | -0.55% | -0.35 | 0.21 |
| mid | 64% | 0.66% | 0.64 | 0.19 |
| high | 90% | 0.93% | 1.13 | 0.16 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ALLK@2018-07-19 | ALLK | -0.084% | -8.1% | 610 |
| BE@2018-07-25 | BE | 0.044% | 4.3% | 547 |
| TRWH@2019-03-29 | BALY | -0.040% | -3.9% | 442 |
| PTC@2004-01-02 | PAR | 0.037% | 3.6% | 442 |
| ROKU@2017-09-28 | ROKU | 0.034% | 3.3% | 819 |
| AMD@2004-01-02 | AMD | 0.032% | 3.1% | 1385 |
| HSWI@2007-10-03 | MARK | -0.030% | -2.9% | 104 |
| HRIw@2016-06-20 | HRI | -0.030% | -2.9% | 1133 |
| SIG@2004-11-16 | SIG | 0.030% | 2.9% | 1414 |
| ARRY@2004-01-02 |  | -0.029% | -2.8% | 690 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-08-05 | ALLK@2018-07-19 | ALLK | -0.00617 | 110.5% | -0.6814% | -6.6% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00083 | 230.9% | 0.1921% | 1.9% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | -0.00112 | 168.1% | -0.1884% | -1.8% |  |
| 2019-08-13 | BE@2018-07-25 | BE | -0.00393 | -42.5% | 0.1669% | 1.6% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | 0.00083 | 193.5% | 0.1597% | 1.5% |  |
| 2021-07-20 | ARDX@2014-06-19 | ARDX | -0.00205 | -73.9% | 0.1517% | 1.5% |  |
| 2020-09-14 | IMMU@2004-01-02 | IMMU | -0.00154 | 98.0% | -0.1510% | -1.5% |  |
| 2021-11-29 | KRYS@2017-09-20 | KRYS | -0.00122 | 121.7% | -0.1479% | -1.4% |  |
| 2020-12-14 | ARVN@2018-09-27 | ARVN | -0.00155 | 95.1% | -0.1469% | -1.4% |  |
| 2020-03-18 | RDNT@2007-02-14 | RDNT | -0.00446 | -32.8% | 0.1463% | 1.4% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.36

- Top 1% of name-days: 81% of the gross P&L (12% of the absolute contributions); top 10 names: 5%.
- Returns clipped at ±30%: gross Sharpe 0.39 (return a year 0.61% against 0.56%).
- Against the market: long side 0.41% a year (Sharpe 0.60), short side 0.15% (Sharpe 0.14; positive = its names lagged the market); long share 73%. Raw: long 3.29%, short -2.73%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 53% | 0.30% | 0.29 | 0.09 |
| mid | 8% | 0.04% | 0.05 | 0.09 |
| high | 40% | 0.22% | 0.35 | 0.07 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| MGNX@2013-10-10 | MGNX | -0.033% | -5.9% | 616 |
| GTT@2013-06-17 | GTT | 0.027% | 4.9% | 486 |
| EPZM@2013-05-31 | EPZM | -0.021% | -3.7% | 597 |
| CLB@2004-01-02 | CLB | -0.020% | -3.6% | 616 |
| DXPE@2004-01-02 | DXPE | 0.020% | 3.5% | 576 |
| PLAY@2014-10-10 | PLAY | 0.019% | 3.4% | 616 |
| AKN@2004-11-24 | AKRX | 0.018% | 3.3% | 283 |
| TGI@2004-01-02 | TGI | 0.018% | 3.2% | 616 |
| MYOK@2015-10-29 | MYOK | -0.018% | -3.1% | 520 |
| OMAM@2014-10-09 | BSIG | 0.018% | 3.1% | 469 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00145 | 230.9% | -0.3342% | -6.0% |  |
| 2016-06-29 | TSRO@2012-06-28 | TSRO | -0.00105 | 108.0% | -0.1133% | -2.0% |  |
| 2018-10-30 | ESIO@2004-01-02 | ESIO | 0.00113 | 91.1% | 0.1027% | 1.8% |  |
| 2019-08-05 | ALLK@2018-07-19 | ALLK | -0.00091 | 110.5% | -0.1009% | -1.8% |  |
| 2019-10-10 | RARX@2016-10-26 | RARX | -0.00087 | 101.1% | -0.0875% | -1.6% |  |
| 2019-08-13 | DCPH@2017-09-28 | DCPH | -0.00106 | 79.9% | -0.0851% | -1.5% |  |
| 2020-03-24 | CHEF@2011-07-28 | CHEF | 0.00151 | 55.2% | 0.0835% | 1.5% |  |
| 2020-04-06 | IMMU@2004-01-02 | IMMU | -0.00083 | 99.8% | -0.0828% | -1.5% |  |
| 2020-03-18 | CHEF@2011-07-28 | CHEF | 0.00153 | -53.1% | -0.0813% | -1.5% |  |
| 2020-03-17 | WVE@2015-11-11 | WVE | 0.00147 | 52.8% | 0.0773% | 1.4% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.38 | 0.09 | 0.18 |

## Trials

Trials in this window, every evaluation counted: **73,145**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
