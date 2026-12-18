# r2_fc22_profit_crossing__fcf_h5_z

cfo_ttm - capex_ttm crossing zero (x > 0 > x[1] or x < 0 < x[1]), dated at the 10-Q; score +-min(|x| / assets[1] / 0.04, 1); held 5 sessions; other universe names 0; no position on sessions with fewer than 30 live events; winsorised z-score instead of rank.

Family FU-C, catalogue idea FC22; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **1.70** |
| Sharpe, gross, unsmoothed | 1.70 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 1.73 / 1.73 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 1.69 / 1.69 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 90% / 54% / 34% |
| rank IC (1 session ahead), mean | 0.0073 |
| IC information ratio, annualised | 1.38 |
| IC t-stat (Newey-West, 10 lags) | 1.40 |
| years with positive IC | 70% |
| share of names scored exactly 0 (sparse above 50%) | 98% |
| event IC (scored names only), mean / t-stat | 0.0639 / 5.60 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 4.23 |
| best-net smoothing half-life (sessions) | 0 |
| Sharpe, gross, best-net half-life | 1.70 |
| Sharpe, net of 5 bps/side, best-net half-life | 1.05 |
| Sharpe, net of 5 bps/side, best-gross half-life | 1.05 |
| Sharpe, net, traded one session later | 0.70 |
| Sharpe, net of the cost model ($100M) | -2.43 |
| annual return, net of 5 bps | 1.19% |
| daily turnover | 6.0% |
| cost-model cost a year | 5.95% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.82% / 1.15% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 8% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.97.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.70 | 1.55 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 1.70 | 1.55 |
| residual Sharpe after momentum and reversal | 1.73 | 1.58 |
| Sharpe, gross, returns clipped at ±30% | 1.69 | 1.55 |
| rank IC x 100 | 0.73 | -0.15 |
| IC t-stat | 1.40 | -0.27 |
| P&L t-stat, gross, unsmoothed | 4.23 | 3.95 |
| Sharpe, gross, best-net half-life | 1.70 | 1.55 |
| Sharpe, net of 5 bps/side, best-net half-life | 1.05 | 0.94 |
| best-net half-life | 0 | 0 |
| style R² | 0.02 | 0.02 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 1.70 | **1.73** | 0.02 | -0.02 | 0.01 |
| unsmoothed (h0) | 1.70 | 1.73 | 0.02 | -0.02 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.03 | -0.05 | 0.04 | -0.02 | -0.03 | 0.02 | 0.05 | 0.05 | 0.05 | 0.08 | -0.02 | -0.04 | -0.02 | -0.01 | 0.03 | 0.02 | 1.03 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 1.05 | 1.70 | 1.19% | 0.76% | 6.0% |
| 2 | 0.85 | 1.29 | 1.29% | 0.64% | 5.0% |
| 5 | 0.90 | 1.24 | 1.81% | 0.63% | 5.0% |
| 10 | 0.75 | 1.05 | 1.85% | 0.67% | 5.3% |
| 20 | 0.83 | 1.12 | 2.52% | 0.73% | 5.8% |
| 40 | 0.14 | 0.35 | 0.43% | 0.43% | 3.4% |
| 60 | 0.07 | 0.28 | 0.21% | 0.43% | 3.4% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.73 | 0.54 | -0.08 | 0.02 | 0.30 | -0.08 | 0.06 | -1.09 | -1.15 | -0.99 | -0.32 | -0.45 | -0.31 | -0.62 | -0.72 | -0.57 | -0.79 | -0.37 | 0.26 | 0.63 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=0).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 3.44 | 2.87 | 1.38 | 2.87 | 1.38 | 2.87 | 1.38 |
| 2013 | 1.79 | 2.45 | 1.37 | 2.45 | 1.37 | 2.45 | 1.37 |
| 2014 | 0.03 | 0.81 | 0.01 | 0.81 | 0.01 | 0.81 | 0.01 |
| 2015 | -1.78 | 1.94 | 1.36 | 1.94 | 1.36 | 1.94 | 1.36 |
| 2016 | 1.36 | 1.71 | 0.91 | 1.71 | 0.91 | 1.71 | 0.91 |
| 2017 | 0.08 | 3.61 | 2.97 | 3.61 | 2.97 | 3.61 | 2.97 |
| 2018 | 2.46 | 1.47 | 0.79 | 1.47 | 0.79 | 1.47 | 0.79 |
| 2019 | 1.97 | 2.68 | 2.18 | 2.68 | 2.18 | 2.68 | 2.18 |
| 2020 | -0.98 | 1.25 | 0.93 | 1.25 | 0.93 | 1.25 | 0.93 |
| 2021 | -1.43 | 0.21 | -0.43 | 0.21 | -0.43 | 0.21 | -0.43 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 1.70

- Top 1% of name-days: 90% of the gross P&L (54% of the absolute contributions); top 10 names: 34%.
- Returns clipped at ±30%: gross Sharpe 1.69 (return a year 1.96% against 1.97%).
- Against the market: long side 0.82% a year (Sharpe 0.82), short side 1.15% (Sharpe 1.13; positive = its names lagged the market); long share 41%. Raw: long -0.25%, short 2.22%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 73% | 1.44% | 1.57 | 0.03 |
| mid | 23% | 0.45% | 0.63 | 0.03 |
| high | 4% | 0.08% | 0.14 | 0.02 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| REGI@2012-01-19 | REGI | 0.097% | 4.9% | 170 |
| UPWK@2018-10-03 | UPWK | 0.073% | 3.7% | 34 |
| ANDE@2004-01-02 | ANDE | 0.073% | 3.7% | 207 |
| FSLR@2006-11-17 | FSLR | 0.068% | 3.4% | 207 |
| MDCA@2004-01-02 | MDCA | 0.067% | 3.4% | 66 |
| PGNX@2004-01-02 | PGNX | 0.065% | 3.3% | 63 |
| SPWRA@2008-09-30 | SPWR | 0.063% | 3.2% | 196 |
| GCA@2005-09-23 | EVRI | 0.061% | 3.1% | 71 |
| NVAX@2004-01-02 | NVAX | 0.057% | 2.9% | 84 |
| HIIQ@2013-02-08 | BFYT | 0.055% | 2.8% | 58 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2015-03-03 | OREX@2007-04-26 | OREX | 0.01569 | 32.0% | 0.5012% | 2.5% |  |
| 2015-03-02 | PCRX@2011-02-03 | PCRX | 0.02136 | -19.6% | -0.4181% | -2.1% |  |
| 2016-03-02 | X@2004-01-02 | X | -0.01559 | 23.5% | -0.3664% | -1.9% |  |
| 2016-11-09 | PGNX@2004-01-02 | PGNX | 0.02534 | 14.4% | 0.3644% | 1.8% |  |
| 2020-05-11 | DRNA@2014-01-30 | DRNA | 0.02125 | 16.8% | 0.3580% | 1.8% |  |
| 2021-05-13 | FLR@2004-01-02 | FLR | -0.01608 | -20.4% | 0.3280% | 1.7% |  |
| 2015-11-11 | HZNP@2011-07-28 | HZNP | 0.01653 | -19.6% | -0.3243% | -1.6% |  |
| 2020-05-12 | UPWK@2018-10-03 | UPWK | 0.01901 | 16.9% | 0.3219% | 1.6% |  |
| 2020-03-04 | CPS@2013-10-17 | CPS | -0.01778 | 18.0% | -0.3206% | -1.6% |  |
| 2020-03-05 | GCA@2005-09-23 | EVRI | -0.01804 | -17.3% | 0.3112% | 1.6% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 1.03 | 0.80 | 0.13 |

## Trials

Trials in this window, every evaluation counted: **69,036**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
