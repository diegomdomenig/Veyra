# r2_pa15_ou_expected_drift__s

Control: minus the OU s-score (m - X) / sigma_eq of the same fit on the same names (plain distance from equilibrium).

Family PX-A, catalogue idea PA15; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **1.36** |
| Sharpe, gross, unsmoothed | 1.36 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 1.07 / 1.07 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 1.45 / 1.45 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 44% / 11% / 3% |
| rank IC (1 session ahead), mean | 0.0025 |
| IC information ratio, annualised | 1.18 |
| IC t-stat (Newey-West, 10 lags) | 3.33 |
| years with positive IC | 100% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0025 / 3.33 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 3.17 |
| best-net smoothing half-life (sessions) | 40 |
| Sharpe, gross, best-net half-life | 1.06 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.38 |
| Sharpe, net of 5 bps/side, best-gross half-life | -1.66 |
| Sharpe, net, traded one session later | 0.29 |
| Sharpe, net of the cost model ($100M) | -0.32 |
| annual return, net of 5 bps | 0.52% |
| daily turnover | 5.5% |
| cost-model cost a year | 1.66% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.87% / 0.58% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 93% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.95.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.36 | 1.05 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 1.36 | 1.05 |
| residual Sharpe after momentum and reversal | 1.07 | 0.81 |
| Sharpe, gross, returns clipped at ±30% | 1.45 | 1.14 |
| rank IC x 100 | 0.25 | 0.23 |
| IC t-stat | 3.33 | 2.99 |
| P&L t-stat, gross, unsmoothed | 3.17 | 2.68 |
| Sharpe, gross, best-net half-life | 1.06 | 1.00 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.38 | 0.44 |
| best-net half-life | 40 | 60 |
| style R² | 0.16 | 0.20 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 1.36 | **1.07** | 0.04 | 0.28 | 0.44 |
| unsmoothed (h0) | 1.36 | 1.07 | 0.04 | 0.28 | 0.44 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.17 | 0.19 | 0.05 | -0.06 | 0.02 | 0.25 | -0.09 | -0.22 | 0.08 | -0.23 | 0.03 | 0.05 | 0.03 | -0.02 | 0.00 | 0.16 | 0.04 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.66 | 1.36 | -2.65% | 4.58% | 36.3% |
| 2 | -0.39 | 1.22 | -0.55% | 2.02% | 16.0% |
| 5 | -0.02 | 1.19 | -0.02% | 1.38% | 11.0% |
| 10 | 0.30 | 1.27 | 0.41% | 1.08% | 8.5% |
| 20 | 0.33 | 1.14 | 0.45% | 0.85% | 6.8% |
| 40 | 0.38 | 1.06 | 0.52% | 0.69% | 5.5% |
| 60 | 0.38 | 1.00 | 0.53% | 0.62% | 4.9% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.25 | 0.22 | 0.24 | 0.24 | 0.22 | 0.22 | 0.19 | 0.16 | 0.17 | 0.15 | 0.13 | 0.09 | 0.07 | 0.06 | 0.07 | 0.08 | 0.09 | 0.06 | 0.05 | 0.05 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=40).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.50 | 3.72 | -1.31 | 3.72 | -1.31 | 2.61 | 1.73 |
| 2013 | 0.11 | 1.13 | -4.38 | 1.13 | -4.38 | 0.55 | -0.57 |
| 2014 | 0.26 | 1.41 | -3.10 | 1.41 | -3.10 | 2.02 | 1.12 |
| 2015 | 0.31 | 1.32 | -3.13 | 1.32 | -3.13 | 0.17 | -0.64 |
| 2016 | 0.29 | 0.32 | -3.75 | 0.32 | -3.75 | 1.65 | 0.85 |
| 2017 | 0.06 | -0.51 | -5.10 | -0.51 | -5.10 | -0.21 | -1.11 |
| 2018 | 0.12 | 1.65 | -2.88 | 1.65 | -2.88 | 0.26 | -0.61 |
| 2019 | 0.08 | 0.45 | -3.13 | 0.45 | -3.13 | 0.63 | -0.14 |
| 2020 | 0.21 | 2.18 | 0.74 | 2.18 | 0.74 | 1.06 | 0.69 |
| 2021 | 0.51 | 2.34 | -0.29 | 2.34 | -0.29 | 2.30 | 1.66 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 1.36

- Top 1% of name-days: 44% of the gross P&L (11% of the absolute contributions); top 10 names: 3%.
- Returns clipped at ±30%: gross Sharpe 1.45 (return a year 2.30% against 2.18%).
- Against the market: long side 0.90% a year (Sharpe 1.07), short side 1.28% (Sharpe 1.42; positive = its names lagged the market); long share 41%. Raw: long 8.78%, short -6.60%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 21% | 0.47% | 0.60 | 0.33 |
| mid | 46% | 1.01% | 1.14 | 0.33 |
| high | 32% | 0.71% | 0.96 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| CAKE@2004-01-02 | CAKE | 0.035% | 1.6% | 2479 |
| MOH@2004-01-02 | MOH | 0.029% | 1.3% | 2401 |
| AVII@2004-01-02 | SRPT | -0.029% | -1.3% | 2141 |
| MSTR@2004-01-02 | MSTR | 0.025% | 1.2% | 2398 |
| CLB@2004-01-02 | CLB | -0.025% | -1.1% | 2406 |
| LE@2014-04-07 | LE | 0.025% | 1.1% | 1538 |
| NVAX@2004-01-02 | NVAX | 0.024% | 1.1% | 704 |
| BLUE@2013-06-19 | BLUE | -0.024% | -1.1% | 1717 |
| TEX@2004-01-02 | TEX | 0.023% | 1.1% | 2475 |
| OFG@2004-01-02 | OFG | -0.023% | -1.0% | 2360 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00111 | 145.0% | 0.1607% | 0.7% |  |
| 2020-03-19 | UCO@2004-01-02 | AROC | -0.00190 | 66.2% | -0.1255% | -0.6% |  |
| 2021-07-26 | DNJR@2018-03-20 | BTBT | -0.00111 | 109.7% | -0.1219% | -0.6% |  |
| 2020-04-06 | IMMU@2004-01-02 | IMMU | 0.00121 | 99.8% | 0.1204% | 0.6% |  |
| 2013-07-15 | LEAP@2005-06-29 | LEAP | 0.00107 | 112.4% | 0.1204% | 0.6% |  |
| 2021-11-29 | KRYS@2017-09-20 | KRYS | 0.00095 | 121.7% | 0.1156% | 0.5% |  |
| 2016-06-29 | TSRO@2012-06-28 | TSRO | -0.00102 | 108.0% | -0.1096% | -0.5% |  |
| 2020-12-14 | ARVN@2018-09-27 | ARVN | -0.00113 | 95.1% | -0.1073% | -0.5% |  |
| 2016-12-20 | FRED@2004-01-02 | FRED | -0.00131 | 81.1% | -0.1061% | -0.5% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | -0.00078 | 130.4% | -0.1013% | -0.5% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.10 | 0.36 | 0.26 |

## Trials

Trials in this window, every evaluation counted: **27,736**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
