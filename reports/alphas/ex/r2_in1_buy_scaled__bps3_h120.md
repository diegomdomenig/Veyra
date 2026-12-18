# r2_in1_buy_scaled__bps3_h120

IN1: discretionary open-market purchases (code P, no 10b5-1 flag, priced within 20% of the close) by officers and directors who are people, per owner and known session, of at least $10,000; only purchases of at least 3 bp of market cap; size LB, decayed over 120 sessions.

Family IN, catalogue idea IN1; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.44** |
| Sharpe, gross, unsmoothed | 0.32 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.48 / 0.44 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.45 / 0.37 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 378% / 25% / 74% |
| rank IC (1 session ahead), mean | 0.0069 |
| IC information ratio, annualised | 0.98 |
| IC t-stat (Newey-West, 10 lags) | 3.21 |
| years with positive IC | 90% |
| share of names scored exactly 0 (sparse above 50%) | 96% |
| event IC (scored names only), mean / t-stat | 0.0028 / 0.94 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.97 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.44 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.19 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.19 |
| Sharpe, net, traded one session later | 0.16 |
| Sharpe, net of the cost model ($100M) | -0.26 |
| annual return, net of 5 bps | 0.42% |
| daily turnover | 2.7% |
| cost-model cost a year | 1.35% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.83% / 0.15% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.76.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.44 | 0.31 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | 0.32 | 0.29 |
| residual Sharpe after momentum and reversal | 0.48 | 0.20 |
| Sharpe, gross, returns clipped at ±30% | 0.45 | 0.24 |
| rank IC x 100 | 0.69 | 0.04 |
| IC t-stat | 3.21 | 0.31 |
| P&L t-stat, gross, unsmoothed | 0.97 | 0.88 |
| Sharpe, gross, best-net half-life | 0.44 | 0.31 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.19 | 0.17 |
| best-net half-life | 60 | 60 |
| style R² | 0.08 | 0.60 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.44 | **0.48** | -0.08 | 0.03 | 0.03 |
| unsmoothed (h0) | 0.32 | 0.44 | -0.12 | -0.02 | 0.05 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.12 | 0.11 | 0.08 | -0.16 | 0.05 | 0.08 | -0.14 | -0.08 | -0.11 | -0.07 | 0.09 | 0.12 | -0.02 | 0.11 | -0.04 | 0.08 | 0.13 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.00 | 0.32 | -0.01% | 0.58% | 4.6% |
| 2 | -0.04 | 0.24 | -0.10% | 0.46% | 3.7% |
| 5 | -0.05 | 0.21 | -0.13% | 0.42% | 3.4% |
| 10 | -0.05 | 0.21 | -0.12% | 0.40% | 3.1% |
| 20 | 0.01 | 0.26 | 0.02% | 0.37% | 2.9% |
| 40 | 0.13 | 0.38 | 0.30% | 0.35% | 2.8% |
| 60 | 0.19 | 0.44 | 0.42% | 0.34% | 2.7% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.69 | 0.68 | 0.68 | 0.68 | 0.69 | 0.68 | 0.67 | 0.66 | 0.66 | 0.65 | 0.66 | 0.67 | 0.68 | 0.69 | 0.70 | 0.69 | 0.69 | 0.70 | 0.70 | 0.70 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.56 | 1.11 | 0.84 | 0.13 | -0.22 | 1.11 | 0.84 |
| 2013 | 0.84 | 1.52 | 1.26 | 0.98 | 0.64 | 1.52 | 1.26 |
| 2014 | 1.34 | -0.11 | -0.37 | -1.26 | -1.60 | -0.11 | -0.37 |
| 2015 | 1.22 | -0.49 | -0.72 | -0.24 | -0.54 | -0.49 | -0.72 |
| 2016 | -0.02 | 2.24 | 1.94 | 1.96 | 1.59 | 2.24 | 1.94 |
| 2017 | 0.32 | -0.91 | -1.16 | -0.31 | -0.65 | -0.91 | -1.16 |
| 2018 | 0.32 | -0.12 | -0.39 | -0.05 | -0.40 | -0.12 | -0.39 |
| 2019 | 0.84 | 2.39 | 2.17 | 2.29 | 2.00 | 2.39 | 2.17 |
| 2020 | 0.48 | -0.25 | -0.50 | 0.33 | 0.00 | -0.25 | -0.50 |
| 2021 | 0.99 | -0.51 | -0.77 | -0.48 | -0.77 | -0.51 | -0.77 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.44

- Top 1% of name-days: 378% of the gross P&L (25% of the absolute contributions); top 10 names: 74%.
- Returns clipped at ±30%: gross Sharpe 0.45 (return a year 0.95% against 1.01%).
- Against the market: long side 0.83% a year (Sharpe 0.27), short side 0.15% (Sharpe 0.08; positive = its names lagged the market); long share 84%. Raw: long 8.71%, short -7.71%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 49% | 0.49% | 0.24 | 0.46 |
| mid | -6% | -0.06% | -0.04 | 0.33 |
| high | 57% | 0.58% | 0.62 | 0.21 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| AVII@2004-01-02 | SRPT | 0.188% | 18.6% | 2328 |
| CD@2004-01-02 | CAR | 0.174% | 17.2% | 2517 |
| TSLA@2010-06-29 | TSLA | 0.123% | 12.2% | 2517 |
| RCAP@2013-06-05 | RCAP | -0.120% | -11.9% | 252 |
| GEVA@2011-11-04 |  | 0.111% | 11.0% | 669 |
| CAS@2004-01-02 | CAS | -0.106% | -10.6% | 794 |
| TDG@2006-03-15 | TDG | 0.100% | 9.9% | 2517 |
| ITCI@2014-01-31 | ITCI | 0.094% | 9.3% | 1595 |
| ESPR@2013-06-26 | ESPR | 0.092% | 9.1% | 1762 |
| BLNK@2018-02-14 | BLNK | 0.089% | 8.8% | 336 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00518 | 199.7% | 1.0343% | 10.3% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | 0.00404 | 193.5% | 0.7810% | 7.7% |  |
| 2021-11-02 | CD@2004-01-02 | CAR | 0.00641 | 108.3% | 0.6945% | 6.9% |  |
| 2015-05-06 | GEVA@2011-11-04 | GEVA | 0.00499 | 112.2% | 0.5602% | 5.6% |  |
| 2018-09-18 | VKTX@2015-04-29 | VKTX | 0.00605 | 87.3% | 0.5283% | 5.2% |  |
| 2017-09-26 | AXON@2015-06-11 | AXON | 0.00655 | -73.9% | -0.4839% | -4.8% |  |
| 2019-12-09 | ARQL@2004-01-02 | ARQL | 0.00441 | 103.9% | 0.4579% | 4.5% |  |
| 2017-08-10 | BW@2015-07-01 | BW | 0.00620 | -72.3% | -0.4483% | -4.4% |  |
| 2021-07-20 | ARDX@2014-06-19 | ARDX | 0.00600 | -73.9% | -0.4431% | -4.4% |  |
| 2016-01-29 | TMSTw@2014-06-19 | TMST | 0.00535 | 75.0% | 0.4009% | 4.0% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.32

- Top 1% of name-days: 553% of the gross P&L (29% of the absolute contributions); top 10 names: 85%.
- Returns clipped at ±30%: gross Sharpe 0.37 (return a year 0.88% against 0.82%).
- Against the market: long side 0.87% a year (Sharpe 0.25), short side -0.07% (Sharpe -0.03; positive = its names lagged the market); long share 108%. Raw: long 8.75%, short -7.93%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 52% | 0.43% | 0.20 | 0.46 |
| mid | 3% | 0.02% | 0.01 | 0.33 |
| high | 45% | 0.37% | 0.34 | 0.21 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| CD@2004-01-02 | CAR | 0.160% | 19.6% | 2517 |
| BLNK@2018-02-14 | BLNK | 0.129% | 15.8% | 336 |
| AVII@2004-01-02 | SRPT | 0.110% | 13.5% | 2328 |
| GEVA@2011-11-04 |  | 0.110% | 13.5% | 669 |
| CAS@2004-01-02 | CAS | -0.105% | -12.9% | 794 |
| UPWK@2018-10-03 | UPWK | 0.100% | 12.2% | 568 |
| EDIT@2016-02-03 | EDIT | 0.097% | 11.8% | 1219 |
| CWEI@2004-01-02 |  | 0.096% | 11.8% | 1340 |
| MDCO@2004-01-02 |  | 0.094% | 11.5% | 2034 |
| RCAP@2013-06-05 | RCAP | -0.093% | -11.5% | 252 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00445 | 199.7% | 0.8893% | 10.9% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | 0.00383 | 193.5% | 0.7415% | 9.1% |  |
| 2015-05-06 | GEVA@2011-11-04 | GEVA | 0.00650 | 112.2% | 0.7291% | 9.0% |  |
| 2013-11-12 | AVII@2004-01-02 | SRPT | 0.00960 | -64.0% | -0.6147% | -7.5% |  |
| 2021-11-02 | CD@2004-01-02 | CAR | 0.00539 | 108.3% | 0.5838% | 7.2% |  |
| 2018-09-18 | VKTX@2015-04-29 | VKTX | 0.00593 | 87.3% | 0.5176% | 6.4% |  |
| 2021-03-01 | ATNX@2017-06-14 | ATNX | 0.00915 | -54.9% | -0.5022% | -6.2% |  |
| 2018-02-14 | FOSL@2004-01-02 | FOSL | 0.00555 | 87.7% | 0.4867% | 6.0% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00250 | 171.6% | 0.4297% | 5.3% |  |
| 2017-08-10 | BW@2015-07-01 | BW | 0.00584 | -72.3% | -0.4222% | -5.2% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.50 | 0.63 | 0.64 |

## Trials

Trials in this window, every evaluation counted: **14,380**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
