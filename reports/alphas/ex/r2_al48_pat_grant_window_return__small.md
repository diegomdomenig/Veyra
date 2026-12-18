# r2_al48_pat_grant_window_return__small

AL48: market verdict on grant days, r_g = 3-day industry-adjusted return from the grant Tuesday / (sqrt 3 * sigma63), clipped +-4, usable from g+3; E_pat (5+ patents in 3 years); names in E without a grant week score 0; G over 26 weeks; E_pat names in the lower half of the universe by dollar volume only.

Family AL, catalogue idea AL48; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=40)** | **0.04** |
| Sharpe, gross, unsmoothed | -0.06 |
| Sharpe, gross, after momentum and reversal (h=40 / h0) | -0.07 / -0.10 |
| Sharpe, gross, returns clipped at ±30% (h=40 / h0) | 0.01 / -0.19 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -1147% / 12% / -19% |
| rank IC (1 session ahead), mean | -0.0003 |
| IC information ratio, annualised | -0.08 |
| IC t-stat (Newey-West, 10 lags) | -0.25 |
| years with positive IC | 60% |
| share of names scored exactly 0 (sparse above 50%) | 9% |
| event IC (scored names only), mean / t-stat | -0.0003 / -0.20 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.19 |
| best-net smoothing half-life (sessions) | 40 |
| Sharpe, gross, best-net half-life | 0.04 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.17 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.17 |
| Sharpe, net, traded one session later | -0.17 |
| Sharpe, net of the cost model ($100M) | -0.66 |
| annual return, net of 5 bps | -0.56% |
| daily turnover | 3.4% |
| cost-model cost a year | 2.02% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 2.19% / -2.05% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 14% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.97.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.04 | 0.05 |
| best-gross half-life | 40 | 40 |
| Sharpe, gross, unsmoothed | -0.06 | -0.11 |
| residual Sharpe after momentum and reversal | -0.07 | 0.02 |
| Sharpe, gross, returns clipped at ±30% | 0.01 | 0.02 |
| rank IC x 100 | -0.03 | -0.01 |
| IC t-stat | -0.25 | -0.06 |
| P&L t-stat, gross, unsmoothed | -0.19 | -0.34 |
| Sharpe, gross, best-net half-life | 0.04 | 0.05 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.17 | -0.14 |
| best-net half-life | 40 | 40 |
| style R² | 0.13 | 0.16 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=40) | 0.04 | **-0.07** | 0.25 | -0.04 | 0.13 |
| unsmoothed (h0) | -0.06 | -0.10 | 0.20 | -0.08 | 0.08 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.05 | -0.05 | 0.01 | 0.05 | -0.02 | -0.07 | 0.32 | 0.06 | 0.11 | 0.12 | -0.12 | -0.10 | -0.11 | -0.11 | 0.10 | 0.13 | -0.19 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.43 | -0.06 | -1.41% | 0.96% | 7.6% |
| 2 | -0.43 | -0.14 | -1.41% | 0.70% | 5.5% |
| 5 | -0.39 | -0.14 | -1.29% | 0.59% | 4.7% |
| 10 | -0.30 | -0.06 | -0.98% | 0.52% | 4.2% |
| 20 | -0.21 | 0.01 | -0.70% | 0.47% | 3.8% |
| 40 | -0.17 | 0.04 | -0.56% | 0.43% | 3.4% |
| 60 | -0.19 | 0.01 | -0.63% | 0.41% | 3.2% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.03 | -0.07 | -0.06 | -0.07 | -0.08 | -0.09 | -0.07 | -0.07 | -0.07 | -0.09 | -0.06 | -0.06 | -0.03 | 0.01 | -0.01 | 0.02 | 0.03 | 0.05 | 0.07 | 0.06 |

## By year

Sharpe gross / net at the best-gross half-life (h=40), unsmoothed (h0) and at the best-net half-life (h=40).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.66 | 0.20 | -0.01 | -0.87 | -1.31 | 0.20 | -0.01 |
| 2013 | 0.22 | 1.19 | 0.95 | 1.45 | 0.99 | 1.19 | 0.95 |
| 2014 | -0.22 | -0.75 | -1.00 | -0.28 | -0.74 | -0.75 | -1.00 |
| 2015 | -0.32 | -1.16 | -1.39 | -1.04 | -1.44 | -1.16 | -1.39 |
| 2016 | 0.30 | 1.37 | 1.11 | 0.56 | 0.15 | 1.37 | 1.11 |
| 2017 | 0.04 | -1.25 | -1.44 | -1.18 | -1.56 | -1.25 | -1.44 |
| 2018 | 0.44 | 0.78 | 0.57 | 0.61 | 0.25 | 0.78 | 0.57 |
| 2019 | 0.61 | 0.68 | 0.50 | 1.39 | 1.07 | 0.68 | 0.50 |
| 2020 | 0.05 | 0.02 | -0.15 | -0.09 | -0.36 | 0.02 | -0.15 |
| 2021 | -0.77 | -0.65 | -0.85 | -1.37 | -1.72 | -0.65 | -0.85 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=40), gross Sharpe 0.04

- Top 1% of name-days: -1147% of the gross P&L (12% of the absolute contributions); top 10 names: -19%.
- Returns clipped at ±30%: gross Sharpe 0.01 (return a year 0.04% against 0.11%).
- Against the market: long side 2.19% a year (Sharpe 0.59), short side -2.05% (Sharpe -0.59; positive = its names lagged the market); long share 1593%. Raw: long 10.03%, short -9.91%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 227% | 0.26% | 0.11 | 0.56 |
| mid | -226% | -0.26% | -0.12 | 0.43 |
| high | 99% | 0.11% | 0.28 | 0.01 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| SGMS@2004-01-02 | SGMS | -0.201% | -174.8% | 2037 |
| SPWRA@2008-09-30 | SPWR | 0.180% | 156.9% | 1148 |
| HTI@2004-11-01 | HALO | -0.152% | -132.5% | 2432 |
| ZONA@2004-01-02 | RPRX | 0.151% | 131.6% | 673 |
| AMRS@2010-09-28 | AMRS | 0.149% | 129.5% | 245 |
| GEVA@2011-11-04 | GEVA | -0.141% | -122.6% | 521 |
| MSTR@2004-01-02 | MSTR | -0.141% | -122.3% | 2181 |
| SEDG@2015-03-26 | SEDG | 0.137% | 119.0% | 749 |
| FOLD@2007-05-31 | FOLD | -0.137% | -118.9% | 1348 |
| GPAC@2015-10-29 | PRPL | 0.132% | 115.0% | 441 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2013-03-28 | ZONA@2004-01-02 | RPRX | 0.01432 | 76.3% | 1.0931% | 95.2% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | -0.00783 | 119.6% | -0.9363% | -81.5% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | -0.00542 | 168.1% | -0.9104% | -79.3% |  |
| 2020-12-14 | ARVN@2018-09-27 | ARVN | -0.00886 | 95.1% | -0.8419% | -73.3% |  |
| 2014-01-09 | ICPT@2012-10-11 | ICPT | 0.00281 | 281.1% | 0.7887% | 68.7% |  |
| 2019-02-25 | ONCE@2015-01-30 | ONCE | 0.00650 | 120.1% | 0.7809% | 68.0% |  |
| 2015-05-06 | GEVA@2011-11-04 | GEVA | -0.00619 | 112.2% | -0.6940% | -60.4% |  |
| 2020-12-09 | ITEK@2015-02-18 | RCKT | 0.00771 | 83.4% | 0.6427% | 56.0% |  |
| 2017-12-22 | RXDX@2014-03-14 | RXDX | 0.00876 | 72.7% | 0.6366% | 55.4% |  |
| 2014-03-21 | ECYT@2011-02-04 | ECYT | 0.00681 | 92.4% | 0.6295% | 54.8% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.06

- Top 1% of name-days: 113% of the gross P&L (12% of the absolute contributions); top 10 names: 13%.
- Returns clipped at ±30%: gross Sharpe -0.19 (return a year -0.59% against -0.20%).
- Against the market: long side 1.64% a year (Sharpe 0.44), short side -1.83% (Sharpe -0.52; positive = its names lagged the market); long share -860%. Raw: long 9.50%, short -9.71%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -50% | 0.10% | 0.04 | 0.63 |
| mid | 150% | -0.31% | -0.15 | 0.37 |
| high | 1% | -0.00% | -0.31 | 0.00 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| SGMS@2004-01-02 | SGMS | -0.206% | 100.5% | 1782 |
| ZONA@2004-01-02 | RPRX | 0.183% | -89.4% | 667 |
| PRTA@2012-12-21 | PRTA | 0.178% | -87.0% | 1330 |
| HTI@2004-11-01 | HALO | -0.165% | 80.4% | 2231 |
| ARM@2004-01-02 | MTOR | -0.161% | 78.4% | 2090 |
| CPS@2013-10-17 | CPS | 0.142% | -69.5% | 1421 |
| AFFY@2006-12-15 | AFFY | 0.142% | -69.4% | 224 |
| MCFT@2015-07-17 | MCFT | -0.139% | 67.8% | 755 |
| OSTK@2004-01-02 | OSTK | -0.121% | 58.9% | 501 |
| RACK@2005-06-10 | SGI | 0.119% | -58.0% | 943 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.00813 | 130.4% | 1.0603% | -51.8% |  |
| 2013-03-28 | ZONA@2004-01-02 | RPRX | 0.01274 | 76.3% | 0.9723% | -47.5% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00399 | 230.9% | -0.9203% | 45.0% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | -0.00697 | 119.6% | -0.8333% | 40.7% |  |
| 2015-12-10 | BLT@2004-01-02 | BLT | 0.00933 | 84.2% | 0.7853% | -38.4% |  |
| 2013-02-25 | AFFY@2006-12-15 | AFFY | -0.00797 | -85.4% | 0.6801% | -33.3% | yes |
| 2020-12-14 | ARVN@2018-09-27 | ARVN | -0.00675 | 95.1% | -0.6416% | 31.4% |  |
| 2019-02-25 | ONCE@2015-01-30 | ONCE | 0.00526 | 120.1% | 0.6321% | -30.9% |  |
| 2020-12-09 | ITEK@2015-02-18 | RCKT | 0.00747 | 83.4% | 0.6228% | -30.5% |  |
| 2019-10-10 | RARX@2016-10-26 | RARX | 0.00574 | 101.1% | 0.5799% | -28.4% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.04 | -0.14 | nan |

## Trials

Trials in this window, every evaluation counted: **44,382**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
