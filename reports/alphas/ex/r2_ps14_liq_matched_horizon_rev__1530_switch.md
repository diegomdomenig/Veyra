# r2_ps14_liq_matched_horizon_rev__1530_switch

__switch ending at 15:30 of t.

Family PS, catalogue idea PS14; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=2)** | **0.76** |
| Sharpe, gross, unsmoothed | 0.75 |
| Sharpe, gross, after momentum and reversal (h=2 / h0) | 0.21 / 0.16 |
| Sharpe, gross, returns clipped at ±30% (h=2 / h0) | 0.83 / 0.81 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 55% / 13% / -0% |
| rank IC (1 session ahead), mean | 0.0033 |
| IC information ratio, annualised | 0.80 |
| IC t-stat (Newey-West, 10 lags) | 2.17 |
| years with positive IC | 90% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0033 / 2.17 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.09 |
| best-net smoothing half-life (sessions) | 10 |
| Sharpe, gross, best-net half-life | 0.69 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.10 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.38 |
| Sharpe, net, traded one session later | -0.01 |
| Sharpe, net of the cost model ($100M) | -0.64 |
| annual return, net of 5 bps | 0.44% |
| daily turnover | 17.7% |
| cost-model cost a year | 5.35% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.52% / 1.39% |
| beta to the equal-weighted market | 0.08 |
| universe coverage | 98% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.91.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.76 | 0.51 |
| best-gross half-life | 2 | 2 |
| Sharpe, gross, unsmoothed | 0.75 | 0.47 |
| residual Sharpe after momentum and reversal | 0.21 | -0.15 |
| Sharpe, gross, returns clipped at ±30% | 0.83 | 0.55 |
| rank IC x 100 | 0.33 | 0.39 |
| IC t-stat | 2.17 | 2.16 |
| P&L t-stat, gross, unsmoothed | 2.09 | 1.45 |
| Sharpe, gross, best-net half-life | 0.69 | 0.42 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.10 | 0.00 |
| best-net half-life | 10 | 10 |
| style R² | 0.59 | 0.56 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=2) | 0.76 | **0.21** | -0.06 | 0.94 | 0.78 |
| unsmoothed (h0) | 0.75 | 0.16 | -0.00 | 0.83 | 0.73 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.38 | 0.38 | 0.04 | -0.11 | 0.07 | 0.25 | -0.26 | -0.62 | -0.03 | -0.31 | 0.15 | 0.27 | 0.17 | 0.18 | -0.02 | 0.59 | -0.94 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.59 | 0.75 | -5.78% | 8.26% | 65.6% |
| 2 | -0.38 | 0.76 | -1.51% | 4.32% | 34.3% |
| 5 | -0.04 | 0.75 | -0.16% | 2.99% | 23.7% |
| 10 | 0.10 | 0.69 | 0.44% | 2.22% | 17.7% |
| 20 | 0.05 | 0.48 | 0.20% | 1.65% | 13.1% |
| 40 | -0.12 | 0.19 | -0.57% | 1.24% | 9.9% |
| 60 | -0.22 | 0.05 | -1.07% | 1.07% | 8.5% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.33 | 0.03 | 0.07 | -0.01 | -0.07 | -0.08 | -0.08 | -0.04 | -0.09 | -0.04 | 0.06 | 0.09 | 0.01 | -0.05 | -0.13 | -0.05 | 0.02 | -0.04 | -0.08 | -0.08 |

## By year

Sharpe gross / net at the best-gross half-life (h=2), unsmoothed (h0) and at the best-net half-life (h=10).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.23 | 2.03 | -0.47 | 1.61 | -3.78 | 2.29 | 1.27 |
| 2013 | 0.34 | 0.47 | -2.41 | 1.31 | -5.05 | -0.57 | -1.73 |
| 2014 | 0.02 | -0.56 | -2.22 | -0.80 | -4.49 | -0.92 | -1.63 |
| 2015 | 0.29 | -0.03 | -1.55 | 0.61 | -2.80 | -0.57 | -1.23 |
| 2016 | 0.33 | 1.02 | -0.68 | 0.89 | -2.60 | 1.77 | 0.96 |
| 2017 | 0.74 | 1.07 | -1.15 | 1.13 | -3.80 | 0.98 | -0.02 |
| 2018 | 0.49 | 1.69 | -0.58 | 2.06 | -2.59 | 0.30 | -0.67 |
| 2019 | -0.16 | -0.10 | -1.92 | -0.81 | -4.52 | 1.60 | 0.75 |
| 2020 | 0.90 | 1.69 | 1.19 | 1.81 | 0.80 | 1.28 | 1.00 |
| 2021 | 0.10 | 0.72 | -0.18 | 0.30 | -1.56 | 0.94 | 0.44 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=2), gross Sharpe 0.76

- Top 1% of name-days: 55% of the gross P&L (13% of the absolute contributions); top 10 names: -0%.
- Returns clipped at ±30%: gross Sharpe 0.83 (return a year 3.21% against 3.06%).
- Against the market: long side 1.56% a year (Sharpe 0.66), short side 1.50% (Sharpe 0.79; positive = its names lagged the market); long share 51%. Raw: long 9.43%, short -6.37%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 27% | 0.82% | 0.59 | 0.31 |
| mid | 46% | 1.42% | 0.88 | 0.35 |
| high | 27% | 0.82% | 0.50 | 0.34 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | -0.037% | -1.2% | 2285 |
| ITCI@2014-01-31 | ITCI | -0.036% | -1.2% | 1595 |
| INSM@2004-01-02 | INSM | 0.032% | 1.1% | 2055 |
| ICPT@2012-10-11 | ICPT | -0.032% | -1.1% | 2014 |
| GCO@2004-01-02 | GCO | 0.029% | 1.0% | 2517 |
| PCR@2004-01-02 | TPC | 0.029% | 1.0% | 2517 |
| GLNG@2004-01-02 | GLNG | 0.029% | 0.9% | 2517 |
| AMC@2013-12-18 | AMC | -0.026% | -0.9% | 1491 |
| CRBP@2015-04-16 | CRBP | 0.026% | 0.9% | 859 |
| BOOT@2014-10-30 | BOOT | -0.026% | -0.9% | 1471 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00128 | 281.1% | -0.3602% | -1.2% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00150 | 193.5% | -0.2911% | -1.0% |  |
| 2021-01-27 | GME@2004-01-02 | GME | -0.00162 | 134.8% | -0.2189% | -0.7% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00121 | 171.6% | 0.2070% | 0.7% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | -0.00207 | 95.2% | -0.1971% | -0.6% |  |
| 2013-07-15 | LEAP@2005-06-29 | LEAP | -0.00153 | 112.4% | -0.1717% | -0.6% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.00119 | 130.4% | 0.1556% | 0.5% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | -0.00086 | 168.1% | -0.1452% | -0.5% |  |
| 2021-01-26 | GME@2004-01-02 | GME | -0.00151 | 92.7% | -0.1401% | -0.5% |  |
| 2012-12-05 | MMR@2004-01-02 | MMR | 0.00161 | 87.0% | 0.1398% | 0.5% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.75

- Top 1% of name-days: 43% of the gross P&L (12% of the absolute contributions); top 10 names: -4%.
- Returns clipped at ±30%: gross Sharpe 0.81 (return a year 2.81% against 2.73%).
- Against the market: long side 1.21% a year (Sharpe 0.62), short side 1.52% (Sharpe 0.85; positive = its names lagged the market); long share 44%. Raw: long 9.09%, short -6.36%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 47% | 1.29% | 0.98 | 0.32 |
| mid | 38% | 1.05% | 0.70 | 0.34 |
| high | 14% | 0.39% | 0.27 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | -0.045% | -1.6% | 2285 |
| GCO@2004-01-02 | GCO | 0.035% | 1.3% | 2517 |
| ITCI@2014-01-31 | ITCI | -0.032% | -1.2% | 1595 |
| CWEI@2004-01-02 |  | -0.028% | -1.0% | 1336 |
| IPOA@2017-09-29 | SPCE | -0.026% | -0.9% | 545 |
| ICPT@2012-10-11 | ICPT | -0.025% | -0.9% | 2013 |
| HOLI@2008-08-01 | HOLI | 0.025% | 0.9% | 2390 |
| TDSC@2004-01-02 | DDD | -0.023% | -0.9% | 2434 |
| SIG@2004-11-16 | SIG | 0.023% | 0.9% | 2517 |
| OSTK@2004-01-02 | OSTK | -0.023% | -0.8% | 2180 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00093 | 281.1% | -0.2623% | -1.0% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00099 | 193.5% | -0.1916% | -0.7% |  |
| 2021-01-27 | GME@2004-01-02 | GME | -0.00129 | 134.8% | -0.1739% | -0.6% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00058 | 295.4% | 0.1714% | 0.6% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | -0.00172 | 95.2% | -0.1635% | -0.6% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00101 | 145.0% | 0.1470% | 0.5% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00083 | 171.6% | 0.1425% | 0.5% |  |
| 2013-07-15 | LEAP@2005-06-29 | LEAP | -0.00102 | 112.4% | -0.1142% | -0.4% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | 0.00091 | 119.6% | 0.1088% | 0.4% |  |
| 2021-01-26 | GME@2004-01-02 | GME | -0.00113 | 92.7% | -0.1044% | -0.4% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.29 | 0.29 | 0.38 |

## Trials

Trials in this window, every evaluation counted: **10,446**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
