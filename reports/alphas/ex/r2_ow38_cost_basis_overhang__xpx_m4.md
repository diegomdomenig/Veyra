# r2_ow38_cost_basis_overhang__xpx_m4

Institutional capital-gains overhang: ACT 13F filers' (10-500 positions) average cost rebuilt from quarterly share changes (13 quarters), share-weighted RP, CGO = 1 - RP / P; __xpx, cost window 4 quarters.

Family OW, catalogue idea OW38; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.88** |
| Sharpe, gross, unsmoothed | 0.71 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.85 / 0.59 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.88 / 0.65 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -37% / 18% / 6% |
| rank IC (1 session ahead), mean | 0.0013 |
| IC information ratio, annualised | 0.49 |
| IC t-stat (Newey-West, 10 lags) | 1.60 |
| years with positive IC | 60% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0013 / 1.60 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.19 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.88 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.60 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.60 |
| Sharpe, net, traded one session later | 0.62 |
| Sharpe, net of the cost model ($100M) | 0.19 |
| annual return, net of 5 bps | 1.33% |
| daily turnover | 3.0% |
| cost-model cost a year | 1.29% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.60% / 1.36% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.80.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.88 | 0.47 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | 0.71 | 0.38 |
| residual Sharpe after momentum and reversal | 0.85 | 0.65 |
| Sharpe, gross, returns clipped at ±30% | 0.88 | 0.51 |
| rank IC x 100 | 0.13 | 0.22 |
| IC t-stat | 1.60 | 2.40 |
| P&L t-stat, gross, unsmoothed | 2.19 | 1.17 |
| Sharpe, gross, best-net half-life | 0.88 | 0.47 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.60 | 0.29 |
| best-net half-life | 60 | 60 |
| style R² | 0.36 | 0.60 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.88 | **0.85** | 0.21 | -0.04 | 0.19 |
| unsmoothed (h0) | 0.71 | 0.59 | 0.20 | 0.02 | 0.16 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.13 | -0.24 | -0.14 | 0.08 | -0.04 | -0.24 | 0.36 | 0.03 | 0.26 | 0.21 | -0.35 | -0.25 | -0.08 | -0.09 | 0.17 | 0.36 | 0.55 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.30 | 0.71 | -0.69% | 2.06% | 16.3% |
| 2 | 0.21 | 0.75 | 0.48% | 0.98% | 7.8% |
| 5 | 0.33 | 0.75 | 0.76% | 0.70% | 5.6% |
| 10 | 0.42 | 0.77 | 0.96% | 0.56% | 4.4% |
| 20 | 0.50 | 0.81 | 1.14% | 0.46% | 3.7% |
| 40 | 0.56 | 0.85 | 1.25% | 0.40% | 3.2% |
| 60 | 0.60 | 0.88 | 1.33% | 0.37% | 3.0% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.13 | 0.14 | 0.15 | 0.15 | 0.14 | 0.16 | 0.16 | 0.15 | 0.18 | 0.18 | 0.18 | 0.15 | 0.16 | 0.18 | 0.16 | 0.16 | 0.14 | 0.15 | 0.18 | 0.17 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.18 | -0.02 | -0.36 | -1.52 | -2.83 | -0.02 | -0.36 |
| 2013 | 0.20 | 1.51 | 1.14 | 1.29 | -0.24 | 1.51 | 1.14 |
| 2014 | 0.26 | 2.99 | 2.67 | 1.73 | 0.56 | 2.99 | 2.67 |
| 2015 | -0.40 | 1.89 | 1.60 | 0.68 | -0.41 | 1.89 | 1.60 |
| 2016 | -0.28 | -0.36 | -0.63 | 0.40 | -0.60 | -0.36 | -0.63 |
| 2017 | 0.08 | 0.96 | 0.61 | 1.48 | 0.31 | 0.96 | 0.61 |
| 2018 | -0.08 | 0.04 | -0.27 | -0.25 | -1.52 | 0.04 | -0.27 |
| 2019 | 0.40 | 0.26 | -0.05 | 0.77 | -0.51 | 0.26 | -0.05 |
| 2020 | 0.77 | 0.76 | 0.51 | 1.47 | 0.73 | 0.76 | 0.51 |
| 2021 | 0.46 | 1.35 | 1.14 | 0.79 | 0.15 | 1.35 | 1.14 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.88

- Top 1% of name-days: -37% of the gross P&L (18% of the absolute contributions); top 10 names: 6%.
- Returns clipped at ±30%: gross Sharpe 0.88 (return a year 1.86% against 1.96%).
- Against the market: long side 0.60% a year (Sharpe 0.33), short side 1.36% (Sharpe 0.51; positive = its names lagged the market); long share 31%. Raw: long 8.46%, short -6.51%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 4% | 0.09% | 0.07 | 0.36 |
| mid | 62% | 1.22% | 0.96 | 0.34 |
| high | 33% | 0.65% | 0.56 | 0.30 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ICPT@2012-10-11 | ICPT | 0.077% | 4.0% | 2014 |
| GME@2004-01-02 | GME | 0.076% | 3.9% | 2285 |
| AXSM@2015-11-19 | AXSM | -0.075% | -3.8% | 695 |
| SDRL@2010-04-15 | SDRL | -0.060% | -3.1% | 1151 |
| RCPT@2013-05-09 |  | -0.056% | -2.9% | 330 |
| FOSL@2004-01-02 | FOSL | 0.055% | 2.8% | 2053 |
| CWEI@2004-01-02 |  | 0.055% | 2.8% | 1340 |
| ENPH@2012-03-30 | ENPH | -0.052% | -2.7% | 989 |
| SOLR@2008-07-24 |  | 0.052% | 2.7% | 506 |
| CLF@2004-01-02 | CLF | 0.051% | 2.6% | 2223 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2012-10-11 | ICPT | 0.00248 | 281.1% | 0.6983% | 3.6% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00302 | 199.7% | 0.6031% | 3.1% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | -0.00300 | 145.0% | -0.4350% | -2.2% |  |
| 2021-07-26 | DNJR@2018-03-20 | BTBT | -0.00277 | 109.7% | -0.3034% | -1.6% |  |
| 2018-09-18 | VKTX@2015-04-29 | VKTX | -0.00282 | 87.3% | -0.2465% | -1.3% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | -0.00143 | 168.1% | -0.2411% | -1.2% |  |
| 2019-12-16 | AXSM@2015-11-19 | AXSM | -0.00332 | 70.5% | -0.2342% | -1.2% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00100 | 230.9% | -0.2319% | -1.2% |  |
| 2015-09-09 | TTPH@2013-03-20 | TTPH | -0.00279 | -78.8% | 0.2196% | 1.1% |  |
| 2019-10-10 | RARX@2016-10-26 | RARX | -0.00208 | 101.1% | -0.2100% | -1.1% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.71

- Top 1% of name-days: -57% of the gross P&L (18% of the absolute contributions); top 10 names: 19%.
- Returns clipped at ±30%: gross Sharpe 0.65 (return a year 1.42% against 1.62%).
- Against the market: long side 0.46% a year (Sharpe 0.21), short side 1.17% (Sharpe 0.41; positive = its names lagged the market); long share 28%. Raw: long 8.34%, short -6.72%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 13% | 0.20% | 0.16 | 0.36 |
| mid | 64% | 1.04% | 0.77 | 0.34 |
| high | 23% | 0.38% | 0.30 | 0.30 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ICPT@2012-10-11 | ICPT | 0.099% | 6.1% | 2011 |
| FOSL@2004-01-02 | FOSL | 0.075% | 4.7% | 2053 |
| FLDM@2011-02-10 | FLDM | 0.067% | 4.2% | 881 |
| AMC@2013-12-18 | AMC | 0.065% | 4.0% | 1491 |
| OVAS@2013-04-30 | OVAS | 0.057% | 3.5% | 463 |
| SGMS@2004-01-02 | SGMS | -0.055% | -3.4% | 2517 |
| SAGE@2014-07-18 | SAGE | 0.049% | 3.0% | 1622 |
| W@2014-10-02 | W | 0.048% | 3.0% | 1572 |
| YELL@2004-01-02 | YRCW | -0.047% | -2.9% | 1386 |
| RLYP@2013-11-15 |  | -0.047% | -2.9% | 401 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2012-10-11 | ICPT | 0.00166 | 281.1% | 0.4666% | 2.9% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00204 | 199.7% | 0.4071% | 2.5% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | -0.00202 | 168.1% | -0.3400% | -2.1% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | 0.00230 | 146.0% | 0.3357% | 2.1% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | 0.00201 | 151.2% | 0.3044% | 1.9% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00102 | 295.4% | 0.3018% | 1.9% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | -0.00207 | 145.0% | -0.3006% | -1.9% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | 0.00139 | 172.2% | 0.2403% | 1.5% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00132 | 171.6% | -0.2267% | -1.4% |  |
| 2021-10-08 | CCXI@2012-02-08 | CCXI | -0.00228 | 96.0% | -0.2193% | -1.4% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.02 | 0.12 | 0.22 |

## Trials

Trials in this window, every evaluation counted: **35,422**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
