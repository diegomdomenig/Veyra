# r2_fs88_line_item_withdrawal__ctrl_ntags

Control: minus log distinct standard XBRL tags in the latest 10-K/10-Q (the dx_reporting_opacity count level), whole universe.

Family FU-S, catalogue idea FS88; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.36** |
| Sharpe, gross, unsmoothed | 0.06 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.24 / -0.08 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.25 / -0.04 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 17% / 12% / 25% |
| rank IC (1 session ahead), mean | 0.0004 |
| IC information ratio, annualised | 0.18 |
| IC t-stat (Newey-West, 10 lags) | 0.54 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0004 / 0.55 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.18 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.36 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.08 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.08 |
| Sharpe, net, traded one session later | 0.10 |
| Sharpe, net of the cost model ($100M) | -0.16 |
| annual return, net of 5 bps | 0.16% |
| daily turnover | 2.2% |
| cost-model cost a year | 0.72% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.46% / 0.22% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 94% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.80.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.36 | 0.06 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | 0.06 | -0.06 |
| residual Sharpe after momentum and reversal | 0.24 | -0.03 |
| Sharpe, gross, returns clipped at ±30% | 0.25 | -0.10 |
| rank IC x 100 | 0.04 | -0.19 |
| IC t-stat | 0.54 | -2.05 |
| P&L t-stat, gross, unsmoothed | 0.18 | -0.19 |
| Sharpe, gross, best-net half-life | 0.36 | 0.06 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.08 | -0.14 |
| best-net half-life | 60 | 60 |
| style R² | 0.56 | 0.67 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.36 | **0.24** | 0.21 | -0.02 | 0.25 |
| unsmoothed (h0) | 0.06 | -0.08 | 0.18 | -0.03 | 0.25 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.16 | -0.12 | 0.28 | -0.05 | 0.05 | -0.03 | 0.44 | 0.04 | 0.36 | -0.00 | -0.31 | -0.45 | -0.45 | -0.56 | 0.29 | 0.56 | 0.52 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.45 | 0.06 | -0.77% | 0.62% | 4.9% |
| 2 | -0.26 | 0.16 | -0.45% | 0.48% | 3.8% |
| 5 | -0.17 | 0.22 | -0.29% | 0.41% | 3.3% |
| 10 | -0.09 | 0.26 | -0.15% | 0.37% | 2.9% |
| 20 | -0.01 | 0.31 | -0.02% | 0.32% | 2.6% |
| 40 | 0.06 | 0.35 | 0.11% | 0.29% | 2.3% |
| 60 | 0.08 | 0.36 | 0.16% | 0.27% | 2.2% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.04 | 0.07 | 0.08 | 0.08 | 0.07 | 0.06 | 0.05 | 0.06 | 0.06 | 0.05 | 0.05 | 0.06 | 0.08 | 0.08 | 0.09 | 0.10 | 0.09 | 0.09 | 0.09 | 0.10 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.07 | -0.83 | -1.17 | -0.61 | -1.18 | -0.83 | -1.17 |
| 2013 | -0.27 | -0.36 | -0.85 | -1.38 | -2.35 | -0.36 | -0.85 |
| 2014 | -0.00 | 0.80 | 0.43 | 0.95 | 0.26 | 0.80 | 0.43 |
| 2015 | 0.30 | 1.48 | 1.20 | 1.13 | 0.65 | 1.48 | 1.20 |
| 2016 | -0.54 | -1.36 | -1.61 | -2.05 | -2.51 | -1.36 | -1.61 |
| 2017 | 0.17 | 1.55 | 1.27 | 0.92 | 0.38 | 1.55 | 1.27 |
| 2018 | 0.48 | 1.86 | 1.49 | 1.55 | 0.86 | 1.86 | 1.49 |
| 2019 | 0.42 | 1.12 | 0.83 | 1.67 | 1.18 | 1.12 | 0.83 |
| 2020 | 0.22 | 1.05 | 0.84 | 0.49 | 0.14 | 1.05 | 0.84 |
| 2021 | -0.28 | -1.67 | -1.97 | -2.13 | -2.64 | -1.67 | -1.97 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.36

- Top 1% of name-days: 17% of the gross P&L (12% of the absolute contributions); top 10 names: 25%.
- Returns clipped at ±30%: gross Sharpe 0.25 (return a year 0.46% against 0.68%).
- Against the market: long side 0.46% a year (Sharpe 0.38), short side 0.22% (Sharpe 0.24; positive = its names lagged the market); long share 68%. Raw: long 8.32%, short -7.64%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 79% | 0.54% | 0.48 | 0.33 |
| mid | 7% | 0.05% | 0.04 | 0.33 |
| high | 14% | 0.09% | 0.11 | 0.34 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| TWP@2004-01-02 | TREX | 0.052% | 7.6% | 2517 |
| TTD@2016-09-21 | TTD | 0.041% | 6.0% | 1070 |
| AMD@2004-01-02 | AMD | 0.040% | 5.9% | 1532 |
| UNFI@2004-01-02 | UNFI | -0.039% | -5.7% | 2517 |
| SPWRA@2008-09-30 | SPWR | -0.039% | -5.7% | 2331 |
| BRK.B@2004-01-02 | BRK.B | 0.038% | 5.6% | 2517 |
| MANH@2004-01-02 | MANH | 0.038% | 5.5% | 2517 |
| ALNY@2004-05-28 | ALNY | 0.037% | 5.5% | 2517 |
| MNK@2013-07-01 | MNK | 0.036% | 5.3% | 1302 |
| CRL@2004-01-02 | CRL | -0.036% | -5.3% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00069 | 295.4% | 0.2038% | 3.0% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | 0.00105 | 168.1% | 0.1773% | 2.6% |  |
| 2014-01-09 | ICPT@2012-10-11 | ICPT | 0.00059 | 281.1% | 0.1664% | 2.5% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00108 | 145.0% | 0.1561% | 2.3% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00066 | 230.9% | 0.1517% | 2.2% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | 0.00095 | 151.2% | 0.1444% | 2.1% |  |
| 2020-03-19 | GES@2004-01-02 | GES | -0.00103 | 124.5% | -0.1278% | -1.9% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | 0.00065 | 193.5% | 0.1260% | 1.9% |  |
| 2016-06-29 | TSRO@2012-06-28 | TSRO | 0.00109 | 108.0% | 0.1175% | 1.7% |  |
| 2020-09-14 | IMMU@2004-01-02 | IMMU | 0.00117 | 98.0% | 0.1148% | 1.7% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.06

- Top 1% of name-days: -238% of the gross P&L (12% of the absolute contributions); top 10 names: 303%.
- Returns clipped at ±30%: gross Sharpe -0.04 (return a year -0.06% against 0.10%).
- Against the market: long side 0.29% a year (Sharpe 0.27), short side -0.19% (Sharpe -0.21; positive = its names lagged the market); long share 283%. Raw: long 8.15%, short -8.05%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 213% | 0.21% | 0.21 | 0.33 |
| mid | 56% | 0.06% | 0.06 | 0.33 |
| high | -169% | -0.17% | -0.22 | 0.34 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| TWP@2004-01-02 | TREX | 0.045% | 45.3% | 2517 |
| AMD@2004-01-02 | AMD | 0.041% | 41.8% | 1532 |
| ALNY@2004-05-28 | ALNY | 0.040% | 40.8% | 2517 |
| STRP@2013-08-01 |  | 0.039% | 39.2% | 565 |
| TTD@2016-09-21 | TTD | 0.037% | 37.4% | 1070 |
| TDW@2004-01-02 | TDW | 0.035% | 35.8% | 1465 |
| BRK.B@2004-01-02 | BRK.B | 0.031% | 31.7% | 2517 |
| ISIS@2004-01-02 | IONS | 0.030% | 30.5% | 2517 |
| ROG@2004-01-02 | ROG | -0.030% | -30.2% | 2517 |
| NBIX@2004-01-02 | NBIX | 0.030% | 30.2% | 2454 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-02-25 | ITMN@2004-01-02 | ITMN | -0.00109 | 170.8% | -0.1856% | -18.8% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | 0.00103 | 168.1% | 0.1726% | 17.5% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00055 | 295.4% | 0.1637% | 16.6% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | 0.00099 | 151.2% | 0.1494% | 15.1% |  |
| 2014-01-09 | ICPT@2012-10-11 | ICPT | 0.00052 | 281.1% | 0.1463% | 14.8% |  |
| 2016-08-08 | MFRM@2011-11-18 | MFRM | -0.00100 | 114.4% | -0.1143% | -11.6% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | 0.00059 | 193.5% | 0.1141% | 11.5% |  |
| 2018-07-26 | SVU@2004-01-02 | SVU | -0.00173 | 65.4% | -0.1134% | -11.5% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00078 | 145.0% | 0.1126% | 11.4% |  |
| 2015-05-06 | GEVA@2011-11-04 | GEVA | 0.00097 | 112.2% | 0.1084% | 11.0% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.02 | 0.10 | 0.15 |

## Trials

Trials in this window, every evaluation counted: **50,948**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
