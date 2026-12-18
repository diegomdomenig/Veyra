# r2_fc22_profit_crossing__fcf_h5

cfo_ttm - capex_ttm crossing zero (x > 0 > x[1] or x < 0 < x[1]), dated at the 10-Q; score +-min(|x| / assets[1] / 0.04, 1); held 5 sessions; other universe names 0; no position on sessions with fewer than 30 live events.

Family FU-C, catalogue idea FC22; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **1.64** |
| Sharpe, gross, unsmoothed | 1.64 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 1.66 / 1.66 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 1.64 / 1.64 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 83% / 52% / 26% |
| rank IC (1 session ahead), mean | 0.0109 |
| IC information ratio, annualised | 2.02 |
| IC t-stat (Newey-West, 10 lags) | 1.80 |
| years with positive IC | 60% |
| share of names scored exactly 0 (sparse above 50%) | 98% |
| event IC (scored names only), mean / t-stat | 0.0601 / 5.21 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 4.18 |
| best-net smoothing half-life (sessions) | 0 |
| Sharpe, gross, best-net half-life | 1.64 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.90 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.90 |
| Sharpe, net, traded one session later | 0.37 |
| Sharpe, net of the cost model ($100M) | -2.62 |
| annual return, net of 5 bps | 0.90% |
| daily turnover | 6.0% |
| cost-model cost a year | 5.55% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.63% / 1.04% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 8% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.98.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.64 | 1.45 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 1.64 | 1.45 |
| residual Sharpe after momentum and reversal | 1.66 | 1.46 |
| Sharpe, gross, returns clipped at ±30% | 1.64 | 1.44 |
| rank IC x 100 | 1.09 | 0.37 |
| IC t-stat | 1.80 | 0.58 |
| P&L t-stat, gross, unsmoothed | 4.18 | 3.77 |
| Sharpe, gross, best-net half-life | 1.64 | 1.45 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.90 | 0.74 |
| best-net half-life | 0 | 0 |
| style R² | 0.02 | 0.02 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 1.64 | **1.66** | 0.01 | -0.01 | 0.01 |
| unsmoothed (h0) | 1.64 | 1.66 | 0.01 | -0.01 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.02 | -0.05 | 0.04 | -0.02 | -0.02 | 0.01 | 0.05 | 0.03 | 0.04 | 0.07 | -0.04 | -0.04 | -0.01 | -0.01 | 0.03 | 0.02 | 0.86 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.90 | 1.64 | 0.90% | 0.75% | 6.0% |
| 2 | 0.71 | 1.21 | 0.95% | 0.63% | 5.0% |
| 5 | 0.78 | 1.15 | 1.41% | 0.63% | 5.0% |
| 10 | 0.64 | 0.98 | 1.44% | 0.66% | 5.3% |
| 20 | 0.72 | 1.05 | 2.00% | 0.72% | 5.7% |
| 40 | 0.10 | 0.34 | 0.30% | 0.43% | 3.4% |
| 60 | 0.05 | 0.28 | 0.14% | 0.43% | 3.4% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 1.09 | 0.36 | -0.18 | 0.07 | 0.38 | -0.01 | 0.13 | -0.61 | -0.73 | -0.31 | -0.22 | -0.32 | -0.52 | -0.91 | -0.76 | -0.71 | -0.49 | -0.08 | 0.39 | 0.70 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=0).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 4.40 | 2.56 | 0.69 | 2.56 | 0.69 | 2.56 | 0.69 |
| 2013 | 2.11 | 2.35 | 1.39 | 2.35 | 1.39 | 2.35 | 1.39 |
| 2014 | -0.30 | 0.29 | -0.59 | 0.29 | -0.59 | 0.29 | -0.59 |
| 2015 | -1.33 | 1.71 | 0.99 | 1.71 | 0.99 | 1.71 | 0.99 |
| 2016 | 0.86 | 1.71 | 0.87 | 1.71 | 0.87 | 1.71 | 0.87 |
| 2017 | 0.50 | 3.65 | 2.95 | 3.65 | 2.95 | 3.65 | 2.95 |
| 2018 | 2.19 | 1.66 | 0.87 | 1.66 | 0.87 | 1.66 | 0.87 |
| 2019 | 3.16 | 2.79 | 2.19 | 2.79 | 2.19 | 2.79 | 2.19 |
| 2020 | -0.36 | 1.17 | 0.79 | 1.17 | 0.79 | 1.17 | 0.79 |
| 2021 | -0.54 | 0.18 | -0.47 | 0.18 | -0.47 | 0.18 | -0.47 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 1.64

- Top 1% of name-days: 83% of the gross P&L (52% of the absolute contributions); top 10 names: 26%.
- Returns clipped at ±30%: gross Sharpe 1.64 (return a year 1.66% against 1.67%).
- Against the market: long side 0.63% a year (Sharpe 0.71), short side 1.04% (Sharpe 1.11; positive = its names lagged the market); long share 38%. Raw: long -0.44%, short 2.11%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 67% | 1.11% | 1.38 | 0.03 |
| mid | 31% | 0.52% | 0.76 | 0.03 |
| high | 2% | 0.04% | 0.07 | 0.02 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| REGI@2012-01-19 | REGI | 0.074% | 4.4% | 170 |
| ATI@2004-01-02 | ATI | -0.067% | -4.0% | 207 |
| ANDE@2004-01-02 | ANDE | 0.058% | 3.5% | 207 |
| UPWK@2018-10-03 | UPWK | 0.058% | 3.5% | 34 |
| ANR@2005-02-15 | ANR | 0.057% | 3.4% | 43 |
| MDCA@2004-01-02 | MDCA | 0.054% | 3.2% | 66 |
| PGNX@2004-01-02 | PGNX | 0.051% | 3.0% | 63 |
| SPWRA@2008-09-30 | SPWR | 0.050% | 3.0% | 196 |
| FI@2013-08-09 | FI | 0.049% | 2.9% | 120 |
| NVAX@2004-01-02 | NVAX | 0.047% | 2.8% | 84 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2015-03-03 | OREX@2007-04-26 | OREX | 0.01396 | 32.0% | 0.4459% | 2.7% |  |
| 2015-03-02 | PCRX@2011-02-03 | PCRX | 0.01994 | -19.6% | -0.3903% | -2.3% |  |
| 2016-08-05 | BMY@2004-01-02 | BMY | 0.01870 | -16.0% | -0.2990% | -1.8% |  |
| 2020-05-11 | DRNA@2014-01-30 | DRNA | 0.01746 | 16.8% | 0.2941% | 1.8% |  |
| 2021-05-13 | FLR@2004-01-02 | FLR | -0.01359 | -20.4% | 0.2772% | 1.7% |  |
| 2020-03-04 | CPS@2013-10-17 | CPS | -0.01515 | 18.0% | -0.2732% | -1.6% |  |
| 2020-08-14 | ASPS@2009-08-10 | ASPS | -0.01608 | 16.9% | -0.2720% | -1.6% |  |
| 2016-11-09 | PGNX@2004-01-02 | PGNX | 0.01856 | 14.4% | 0.2669% | 1.6% |  |
| 2020-03-05 | GCA@2005-09-23 | EVRI | -0.01514 | -17.3% | 0.2612% | 1.6% |  |
| 2016-03-02 | X@2004-01-02 | X | -0.01100 | 23.5% | -0.2585% | -1.5% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 1.39 | 1.13 | 0.67 |

## Trials

Trials in this window, every evaluation counted: **68,560**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
