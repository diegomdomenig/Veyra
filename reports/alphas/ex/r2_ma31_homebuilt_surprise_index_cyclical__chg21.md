# r2_ma31_homebuilt_surprise_index_cyclical__chg21

Home-built surprise index x cyclical exposure: first prints of payrolls, unemployment, claims, retail sales, industrial production, capital-goods orders, housing starts, permits, new home sales, the Philadelphia and Empire surveys (strict ALFRED vintages) and GDPNow revisions, each against its real-time trend, standardised, summed and decayed; the index's time-series z-score times the stock's within-industry exposure to cyclical minus defensive sectors: the 21-session change of the index in place of its level.

Family MA, catalogue idea MA31; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=5)** | **0.07** |
| Sharpe, gross, unsmoothed | -0.06 |
| Sharpe, gross, after momentum and reversal (h=5 / h0) | -0.01 / -0.06 |
| Sharpe, gross, returns clipped at ±30% (h=5 / h0) | 0.06 / -0.09 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -97% / 12% / 169% |
| rank IC (1 session ahead), mean | -0.0003 |
| IC information ratio, annualised | -0.07 |
| IC t-stat (Newey-West, 10 lags) | -0.23 |
| years with positive IC | 30% |
| share of names scored exactly 0 (sparse above 50%) | 2% |
| event IC (scored names only), mean / t-stat | -0.0003 / -0.25 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.18 |
| best-net smoothing half-life (sessions) | 10 |
| Sharpe, gross, best-net half-life | 0.04 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.80 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.84 |
| Sharpe, net, traded one session later | -0.78 |
| Sharpe, net of the cost model ($100M) | -2.07 |
| annual return, net of 5 bps | -1.56% |
| daily turnover | 11.0% |
| cost-model cost a year | 4.05% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.61% / -0.55% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 84% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.32.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.07 | -0.19 |
| best-gross half-life | 5 | 2 |
| Sharpe, gross, unsmoothed | -0.06 | -0.28 |
| residual Sharpe after momentum and reversal | -0.01 | -0.23 |
| Sharpe, gross, returns clipped at ±30% | 0.06 | -0.20 |
| rank IC x 100 | -0.03 | -0.05 |
| IC t-stat | -0.23 | -0.22 |
| P&L t-stat, gross, unsmoothed | -0.18 | -0.83 |
| Sharpe, gross, best-net half-life | 0.04 | -0.33 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.80 | -0.64 |
| best-net half-life | 10 | 60 |
| style R² | 0.01 | 0.10 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=5) | 0.07 | **-0.01** | 0.03 | 0.04 | 0.01 |
| unsmoothed (h0) | -0.06 | -0.06 | 0.04 | -0.02 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.00 | -0.00 | 0.03 | 0.02 | 0.01 | 0.05 | 0.05 | -0.04 | 0.03 | -0.01 | -0.04 | -0.07 | -0.04 | -0.05 | 0.05 | 0.01 | -0.84 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.43 | -0.06 | -2.86% | 2.50% | 19.8% |
| 2 | -1.19 | -0.05 | -2.36% | 2.02% | 16.1% |
| 5 | -0.84 | 0.07 | -1.66% | 1.56% | 12.4% |
| 10 | -0.80 | 0.04 | -1.56% | 1.38% | 11.0% |
| 20 | -0.82 | -0.10 | -1.60% | 1.16% | 9.2% |
| 40 | -0.94 | -0.32 | -1.90% | 1.00% | 7.9% |
| 60 | -0.95 | -0.40 | -1.96% | 0.89% | 7.1% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.03 | -0.06 | -0.15 | -0.06 | -0.02 | 0.08 | -0.04 | -0.03 | 0.04 | 0.02 | -0.05 | -0.02 | -0.09 | -0.10 | -0.04 | -0.11 | 0.03 | 0.05 | 0.09 | 0.12 |

## By year

Sharpe gross / net at the best-gross half-life (h=5), unsmoothed (h0) and at the best-net half-life (h=10).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.70 | 1.51 | 0.14 | 2.63 | 1.01 | 1.36 | 0.04 |
| 2013 | -0.03 | -0.82 | -2.35 | -0.83 | -2.50 | -0.07 | -1.66 |
| 2014 | 0.23 | 1.99 | 0.73 | 1.79 | -0.56 | 2.10 | 1.07 |
| 2015 | -0.51 | -0.68 | -1.44 | -1.50 | -2.89 | -0.35 | -0.99 |
| 2016 | -0.08 | -0.29 | -0.89 | 0.31 | -0.58 | 0.06 | -0.57 |
| 2017 | -0.06 | 0.50 | -0.51 | 0.02 | -1.57 | -0.21 | -1.19 |
| 2018 | 0.25 | -0.50 | -1.67 | 0.09 | -2.19 | -0.48 | -1.52 |
| 2019 | -0.22 | 0.97 | 0.11 | -0.75 | -1.87 | 0.73 | -0.01 |
| 2020 | -0.49 | -0.36 | -1.01 | -0.48 | -1.56 | -1.14 | -1.78 |
| 2021 | -0.08 | -0.72 | -1.69 | -0.41 | -1.65 | -0.54 | -1.19 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=5), gross Sharpe 0.07

- Top 1% of name-days: -97% of the gross P&L (12% of the absolute contributions); top 10 names: 169%.
- Returns clipped at ±30%: gross Sharpe 0.06 (return a year 0.11% against 0.15%).
- Against the market: long side 0.52% a year (Sharpe 0.45), short side -0.40% (Sharpe -0.32; positive = its names lagged the market); long share 435%. Raw: long 8.40%, short -8.26%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 354% | 0.51% | 0.51 | 0.31 |
| mid | 94% | 0.14% | 0.14 | 0.33 |
| high | -348% | -0.51% | -0.45 | 0.36 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ENDP@2004-01-02 | ENDP | 0.068% | 46.6% | 1948 |
| SIG@2004-11-16 | SIG | 0.040% | 27.4% | 2517 |
| HOC@2004-01-02 | HFC | 0.039% | 27.1% | 2517 |
| CLB@2004-01-02 | CLB | -0.039% | -27.1% | 2517 |
| XEC@2004-01-02 |  | 0.037% | 25.1% | 2475 |
| HTI@2004-11-01 | HALO | -0.036% | -25.0% | 2517 |
| DVN@2004-01-02 | DVN | 0.036% | 24.7% | 2517 |
| SABR@2014-04-17 | SABR | 0.035% | 23.8% | 1383 |
| THRX@2004-10-05 | INVA | 0.034% | 23.7% | 2517 |
| SCSS@2004-01-02 | SNBR | 0.032% | 22.2% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-12-05 | ENDP@2004-01-02 | ENDP | -0.03498 | -12.4% | 0.4353% | 30.0% |  |
| 2021-02-08 | CLNE@2007-05-25 | CLNE | -0.00911 | 37.8% | -0.3440% | -23.7% |  |
| 2019-12-05 | CLVS@2011-11-16 | CLVS | -0.00917 | -26.9% | 0.2468% | 17.0% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00129 | 171.6% | 0.2221% | 15.3% |  |
| 2019-09-09 | TNDM@2013-11-14 | TNDM | 0.02169 | -9.4% | -0.2030% | -14.0% |  |
| 2016-08-03 | CHK@2004-01-02 | CHK | 0.02231 | 8.0% | 0.1775% | 12.2% |  |
| 2016-09-16 | NVAX@2004-01-02 | NVAX | 0.00198 | -84.5% | -0.1672% | -11.5% | yes |
| 2021-11-29 | KRYS@2017-09-20 | KRYS | -0.00130 | 121.7% | -0.1587% | -10.9% |  |
| 2016-01-07 | WFR@2004-01-02 | SUNE | 0.00402 | -39.4% | -0.1584% | -10.9% |  |
| 2014-11-05 | CHUY@2012-07-24 | CHUY | 0.00488 | -31.5% | -0.1534% | -10.6% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.06

- Top 1% of name-days: 171% of the gross P&L (11% of the absolute contributions); top 10 names: -130%.
- Returns clipped at ±30%: gross Sharpe -0.09 (return a year -0.17% against -0.11%).
- Against the market: long side 0.43% a year (Sharpe 0.37), short side -0.55% (Sharpe -0.45; positive = its names lagged the market); long share -370%. Raw: long 8.30%, short -8.41%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -278% | 0.31% | 0.31 | 0.31 |
| mid | 101% | -0.11% | -0.12 | 0.33 |
| high | 276% | -0.31% | -0.27 | 0.36 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| EXAS@2004-01-02 | EXAS | -0.048% | 42.9% | 2475 |
| CWH@2016-10-07 | CWH | 0.043% | -38.4% | 753 |
| CHEF@2011-07-28 | CHEF | 0.043% | -37.7% | 480 |
| RH@2012-11-02 | RH | 0.038% | -33.8% | 1740 |
| GES@2004-01-02 | GES | 0.037% | -32.9% | 2517 |
| HTI@2004-11-01 | HALO | -0.036% | 31.9% | 2517 |
| ERI@2014-09-22 | CZR | 0.036% | -31.5% | 858 |
| PENN@2004-01-02 | PENN | 0.034% | -29.9% | 2517 |
| XEC@2004-01-02 |  | 0.033% | -29.5% | 2475 |
| FFIV@2004-01-02 | FFIV | -0.033% | 28.9% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00128 | 171.6% | 0.2189% | -19.4% |  |
| 2016-09-16 | NVAX@2004-01-02 | NVAX | 0.00192 | -84.5% | -0.1623% | 14.4% | yes |
| 2021-11-29 | KRYS@2017-09-20 | KRYS | -0.00126 | 121.7% | -0.1528% | 13.5% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00061 | 230.9% | 0.1412% | -12.5% |  |
| 2016-12-12 | OPHT@2013-09-25 | OPHT | -0.00144 | -86.4% | 0.1247% | -11.0% | yes |
| 2020-03-19 | GES@2004-01-02 | GES | 0.00099 | 124.5% | 0.1233% | -10.9% |  |
| 2016-11-11 | PTCT@2013-06-20 | PTCT | -0.00131 | 88.3% | -0.1155% | 10.2% |  |
| 2021-12-22 | ALLK@2018-07-19 | ALLK | -0.00127 | -89.9% | 0.1144% | -10.1% | yes |
| 2014-03-21 | ECYT@2011-02-04 | ECYT | -0.00120 | 92.4% | -0.1113% | 9.9% |  |
| 2018-10-30 | ESIO@2004-01-02 | ESIO | 0.00120 | 91.1% | 0.1096% | -9.7% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.04 | 0.04 | -0.08 |

## Trials

Trials in this window, every evaluation counted: **70,590**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
