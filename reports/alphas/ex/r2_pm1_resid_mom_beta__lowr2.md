# r2_pm1_resid_mom_beta__lowr2

Main, only the half with low R^2 on market+industry.

Family PM, catalogue idea PM1; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.43** |
| Sharpe, gross, unsmoothed | 0.41 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.16 / 0.17 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.44 / 0.42 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -54% / 17% / 19% |
| rank IC (1 session ahead), mean | 0.0064 |
| IC information ratio, annualised | 1.35 |
| IC t-stat (Newey-West, 10 lags) | 4.50 |
| years with positive IC | 100% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0090 / 4.25 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.37 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.43 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.31 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.31 |
| Sharpe, net, traded one session later | 0.31 |
| Sharpe, net of the cost model ($100M) | 0.15 |
| annual return, net of 5 bps | 1.52% |
| daily turnover | 2.8% |
| cost-model cost a year | 1.14% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.71% / 1.41% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.89.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.43 | 0.21 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | 0.41 | 0.17 |
| residual Sharpe after momentum and reversal | 0.16 | 0.27 |
| Sharpe, gross, returns clipped at ±30% | 0.44 | 0.22 |
| rank IC x 100 | 0.64 | 0.71 |
| IC t-stat | 4.50 | 3.86 |
| P&L t-stat, gross, unsmoothed | 1.37 | 0.56 |
| Sharpe, gross, best-net half-life | 0.43 | 0.21 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.31 | 0.12 |
| best-net half-life | 60 | 60 |
| style R² | 0.87 | 0.82 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.43 | **0.16** | 1.00 | 0.03 | 0.83 |
| unsmoothed (h0) | 0.41 | 0.17 | 1.14 | 0.01 | 0.93 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.00 | -0.09 | 0.22 | 0.00 | -0.03 | 0.03 | 0.90 | -0.04 | 0.48 | 0.08 | -0.35 | -0.38 | -0.29 | -0.35 | 0.30 | 0.87 | 0.07 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.11 | 0.41 | 0.56% | 1.39% | 11.0% |
| 2 | 0.23 | 0.42 | 1.25% | 0.71% | 5.6% |
| 5 | 0.27 | 0.42 | 1.42% | 0.54% | 4.3% |
| 10 | 0.28 | 0.41 | 1.44% | 0.45% | 3.6% |
| 20 | 0.27 | 0.40 | 1.39% | 0.40% | 3.1% |
| 40 | 0.28 | 0.41 | 1.42% | 0.36% | 2.9% |
| 60 | 0.31 | 0.43 | 1.52% | 0.35% | 2.8% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.64 | 0.63 | 0.62 | 0.61 | 0.64 | 0.64 | 0.63 | 0.63 | 0.62 | 0.62 | 0.63 | 0.62 | 0.61 | 0.59 | 0.59 | 0.61 | 0.61 | 0.60 | 0.58 | 0.59 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.46 | 0.65 | 0.49 | 0.50 | 0.11 | 0.65 | 0.49 |
| 2013 | 0.61 | 0.80 | 0.63 | 0.79 | 0.34 | 0.80 | 0.63 |
| 2014 | 0.40 | 0.37 | 0.19 | 0.76 | 0.30 | 0.37 | 0.19 |
| 2015 | 1.59 | 1.16 | 1.06 | 1.09 | 0.85 | 1.16 | 1.06 |
| 2016 | 0.13 | -1.26 | -1.39 | -1.16 | -1.53 | -1.26 | -1.39 |
| 2017 | 0.79 | 1.01 | 0.87 | 1.08 | 0.72 | 1.01 | 0.87 |
| 2018 | 0.73 | 0.66 | 0.53 | 0.89 | 0.55 | 0.66 | 0.53 |
| 2019 | 0.04 | -0.19 | -0.31 | -0.56 | -0.87 | -0.19 | -0.31 |
| 2020 | 0.77 | 0.71 | 0.61 | 0.18 | -0.02 | 0.71 | 0.61 |
| 2021 | 0.87 | 0.45 | 0.35 | 0.83 | 0.54 | 0.45 | 0.35 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.43

- Top 1% of name-days: -54% of the gross P&L (17% of the absolute contributions); top 10 names: 19%.
- Returns clipped at ±30%: gross Sharpe 0.44 (return a year 2.18% against 2.12%).
- Against the market: long side 0.71% a year (Sharpe 0.18), short side 1.41% (Sharpe 0.59; positive = its names lagged the market); long share 33%. Raw: long 8.57%, short -6.45%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 16% | 0.34% | 0.19 | 0.36 |
| mid | 56% | 1.18% | 0.52 | 0.35 |
| high | 28% | 0.60% | 0.31 | 0.30 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ENPH@2012-03-30 | ENPH | 0.075% | 3.5% | 989 |
| SDRL@2010-04-15 | SDRL | 0.073% | 3.4% | 1151 |
| PCYC@2004-01-02 |  | 0.070% | 3.3% | 857 |
| AMC@2013-12-18 | AMC | -0.063% | -3.0% | 1491 |
| AXSM@2015-11-19 | AXSM | 0.063% | 3.0% | 695 |
| INHX@2004-06-04 |  | 0.060% | 2.8% | 40 |
| SNTS@2004-04-01 |  | 0.058% | 2.7% | 377 |
| SHOP@2015-05-21 | SHOP | 0.057% | 2.7% | 1407 |
| AMD@2004-01-02 | AMD | 0.056% | 2.7% | 1532 |
| FSLR@2006-11-17 | FSLR | -0.056% | -2.6% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-01-09 | INHX@2004-06-04 | INHX | 0.00405 | 140.1% | 0.5678% | 2.7% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00287 | 145.0% | 0.4160% | 2.0% |  |
| 2013-01-31 | CLN@2004-01-02 | CLSN | 0.00419 | -81.2% | -0.3403% | -1.6% | yes |
| 2012-04-19 | HGSI@2004-01-02 | HGSI | -0.00300 | 97.6% | -0.2933% | -1.4% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00121 | 230.9% | -0.2790% | -1.3% |  |
| 2018-09-18 | VKTX@2015-04-29 | VKTX | 0.00306 | 87.3% | 0.2672% | 1.3% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00129 | 199.7% | 0.2580% | 1.2% |  |
| 2019-10-10 | RARX@2016-10-26 | RARX | 0.00251 | 101.1% | 0.2538% | 1.2% |  |
| 2018-02-14 | FOSL@2004-01-02 | FOSL | -0.00272 | 87.7% | -0.2385% | -1.1% |  |
| 2019-12-16 | AXSM@2015-11-19 | AXSM | 0.00326 | 70.5% | 0.2303% | 1.1% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.41

- Top 1% of name-days: -61% of the gross P&L (13% of the absolute contributions); top 10 names: 27%.
- Returns clipped at ±30%: gross Sharpe 0.42 (return a year 2.21% against 2.20%).
- Against the market: long side 0.85% a year (Sharpe 0.21), short side 1.37% (Sharpe 0.51; positive = its names lagged the market); long share 38%. Raw: long 8.70%, short -6.49%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 3% | 0.08% | 0.04 | 0.36 |
| mid | 54% | 1.18% | 0.51 | 0.34 |
| high | 43% | 0.95% | 0.45 | 0.30 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ENPH@2012-03-30 | ENPH | 0.072% | 3.3% | 853 |
| SDRL@2010-04-15 | SDRL | 0.071% | 3.2% | 677 |
| PCYC@2004-01-02 |  | 0.070% | 3.2% | 857 |
| AEGR@2010-10-22 | AEGR | 0.064% | 2.9% | 816 |
| TGTX@2013-05-30 | TGTX | 0.058% | 2.6% | 1224 |
| SHOP@2015-05-21 | SHOP | 0.055% | 2.5% | 1261 |
| TROX@2012-06-18 | TROX | 0.054% | 2.5% | 1591 |
| SODA@2010-11-03 |  | 0.053% | 2.4% | 1761 |
| INHX@2004-06-04 |  | 0.051% | 2.3% | 40 |
| BLDP@2004-01-02 | BLDP | 0.049% | 2.2% | 525 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-01-09 | INHX@2004-06-04 | INHX | 0.00350 | 140.1% | 0.4904% | 2.2% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00274 | 145.0% | 0.3975% | 1.8% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00163 | 230.9% | -0.3756% | -1.7% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | -0.00259 | 130.0% | -0.3367% | -1.5% |  |
| 2013-01-31 | CLN@2004-01-02 | CLSN | 0.00390 | -81.2% | -0.3165% | -1.4% | yes |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00103 | 295.4% | -0.3031% | -1.4% |  |
| 2012-04-19 | HGSI@2004-01-02 | HGSI | -0.00295 | 97.6% | -0.2879% | -1.3% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00137 | 199.7% | 0.2741% | 1.2% |  |
| 2020-08-19 | MNTA@2004-06-22 | MNTA | 0.00354 | 69.2% | 0.2451% | 1.1% |  |
| 2020-03-02 | KPTI@2013-11-06 | KPTI | 0.00346 | 69.6% | 0.2407% | 1.1% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.50 | 0.60 | 0.83 |

## Trials

Trials in this window, every evaluation counted: **7,912**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
