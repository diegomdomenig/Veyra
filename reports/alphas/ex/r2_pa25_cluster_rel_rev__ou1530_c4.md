# r2_pa25_cluster_rel_rev__ou1530_c4

PA25 (a) with clusters of ~4 and the 15:30 gap of day t added to the last cumulative value.

Family PX-A, catalogue idea PA25; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **1.51** |
| Sharpe, gross, unsmoothed | 1.51 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 1.37 / 1.37 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 1.53 / 1.53 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 56% / 11% / 8% |
| rank IC (1 session ahead), mean | 0.0032 |
| IC information ratio, annualised | 1.09 |
| IC t-stat (Newey-West, 10 lags) | 2.85 |
| years with positive IC | 80% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0032 / 2.85 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 3.98 |
| best-net smoothing half-life (sessions) | 10 |
| Sharpe, gross, best-net half-life | 1.25 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.29 |
| Sharpe, net of 5 bps/side, best-gross half-life | -1.37 |
| Sharpe, net, traded one session later | 0.07 |
| Sharpe, net of the cost model ($100M) | -1.05 |
| annual return, net of 5 bps | 0.51% |
| daily turnover | 11.7% |
| cost-model cost a year | 3.85% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.02% / 1.21% |
| beta to the equal-weighted market | 0.03 |
| universe coverage | 44% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.92.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.51 | 1.12 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 1.51 | 1.12 |
| residual Sharpe after momentum and reversal | 1.37 | 0.93 |
| Sharpe, gross, returns clipped at ±30% | 1.53 | 1.14 |
| rank IC x 100 | 0.32 | 0.27 |
| IC t-stat | 2.85 | 2.25 |
| P&L t-stat, gross, unsmoothed | 3.98 | 3.23 |
| Sharpe, gross, best-net half-life | 1.25 | 0.87 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.29 | 0.16 |
| best-net half-life | 10 | 10 |
| style R² | 0.42 | 0.51 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 1.51 | **1.37** | -0.02 | 0.43 | 0.49 |
| unsmoothed (h0) | 1.51 | 1.37 | -0.02 | 0.43 | 0.49 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.34 | 0.32 | 0.03 | -0.11 | 0.07 | 0.24 | -0.23 | -0.49 | -0.03 | -0.30 | 0.13 | 0.24 | 0.14 | 0.16 | -0.03 | 0.42 | -0.43 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.37 | 1.51 | -3.13% | 6.35% | 50.4% |
| 2 | 0.03 | 1.36 | 0.08% | 2.74% | 21.7% |
| 5 | 0.22 | 1.35 | 0.43% | 1.92% | 15.2% |
| 10 | 0.29 | 1.25 | 0.51% | 1.47% | 11.7% |
| 20 | 0.23 | 0.94 | 0.40% | 0.98% | 7.8% |
| 40 | 0.03 | 0.52 | 0.06% | 0.66% | 5.2% |
| 60 | 0.03 | 0.44 | 0.06% | 0.54% | 4.3% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.32 | 0.14 | 0.09 | 0.12 | 0.05 | 0.04 | 0.11 | 0.10 | 0.09 | 0.08 | 0.04 | 0.02 | -0.00 | -0.01 | -0.04 | 0.01 | 0.03 | 0.00 | -0.04 | -0.06 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=10).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.22 | 2.54 | -2.45 | 2.54 | -2.45 | 2.04 | 0.83 |
| 2013 | 0.18 | 0.60 | -5.22 | 0.60 | -5.22 | 0.57 | -1.08 |
| 2014 | 0.33 | 0.40 | -4.09 | 0.40 | -4.09 | 0.24 | -0.96 |
| 2015 | 0.51 | 2.11 | -1.86 | 2.11 | -1.86 | 0.08 | -1.08 |
| 2016 | 0.45 | 1.92 | -1.92 | 1.92 | -1.92 | 1.88 | 0.67 |
| 2017 | 0.42 | 2.51 | -2.30 | 2.51 | -2.30 | 1.94 | 0.48 |
| 2018 | -0.11 | 0.93 | -3.67 | 0.93 | -3.67 | 0.38 | -0.96 |
| 2019 | 0.22 | 1.37 | -2.81 | 1.37 | -2.81 | 1.70 | 0.45 |
| 2020 | 0.99 | 2.56 | 1.30 | 2.56 | 1.30 | 2.11 | 1.64 |
| 2021 | -0.02 | 1.06 | -1.46 | 1.06 | -1.46 | 1.48 | 0.52 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 1.51

- Top 1% of name-days: 56% of the gross P&L (11% of the absolute contributions); top 10 names: 8%.
- Returns clipped at ±30%: gross Sharpe 1.53 (return a year 3.45% against 3.47%).
- Against the market: long side 1.71% a year (Sharpe 1.18), short side 1.76% (Sharpe 1.14; positive = its names lagged the market); long share 49%. Raw: long 9.60%, short -6.13%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 37% | 1.29% | 1.23 | 0.28 |
| mid | 31% | 1.09% | 0.97 | 0.33 |
| high | 31% | 1.09% | 0.99 | 0.39 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| WYNw@2006-07-19 | TNL | 0.050% | 1.4% | 1908 |
| SEDG@2015-03-26 | SEDG | 0.049% | 1.4% | 1069 |
| AEL@2004-01-02 | AEL | 0.042% | 1.2% | 1178 |
| PATK@2004-01-02 | PATK | 0.042% | 1.2% | 984 |
| HP@2004-01-02 | HP | 0.041% | 1.2% | 1698 |
| ARVN@2018-09-27 | ARVN | -0.039% | -1.1% | 37 |
| SCHN@2004-01-02 | SCHN | 0.038% | 1.1% | 1629 |
| BANR@2004-01-02 | BANR | 0.037% | 1.1% | 1113 |
| UAUA@2006-02-02 | UAL | 0.036% | 1.0% | 1857 |
| VRX@2004-01-02 | BHC | -0.036% | -1.0% | 1119 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-12-14 | ARVN@2018-09-27 | ARVN | -0.00271 | 95.1% | -0.2574% | -0.7% |  |
| 2020-03-18 | PCR@2004-01-02 | TPC | 0.00389 | 60.8% | 0.2369% | 0.7% |  |
| 2014-12-09 | BLUE@2013-06-19 | BLUE | -0.00259 | 72.4% | -0.1875% | -0.5% |  |
| 2016-08-08 | MFRM@2011-11-18 | MFRM | 0.00163 | 114.4% | 0.1859% | 0.5% |  |
| 2015-12-28 | CMRX@2013-04-11 | CMRX | 0.00228 | -81.4% | -0.1857% | -0.5% | yes |
| 2016-06-29 | TSRO@2012-06-28 | TSRO | 0.00167 | 108.0% | 0.1804% | 0.5% |  |
| 2020-03-13 | EXTN@2015-11-04 | EXTN | -0.00322 | 55.7% | -0.1794% | -0.5% |  |
| 2021-07-20 | ARDX@2014-06-19 | ARDX | -0.00236 | -73.9% | 0.1745% | 0.5% |  |
| 2021-12-22 | ALLK@2018-07-19 | ALLK | -0.00185 | -89.9% | 0.1662% | 0.5% | yes |
| 2018-02-14 | FOSL@2004-01-02 | FOSL | -0.00187 | 87.7% | -0.1636% | -0.5% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.42 | 0.30 | 0.25 |

## Trials

Trials in this window, every evaluation counted: **47,252**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
