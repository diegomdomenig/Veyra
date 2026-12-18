# r2_ma31_homebuilt_surprise_index_cyclical__nosurv

Home-built surprise index x cyclical exposure: first prints of payrolls, unemployment, claims, retail sales, industrial production, capital-goods orders, housing starts, permits, new home sales, the Philadelphia and Empire surveys (strict ALFRED vintages) and GDPNow revisions, each against its real-time trend, standardised, summed and decayed; the index's time-series z-score times the stock's within-industry exposure to cyclical minus defensive sectors: without the two regional surveys (strict vintages only from 2014-15).

Family MA, catalogue idea MA31; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=5)** | **0.33** |
| Sharpe, gross, unsmoothed | 0.23 |
| Sharpe, gross, after momentum and reversal (h=5 / h0) | 0.30 / 0.21 |
| Sharpe, gross, returns clipped at ±30% (h=5 / h0) | 0.28 / 0.18 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 1% / 11% / -9% |
| rank IC (1 session ahead), mean | 0.0008 |
| IC information ratio, annualised | 0.20 |
| IC t-stat (Newey-West, 10 lags) | 0.59 |
| years with positive IC | 70% |
| share of names scored exactly 0 (sparse above 50%) | 2% |
| event IC (scored names only), mean / t-stat | 0.0008 / 0.58 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.68 |
| best-net smoothing half-life (sessions) | 5 |
| Sharpe, gross, best-net half-life | 0.33 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.52 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.52 |
| Sharpe, net, traded one session later | -0.66 |
| Sharpe, net of the cost model ($100M) | -1.83 |
| annual return, net of 5 bps | -1.02% |
| daily turnover | 11.1% |
| cost-model cost a year | 4.26% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.79% / -0.15% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 84% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.55.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.33 | 0.28 |
| best-gross half-life | 5 | 10 |
| Sharpe, gross, unsmoothed | 0.23 | 0.12 |
| residual Sharpe after momentum and reversal | 0.30 | 0.20 |
| Sharpe, gross, returns clipped at ±30% | 0.28 | 0.27 |
| rank IC x 100 | 0.08 | 0.06 |
| IC t-stat | 0.59 | 0.26 |
| P&L t-stat, gross, unsmoothed | 0.68 | 0.34 |
| Sharpe, gross, best-net half-life | 0.33 | 0.28 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.52 | -0.07 |
| best-net half-life | 5 | 10 |
| style R² | 0.01 | 0.02 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=5) | 0.33 | **0.30** | -0.00 | 0.02 | 0.00 |
| unsmoothed (h0) | 0.23 | 0.21 | 0.01 | 0.01 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.04 | 0.04 | 0.00 | -0.02 | 0.02 | 0.01 | -0.01 | -0.02 | 0.05 | 0.01 | -0.01 | -0.00 | 0.02 | -0.01 | 0.03 | 0.01 | -0.61 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.84 | 0.23 | -1.67% | 1.86% | 14.8% |
| 2 | -0.75 | 0.22 | -1.52% | 1.71% | 13.6% |
| 5 | -0.52 | 0.33 | -1.02% | 1.40% | 11.1% |
| 10 | -0.65 | 0.08 | -1.25% | 1.16% | 9.2% |
| 20 | -0.70 | -0.08 | -1.34% | 0.94% | 7.5% |
| 40 | -0.70 | -0.19 | -1.34% | 0.73% | 5.8% |
| 60 | -0.70 | -0.26 | -1.38% | 0.62% | 4.9% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.08 | 0.04 | 0.09 | 0.17 | 0.05 | 0.00 | -0.07 | -0.03 | -0.03 | -0.04 | -0.10 | -0.05 | -0.00 | -0.06 | -0.14 | -0.14 | -0.14 | -0.21 | -0.24 | -0.10 |

## By year

Sharpe gross / net at the best-gross half-life (h=5), unsmoothed (h0) and at the best-net half-life (h=5).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.91 | 2.61 | 1.64 | 3.23 | 1.98 | 2.61 | 1.64 |
| 2013 | 0.14 | 1.19 | -0.35 | 0.73 | -0.82 | 1.19 | -0.35 |
| 2014 | 0.31 | 0.73 | -0.82 | 0.75 | -1.22 | 0.73 | -0.82 |
| 2015 | -0.73 | 0.01 | -0.50 | -1.02 | -1.72 | 0.01 | -0.50 |
| 2016 | 0.32 | -0.10 | -0.60 | 0.43 | -0.28 | -0.10 | -0.60 |
| 2017 | 0.22 | -0.27 | -1.02 | 0.76 | -0.36 | -0.27 | -1.02 |
| 2018 | 0.02 | 0.01 | -1.36 | 0.19 | -1.94 | 0.01 | -1.36 |
| 2019 | -0.15 | 0.75 | -0.21 | -0.44 | -1.45 | 0.75 | -0.21 |
| 2020 | -0.46 | -0.16 | -0.55 | -0.20 | -0.71 | -0.16 | -0.55 |
| 2021 | 0.17 | -0.06 | -1.21 | -0.40 | -1.60 | -0.06 | -1.21 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=5), gross Sharpe 0.33

- Top 1% of name-days: 1% of the gross P&L (11% of the absolute contributions); top 10 names: -9%.
- Returns clipped at ±30%: gross Sharpe 0.28 (return a year 0.54% against 0.63%).
- Against the market: long side 0.79% a year (Sharpe 0.66), short side -0.15% (Sharpe -0.13; positive = its names lagged the market); long share 124%. Raw: long 8.66%, short -8.02%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 66% | 0.42% | 0.41 | 0.31 |
| mid | 10% | 0.06% | 0.06 | 0.33 |
| high | 24% | 0.15% | 0.13 | 0.36 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| LPI@2011-12-15 | LPI | -0.060% | -9.5% | 1281 |
| OSTK@2004-01-02 | OSTK | 0.056% | 8.9% | 2181 |
| PTCT@2013-06-20 | PTCT | 0.055% | 8.7% | 1509 |
| SGMO@2004-01-02 | SGMO | -0.043% | -6.7% | 1890 |
| CLNE@2007-05-25 | CLNE | -0.035% | -5.5% | 1136 |
| ANGI@2011-11-17 | ANGI | -0.030% | -4.8% | 1718 |
| SCSS@2004-01-02 | SNBR | 0.030% | 4.8% | 2517 |
| KRA@2009-12-17 | KRA | -0.028% | -4.5% | 2475 |
| NVAX@2004-01-02 | NVAX | -0.027% | -4.3% | 985 |
| SM@2004-01-02 | SM | 0.027% | 4.2% | 2307 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-08-04 | LPI@2011-12-15 | LPI | 0.05515 | -10.8% | -0.5970% | -9.4% |  |
| 2020-07-02 | OSTK@2004-01-02 | OSTK | 0.03718 | 11.2% | 0.4155% | 6.6% |  |
| 2017-09-05 | SGMO@2004-01-02 | SGMO | 0.07416 | -4.9% | -0.3643% | -5.7% |  |
| 2019-08-08 | TRHC@2016-09-29 | TRHC | 0.03025 | 7.8% | 0.2372% | 3.7% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00129 | 171.6% | 0.2221% | 3.5% |  |
| 2021-02-03 | CLNE@2007-05-25 | CLNE | -0.00749 | 22.5% | -0.1688% | -2.7% |  |
| 2016-09-16 | NVAX@2004-01-02 | NVAX | 0.00196 | -84.5% | -0.1660% | -2.6% | yes |
| 2017-09-05 | INSM@2004-01-02 | INSM | -0.00137 | 119.6% | -0.1642% | -2.6% |  |
| 2021-11-29 | KRYS@2017-09-20 | KRYS | 0.00132 | 121.7% | 0.1604% | 2.5% |  |
| 2017-01-12 | AAOI@2013-09-26 | AAOI | -0.00489 | 31.4% | -0.1536% | -2.4% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.23

- Top 1% of name-days: -11% of the gross P&L (11% of the absolute contributions); top 10 names: 37%.
- Returns clipped at ±30%: gross Sharpe 0.18 (return a year 0.34% against 0.45%).
- Against the market: long side 0.72% a year (Sharpe 0.60), short side -0.26% (Sharpe -0.22; positive = its names lagged the market); long share 158%. Raw: long 8.58%, short -8.13%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 67% | 0.30% | 0.30 | 0.31 |
| mid | -1% | -0.00% | -0.00 | 0.33 |
| high | 34% | 0.15% | 0.13 | 0.36 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| PTCT@2013-06-20 | PTCT | 0.054% | 12.1% | 1509 |
| MTDR@2012-02-02 | MTDR | 0.039% | 8.6% | 1677 |
| ERI@2014-09-22 | CZR | 0.034% | 7.7% | 858 |
| CHEF@2011-07-28 | CHEF | 0.031% | 6.9% | 480 |
| SM@2004-01-02 | SM | 0.029% | 6.5% | 2307 |
| ANGI@2011-11-17 | ANGI | -0.028% | -6.3% | 1718 |
| CWH@2016-10-07 | CWH | 0.028% | 6.2% | 753 |
| PKw@2016-12-13 | PK | 0.028% | 6.2% | 711 |
| RUTH@2005-08-09 | RUTH | -0.025% | -5.6% | 756 |
| DXCM@2005-04-14 | DXCM | -0.024% | -5.4% | 2328 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00128 | 171.6% | 0.2189% | 4.9% |  |
| 2016-09-16 | NVAX@2004-01-02 | NVAX | 0.00192 | -84.5% | -0.1623% | -3.6% | yes |
| 2021-11-29 | KRYS@2017-09-20 | KRYS | -0.00126 | 121.7% | -0.1528% | -3.4% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00061 | 230.9% | 0.1412% | 3.2% |  |
| 2016-12-12 | OPHT@2013-09-25 | OPHT | 0.00144 | -86.4% | -0.1247% | -2.8% | yes |
| 2020-03-19 | GES@2004-01-02 | GES | -0.00099 | 124.5% | -0.1233% | -2.8% |  |
| 2016-11-11 | PTCT@2013-06-20 | PTCT | 0.00131 | 88.3% | 0.1155% | 2.6% |  |
| 2021-12-22 | ALLK@2018-07-19 | ALLK | -0.00127 | -89.9% | 0.1144% | 2.6% | yes |
| 2014-03-21 | ECYT@2011-02-04 | ECYT | -0.00120 | 92.4% | -0.1113% | -2.5% |  |
| 2018-10-30 | ESIO@2004-01-02 | ESIO | 0.00120 | 91.1% | 0.1096% | 2.5% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.09 | 0.06 | 0.08 |

## Trials

Trials in this window, every evaluation counted: **70,856**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
