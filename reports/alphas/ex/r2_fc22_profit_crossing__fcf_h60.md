# r2_fc22_profit_crossing__fcf_h60

cfo_ttm - capex_ttm crossing zero (x > 0 > x[1] or x < 0 < x[1]), dated at the 10-Q; score +-min(|x| / assets[1] / 0.04, 1); held 60 sessions; other universe names 0; no position on sessions with fewer than 30 live events.

Family FU-C, catalogue idea FC22; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **1.02** |
| Sharpe, gross, unsmoothed | 1.02 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.91 / 0.91 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 1.00 / 1.00 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 45% / 40% / -1% |
| rank IC (1 session ahead), mean | 0.0011 |
| IC information ratio, annualised | 0.23 |
| IC t-stat (Newey-West, 10 lags) | 0.76 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 96% |
| event IC (scored names only), mean / t-stat | 0.0118 / 5.25 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 3.25 |
| best-net smoothing half-life (sessions) | 0 |
| Sharpe, gross, best-net half-life | 1.02 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.53 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.53 |
| Sharpe, net, traded one session later | 0.18 |
| Sharpe, net of the cost model ($100M) | -1.12 |
| annual return, net of 5 bps | 1.47% |
| daily turnover | 8.8% |
| cost-model cost a year | 5.80% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.83% / 1.01% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 97% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.97.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.02 | 0.86 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 1.02 | 0.86 |
| residual Sharpe after momentum and reversal | 0.91 | 0.81 |
| Sharpe, gross, returns clipped at ±30% | 1.00 | 0.84 |
| rank IC x 100 | 0.11 | -0.07 |
| IC t-stat | 0.76 | -0.49 |
| P&L t-stat, gross, unsmoothed | 3.25 | 2.72 |
| Sharpe, gross, best-net half-life | 1.02 | 0.86 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.53 | 0.44 |
| best-net half-life | 0 | 0 |
| style R² | 0.13 | 0.13 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 1.02 | **0.91** | 0.18 | 0.04 | 0.09 |
| unsmoothed (h0) | 1.02 | 0.91 | 0.18 | 0.04 | 0.09 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.05 | -0.15 | 0.06 | -0.03 | 0.01 | -0.06 | 0.27 | -0.09 | 0.03 | 0.08 | -0.09 | -0.11 | -0.00 | -0.08 | 0.12 | 0.13 | 0.45 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.53 | 1.02 | 1.47% | 1.11% | 8.8% |
| 2 | 0.31 | 0.68 | 0.87% | 0.82% | 6.5% |
| 5 | 0.32 | 0.65 | 0.91% | 0.69% | 5.5% |
| 10 | 0.31 | 0.61 | 0.89% | 0.60% | 4.7% |
| 20 | 0.30 | 0.59 | 0.82% | 0.53% | 4.2% |
| 40 | 0.22 | 0.50 | 0.57% | 0.47% | 3.7% |
| 60 | 0.12 | 0.39 | 0.29% | 0.44% | 3.5% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.11 | 0.12 | 0.07 | 0.08 | 0.10 | 0.08 | 0.07 | 0.05 | -0.02 | -0.06 | -0.00 | -0.01 | -0.05 | -0.04 | -0.05 | 0.01 | 0.09 | 0.08 | 0.02 | 0.03 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=0).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.48 | 0.85 | 0.28 | 0.85 | 0.28 | 0.85 | 0.28 |
| 2013 | 0.02 | 2.06 | 1.45 | 2.06 | 1.45 | 2.06 | 1.45 |
| 2014 | -0.56 | 0.56 | -0.12 | 0.56 | -0.12 | 0.56 | -0.12 |
| 2015 | 0.40 | 1.66 | 1.14 | 1.66 | 1.14 | 1.66 | 1.14 |
| 2016 | 0.95 | 0.79 | 0.25 | 0.79 | 0.25 | 0.79 | 0.25 |
| 2017 | 0.73 | 3.02 | 2.43 | 3.02 | 2.43 | 3.02 | 2.43 |
| 2018 | -0.46 | 1.64 | 1.13 | 1.64 | 1.13 | 1.64 | 1.13 |
| 2019 | -0.21 | 1.54 | 1.02 | 1.54 | 1.02 | 1.54 | 1.02 |
| 2020 | -0.03 | -0.63 | -0.94 | -0.63 | -0.94 | -0.63 | -0.94 |
| 2021 | 0.68 | 0.83 | 0.38 | 0.83 | 0.38 | 0.83 | 0.38 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 1.02

- Top 1% of name-days: 45% of the gross P&L (40% of the absolute contributions); top 10 names: -1%.
- Returns clipped at ±30%: gross Sharpe 1.00 (return a year 2.69% against 2.82%).
- Against the market: long side 1.83% a year (Sharpe 0.83), short side 1.01% (Sharpe 0.43; positive = its names lagged the market); long share 64%. Raw: long 8.89%, short -6.06%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 75% | 2.13% | 1.11 | 0.38 |
| mid | 19% | 0.55% | 0.29 | 0.32 |
| high | 5% | 0.15% | 0.10 | 0.27 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GTT@2013-06-17 | GTT | 0.153% | 5.4% | 794 |
| IMPV@2011-11-09 |  | -0.135% | -4.8% | 1533 |
| ADNT@2016-10-31 | ADNT | -0.127% | -4.5% | 1018 |
| OII@2004-01-02 | OII | -0.112% | -4.0% | 2008 |
| AIR@2004-01-02 | AIR | 0.109% | 3.8% | 2445 |
| MWK@2019-06-12 | ATER | -0.108% | -3.8% | 169 |
| FSLR@2006-11-17 | FSLR | 0.108% | 3.8% | 2445 |
| HUN@2005-02-11 | HUN | -0.107% | -3.8% | 2445 |
| MDCA@2004-01-02 | MDCA | 0.104% | 3.7% | 662 |
| BLI@2004-01-02 | BIG | 0.100% | 3.5% | 2445 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2015-01-20 | FXCM@2010-12-02 | FXCM | -0.00666 | -87.3% | 0.5820% | 2.1% | yes |
| 2019-08-15 | PVTL@2018-04-20 | PVTL | 0.00831 | 68.7% | 0.5707% | 2.0% |  |
| 2020-03-19 | ANK@2004-01-02 | ATNI | 0.00891 | 62.9% | 0.5610% | 2.0% |  |
| 2020-03-16 | GCA@2005-09-23 | EVRI | -0.00834 | -60.5% | 0.5052% | 1.8% |  |
| 2012-08-02 | NITE@2004-01-02 | KCG | -0.00736 | -62.8% | 0.4625% | 1.6% |  |
| 2015-11-06 | MW@2004-01-02 | MW | 0.01066 | -43.4% | -0.4625% | -1.6% |  |
| 2019-08-02 | ACOR@2006-02-10 | ACOR | -0.00900 | -48.9% | 0.4404% | 1.6% |  |
| 2020-01-31 | ADNT@2016-10-31 | ADNT | -0.01322 | 33.1% | -0.4371% | -1.5% |  |
| 2012-08-03 | NITE@2004-01-02 | KCG | -0.00753 | 57.0% | -0.4291% | -1.5% |  |
| 2015-10-15 | FPRX@2013-09-18 | FPRX | -0.00631 | 65.2% | -0.4110% | -1.5% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.24 | 0.11 | 0.07 |

## Trials

Trials in this window, every evaluation counted: **68,476**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
