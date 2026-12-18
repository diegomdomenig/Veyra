# r2_fc22_profit_crossing__run2

Up-event at the release of a quarter with net_income_q > 0 after at least two consecutive losses, down-event after at least two profits; score +-min(|net_income_q| / assets[1] / 0.01, 1); held 120 sessions; other universe names 0; no position on sessions with fewer than 30 live events.

Family FU-C, catalogue idea FC22; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.48** |
| Sharpe, gross, unsmoothed | 0.48 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.40 / 0.40 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.46 / 0.46 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -24% / 22% / -5% |
| rank IC (1 session ahead), mean | 0.0006 |
| IC information ratio, annualised | 0.15 |
| IC t-stat (Newey-West, 10 lags) | 0.54 |
| years with positive IC | 60% |
| share of names scored exactly 0 (sparse above 50%) | 85% |
| event IC (scored names only), mean / t-stat | -0.0003 / -0.18 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.57 |
| best-net smoothing half-life (sessions) | 0 |
| Sharpe, gross, best-net half-life | 0.48 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.06 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.06 |
| Sharpe, net, traded one session later | -0.06 |
| Sharpe, net of the cost model ($100M) | -0.73 |
| annual return, net of 5 bps | 0.13% |
| daily turnover | 5.0% |
| cost-model cost a year | 2.30% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -0.20% / 1.21% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.93.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.48 | 0.50 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.48 | 0.50 |
| residual Sharpe after momentum and reversal | 0.40 | 0.56 |
| Sharpe, gross, returns clipped at ±30% | 0.46 | 0.48 |
| rank IC x 100 | 0.06 | 0.12 |
| IC t-stat | 0.54 | 1.26 |
| P&L t-stat, gross, unsmoothed | 1.57 | 1.70 |
| Sharpe, gross, best-net half-life | 0.48 | 0.50 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.06 | 0.17 |
| best-net half-life | 0 | 0 |
| style R² | 0.28 | 0.33 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.48 | **0.40** | 0.23 | -0.04 | 0.25 |
| unsmoothed (h0) | 0.48 | 0.40 | 0.23 | -0.04 | 0.25 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.14 | -0.16 | 0.12 | -0.00 | -0.01 | 0.02 | 0.43 | 0.05 | 0.13 | 0.08 | -0.24 | -0.28 | -0.29 | -0.17 | 0.23 | 0.28 | 0.20 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.06 | 0.48 | 0.13% | 0.63% | 5.0% |
| 2 | -0.02 | 0.34 | -0.04% | 0.50% | 4.0% |
| 5 | -0.04 | 0.28 | -0.09% | 0.45% | 3.6% |
| 10 | -0.07 | 0.24 | -0.15% | 0.42% | 3.3% |
| 20 | -0.11 | 0.19 | -0.23% | 0.39% | 3.1% |
| 40 | -0.19 | 0.10 | -0.40% | 0.35% | 2.8% |
| 60 | -0.22 | 0.06 | -0.45% | 0.33% | 2.6% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.06 | 0.04 | 0.05 | 0.05 | 0.05 | 0.07 | 0.08 | 0.07 | 0.06 | 0.06 | 0.07 | 0.08 | 0.08 | 0.08 | 0.07 | 0.07 | 0.08 | 0.08 | 0.09 | 0.09 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=0).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.71 | 0.91 | 0.44 | 0.91 | 0.44 | 0.91 | 0.44 |
| 2013 | 0.31 | 1.01 | 0.44 | 1.01 | 0.44 | 1.01 | 0.44 |
| 2014 | 0.37 | 1.56 | 1.04 | 1.56 | 1.04 | 1.56 | 1.04 |
| 2015 | -0.18 | 0.51 | 0.11 | 0.51 | 0.11 | 0.51 | 0.11 |
| 2016 | 0.43 | -0.12 | -0.53 | -0.12 | -0.53 | -0.12 | -0.53 |
| 2017 | 0.07 | 0.36 | -0.11 | 0.36 | -0.11 | 0.36 | -0.11 |
| 2018 | 0.15 | 0.58 | 0.08 | 0.58 | 0.08 | 0.58 | 0.08 |
| 2019 | -0.38 | -0.01 | -0.43 | -0.01 | -0.43 | -0.01 | -0.43 |
| 2020 | -0.37 | 0.34 | 0.06 | 0.34 | 0.06 | 0.34 | 0.06 |
| 2021 | 0.93 | 0.42 | -0.08 | 0.42 | -0.08 | 0.42 | -0.08 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.48

- Top 1% of name-days: -24% of the gross P&L (22% of the absolute contributions); top 10 names: -5%.
- Returns clipped at ±30%: gross Sharpe 0.46 (return a year 0.95% against 1.01%).
- Against the market: long side -0.20% a year (Sharpe -0.12), short side 1.21% (Sharpe 0.55; positive = its names lagged the market); long share -20%. Raw: long 7.67%, short -6.66%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 12% | 0.12% | 0.10 | 0.37 |
| mid | 61% | 0.61% | 0.56 | 0.33 |
| high | 27% | 0.28% | 0.27 | 0.30 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| X@2004-01-02 | X | 0.092% | 9.2% | 2517 |
| TSLA@2010-06-29 | TSLA | 0.080% | 7.9% | 2517 |
| KIND@2004-01-02 |  | -0.062% | -6.2% | 1656 |
| AVII@2004-01-02 | SRPT | 0.062% | 6.1% | 2328 |
| HIBB@2004-01-02 | HIBB | -0.060% | -5.9% | 2517 |
| TEN@2004-01-02 | TEN | 0.057% | 5.6% | 2181 |
| MSTR@2004-01-02 | MSTR | -0.055% | -5.4% | 2517 |
| SLCA@2012-02-01 | SLCA | -0.054% | -5.3% | 1740 |
| GME@2004-01-02 | GME | -0.053% | -5.3% | 2285 |
| BAS@2005-12-09 | BAS | -0.053% | -5.3% | 1383 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00297 | 199.7% | 0.5927% | 5.9% |  |
| 2021-11-02 | CD@2004-01-02 | CAR | 0.00289 | 108.3% | 0.3131% | 3.1% |  |
| 2017-10-30 | CAND@2004-01-02 | ICON | 0.00472 | -62.3% | -0.2940% | -2.9% |  |
| 2015-01-20 | FXCM@2010-12-02 | FXCM | -0.00314 | -87.3% | 0.2743% | 2.7% | yes |
| 2012-12-05 | MMR@2004-01-02 | MMR | -0.00284 | 87.0% | -0.2472% | -2.5% |  |
| 2017-01-09 | ARIA@2004-01-02 | ARIA | 0.00300 | 72.9% | 0.2184% | 2.2% |  |
| 2018-10-31 | OMI@2004-01-02 | OMI | -0.00483 | -44.4% | 0.2143% | 2.1% |  |
| 2016-08-08 | MFRM@2011-11-18 | MFRM | -0.00174 | 114.4% | -0.1995% | -2.0% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | 0.00135 | 146.0% | 0.1970% | 2.0% |  |
| 2016-11-04 | MDCA@2004-01-02 | MDCA | 0.00327 | -59.5% | -0.1948% | -1.9% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.12 | 0.08 | -0.01 |

## Trials

Trials in this window, every evaluation counted: **68,147**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
