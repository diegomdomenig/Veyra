# r2_ow67_13d_first_fast__small_h1

First 13D of a stake (non-index holder, pct >= 5, no pure deal 13D), v = 1 + clip((pct - 5) / 5, 0, 2) held H sessions from the entry row; less liquid half, H = 1.

Family OW, catalogue idea OW67; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=2)** | **0.15** |
| Sharpe, gross, unsmoothed | 0.15 |
| Sharpe, gross, after momentum and reversal (h=2 / h0) | 0.21 / 0.22 |
| Sharpe, gross, returns clipped at ±30% (h=2 / h0) | 0.20 / 0.15 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 239% / 53% / 202% |
| rank IC (1 session ahead), mean | 0.0064 |
| IC information ratio, annualised | 0.87 |
| IC t-stat (Newey-West, 10 lags) | 1.13 |
| years with positive IC | 90% |
| share of names scored exactly 0 (sparse above 50%) | 100% |
| event IC (scored names only), mean / t-stat | n/a / n/a |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.45 |
| best-net smoothing half-life (sessions) | 2 |
| Sharpe, gross, best-net half-life | 0.15 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.22 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.22 |
| Sharpe, net, traded one session later | -0.31 |
| Sharpe, net of the cost model ($100M) | -4.48 |
| annual return, net of 5 bps | -1.73% |
| daily turnover | 21.5% |
| cost-model cost a year | 46.13% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.05% / 0.11% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 16% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.96.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.15 | 0.15 |
| best-gross half-life | 2 | 0 |
| Sharpe, gross, unsmoothed | 0.15 | 0.15 |
| residual Sharpe after momentum and reversal | 0.21 | 0.19 |
| Sharpe, gross, returns clipped at ±30% | 0.20 | 0.16 |
| rank IC x 100 | 0.64 | -0.31 |
| IC t-stat | 1.13 | -0.92 |
| P&L t-stat, gross, unsmoothed | 0.45 | 0.48 |
| Sharpe, gross, best-net half-life | 0.15 | 0.06 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.22 | -0.18 |
| best-net half-life | 2 | 2 |
| style R² | 0.01 | 0.02 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=2) | 0.15 | **0.21** | -0.07 | -0.13 | 0.01 |
| unsmoothed (h0) | 0.15 | 0.22 | -0.04 | -0.09 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.02 | -0.03 | 0.02 | 0.01 | 0.00 | -0.02 | -0.04 | 0.03 | -0.03 | -0.00 | 0.01 | -0.02 | -0.03 | -0.03 | 0.02 | 0.01 | -0.13 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.66 | 0.15 | -3.21% | 3.88% | 30.8% |
| 2 | -0.22 | 0.15 | -1.73% | 2.71% | 21.5% |
| 5 | -0.65 | -0.38 | -4.63% | 1.71% | 13.5% |
| 10 | -0.88 | -0.68 | -4.81% | 0.85% | 6.7% |
| 20 | -0.61 | -0.43 | -2.53% | 0.52% | 4.2% |
| 40 | -0.43 | -0.25 | -1.75% | 0.49% | 3.9% |
| 60 | -0.37 | -0.20 | -1.52% | 0.48% | 3.8% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.64 | 1.01 | 0.89 | 0.15 | -0.12 | 1.14 | -0.07 | -0.24 | 0.19 | -0.04 | 0.06 | -0.16 | 0.97 | 0.51 | 0.53 | 1.14 | 0.52 | 1.43 | 1.10 | 0.42 |

## By year

Sharpe gross / net at the best-gross half-life (h=2), unsmoothed (h0) and at the best-net half-life (h=2).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.18 | -1.27 | -1.58 | -0.02 | -0.72 | -1.27 | -1.58 |
| 2013 | 0.51 | 0.60 | 0.08 | 1.07 | 0.08 | 0.60 | 0.08 |
| 2014 | 2.47 | -0.75 | -1.33 | 0.04 | -1.16 | -0.75 | -1.33 |
| 2015 | 1.11 | 0.10 | -0.33 | -0.85 | -1.79 | 0.10 | -0.33 |
| 2016 | 0.62 | 1.19 | 0.74 | 0.82 | -0.03 | 1.19 | 0.74 |
| 2017 | 0.15 | 0.22 | -0.10 | 0.78 | -0.13 | 0.22 | -0.10 |
| 2018 | -1.91 | 1.66 | 1.21 | 0.19 | -0.66 | 1.66 | 1.21 |
| 2019 | 1.51 | -1.46 | -1.87 | -0.02 | -0.94 | -1.46 | -1.87 |
| 2020 | 1.03 | -0.62 | -0.86 | -1.00 | -1.44 | -0.62 | -0.86 |
| 2021 | 1.29 | 1.52 | 1.18 | 1.61 | 0.73 | 1.52 | 1.18 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=2), gross Sharpe 0.15

- Top 1% of name-days: 239% of the gross P&L (53% of the absolute contributions); top 10 names: 202%.
- Returns clipped at ±30%: gross Sharpe 0.20 (return a year 1.55% against 1.12%).
- Against the market: long side 1.05% a year (Sharpe 0.13), short side 0.11% (Sharpe 0.04; positive = its names lagged the market); long share 91%. Raw: long 5.85%, short -4.73%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 32% | 0.36% | 0.06 | 0.25 |
| mid | 26% | 0.29% | 0.06 | 0.19 |
| high | 43% | 0.48% | 0.34 | 0.13 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| CRSP@2016-10-19 | CRSP | 0.608% | 54.1% | 538 |
| CUTR@2004-03-31 | CUTR | 0.597% | 53.2% | 568 |
| CWEI@2004-01-02 |  | 0.561% | 49.9% | 766 |
| HTWR@2009-02-25 |  | 0.494% | 43.9% | 662 |
| STAY@2013-11-13 |  | 0.489% | 43.6% | 978 |
| GLNG@2004-01-02 | GLNG | -0.478% | -42.5% | 1447 |
| BNFT@2013-09-18 | BNFT | -0.473% | -42.1% | 822 |
| KNL@2004-12-14 |  | 0.456% | 40.6% | 1384 |
| FINL@2004-01-02 |  | 0.452% | 40.2% | 962 |
| MGLN@2004-01-06 | MGLN | -0.435% | -38.7% | 1447 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-06-11 | BNFT@2013-09-18 | BNFT | 0.29357 | -19.4% | -5.6906% | -50.7% |  |
| 2020-11-16 | GMS@2016-05-26 | GMS | 0.32355 | 17.3% | 5.5909% | 49.8% |  |
| 2017-05-16 | VRTU@2007-08-03 | VRTU | 0.35792 | -15.5% | -5.5565% | -49.5% |  |
| 2017-09-26 | AXON@2015-06-11 | AXON | 0.07397 | -73.9% | -5.4658% | -48.7% |  |
| 2012-08-01 | DRIV@2004-01-02 | DRIV | 0.17535 | -20.1% | -3.5188% | -31.4% |  |
| 2018-01-31 | TOH@2007-10-08 | REN | 0.27121 | 10.6% | 2.8642% | 25.5% |  |
| 2020-04-24 | GTT@2013-06-17 | GTT | 0.18364 | 15.3% | 2.8062% | 25.0% |  |
| 2013-04-15 | GORO@2010-08-30 | GORO | 0.28025 | -9.9% | -2.7869% | -24.8% |  |
| 2021-12-02 | RUTH@2005-08-09 | RUTH | 0.29414 | 9.3% | 2.7406% | 24.4% |  |
| 2020-10-08 | JNS@2004-01-02 | JHG | 0.35640 | 7.5% | 2.6901% | 24.0% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.15

- Top 1% of name-days: 239% of the gross P&L (55% of the absolute contributions); top 10 names: 58%.
- Returns clipped at ±30%: gross Sharpe 0.15 (return a year 0.73% against 0.71%).
- Against the market: long side 0.43% a year (Sharpe 0.09), short side 0.30% (Sharpe 0.20; positive = its names lagged the market); long share 59%. Raw: long 2.49%, short -1.78%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 78% | 0.56% | 0.13 | 0.07 |
| mid | -16% | -0.11% | -0.04 | 0.05 |
| high | 37% | 0.26% | 0.30 | 0.04 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| BNFT@2013-09-18 | BNFT | -0.526% | -74.3% | 227 |
| GTT@2013-06-17 | GTT | 0.438% | 61.8% | 139 |
| CWEI@2004-01-02 | CWEI | 0.322% | 45.4% | 212 |
| EOLS@2018-02-08 | EOLS | -0.293% | -41.3% | 42 |
| PUMP@2017-03-17 | PUMP | 0.281% | 39.6% | 86 |
| WMS@2014-07-25 | WMS | -0.276% | -38.9% | 261 |
| CAS@2004-01-02 | CAS | 0.237% | 33.5% | 119 |
| CATM@2007-12-11 |  | 0.225% | 31.7% | 378 |
| EURN@2015-01-23 | EURN | 0.217% | 30.7% | 238 |
| PGNY@2019-10-25 | PGNY | -0.211% | -29.8% | 40 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-06-11 | BNFT@2013-09-18 | BNFT | 0.29357 | -19.4% | -5.6906% | -80.4% |  |
| 2020-04-24 | GTT@2013-06-17 | GTT | 0.28646 | 15.3% | 4.3773% | 61.8% |  |
| 2016-03-29 | CWEI@2004-01-02 | CWEI | 0.23370 | 13.7% | 3.2076% | 45.3% |  |
| 2020-01-22 | EOLS@2018-02-08 | EOLS | 0.30648 | -9.5% | -2.9110% | -41.1% |  |
| 2012-08-22 | CAS@2004-01-02 | CAS | 0.25261 | 11.5% | 2.8956% | 40.9% |  |
| 2017-08-09 | WMS@2014-07-25 | WMS | 0.35429 | -7.8% | -2.7556% | -38.9% |  |
| 2019-01-09 | PUMP@2017-03-17 | PUMP | 0.36342 | 7.1% | 2.5978% | 36.7% |  |
| 2020-04-01 | CVLT@2006-09-22 | CVLT | 0.36154 | -7.0% | -2.5454% | -35.9% |  |
| 2018-02-01 | CATM@2007-12-11 | CATM | 0.29450 | 7.8% | 2.2876% | 32.3% |  |
| 2020-03-26 | WGO@2004-01-02 | WGO | 0.34653 | 6.4% | 2.2318% | 31.5% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.65 | 0.37 | 0.70 |

## Trials

Trials in this window, every evaluation counted: **54,266**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
