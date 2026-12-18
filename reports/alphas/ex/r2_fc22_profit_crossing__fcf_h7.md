# r2_fc22_profit_crossing__fcf_h7

cfo_ttm - capex_ttm crossing zero (x > 0 > x[1] or x < 0 < x[1]), dated at the 10-Q; score +-min(|x| / assets[1] / 0.04, 1); held 7 sessions; other universe names 0; no position on sessions with fewer than 30 live events.

Family FU-C, catalogue idea FC22; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **1.11** |
| Sharpe, gross, unsmoothed | 1.11 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 1.08 / 1.08 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 1.11 / 1.11 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 64% / 50% / -7% |
| rank IC (1 session ahead), mean | 0.0027 |
| IC information ratio, annualised | 0.51 |
| IC t-stat (Newey-West, 10 lags) | 0.60 |
| years with positive IC | 60% |
| share of names scored exactly 0 (sparse above 50%) | 98% |
| event IC (scored names only), mean / t-stat | 0.0430 / 5.19 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.96 |
| best-net smoothing half-life (sessions) | 20 |
| Sharpe, gross, best-net half-life | 0.92 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.56 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.41 |
| Sharpe, net, traded one session later | 0.39 |
| Sharpe, net of the cost model ($100M) | -0.66 |
| annual return, net of 5 bps | 1.44% |
| daily turnover | 5.9% |
| cost-model cost a year | 3.99% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.16% / 1.23% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 13% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.97.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.11 | 1.00 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 1.11 | 1.00 |
| residual Sharpe after momentum and reversal | 1.08 | 1.00 |
| Sharpe, gross, returns clipped at ±30% | 1.11 | 1.00 |
| rank IC x 100 | 0.27 | 0.15 |
| IC t-stat | 0.60 | 0.33 |
| P&L t-stat, gross, unsmoothed | 2.96 | 2.83 |
| Sharpe, gross, best-net half-life | 0.92 | 0.81 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.56 | 0.48 |
| best-net half-life | 20 | 20 |
| style R² | 0.09 | 0.09 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 1.11 | **1.08** | 0.04 | -0.01 | 0.02 |
| unsmoothed (h0) | 1.11 | 1.08 | 0.04 | -0.01 | 0.02 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.00 | -0.12 | 0.10 | -0.04 | -0.01 | -0.02 | 0.19 | -0.08 | 0.01 | 0.06 | -0.04 | -0.08 | -0.01 | -0.05 | 0.13 | 0.09 | 0.46 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.41 | 1.11 | 0.54% | 0.91% | 7.2% |
| 2 | 0.46 | 1.01 | 0.66% | 0.73% | 5.8% |
| 5 | 0.49 | 0.91 | 0.90% | 0.71% | 5.6% |
| 10 | 0.45 | 0.85 | 0.97% | 0.74% | 5.9% |
| 20 | 0.56 | 0.92 | 1.44% | 0.74% | 5.9% |
| 40 | 0.14 | 0.39 | 0.38% | 0.44% | 3.5% |
| 60 | 0.15 | 0.40 | 0.43% | 0.43% | 3.4% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.27 | 0.41 | 0.22 | 0.18 | 0.33 | 0.06 | -0.21 | -0.20 | -0.00 | -0.53 | -0.48 | -0.61 | -0.26 | -0.60 | -0.30 | -0.07 | 0.07 | 0.37 | 0.21 | 0.20 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=20).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.90 | 3.28 | 1.63 | 3.28 | 1.63 | 1.87 | 1.33 |
| 2013 | -1.11 | 1.59 | 0.56 | 1.59 | 0.56 | 3.18 | 2.72 |
| 2014 | -0.93 | 0.21 | -0.79 | 0.21 | -0.79 | 0.55 | 0.08 |
| 2015 | -0.39 | 2.46 | 1.73 | 2.46 | 1.73 | 1.06 | 0.67 |
| 2016 | 1.41 | 0.85 | -0.02 | 0.85 | -0.02 | 0.15 | -0.24 |
| 2017 | 0.84 | 3.82 | 3.02 | 3.82 | 3.02 | 2.24 | 1.84 |
| 2018 | 0.88 | 1.39 | 0.64 | 1.39 | 0.64 | 1.74 | 1.34 |
| 2019 | 2.29 | 3.29 | 2.56 | 3.29 | 2.56 | 0.94 | 0.59 |
| 2020 | -1.42 | -0.76 | -1.09 | -0.76 | -1.09 | -0.98 | -1.23 |
| 2021 | 0.14 | 0.03 | -0.69 | 0.03 | -0.69 | 1.38 | 1.02 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 1.11

- Top 1% of name-days: 64% of the gross P&L (50% of the absolute contributions); top 10 names: -7%.
- Returns clipped at ±30%: gross Sharpe 1.11 (return a year 1.48% against 1.49%).
- Against the market: long side 0.46% a year (Sharpe 0.46), short side 1.03% (Sharpe 0.87; positive = its names lagged the market); long share 31%. Raw: long 0.72%, short 0.77%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 84% | 1.25% | 1.28 | 0.05 |
| mid | 10% | 0.14% | 0.17 | 0.04 |
| high | 6% | 0.09% | 0.15 | 0.04 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| OII@2004-01-02 | OII | -0.124% | -8.3% | 285 |
| RUBI@2014-04-02 | MGNI | -0.084% | -5.7% | 134 |
| FOXF@2013-08-08 | FOXF | -0.068% | -4.6% | 143 |
| REGI@2012-01-19 | REGI | 0.066% | 4.4% | 278 |
| CDLX@2018-02-09 | CDLX | -0.060% | -4.1% | 63 |
| PBF@2012-12-13 | PBF | 0.059% | 3.9% | 261 |
| MDCA@2004-01-02 | MDCA | 0.058% | 3.9% | 94 |
| FTI@2004-01-02 | FTI | -0.055% | -3.7% | 339 |
| PGNX@2004-01-02 | PGNX | 0.054% | 3.6% | 96 |
| ANR@2005-02-15 | ANR | 0.053% | 3.5% | 77 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-03-09 | OII@2004-01-02 | OII | 0.01641 | -41.1% | -0.6749% | -4.5% |  |
| 2020-05-18 | EB@2018-09-20 | EB | -0.01866 | 24.6% | -0.4585% | -3.1% |  |
| 2020-03-09 | FTI@2004-01-02 | FTI | 0.01690 | -26.3% | -0.4440% | -3.0% |  |
| 2015-03-09 | RTI@2004-01-02 | RTI | 0.01106 | 39.3% | 0.4345% | 2.9% |  |
| 2015-03-03 | OREX@2007-04-26 | OREX | 0.01352 | 32.0% | 0.4319% | 2.9% |  |
| 2020-05-18 | DK@2006-05-04 | DK | -0.01717 | 21.5% | -0.3694% | -2.5% |  |
| 2020-11-09 | CHGO@2004-01-02 | BJRI | 0.01665 | 21.7% | 0.3613% | 2.4% |  |
| 2020-03-10 | GKOS@2015-06-25 | GKOS | -0.02227 | 15.8% | -0.3527% | -2.4% |  |
| 2016-11-09 | CVI@2007-10-23 | CVI | -0.01456 | 24.1% | -0.3507% | -2.4% |  |
| 2015-03-02 | PCRX@2011-02-03 | PCRX | 0.01691 | -19.6% | -0.3310% | -2.2% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.80 | 0.33 | -0.02 |

## Trials

Trials in this window, every evaluation counted: **69,792**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
