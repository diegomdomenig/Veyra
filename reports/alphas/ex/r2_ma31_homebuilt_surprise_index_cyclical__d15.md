# r2_ma31_homebuilt_surprise_index_cyclical__d15

Home-built surprise index x cyclical exposure: first prints of payrolls, unemployment, claims, retail sales, industrial production, capital-goods orders, housing starts, permits, new home sales, the Philadelphia and Empire surveys (strict ALFRED vintages) and GDPNow revisions, each against its real-time trend, standardised, summed and decayed; the index's time-series z-score times the stock's within-industry exposure to cyclical minus defensive sectors: decay 15 sessions.

Family MA, catalogue idea MA31; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=5)** | **0.45** |
| Sharpe, gross, unsmoothed | 0.39 |
| Sharpe, gross, after momentum and reversal (h=5 / h0) | 0.40 / 0.39 |
| Sharpe, gross, returns clipped at ±30% (h=5 / h0) | 0.42 / 0.32 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 6% / 11% / 3% |
| rank IC (1 session ahead), mean | 0.0010 |
| IC information ratio, annualised | 0.26 |
| IC t-stat (Newey-West, 10 lags) | 0.77 |
| years with positive IC | 70% |
| share of names scored exactly 0 (sparse above 50%) | 2% |
| event IC (scored names only), mean / t-stat | 0.0010 / 0.74 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.17 |
| best-net smoothing half-life (sessions) | 5 |
| Sharpe, gross, best-net half-life | 0.45 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.43 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.43 |
| Sharpe, net, traded one session later | -0.66 |
| Sharpe, net of the cost model ($100M) | -1.84 |
| annual return, net of 5 bps | -0.84% |
| daily turnover | 11.8% |
| cost-model cost a year | 4.59% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.98% / -0.09% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 84% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.62.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.45 | 0.18 |
| best-gross half-life | 5 | 5 |
| Sharpe, gross, unsmoothed | 0.39 | -0.06 |
| residual Sharpe after momentum and reversal | 0.40 | 0.10 |
| Sharpe, gross, returns clipped at ±30% | 0.42 | 0.16 |
| rank IC x 100 | 0.10 | -0.01 |
| IC t-stat | 0.77 | -0.04 |
| P&L t-stat, gross, unsmoothed | 1.17 | -0.17 |
| Sharpe, gross, best-net half-life | 0.45 | 0.18 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.43 | -0.24 |
| best-net half-life | 5 | 5 |
| style R² | 0.01 | 0.02 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=5) | 0.45 | **0.40** | 0.00 | 0.04 | 0.00 |
| unsmoothed (h0) | 0.39 | 0.39 | 0.01 | -0.01 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.03 | 0.03 | -0.00 | 0.01 | 0.02 | 0.04 | 0.00 | -0.04 | 0.04 | -0.02 | -0.01 | -0.01 | -0.02 | -0.02 | 0.02 | 0.01 | -0.52 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.84 | 0.39 | -1.68% | 2.18% | 17.3% |
| 2 | -0.67 | 0.35 | -1.37% | 1.82% | 14.5% |
| 5 | -0.43 | 0.45 | -0.84% | 1.49% | 11.8% |
| 10 | -0.53 | 0.28 | -1.02% | 1.30% | 10.4% |
| 20 | -0.84 | -0.15 | -1.63% | 1.09% | 8.6% |
| 40 | -0.76 | -0.21 | -1.48% | 0.82% | 6.5% |
| 60 | -0.72 | -0.23 | -1.44% | 0.73% | 5.8% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.10 | 0.06 | 0.08 | 0.17 | 0.14 | -0.01 | -0.12 | -0.15 | -0.06 | -0.09 | -0.09 | -0.03 | -0.00 | -0.02 | -0.06 | -0.16 | -0.13 | -0.13 | -0.07 | -0.03 |

## By year

Sharpe gross / net at the best-gross half-life (h=5), unsmoothed (h0) and at the best-net half-life (h=5).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 1.18 | 3.41 | 2.24 | 4.17 | 2.31 | 3.41 | 2.24 |
| 2013 | 0.16 | 0.55 | -1.04 | 0.41 | -1.43 | 0.55 | -1.04 |
| 2014 | 0.45 | 2.57 | 1.06 | 1.93 | -0.14 | 2.57 | 1.06 |
| 2015 | -0.29 | -0.81 | -1.53 | -0.42 | -1.52 | -0.81 | -1.53 |
| 2016 | 0.09 | 0.21 | -0.33 | 0.32 | -0.46 | 0.21 | -0.33 |
| 2017 | 0.06 | 0.37 | -0.32 | 0.49 | -0.88 | 0.37 | -0.32 |
| 2018 | 0.15 | -0.21 | -1.61 | 0.68 | -1.16 | -0.21 | -1.61 |
| 2019 | -0.34 | 1.33 | 0.16 | -0.34 | -1.52 | 1.33 | 0.16 |
| 2020 | -0.54 | -0.16 | -0.54 | -0.47 | -1.00 | -0.16 | -0.54 |
| 2021 | 0.08 | -0.67 | -1.65 | -0.59 | -2.00 | -0.67 | -1.65 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=5), gross Sharpe 0.45

- Top 1% of name-days: 6% of the gross P&L (11% of the absolute contributions); top 10 names: 3%.
- Returns clipped at ±30%: gross Sharpe 0.42 (return a year 0.82% against 0.89%).
- Against the market: long side 0.98% a year (Sharpe 0.81), short side -0.09% (Sharpe -0.08; positive = its names lagged the market); long share 110%. Raw: long 8.85%, short -7.95%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 83% | 0.74% | 0.73 | 0.31 |
| mid | 28% | 0.25% | 0.25 | 0.33 |
| high | -11% | -0.10% | -0.09 | 0.36 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| IMGN@2004-01-02 | IMGN | 0.062% | 6.9% | 1508 |
| CLNE@2007-05-25 | CLNE | -0.052% | -5.8% | 1136 |
| PTCT@2013-06-20 | PTCT | 0.049% | 5.4% | 1509 |
| ANGI@2011-11-17 | ANGI | -0.039% | -4.4% | 1718 |
| SCSS@2004-01-02 | SNBR | 0.031% | 3.4% | 2517 |
| OMI@2004-01-02 | OMI | -0.029% | -3.3% | 2367 |
| HOC@2004-01-02 | HFC | 0.029% | 3.3% | 2517 |
| HIIQ@2013-02-08 |  | -0.029% | -3.2% | 438 |
| MCFT@2015-07-17 | MCFT | 0.027% | 3.0% | 438 |
| NVAX@2004-01-02 | NVAX | -0.026% | -2.9% | 985 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-02-06 | IMGN@2004-01-02 | IMGN | 0.04147 | 13.7% | 0.5667% | 6.3% |  |
| 2021-02-08 | CLNE@2007-05-25 | CLNE | -0.01021 | 37.8% | -0.3856% | -4.3% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00129 | 171.6% | 0.2221% | 2.5% |  |
| 2013-02-04 | TQNT@2004-01-02 | TQNT | 0.04217 | -4.2% | -0.1767% | -2.0% |  |
| 2016-09-16 | NVAX@2004-01-02 | NVAX | 0.00196 | -84.5% | -0.1660% | -1.9% | yes |
| 2021-11-29 | KRYS@2017-09-20 | KRYS | -0.00130 | 121.7% | -0.1581% | -1.8% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00065 | 230.9% | 0.1506% | 1.7% |  |
| 2021-02-19 | PBF@2012-12-13 | PBF | -0.01023 | 14.6% | -0.1491% | -1.7% |  |
| 2020-03-19 | GES@2004-01-02 | GES | -0.00118 | 124.5% | -0.1468% | -1.6% |  |
| 2018-04-06 | ARWR@2004-09-03 | ARWR | -0.02076 | -7.0% | 0.1455% | 1.6% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.39

- Top 1% of name-days: 6% of the gross P&L (11% of the absolute contributions); top 10 names: 34%.
- Returns clipped at ±30%: gross Sharpe 0.32 (return a year 0.62% against 0.75%).
- Against the market: long side 0.87% a year (Sharpe 0.73), short side -0.11% (Sharpe -0.09; positive = its names lagged the market); long share 115%. Raw: long 8.74%, short -7.98%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 85% | 0.64% | 0.63 | 0.31 |
| mid | 32% | 0.24% | 0.25 | 0.33 |
| high | -17% | -0.13% | -0.11 | 0.36 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| MTDR@2012-02-02 | MTDR | 0.056% | 7.4% | 1677 |
| PTCT@2013-06-20 | PTCT | 0.044% | 5.8% | 1509 |
| ERI@2014-09-22 | CZR | 0.043% | 5.6% | 858 |
| PENN@2004-01-02 | PENN | 0.040% | 5.4% | 2517 |
| CHEF@2011-07-28 | CHEF | 0.040% | 5.3% | 480 |
| ANGI@2011-11-17 | ANGI | -0.039% | -5.2% | 1718 |
| XEC@2004-01-02 |  | 0.037% | 4.9% | 2475 |
| GES@2004-01-02 | GES | 0.035% | 4.7% | 2517 |
| TPX@2004-01-02 | TPX | 0.035% | 4.7% | 2517 |
| SPLK@2012-04-19 | SPLK | -0.035% | -4.6% | 1866 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00128 | 171.6% | 0.2189% | 2.9% |  |
| 2016-09-16 | NVAX@2004-01-02 | NVAX | 0.00192 | -84.5% | -0.1623% | -2.2% | yes |
| 2021-11-29 | KRYS@2017-09-20 | KRYS | -0.00126 | 121.7% | -0.1528% | -2.0% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00061 | 230.9% | 0.1412% | 1.9% |  |
| 2016-12-12 | OPHT@2013-09-25 | OPHT | -0.00144 | -86.4% | 0.1247% | 1.7% | yes |
| 2020-03-19 | GES@2004-01-02 | GES | 0.00099 | 124.5% | 0.1233% | 1.6% |  |
| 2016-11-11 | PTCT@2013-06-20 | PTCT | 0.00131 | 88.3% | 0.1155% | 1.5% |  |
| 2021-12-22 | ALLK@2018-07-19 | ALLK | -0.00127 | -89.9% | 0.1144% | 1.5% | yes |
| 2014-03-21 | ECYT@2011-02-04 | ECYT | -0.00120 | 92.4% | -0.1113% | -1.5% |  |
| 2018-10-30 | ESIO@2004-01-02 | ESIO | 0.00120 | 91.1% | 0.1096% | 1.5% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.17 | 0.17 | -0.03 |

## Trials

Trials in this window, every evaluation counted: **70,520**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
