# r2_ma31_homebuilt_surprise_index_cyclical__cfnai

Home-built surprise index x cyclical exposure: first prints of payrolls, unemployment, claims, retail sales, industrial production, capital-goods orders, housing starts, permits, new home sales, the Philadelphia and Empire surveys (strict ALFRED vintages) and GDPNow revisions, each against its real-time trend, standardised, summed and decayed; the index's time-series z-score times the stock's within-industry exposure to cyclical minus defensive sectors: the latest first print of CFNAIMA3 (z-scored over 360 sessions) in place of the index.

Family MA, catalogue idea MA31; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=10)** | **0.22** |
| Sharpe, gross, unsmoothed | 0.04 |
| Sharpe, gross, after momentum and reversal (h=10 / h0) | 0.25 / -0.03 |
| Sharpe, gross, returns clipped at ±30% (h=10 / h0) | 0.22 / 0.03 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 10% / 11% / 38% |
| rank IC (1 session ahead), mean | 0.0006 |
| IC information ratio, annualised | 0.16 |
| IC t-stat (Newey-West, 10 lags) | 0.45 |
| years with positive IC | 40% |
| share of names scored exactly 0 (sparse above 50%) | 2% |
| event IC (scored names only), mean / t-stat | 0.0006 / 0.42 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.12 |
| best-net smoothing half-life (sessions) | 40 |
| Sharpe, gross, best-net half-life | 0.16 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.16 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.17 |
| Sharpe, net, traded one session later | -0.15 |
| Sharpe, net of the cost model ($100M) | -0.42 |
| annual return, net of 5 bps | -0.30% |
| daily turnover | 2.9% |
| cost-model cost a year | 0.86% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.63% / -0.33% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 78% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.65.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.22 | 0.23 |
| best-gross half-life | 10 | 2 |
| Sharpe, gross, unsmoothed | 0.04 | 0.19 |
| residual Sharpe after momentum and reversal | 0.25 | 0.22 |
| Sharpe, gross, returns clipped at ±30% | 0.22 | 0.22 |
| rank IC x 100 | 0.06 | 0.09 |
| IC t-stat | 0.45 | 0.38 |
| P&L t-stat, gross, unsmoothed | 0.12 | 0.60 |
| Sharpe, gross, best-net half-life | 0.16 | 0.20 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.16 | 0.04 |
| best-net half-life | 40 | 20 |
| style R² | 0.07 | 0.12 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=10) | 0.22 | **0.25** | 0.09 | -0.07 | 0.06 |
| unsmoothed (h0) | 0.04 | -0.03 | 0.09 | -0.01 | 0.04 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.10 | -0.12 | -0.02 | 0.00 | 0.01 | -0.08 | 0.16 | 0.14 | 0.10 | 0.01 | -0.08 | -0.13 | -0.10 | -0.10 | 0.06 | 0.07 | -0.01 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.40 | 0.04 | -0.76% | 0.60% | 4.8% |
| 2 | -0.44 | 0.01 | -0.83% | 0.62% | 4.9% |
| 5 | -0.33 | 0.08 | -0.65% | 0.57% | 4.5% |
| 10 | -0.17 | 0.22 | -0.33% | 0.53% | 4.2% |
| 20 | -0.29 | 0.07 | -0.54% | 0.44% | 3.5% |
| 40 | -0.16 | 0.16 | -0.30% | 0.36% | 2.9% |
| 60 | -0.20 | 0.10 | -0.38% | 0.33% | 2.6% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.06 | 0.05 | 0.08 | 0.10 | 0.08 | 0.13 | 0.14 | 0.16 | 0.18 | 0.19 | 0.20 | 0.18 | 0.14 | 0.12 | 0.09 | 0.07 | 0.09 | 0.07 | 0.08 | 0.07 |

## By year

Sharpe gross / net at the best-gross half-life (h=10), unsmoothed (h0) and at the best-net half-life (h=40).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.52 | -1.29 | -1.54 | -0.88 | -1.35 | -1.31 | -1.54 |
| 2013 | -0.45 | -0.07 | -1.09 | -1.53 | -2.47 | -0.95 | -1.73 |
| 2014 | -0.05 | -0.23 | -0.98 | 0.11 | -0.64 | -0.64 | -1.02 |
| 2015 | 0.79 | 1.47 | 1.17 | 1.22 | 0.92 | 1.79 | 1.52 |
| 2016 | 0.14 | 0.40 | 0.11 | -0.23 | -0.56 | -0.22 | -0.48 |
| 2017 | -0.16 | -0.56 | -1.07 | -0.52 | -1.00 | -1.12 | -1.47 |
| 2018 | -0.52 | -0.81 | -1.30 | -0.70 | -1.28 | -0.83 | -1.27 |
| 2019 | 0.23 | 0.09 | -0.18 | -0.13 | -0.39 | 0.04 | -0.22 |
| 2020 | 0.73 | 1.07 | 0.73 | 1.40 | 0.95 | 1.90 | 1.63 |
| 2021 | -0.02 | 0.14 | -0.22 | -0.21 | -0.64 | 0.08 | -0.25 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=10), gross Sharpe 0.22

- Top 1% of name-days: 10% of the gross P&L (11% of the absolute contributions); top 10 names: 38%.
- Returns clipped at ±30%: gross Sharpe 0.22 (return a year 0.42% against 0.43%).
- Against the market: long side 0.68% a year (Sharpe 0.58), short side -0.26% (Sharpe -0.22; positive = its names lagged the market); long share 160%. Raw: long 7.95%, short -7.52%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 1% | 0.01% | 0.01 | 0.29 |
| mid | 34% | 0.15% | 0.15 | 0.30 |
| high | 65% | 0.28% | 0.26 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| HA@2004-01-02 | HA | 0.030% | 6.9% | 2312 |
| TMSTw@2014-06-19 | TMST | 0.029% | 6.7% | 857 |
| DVN@2004-01-02 | DVN | -0.028% | -6.4% | 2312 |
| EHTH@2006-10-13 | EHTH | 0.027% | 6.4% | 1619 |
| MCFT@2015-07-17 | MCFT | 0.027% | 6.3% | 438 |
| MGNX@2013-10-10 | MGNX | 0.027% | 6.2% | 1425 |
| PRTA@2012-12-21 | PRTA | 0.026% | 6.1% | 1593 |
| LXU@2004-01-02 | LXU | 0.025% | 5.9% | 1387 |
| ABMD@2004-01-02 | ABMD | -0.025% | -5.9% | 2312 |
| KSS@2004-01-02 | KSS | 0.024% | 5.6% | 2312 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00133 | 171.6% | -0.2286% | -5.3% |  |
| 2016-09-16 | NVAX@2004-01-02 | NVAX | -0.00196 | -84.5% | 0.1659% | 3.9% | yes |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00071 | 230.9% | 0.1630% | 3.8% |  |
| 2021-11-29 | KRYS@2017-09-20 | KRYS | -0.00129 | 121.7% | -0.1573% | -3.7% |  |
| 2017-12-18 | BETR@2015-08-05 | BETR | -0.00203 | 71.6% | -0.1456% | -3.4% |  |
| 2020-03-19 | GES@2004-01-02 | GES | 0.00117 | 124.5% | 0.1451% | 3.4% |  |
| 2017-11-06 | CRC@2014-12-01 | CRC | 0.00728 | 17.4% | 0.1263% | 3.0% |  |
| 2013-07-09 | YELL@2004-01-02 | YRCW | -0.00921 | 13.7% | -0.1261% | -2.9% |  |
| 2021-12-22 | ALLK@2018-07-19 | ALLK | -0.00133 | -89.9% | 0.1196% | 2.8% | yes |
| 2018-10-30 | ESIO@2004-01-02 | ESIO | -0.00121 | 91.1% | -0.1098% | -2.6% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.04

- Top 1% of name-days: -192% of the gross P&L (11% of the absolute contributions); top 10 names: -162%.
- Returns clipped at ±30%: gross Sharpe 0.03 (return a year 0.05% against 0.07%).
- Against the market: long side 0.52% a year (Sharpe 0.45), short side -0.45% (Sharpe -0.39; positive = its names lagged the market); long share 760%. Raw: long 7.79%, short -7.72%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -12% | -0.01% | -0.01 | 0.29 |
| mid | -211% | -0.15% | -0.16 | 0.30 |
| high | 323% | 0.23% | 0.21 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| EXAS@2004-01-02 | EXAS | -0.032% | -44.8% | 2312 |
| DK@2006-05-04 | DK | -0.032% | -43.9% | 2312 |
| HA@2004-01-02 | HA | 0.030% | 41.1% | 2312 |
| ABMD@2004-01-02 | ABMD | -0.029% | -39.6% | 2312 |
| BHL@2004-01-02 | BHLB | -0.028% | -38.5% | 1048 |
| EHTH@2006-10-13 | EHTH | 0.027% | 37.2% | 1619 |
| KRA@2009-12-17 | KRA | -0.027% | -36.8% | 2312 |
| OZRK@2004-01-02 | OZK | -0.026% | -36.4% | 2312 |
| INSM@2004-01-02 | INSM | -0.026% | -36.3% | 1740 |
| LXU@2004-01-02 | LXU | 0.026% | 35.7% | 1387 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00128 | 171.6% | 0.2189% | 30.3% |  |
| 2016-09-16 | NVAX@2004-01-02 | NVAX | -0.00192 | -84.5% | 0.1623% | 22.5% | yes |
| 2021-11-29 | KRYS@2017-09-20 | KRYS | -0.00126 | 121.7% | -0.1528% | -21.2% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00061 | 230.9% | 0.1412% | 19.6% |  |
| 2016-12-12 | OPHT@2013-09-25 | OPHT | 0.00144 | -86.4% | -0.1247% | -17.3% | yes |
| 2020-03-19 | GES@2004-01-02 | GES | -0.00099 | 124.5% | -0.1233% | -17.1% |  |
| 2016-11-11 | PTCT@2013-06-20 | PTCT | 0.00131 | 88.3% | 0.1155% | 16.0% |  |
| 2021-12-22 | ALLK@2018-07-19 | ALLK | -0.00127 | -89.9% | 0.1144% | 15.8% | yes |
| 2014-03-21 | ECYT@2011-02-04 | ECYT | -0.00120 | 92.4% | -0.1113% | -15.4% |  |
| 2018-10-30 | ESIO@2004-01-02 | ESIO | -0.00120 | 91.1% | -0.1096% | -15.2% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.00 | 0.13 | 0.07 |

## Trials

Trials in this window, every evaluation counted: **71,171**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
