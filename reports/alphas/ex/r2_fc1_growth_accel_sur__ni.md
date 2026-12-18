# r2_fc1_growth_accel_sur__ni

Net-income acceleration: g = SD4(net income) / assets[4], (g - g[1]) standardised by its own previous 8 quarters; held 60 sessions from the release (the old fund_accel line).

Family FU-C, catalogue idea FC1; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=40)** | **-0.10** |
| Sharpe, gross, unsmoothed | -0.11 |
| Sharpe, gross, after momentum and reversal (h=40 / h0) | -0.25 / -0.27 |
| Sharpe, gross, returns clipped at ±30% (h=40 / h0) | -0.07 / -0.15 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 802% / 14% / 57% |
| rank IC (1 session ahead), mean | 0.0016 |
| IC information ratio, annualised | 0.82 |
| IC t-stat (Newey-West, 10 lags) | 2.40 |
| years with positive IC | 80% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0016 / 2.41 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.34 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | -0.11 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.58 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.62 |
| Sharpe, net, traded one session later | -0.60 |
| Sharpe, net of the cost model ($100M) | -1.02 |
| annual return, net of 5 bps | -0.87% |
| daily turnover | 3.6% |
| cost-model cost a year | 1.12% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.27% / -0.44% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 73% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.93.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | -0.10 | 0.04 |
| best-gross half-life | 40 | 40 |
| Sharpe, gross, unsmoothed | -0.11 | 0.00 |
| residual Sharpe after momentum and reversal | -0.25 | 0.04 |
| Sharpe, gross, returns clipped at ±30% | -0.07 | 0.09 |
| rank IC x 100 | 0.16 | 0.18 |
| IC t-stat | 2.40 | 2.59 |
| P&L t-stat, gross, unsmoothed | -0.34 | 0.00 |
| Sharpe, gross, best-net half-life | -0.11 | 0.04 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.58 | -0.41 |
| best-net half-life | 60 | 40 |
| style R² | 0.24 | 0.27 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=40) | -0.10 | **-0.25** | 0.14 | -0.02 | 0.22 |
| unsmoothed (h0) | -0.11 | -0.27 | 0.07 | 0.02 | 0.08 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.07 | -0.13 | -0.03 | 0.03 | -0.00 | -0.09 | 0.41 | 0.07 | 0.04 | 0.17 | -0.18 | -0.15 | -0.12 | -0.06 | 0.17 | 0.24 | -0.70 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.17 | -0.11 | -1.35% | 0.97% | 7.7% |
| 2 | -1.17 | -0.34 | -1.37% | 0.72% | 5.7% |
| 5 | -1.17 | -0.44 | -1.40% | 0.63% | 5.0% |
| 10 | -0.95 | -0.31 | -1.19% | 0.56% | 4.4% |
| 20 | -0.79 | -0.19 | -1.02% | 0.52% | 4.1% |
| 40 | -0.62 | -0.10 | -0.86% | 0.48% | 3.8% |
| 60 | -0.58 | -0.11 | -0.87% | 0.46% | 3.6% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.16 | 0.09 | 0.08 | 0.08 | 0.05 | 0.05 | 0.04 | 0.04 | 0.05 | 0.07 | 0.08 | 0.06 | 0.05 | 0.03 | 0.03 | 0.04 | 0.03 | 0.06 | 0.05 | 0.05 |

## By year

Sharpe gross / net at the best-gross half-life (h=40), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.12 | -0.34 | -0.95 | -0.13 | -1.25 | -0.15 | -0.75 |
| 2013 | 0.21 | -1.92 | -2.67 | -0.57 | -2.06 | -2.01 | -2.71 |
| 2014 | 0.21 | 1.02 | 0.33 | 0.75 | -0.69 | 0.97 | 0.32 |
| 2015 | 0.51 | 0.09 | -0.45 | 0.75 | -0.39 | 0.12 | -0.37 |
| 2016 | 0.18 | -0.03 | -0.61 | -1.13 | -2.35 | 0.01 | -0.50 |
| 2017 | 0.45 | 0.16 | -0.45 | 2.11 | 0.76 | 0.32 | -0.21 |
| 2018 | 0.04 | -0.95 | -1.54 | -0.34 | -1.62 | -1.15 | -1.70 |
| 2019 | -0.30 | -0.36 | -0.92 | -0.94 | -2.14 | -0.60 | -1.12 |
| 2020 | -0.26 | -0.41 | -0.73 | -1.52 | -2.16 | -0.42 | -0.71 |
| 2021 | 0.41 | 1.61 | 1.10 | 1.37 | 0.37 | 1.58 | 1.11 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=40), gross Sharpe -0.10

- Top 1% of name-days: 802% of the gross P&L (14% of the absolute contributions); top 10 names: 57%.
- Returns clipped at ±30%: gross Sharpe -0.07 (return a year -0.09% against -0.14%).
- Against the market: long side 0.35% a year (Sharpe 0.35), short side -0.49% (Sharpe -0.45; positive = its names lagged the market); long share -247%. Raw: long 8.21%, short -8.35%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 94% | -0.13% | -0.16 | 0.30 |
| mid | 93% | -0.13% | -0.15 | 0.31 |
| high | -86% | 0.12% | 0.14 | 0.39 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| AXSM@2015-11-19 | AXSM | -0.042% | 30.8% | 695 |
| VNDA@2006-04-12 | VNDA | -0.040% | 29.6% | 2051 |
| ACI@2004-01-02 | ACI | -0.036% | 26.8% | 353 |
| NFLX@2004-01-02 | NFLX | 0.036% | -26.4% | 2517 |
| MU@2004-01-02 | MU | 0.036% | -26.4% | 2272 |
| APPY@2007-08-28 | RIOT | 0.035% | -26.2% | 439 |
| SOLR@2008-07-24 |  | 0.035% | -25.8% | 314 |
| SGMS@2004-01-02 | SGMS | -0.034% | 25.2% | 2088 |
| SPWRA@2008-09-30 | SPWR | -0.034% | 24.9% | 2200 |
| SFIX@2017-11-17 | SFIX | -0.033% | 24.0% | 519 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2017-04-10 | STRP@2013-08-01 | STRP | -0.00149 | 151.2% | -0.2259% | 16.7% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | -0.00144 | 146.0% | -0.2101% | 15.5% |  |
| 2021-07-02 | ALEC@2019-02-07 | ALEC | 0.00341 | 57.1% | 0.1950% | -14.4% |  |
| 2012-04-18 | GNW@2004-05-25 | GNW | 0.00807 | -23.8% | -0.1918% | 14.2% |  |
| 2020-03-19 | GES@2004-01-02 | GES | 0.00153 | 124.5% | 0.1907% | -14.1% |  |
| 2019-06-06 | LJPC@2004-01-02 | LJPC | 0.00190 | 92.5% | 0.1753% | -12.9% |  |
| 2019-12-16 | AXSM@2015-11-19 | AXSM | -0.00245 | 70.5% | -0.1727% | 12.8% |  |
| 2013-11-12 | VNDA@2006-04-12 | VNDA | -0.00174 | 95.9% | -0.1665% | 12.3% |  |
| 2019-12-03 | BOLD@2016-07-20 | BOLD | 0.00151 | 106.0% | 0.1603% | -11.8% |  |
| 2018-09-18 | VKTX@2015-04-29 | VKTX | -0.00180 | 87.3% | -0.1569% | 11.6% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.11

- Top 1% of name-days: 624% of the gross P&L (12% of the absolute contributions); top 10 names: 90%.
- Returns clipped at ±30%: gross Sharpe -0.15 (return a year -0.16% against -0.12%).
- Against the market: long side 0.22% a year (Sharpe 0.23), short side -0.35% (Sharpe -0.34; positive = its names lagged the market); long share -175%. Raw: long 8.10%, short -8.22%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 97% | -0.12% | -0.19 | 0.29 |
| mid | 167% | -0.21% | -0.32 | 0.31 |
| high | -164% | 0.20% | 0.30 | 0.41 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| FSLR@2006-11-17 | FSLR | 0.052% | -41.3% | 2263 |
| AXSM@2015-11-19 | AXSM | -0.036% | 29.1% | 635 |
| MET@2004-01-02 | MET | 0.035% | -28.3% | 2346 |
| IPOA@2017-09-29 | SPCE | -0.034% | 27.4% | 436 |
| ESPR@2013-06-26 | ESPR | -0.034% | 27.3% | 1413 |
| NVAX@2004-01-02 | NVAX | -0.033% | 26.8% | 882 |
| UNFI@2004-01-02 | UNFI | 0.033% | -26.4% | 2124 |
| NBR@2004-01-02 | NBR | -0.032% | 25.7% | 1783 |
| WDC@2004-01-02 | WDC | -0.031% | 24.8% | 2365 |
| JOYG@2004-01-02 |  | -0.031% | 24.6% | 1244 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00114 | 171.6% | 0.1957% | -15.7% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | -0.00120 | 151.2% | -0.1812% | 14.6% |  |
| 2012-04-18 | GNW@2004-05-25 | GNW | 0.00718 | -23.8% | -0.1707% | 13.7% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | 0.00078 | 193.5% | 0.1501% | -12.1% |  |
| 2016-01-29 | GGC@2004-01-02 | AXLL | -0.00176 | 83.0% | -0.1458% | 11.7% |  |
| 2012-01-26 | JCP@2004-01-02 | JCP | -0.00718 | 18.8% | -0.1348% | 10.8% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | -0.00096 | 130.0% | -0.1251% | 10.0% |  |
| 2015-01-20 | FXCM@2010-12-02 | FXCM | 0.00140 | -87.3% | -0.1221% | 9.8% | yes |
| 2012-05-21 | CBE@2004-01-02 | CBE | -0.00481 | 25.1% | -0.1210% | 9.7% |  |
| 2012-08-01 | CECO@2004-01-02 | CECO | 0.00528 | -21.7% | -0.1143% | 9.2% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.07 | 0.12 | 0.35 |

## Trials

Trials in this window, every evaluation counted: **56,758**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
