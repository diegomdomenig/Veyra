# r2_fc22_profit_crossing__ctrl_fsur_h5

Control on the __fcf_h5 book: FC10's standardised seasonal change of (2 x (cfo_q - capex_q) - net_income_q) / assets[1] (the FCF surprise at the 10-Q) for the same names and sessions; other universe names 0; no position on sessions with fewer than 30 live events.

Family FU-C, catalogue idea FC22; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **1.66** |
| Sharpe, gross, unsmoothed | 1.66 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 1.68 / 1.68 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 1.66 / 1.66 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 74% / 54% / 29% |
| rank IC (1 session ahead), mean | 0.0166 |
| IC information ratio, annualised | 2.86 |
| IC t-stat (Newey-West, 10 lags) | 3.00 |
| years with positive IC | 80% |
| share of names scored exactly 0 (sparse above 50%) | 98% |
| event IC (scored names only), mean / t-stat | 0.0625 / 6.05 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 4.17 |
| best-net smoothing half-life (sessions) | 0 |
| Sharpe, gross, best-net half-life | 1.66 |
| Sharpe, net of 5 bps/side, best-net half-life | 1.00 |
| Sharpe, net of 5 bps/side, best-gross half-life | 1.00 |
| Sharpe, net, traded one session later | 0.39 |
| Sharpe, net of the cost model ($100M) | -2.39 |
| annual return, net of 5 bps | 1.11% |
| daily turnover | 6.0% |
| cost-model cost a year | 5.51% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.68% / 1.21% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 8% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.29.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.66 | 1.44 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 1.66 | 1.44 |
| residual Sharpe after momentum and reversal | 1.68 | 1.45 |
| Sharpe, gross, returns clipped at ±30% | 1.66 | 1.44 |
| rank IC x 100 | 1.66 | 0.34 |
| IC t-stat | 3.00 | 0.56 |
| P&L t-stat, gross, unsmoothed | 4.17 | 3.90 |
| Sharpe, gross, best-net half-life | 1.66 | 1.18 |
| Sharpe, net of 5 bps/side, best-net half-life | 1.00 | 0.89 |
| best-net half-life | 0 | 20 |
| style R² | 0.01 | 0.04 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 1.66 | **1.68** | 0.01 | -0.01 | 0.00 |
| unsmoothed (h0) | 1.66 | 1.68 | 0.01 | -0.01 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.03 | -0.04 | 0.03 | -0.02 | -0.03 | 0.00 | 0.04 | 0.03 | 0.02 | 0.05 | -0.04 | -0.03 | -0.02 | -0.03 | 0.02 | 0.01 | 1.00 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 1.00 | 1.66 | 1.11% | 0.76% | 6.0% |
| 2 | 0.71 | 1.20 | 0.96% | 0.63% | 5.0% |
| 5 | 0.65 | 1.01 | 1.22% | 0.62% | 4.9% |
| 10 | 0.67 | 1.01 | 1.51% | 0.66% | 5.2% |
| 20 | 0.85 | 1.16 | 2.37% | 0.72% | 5.7% |
| 40 | 0.12 | 0.35 | 0.34% | 0.43% | 3.4% |
| 60 | 0.11 | 0.35 | 0.32% | 0.43% | 3.4% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 1.66 | 0.43 | -0.07 | -0.33 | -0.29 | -0.43 | -0.28 | -0.85 | -0.63 | -0.22 | 0.07 | -0.02 | -0.38 | -1.07 | -0.56 | -0.88 | -0.11 | -0.10 | 0.77 | 0.40 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=0).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 3.76 | 1.17 | 0.57 | 1.17 | 0.57 | 1.17 | 0.57 |
| 2013 | 1.42 | 1.19 | 0.13 | 1.19 | 0.13 | 1.19 | 0.13 |
| 2014 | -0.47 | 1.19 | 0.29 | 1.19 | 0.29 | 1.19 | 0.29 |
| 2015 | 0.16 | 1.62 | 0.74 | 1.62 | 0.74 | 1.62 | 0.74 |
| 2016 | 2.43 | 3.04 | 2.43 | 3.04 | 2.43 | 3.04 | 2.43 |
| 2017 | 3.00 | 2.76 | 1.91 | 2.76 | 1.91 | 2.76 | 1.91 |
| 2018 | 2.21 | 1.25 | 0.55 | 1.25 | 0.55 | 1.25 | 0.55 |
| 2019 | 3.02 | 2.60 | 2.19 | 2.60 | 2.19 | 2.60 | 2.19 |
| 2020 | -0.77 | 1.13 | 0.70 | 1.13 | 0.70 | 1.13 | 0.70 |
| 2021 | 0.40 | 0.88 | 0.20 | 0.88 | 0.20 | 0.88 | 0.20 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 1.66

- Top 1% of name-days: 74% of the gross P&L (54% of the absolute contributions); top 10 names: 29%.
- Returns clipped at ±30%: gross Sharpe 1.66 (return a year 1.88% against 1.89%).
- Against the market: long side 0.68% a year (Sharpe 0.75), short side 1.21% (Sharpe 1.11; positive = its names lagged the market); long share 36%. Raw: long -0.38%, short 2.28%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 66% | 1.24% | 1.34 | 0.03 |
| mid | 35% | 0.67% | 0.87 | 0.03 |
| high | -1% | -0.01% | -0.03 | 0.02 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| EDMC@2009-10-02 | EDMC | 0.224% | 11.8% | 14 |
| MDR@2004-01-02 | MDR | -0.114% | -6.0% | 137 |
| PWR@2004-01-02 | PWR | 0.090% | 4.7% | 207 |
| REGI@2012-01-19 | REGI | 0.083% | 4.4% | 170 |
| SPWRA@2008-09-30 | SPWR | 0.075% | 4.0% | 196 |
| ANDE@2004-01-02 | ANDE | 0.068% | 3.6% | 207 |
| FSLR@2006-11-17 | FSLR | 0.067% | 3.5% | 207 |
| MDCA@2004-01-02 | MDCA | 0.056% | 2.9% | 66 |
| PGNX@2004-01-02 | PGNX | 0.055% | 2.9% | 63 |
| ESV@2004-01-02 | ESV | -0.051% | -2.7% | 145 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-05-11 | EDMC@2009-10-02 | EDMC | -0.17192 | -8.0% | 1.3825% | 7.3% |  |
| 2012-05-17 | EDMC@2009-10-02 | EDMC | -0.11530 | -7.2% | 0.8321% | 4.4% |  |
| 2012-05-10 | OKE@2004-01-02 | OKE | -0.38601 | 1.7% | -0.6656% | -3.5% |  |
| 2012-05-15 | MDR@2004-01-02 | MDR | 0.12465 | -3.2% | -0.4025% | -2.1% |  |
| 2015-03-02 | PCRX@2011-02-03 | PCRX | 0.02051 | -19.6% | -0.4015% | -2.1% |  |
| 2012-05-17 | PWR@2004-01-02 | PWR | -0.10499 | -3.2% | 0.3370% | 1.8% |  |
| 2020-05-11 | DRNA@2014-01-30 | DRNA | 0.01913 | 16.8% | 0.3221% | 1.7% |  |
| 2016-08-05 | BMY@2004-01-02 | BMY | -0.01979 | -16.0% | 0.3163% | 1.7% |  |
| 2020-03-04 | CPS@2013-10-17 | CPS | -0.01713 | 18.0% | -0.3088% | -1.6% |  |
| 2020-03-05 | GCA@2005-09-23 | EVRI | -0.01751 | -17.3% | 0.3021% | 1.6% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 1.65 | 1.93 | 2.00 |

## Trials

Trials in this window, every evaluation counted: **69,162**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
