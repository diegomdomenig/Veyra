# r2_fc22_profit_crossing__fcf_h5_vs

cfo_ttm - capex_ttm crossing zero (x > 0 > x[1] or x < 0 < x[1]), dated at the 10-Q; score +-min(|x| / assets[1] / 0.04, 1); held 5 sessions; other universe names 0; no position on sessions with fewer than 30 live events; sized by inverse volatility.

Family FU-C, catalogue idea FC22; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **1.59** |
| Sharpe, gross, unsmoothed | 1.59 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 1.61 / 1.61 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 1.59 / 1.59 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 83% / 50% / 14% |
| rank IC (1 session ahead), mean | 0.0109 |
| IC information ratio, annualised | 2.02 |
| IC t-stat (Newey-West, 10 lags) | 1.80 |
| years with positive IC | 60% |
| share of names scored exactly 0 (sparse above 50%) | 98% |
| event IC (scored names only), mean / t-stat | 0.0601 / 5.21 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 3.95 |
| best-net smoothing half-life (sessions) | 0 |
| Sharpe, gross, best-net half-life | 1.59 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.74 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.74 |
| Sharpe, net, traded one session later | 0.28 |
| Sharpe, net of the cost model ($100M) | -2.53 |
| annual return, net of 5 bps | 0.64% |
| daily turnover | 6.0% |
| cost-model cost a year | 4.60% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.63% / 0.79% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 8% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.47.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.59 | 1.41 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 1.59 | 1.41 |
| residual Sharpe after momentum and reversal | 1.61 | 1.43 |
| Sharpe, gross, returns clipped at ±30% | 1.59 | 1.41 |
| rank IC x 100 | 1.09 | 0.37 |
| IC t-stat | 1.80 | 0.58 |
| P&L t-stat, gross, unsmoothed | 3.95 | 3.58 |
| Sharpe, gross, best-net half-life | 1.59 | 1.04 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.74 | 0.64 |
| best-net half-life | 0 | 5 |
| style R² | 0.02 | 0.12 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 1.59 | **1.61** | 0.01 | -0.01 | 0.01 |
| unsmoothed (h0) | 1.59 | 1.61 | 0.01 | -0.01 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.03 | -0.05 | 0.04 | -0.01 | -0.03 | 0.02 | 0.05 | 0.03 | 0.03 | 0.08 | -0.04 | -0.03 | -0.01 | -0.01 | 0.03 | 0.02 | 0.70 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.74 | 1.59 | 0.64% | 0.76% | 6.0% |
| 2 | 0.61 | 1.18 | 0.71% | 0.64% | 5.0% |
| 5 | 0.67 | 1.09 | 1.12% | 0.63% | 5.0% |
| 10 | 0.63 | 1.03 | 1.24% | 0.68% | 5.4% |
| 20 | 0.59 | 0.98 | 1.41% | 0.76% | 6.0% |
| 40 | 0.10 | 0.40 | 0.23% | 0.47% | 3.7% |
| 60 | 0.04 | 0.35 | 0.09% | 0.47% | 3.7% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 1.09 | 0.36 | -0.18 | 0.07 | 0.38 | -0.01 | 0.13 | -0.61 | -0.73 | -0.31 | -0.22 | -0.32 | -0.52 | -0.91 | -0.76 | -0.71 | -0.49 | -0.08 | 0.39 | 0.70 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=0).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 4.40 | 1.66 | -0.20 | 1.66 | -0.20 | 1.66 | -0.20 |
| 2013 | 2.11 | 2.48 | 1.30 | 2.48 | 1.30 | 2.48 | 1.30 |
| 2014 | -0.30 | 0.10 | -0.83 | 0.10 | -0.83 | 0.10 | -0.83 |
| 2015 | -1.33 | 1.97 | 0.97 | 1.97 | 0.97 | 1.97 | 0.97 |
| 2016 | 0.86 | 1.18 | 0.24 | 1.18 | 0.24 | 1.18 | 0.24 |
| 2017 | 0.50 | 3.36 | 2.47 | 3.36 | 2.47 | 3.36 | 2.47 |
| 2018 | 2.19 | 2.06 | 1.27 | 2.06 | 1.27 | 2.06 | 1.27 |
| 2019 | 3.16 | 2.46 | 1.71 | 2.46 | 1.71 | 2.46 | 1.71 |
| 2020 | -0.36 | 1.63 | 1.23 | 1.63 | 1.23 | 1.63 | 1.23 |
| 2021 | -0.54 | 0.01 | -0.82 | 0.01 | -0.82 | 0.01 | -0.82 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 1.59

- Top 1% of name-days: 83% of the gross P&L (50% of the absolute contributions); top 10 names: 14%.
- Returns clipped at ±30%: gross Sharpe 1.59 (return a year 1.42% against 1.42%).
- Against the market: long side 0.63% a year (Sharpe 0.83), short side 0.79% (Sharpe 1.02; positive = its names lagged the market); long share 44%. Raw: long -0.43%, short 1.85%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 60% | 0.85% | 1.27 | 0.03 |
| mid | 32% | 0.46% | 0.81 | 0.03 |
| high | 8% | 0.11% | 0.25 | 0.02 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| UPWK@2018-10-03 | UPWK | 0.064% | 4.5% | 34 |
| ANDE@2004-01-02 | ANDE | 0.062% | 4.4% | 207 |
| ONB@2004-01-02 | ONB | -0.062% | -4.3% | 207 |
| REGI@2012-01-19 | REGI | 0.058% | 4.1% | 170 |
| BMY@2004-01-02 | BMY | -0.053% | -3.7% | 207 |
| PWR@2004-01-02 | PWR | 0.051% | 3.6% | 207 |
| ATI@2004-01-02 | ATI | -0.051% | -3.6% | 207 |
| FOE@2004-01-02 | FOE | 0.044% | 3.1% | 196 |
| CORE@2005-12-02 | CORE | 0.043% | 3.0% | 203 |
| HUM@2004-01-02 | HUM | 0.039% | 2.8% | 207 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2016-08-05 | BMY@2004-01-02 | BMY | 0.03110 | -16.0% | -0.4972% | -3.5% |  |
| 2015-03-03 | OREX@2007-04-26 | OREX | 0.01024 | 32.0% | 0.3271% | 2.3% |  |
| 2020-05-11 | DRNA@2014-01-30 | DRNA | 0.01911 | 16.8% | 0.3219% | 2.3% |  |
| 2015-03-02 | PCRX@2011-02-03 | PCRX | 0.01543 | -19.6% | -0.3020% | -2.1% |  |
| 2020-05-12 | UPWK@2018-10-03 | UPWK | 0.01652 | 16.9% | 0.2797% | 2.0% |  |
| 2016-11-09 | LOPE@2008-11-20 | LOPE | 0.02087 | 10.5% | 0.2200% | 1.5% |  |
| 2021-03-04 | MMI@2013-10-31 | MMI | 0.02793 | -7.2% | -0.2007% | -1.4% |  |
| 2020-03-05 | GCA@2005-09-23 | EVRI | -0.01145 | -17.3% | 0.1976% | 1.4% |  |
| 2019-08-12 | PEGI@2013-09-27 | PEGI | -0.02346 | 7.9% | -0.1862% | -1.3% |  |
| 2020-03-05 | UMPQ@2004-01-02 | UMPQ | -0.02307 | -8.0% | 0.1837% | 1.3% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 1.39 | 1.13 | 0.67 |

## Trials

Trials in this window, every evaluation counted: **69,050**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
