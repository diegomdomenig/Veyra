# r2_al62_tech_peer_momentum__ctrl_rnd_l1_1530_xown

AL62 placebo: as ``__l1_1530_xown`` with each company's peers drawn at random from E_pat (same number and weights), redrawn monthly.

Family AL, catalogue idea AL62; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.05** |
| Sharpe, gross, unsmoothed | -0.31 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.02 / -0.35 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | -0.01 / -0.40 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 19% / 15% / -282% |
| rank IC (1 session ahead), mean | 0.0001 |
| IC information ratio, annualised | 0.05 |
| IC t-stat (Newey-West, 10 lags) | 0.16 |
| years with positive IC | 40% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0001 / 0.16 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.95 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.05 |
| Sharpe, net of 5 bps/side, best-net half-life | -1.14 |
| Sharpe, net of 5 bps/side, best-gross half-life | -1.14 |
| Sharpe, net, traded one session later | -0.92 |
| Sharpe, net of the cost model ($100M) | -4.00 |
| annual return, net of 5 bps | -2.59% |
| daily turnover | 19.4% |
| cost-model cost a year | 9.26% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.94% / -1.87% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 34% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.97.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.05 | 0.02 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | -0.31 | -0.20 |
| residual Sharpe after momentum and reversal | 0.02 | -0.01 |
| Sharpe, gross, returns clipped at ±30% | -0.01 | -0.09 |
| rank IC x 100 | 0.01 | 0.03 |
| IC t-stat | 0.16 | 0.43 |
| P&L t-stat, gross, unsmoothed | -0.95 | -0.61 |
| Sharpe, gross, best-net half-life | 0.05 | 0.02 |
| Sharpe, net of 5 bps/side, best-net half-life | -1.14 | -1.13 |
| best-net half-life | 60 | 60 |
| style R² | 0.01 | 0.01 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.05 | **0.02** | 0.00 | 0.01 | 0.00 |
| unsmoothed (h0) | -0.31 | -0.35 | 0.02 | 0.01 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.01 | 0.01 | -0.01 | 0.00 | 0.04 | -0.02 | 0.01 | 0.00 | 0.04 | -0.02 | -0.00 | -0.04 | 0.02 | -0.07 | 0.03 | 0.01 | -1.14 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -10.98 | -0.31 | -17.60% | 16.85% | 133.7% |
| 2 | -6.21 | -0.21 | -10.66% | 10.04% | 79.7% |
| 5 | -4.17 | -0.16 | -7.40% | 6.87% | 54.5% |
| 10 | -2.94 | -0.09 | -5.46% | 5.04% | 40.0% |
| 20 | -2.06 | -0.04 | -4.04% | 3.72% | 29.5% |
| 40 | -1.43 | 0.02 | -3.04% | 2.82% | 22.4% |
| 60 | -1.14 | 0.05 | -2.59% | 2.44% | 19.4% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.01 | 0.07 | -0.08 | -0.01 | 0.03 | 0.04 | -0.00 | -0.02 | -0.16 | 0.04 | 0.13 | 0.00 | -0.03 | -0.03 | 0.03 | -0.12 | -0.01 | 0.04 | 0.10 | -0.03 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.12 | 0.08 | -0.86 | -1.53 | -12.36 | 0.08 | -0.86 |
| 2013 | -0.03 | -0.31 | -1.80 | -1.15 | -14.09 | -0.31 | -1.80 |
| 2014 | -0.24 | -0.09 | -1.07 | 0.35 | -11.47 | -0.09 | -1.07 |
| 2015 | 0.43 | -0.79 | -2.16 | 0.98 | -10.71 | -0.79 | -2.16 |
| 2016 | -0.03 | -0.55 | -1.84 | 0.46 | -11.25 | -0.55 | -1.84 |
| 2017 | -0.20 | 1.07 | -0.29 | -0.73 | -12.31 | 1.07 | -0.29 |
| 2018 | 0.05 | 1.99 | 0.56 | -1.73 | -11.96 | 1.99 | 0.56 |
| 2019 | 0.18 | -0.20 | -1.42 | 0.55 | -9.95 | -0.20 | -1.42 |
| 2020 | -0.10 | -0.17 | -1.21 | -0.34 | -8.17 | -0.17 | -1.21 |
| 2021 | -0.06 | -0.28 | -1.48 | 0.06 | -10.25 | -0.28 | -1.48 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.05

- Top 1% of name-days: 19% of the gross P&L (15% of the absolute contributions); top 10 names: -282%.
- Returns clipped at ±30%: gross Sharpe -0.01 (return a year -0.02% against 0.11%).
- Against the market: long side 1.94% a year (Sharpe 0.71), short side -1.87% (Sharpe -0.69; positive = its names lagged the market); long share 2936%. Raw: long 9.82%, short -9.71%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 498% | 0.52% | 0.37 | 0.26 |
| mid | -332% | -0.35% | -0.20 | 0.30 |
| high | -65% | -0.07% | -0.06 | 0.44 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ICPT@2012-10-11 | ICPT | -0.174% | -165.6% | 2014 |
| ITCI@2014-01-31 | ITCI | -0.138% | -131.3% | 1595 |
| SEDG@2015-03-26 | SEDG | 0.103% | 98.4% | 1449 |
| AVAN@2008-04-07 | CLDX | -0.101% | -95.7% | 837 |
| SNCR@2006-06-15 | SNCR | 0.094% | 89.5% | 1342 |
| UBNT@2011-10-14 | UI | 0.092% | 88.0% | 2184 |
| CGEN@2004-01-02 | CGEN | -0.087% | -83.1% | 421 |
| SPWRA@2008-09-30 | SPWR | -0.085% | -80.8% | 2331 |
| SGMO@2004-01-02 | SGMO | -0.081% | -76.7% | 1808 |
| EXEL@2004-01-02 | EXEL | 0.079% | 75.3% | 1659 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00943 | 199.7% | 1.8840% | 179.6% |  |
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00659 | 281.1% | -1.8521% | -176.5% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00261 | 295.4% | 0.7717% | 73.5% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00375 | 193.5% | -0.7264% | -69.2% |  |
| 2019-02-25 | ONCE@2015-01-30 | ONCE | 0.00579 | 120.1% | 0.6950% | 66.2% |  |
| 2013-02-08 | SNCR@2006-06-15 | SNCR | 0.03369 | 19.6% | 0.6600% | 62.9% |  |
| 2013-03-04 | FOE@2004-01-02 | FOE | -0.02039 | 30.8% | -0.6273% | -59.8% |  |
| 2012-12-10 | AVAN@2008-04-07 | CLDX | -0.02004 | 25.5% | -0.5118% | -48.8% |  |
| 2021-02-03 | FUV@2017-09-21 | FUV | 0.02551 | 19.1% | 0.4875% | 46.5% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | -0.00364 | 130.4% | -0.4741% | -45.2% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.31

- Top 1% of name-days: 93% of the gross P&L (11% of the absolute contributions); top 10 names: -8%.
- Returns clipped at ±30%: gross Sharpe -0.40 (return a year -0.61% against -0.50%).
- Against the market: long side 0.94% a year (Sharpe 0.39), short side -1.44% (Sharpe -0.61; positive = its names lagged the market); long share -188%. Raw: long 8.82%, short -9.32%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 26% | -0.13% | -0.12 | 0.24 |
| mid | 4% | -0.02% | -0.02 | 0.30 |
| high | 70% | -0.35% | -0.38 | 0.46 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| HTI@2004-11-01 | HALO | 0.095% | -19.0% | 2517 |
| UBNT@2011-10-14 | UI | 0.072% | -14.5% | 2184 |
| ITCI@2014-01-31 | ITCI | -0.069% | 13.9% | 1595 |
| TSLA@2010-06-29 | TSLA | -0.064% | 12.8% | 2517 |
| IRTC@2016-10-20 | IRTC | 0.062% | -12.4% | 652 |
| COTY@2013-06-13 | COTY | 0.061% | -12.3% | 1424 |
| MTSI@2012-03-15 | MTSI | -0.061% | 12.2% | 1723 |
| RDUS@2014-06-06 | RDUS | -0.060% | 12.1% | 1660 |
| DERM@2014-10-03 |  | 0.058% | -11.7% | 748 |
| RETA@2016-05-26 | RETA | -0.055% | 11.1% | 837 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00221 | 171.6% | 0.3791% | -7.6% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | 0.00224 | 168.1% | 0.3772% | -7.6% |  |
| 2019-02-25 | ONCE@2015-01-30 | ONCE | 0.00285 | 120.1% | 0.3417% | -6.9% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00098 | 295.4% | -0.2891% | 5.8% |  |
| 2012-04-19 | HGSI@2004-01-02 | HGSI | 0.00267 | 97.6% | 0.2606% | -5.2% |  |
| 2015-09-16 | ITCI@2014-01-31 | ITCI | -0.00292 | 86.9% | -0.2537% | 5.1% |  |
| 2015-12-10 | BLT@2004-01-02 | BLT | -0.00284 | 84.2% | -0.2391% | 4.8% |  |
| 2018-10-30 | ESIO@2004-01-02 | ESIO | -0.00260 | 91.1% | -0.2369% | 4.7% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | 0.00182 | 130.0% | 0.2360% | -4.7% |  |
| 2014-03-21 | ECYT@2011-02-04 | ECYT | 0.00248 | 92.4% | 0.2288% | -4.6% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.13 | 0.10 | -0.13 |

## Trials

Trials in this window, every evaluation counted: **56,254**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
