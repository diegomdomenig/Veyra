# r2_fc1_growth_accel_sur__ni

Net-income acceleration: g = SD4(net income) / assets[4], (g - g[1]) standardised by its own previous 8 quarters; held 60 sessions from the release (the old fund_accel line).

Family FU-C, catalogue idea FC1; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=40)** | **-0.06** |
| Sharpe, gross, unsmoothed | -0.06 |
| Sharpe, gross, after momentum and reversal (h=40 / h0) | -0.22 / -0.22 |
| Sharpe, gross, returns clipped at ±30% (h=40 / h0) | -0.04 / -0.10 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 1059% / 14% / -91% |
| rank IC (1 session ahead), mean | 0.0017 |
| IC information ratio, annualised | 0.87 |
| IC t-stat (Newey-West, 10 lags) | 2.51 |
| years with positive IC | 80% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0017 / 2.51 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.20 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | -0.10 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.57 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.58 |
| Sharpe, net, traded one session later | -0.62 |
| Sharpe, net of the cost model ($100M) | -1.02 |
| annual return, net of 5 bps | -0.86% |
| daily turnover | 3.6% |
| cost-model cost a year | 1.12% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.20% / -0.36% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 74% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.93.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | -0.06 | 0.05 |
| best-gross half-life | 40 | 40 |
| Sharpe, gross, unsmoothed | -0.06 | 0.03 |
| residual Sharpe after momentum and reversal | -0.22 | 0.03 |
| Sharpe, gross, returns clipped at ±30% | -0.04 | 0.10 |
| rank IC x 100 | 0.17 | 0.19 |
| IC t-stat | 2.51 | 2.63 |
| P&L t-stat, gross, unsmoothed | -0.20 | 0.09 |
| Sharpe, gross, best-net half-life | -0.10 | 0.05 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.57 | -0.40 |
| best-net half-life | 60 | 40 |
| style R² | 0.25 | 0.28 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=40) | -0.06 | **-0.22** | 0.14 | -0.02 | 0.22 |
| unsmoothed (h0) | -0.06 | -0.22 | 0.07 | 0.02 | 0.08 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.07 | -0.14 | -0.03 | 0.02 | 0.00 | -0.09 | 0.42 | 0.05 | 0.03 | 0.18 | -0.18 | -0.15 | -0.12 | -0.05 | 0.17 | 0.25 | -0.73 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.12 | -0.06 | -1.29% | 0.97% | 7.7% |
| 2 | -1.11 | -0.29 | -1.30% | 0.72% | 5.7% |
| 5 | -1.08 | -0.36 | -1.31% | 0.63% | 5.0% |
| 10 | -0.87 | -0.23 | -1.09% | 0.56% | 4.4% |
| 20 | -0.71 | -0.12 | -0.92% | 0.51% | 4.1% |
| 40 | -0.58 | -0.06 | -0.81% | 0.48% | 3.8% |
| 60 | -0.57 | -0.10 | -0.86% | 0.46% | 3.6% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.17 | 0.10 | 0.09 | 0.09 | 0.06 | 0.06 | 0.05 | 0.05 | 0.06 | 0.08 | 0.09 | 0.08 | 0.07 | 0.05 | 0.06 | 0.06 | 0.06 | 0.08 | 0.07 | 0.07 |

## By year

Sharpe gross / net at the best-gross half-life (h=40), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.19 | 0.27 | -0.31 | 0.02 | -1.06 | 0.35 | -0.22 |
| 2013 | 0.22 | -1.85 | -2.59 | -0.40 | -1.89 | -1.99 | -2.69 |
| 2014 | 0.19 | 0.93 | 0.23 | 0.74 | -0.68 | 0.87 | 0.23 |
| 2015 | 0.51 | 0.12 | -0.42 | 0.77 | -0.38 | 0.14 | -0.35 |
| 2016 | 0.18 | -0.03 | -0.62 | -1.07 | -2.30 | 0.02 | -0.50 |
| 2017 | 0.45 | 0.07 | -0.55 | 2.07 | 0.72 | 0.21 | -0.34 |
| 2018 | 0.04 | -0.89 | -1.49 | -0.40 | -1.67 | -1.11 | -1.65 |
| 2019 | -0.28 | -0.26 | -0.82 | -0.84 | -2.06 | -0.45 | -0.97 |
| 2020 | -0.25 | -0.54 | -0.87 | -1.46 | -2.10 | -0.59 | -0.89 |
| 2021 | 0.41 | 1.58 | 1.07 | 1.37 | 0.37 | 1.50 | 1.03 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=40), gross Sharpe -0.06

- Top 1% of name-days: 1059% of the gross P&L (14% of the absolute contributions); top 10 names: -91%.
- Returns clipped at ±30%: gross Sharpe -0.04 (return a year -0.05% against -0.09%).
- Against the market: long side 0.32% a year (Sharpe 0.32), short side -0.41% (Sharpe -0.39; positive = its names lagged the market); long share -338%. Raw: long 8.19%, short -8.27%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 97% | -0.09% | -0.11 | 0.30 |
| mid | 166% | -0.15% | -0.17 | 0.32 |
| high | -163% | 0.14% | 0.17 | 0.38 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| EDMC@2009-10-02 | EDMC | 0.056% | -63.2% | 125 |
| AXSM@2015-11-19 | AXSM | -0.041% | 47.1% | 695 |
| VNDA@2006-04-12 | VNDA | -0.040% | 45.9% | 2051 |
| MU@2004-01-02 | MU | 0.036% | -41.3% | 2272 |
| CECO@2004-01-02 | PRDO | -0.036% | 40.9% | 708 |
| LE@2014-04-07 | LE | 0.035% | -40.3% | 1545 |
| APPY@2007-08-28 | RIOT | 0.035% | -40.1% | 439 |
| SOLR@2008-07-24 |  | 0.035% | -40.1% | 314 |
| SGMS@2004-01-02 | SGMS | -0.034% | 38.2% | 2088 |
| NFLX@2004-01-02 | NFLX | 0.034% | -38.1% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2017-04-10 | STRP@2013-08-01 | STRP | -0.00149 | 151.2% | -0.2246% | 25.6% |  |
| 2021-07-02 | ALEC@2019-02-07 | ALEC | 0.00342 | 57.1% | 0.1951% | -22.2% |  |
| 2020-03-19 | GES@2004-01-02 | GES | 0.00151 | 124.5% | 0.1885% | -21.5% |  |
| 2012-08-01 | CECO@2004-01-02 | CECO | 0.00822 | -21.7% | -0.1780% | 20.3% |  |
| 2019-06-06 | LJPC@2004-01-02 | LJPC | 0.00189 | 92.5% | 0.1750% | -19.9% |  |
| 2019-12-16 | AXSM@2015-11-19 | AXSM | -0.00242 | 70.5% | -0.1710% | 19.5% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | -0.00117 | 146.0% | -0.1706% | 19.4% |  |
| 2013-11-12 | VNDA@2006-04-12 | VNDA | -0.00176 | 95.9% | -0.1688% | 19.2% |  |
| 2012-04-18 | GNW@2004-05-25 | GNW | 0.00685 | -23.8% | -0.1628% | 18.5% |  |
| 2019-12-03 | BOLD@2016-07-20 | BOLD | 0.00150 | 106.0% | 0.1587% | -18.1% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.06

- Top 1% of name-days: 1042% of the gross P&L (12% of the absolute contributions); top 10 names: -16%.
- Returns clipped at ±30%: gross Sharpe -0.10 (return a year -0.11% against -0.07%).
- Against the market: long side 0.24% a year (Sharpe 0.25), short side -0.31% (Sharpe -0.31; positive = its names lagged the market); long share -305%. Raw: long 8.11%, short -8.18%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 59% | -0.04% | -0.07 | 0.29 |
| mid | 326% | -0.24% | -0.36 | 0.31 |
| high | -285% | 0.21% | 0.31 | 0.40 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| FSLR@2006-11-17 | FSLR | 0.046% | -63.5% | 2263 |
| EDMC@2009-10-02 | EDMC | 0.041% | -55.7% | 120 |
| AXSM@2015-11-19 | AXSM | -0.036% | 49.6% | 635 |
| IPOA@2017-09-29 | SPCE | -0.034% | 46.8% | 436 |
| ESPR@2013-06-26 | ESPR | -0.034% | 46.6% | 1413 |
| NVAX@2004-01-02 | NVAX | -0.034% | 46.3% | 882 |
| UNFI@2004-01-02 | UNFI | 0.033% | -45.1% | 2124 |
| MET@2004-01-02 | MET | 0.032% | -43.6% | 2346 |
| NBR@2004-01-02 | NBR | -0.030% | 41.7% | 1783 |
| RDUS@2014-06-06 | RDUS | 0.029% | -39.3% | 1509 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00114 | 171.6% | 0.1959% | -26.9% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | -0.00119 | 151.2% | -0.1807% | 24.8% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | 0.00077 | 193.5% | 0.1497% | -20.5% |  |
| 2016-01-29 | GGC@2004-01-02 | AXLL | -0.00175 | 83.0% | -0.1454% | 20.0% |  |
| 2012-04-18 | GNW@2004-05-25 | GNW | 0.00577 | -23.8% | -0.1370% | 18.8% |  |
| 2012-08-01 | CECO@2004-01-02 | CECO | 0.00602 | -21.7% | -0.1303% | 17.9% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | -0.00097 | 130.0% | -0.1258% | 17.3% |  |
| 2015-01-20 | FXCM@2010-12-02 | FXCM | 0.00140 | -87.3% | -0.1227% | 16.8% | yes |
| 2012-01-26 | JCP@2004-01-02 | JCP | -0.00645 | 18.8% | -0.1213% | 16.6% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | 0.00118 | 95.2% | 0.1126% | -15.5% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.04 | 0.10 | 0.35 |

## Trials

Trials in this window, every evaluation counted: **11,118**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
