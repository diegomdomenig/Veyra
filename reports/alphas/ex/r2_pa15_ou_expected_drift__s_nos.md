# r2_pa15_ou_expected_drift__s_nos

Expected 5-session drift per unit of equilibrium risk with the stock's own b: (m - X) (1 - b^5) / sigma_eq (the strongest own-speed tilt).

Family PX-A, catalogue idea PA15; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **1.35** |
| Sharpe, gross, unsmoothed | 1.35 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 1.12 / 1.12 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 1.43 / 1.43 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 60% / 11% / 5% |
| rank IC (1 session ahead), mean | 0.0019 |
| IC information ratio, annualised | 0.87 |
| IC t-stat (Newey-West, 10 lags) | 2.32 |
| years with positive IC | 100% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0019 / 2.32 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 3.09 |
| best-net smoothing half-life (sessions) | 10 |
| Sharpe, gross, best-net half-life | 1.23 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.39 |
| Sharpe, net of 5 bps/side, best-gross half-life | -1.22 |
| Sharpe, net, traded one session later | 0.29 |
| Sharpe, net of the cost model ($100M) | -0.50 |
| annual return, net of 5 bps | 0.63% |
| daily turnover | 8.7% |
| cost-model cost a year | 2.51% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.04% / 0.93% |
| beta to the equal-weighted market | 0.02 |
| universe coverage | 93% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.91.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.35 | 1.04 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 1.35 | 1.04 |
| residual Sharpe after momentum and reversal | 1.12 | 0.82 |
| Sharpe, gross, returns clipped at ±30% | 1.43 | 1.12 |
| rank IC x 100 | 0.19 | 0.18 |
| IC t-stat | 2.32 | 2.02 |
| P&L t-stat, gross, unsmoothed | 3.09 | 2.67 |
| Sharpe, gross, best-net half-life | 1.23 | 0.93 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.39 | 0.37 |
| best-net half-life | 10 | 20 |
| style R² | 0.31 | 0.41 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 1.35 | **1.12** | 0.00 | 0.32 | 0.50 |
| unsmoothed (h0) | 1.35 | 1.12 | 0.00 | 0.32 | 0.50 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.27 | 0.28 | 0.01 | -0.09 | 0.05 | 0.30 | -0.19 | -0.36 | 0.01 | -0.26 | 0.11 | 0.18 | 0.11 | 0.11 | 0.00 | 0.31 | -0.18 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.22 | 1.35 | -2.07% | 4.12% | 32.7% |
| 2 | -0.06 | 1.31 | -0.10% | 1.98% | 15.7% |
| 5 | 0.22 | 1.26 | 0.35% | 1.39% | 11.1% |
| 10 | 0.39 | 1.23 | 0.63% | 1.09% | 8.7% |
| 20 | 0.38 | 1.07 | 0.62% | 0.87% | 6.9% |
| 40 | 0.31 | 0.86 | 0.52% | 0.70% | 5.6% |
| 60 | 0.24 | 0.73 | 0.43% | 0.62% | 4.9% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.19 | 0.19 | 0.20 | 0.20 | 0.19 | 0.20 | 0.17 | 0.14 | 0.12 | 0.11 | 0.10 | 0.04 | 0.03 | 0.02 | 0.02 | 0.04 | 0.03 | 0.01 | -0.01 | -0.02 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=10).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.52 | 4.27 | -0.07 | 4.27 | -0.07 | 3.06 | 1.96 |
| 2013 | 0.11 | 1.06 | -3.87 | 1.06 | -3.87 | -0.07 | -1.49 |
| 2014 | 0.22 | 1.05 | -2.92 | 1.05 | -2.92 | 1.83 | 0.62 |
| 2015 | 0.06 | 0.68 | -3.18 | 0.68 | -3.18 | -0.06 | -1.19 |
| 2016 | 0.34 | 0.87 | -2.56 | 0.87 | -2.56 | 2.50 | 1.48 |
| 2017 | 0.07 | -0.45 | -4.68 | -0.45 | -4.68 | -0.50 | -1.79 |
| 2018 | 0.05 | 1.50 | -2.44 | 1.50 | -2.44 | -0.12 | -1.26 |
| 2019 | 0.04 | 0.45 | -2.86 | 0.45 | -2.86 | 0.74 | -0.36 |
| 2020 | 0.14 | 2.22 | 1.01 | 2.22 | 1.01 | 1.80 | 1.40 |
| 2021 | 0.37 | 2.19 | -0.02 | 2.19 | -0.02 | 2.69 | 1.81 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 1.35

- Top 1% of name-days: 60% of the gross P&L (11% of the absolute contributions); top 10 names: 5%.
- Returns clipped at ±30%: gross Sharpe 1.43 (return a year 2.42% against 2.30%).
- Against the market: long side 1.00% a year (Sharpe 1.09), short side 1.30% (Sharpe 1.38; positive = its names lagged the market); long share 43%. Raw: long 8.88%, short -6.58%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 24% | 0.55% | 0.68 | 0.34 |
| mid | 48% | 1.10% | 1.25 | 0.33 |
| high | 28% | 0.65% | 0.82 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| CAKE@2004-01-02 | CAKE | 0.039% | 1.7% | 2479 |
| HRTX@2014-01-23 | HRTX | 0.030% | 1.3% | 1553 |
| MOH@2004-01-02 | MOH | 0.029% | 1.3% | 2401 |
| BLUE@2013-06-19 | BLUE | -0.026% | -1.1% | 1717 |
| TEX@2004-01-02 | TEX | 0.025% | 1.1% | 2475 |
| WOR@2004-01-02 | WOR | -0.025% | -1.1% | 2371 |
| INSM@2004-01-02 | INSM | 0.025% | 1.1% | 1928 |
| LAZ@2005-05-05 | LAZ | 0.025% | 1.1% | 2465 |
| OFG@2004-01-02 | OFG | -0.024% | -1.0% | 2401 |
| BGC@2004-01-02 | BGC | 0.023% | 1.0% | 1443 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00110 | 145.0% | 0.1593% | 0.7% |  |
| 2016-06-29 | TSRO@2012-06-28 | TSRO | -0.00123 | 108.0% | -0.1326% | -0.6% |  |
| 2020-03-19 | UCO@2004-01-02 | AROC | -0.00184 | 66.2% | -0.1220% | -0.5% |  |
| 2021-11-29 | KRYS@2017-09-20 | KRYS | 0.00099 | 121.7% | 0.1208% | 0.5% |  |
| 2020-04-06 | IMMU@2004-01-02 | IMMU | 0.00117 | 99.8% | 0.1170% | 0.5% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | -0.00062 | 172.2% | -0.1062% | -0.5% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | -0.00069 | 151.2% | -0.1043% | -0.5% |  |
| 2020-12-14 | ARVN@2018-09-27 | ARVN | -0.00107 | 95.1% | -0.1015% | -0.4% |  |
| 2020-03-18 | UCO@2004-01-02 | AROC | -0.00227 | -44.4% | 0.1010% | 0.4% |  |
| 2015-05-06 | GEVA@2011-11-04 | GEVA | -0.00089 | 112.2% | -0.0996% | -0.4% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.05 | 0.31 | 0.20 |

## Trials

Trials in this window, every evaluation counted: **28,674**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
