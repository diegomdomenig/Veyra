# r2_in27_stake_depletion__z

IN27: how much of their stakes insiders sold over the year. DEP = shares sold (code S, plans and exercise-linked sales included, sell-to-cover excluded) by officers and directors who are people on the roster with a known stake, with K in the last W sessions, over the sum of (stake + those sales); stake = the latest shares after of each common-stock account reported on a Form 3/4/5 in the last 400 days, split-adjusted; score -DEP, carried (0 where no counted owner sold; no score where none counts); W = 252 sessions, z-scored (heavy depleters weigh more).

Family IN, catalogue idea IN27; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=20)** | **-0.20** |
| Sharpe, gross, unsmoothed | -0.24 |
| Sharpe, gross, after momentum and reversal (h=20 / h0) | 0.13 / 0.13 |
| Sharpe, gross, returns clipped at ±30% (h=20 / h0) | -0.34 / -0.37 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -28% / 14% / 77% |
| rank IC (1 session ahead), mean | -0.0040 |
| IC information ratio, annualised | -1.77 |
| IC t-stat (Newey-West, 10 lags) | -5.31 |
| years with positive IC | 10% |
| share of names scored exactly 0 (sparse above 50%) | 12% |
| event IC (scored names only), mean / t-stat | -0.0029 / -3.83 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.73 |
| best-net smoothing half-life (sessions) | 20 |
| Sharpe, gross, best-net half-life | -0.20 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.44 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.44 |
| Sharpe, net, traded one session later | -0.45 |
| Sharpe, net of the cost model ($100M) | -0.62 |
| annual return, net of 5 bps | -0.96% |
| daily turnover | 2.1% |
| cost-model cost a year | 0.66% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.00% / -0.45% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 93% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.89.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | -0.20 | 0.02 |
| best-gross half-life | 20 | 0 |
| Sharpe, gross, unsmoothed | -0.24 | 0.02 |
| residual Sharpe after momentum and reversal | 0.13 | 0.12 |
| Sharpe, gross, returns clipped at ±30% | -0.34 | -0.09 |
| rank IC x 100 | -0.40 | -0.54 |
| IC t-stat | -5.31 | -5.25 |
| P&L t-stat, gross, unsmoothed | -0.73 | 0.05 |
| Sharpe, gross, best-net half-life | -0.20 | 0.01 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.44 | -0.16 |
| best-net half-life | 20 | 5 |
| style R² | 0.65 | 0.74 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=20) | -0.20 | **0.13** | -0.33 | -0.03 | 0.48 |
| unsmoothed (h0) | -0.24 | 0.13 | -0.36 | -0.04 | 0.52 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.05 | 0.09 | -0.23 | -0.07 | 0.08 | -0.12 | -0.65 | 0.05 | -0.54 | -0.01 | 0.43 | 0.42 | 0.33 | 0.37 | -0.39 | 0.65 | -0.34 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.52 | -0.24 | -1.16% | 0.37% | 3.0% |
| 2 | -0.48 | -0.23 | -1.07% | 0.31% | 2.5% |
| 5 | -0.46 | -0.22 | -1.03% | 0.29% | 2.3% |
| 10 | -0.45 | -0.21 | -0.99% | 0.27% | 2.2% |
| 20 | -0.44 | -0.20 | -0.96% | 0.26% | 2.1% |
| 40 | -0.44 | -0.21 | -0.95% | 0.25% | 2.0% |
| 60 | -0.45 | -0.22 | -0.96% | 0.25% | 2.0% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.40 | -0.40 | -0.39 | -0.39 | -0.39 | -0.38 | -0.38 | -0.38 | -0.37 | -0.38 | -0.38 | -0.37 | -0.37 | -0.38 | -0.37 | -0.38 | -0.38 | -0.37 | -0.37 | -0.37 |

## By year

Sharpe gross / net at the best-gross half-life (h=20), unsmoothed (h0) and at the best-net half-life (h=20).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.16 | 1.11 | 0.75 | 1.34 | 0.90 | 1.11 | 0.75 |
| 2013 | -0.10 | 0.18 | -0.28 | 0.12 | -0.44 | 0.18 | -0.28 |
| 2014 | -0.58 | -1.16 | -1.53 | -1.28 | -1.72 | -1.16 | -1.53 |
| 2015 | -0.76 | -0.90 | -1.16 | -1.09 | -1.39 | -0.90 | -1.16 |
| 2016 | 0.14 | 2.44 | 2.19 | 2.38 | 2.06 | 2.44 | 2.19 |
| 2017 | -0.52 | -1.35 | -1.71 | -1.24 | -1.67 | -1.35 | -1.71 |
| 2018 | -0.43 | -0.97 | -1.23 | -1.00 | -1.30 | -0.97 | -1.23 |
| 2019 | -0.23 | 0.55 | 0.34 | 0.70 | 0.45 | 0.55 | 0.34 |
| 2020 | -0.65 | -1.71 | -1.88 | -1.71 | -1.90 | -1.71 | -1.88 |
| 2021 | -0.70 | 0.32 | 0.14 | 0.17 | -0.05 | 0.32 | 0.14 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=20), gross Sharpe -0.20

- Top 1% of name-days: -28% of the gross P&L (14% of the absolute contributions); top 10 names: 77%.
- Returns clipped at ±30%: gross Sharpe -0.34 (return a year -0.73% against -0.44%).
- Against the market: long side 0.00% a year (Sharpe 0.00), short side -0.45% (Sharpe -0.20; positive = its names lagged the market); long share -0%. Raw: long 7.86%, short -8.31%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -119% | 0.53% | 0.53 | 0.28 |
| mid | 172% | -0.76% | -0.67 | 0.33 |
| high | 47% | -0.21% | -0.18 | 0.38 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| TTD@2016-09-21 | TTD | -0.079% | 17.9% | 1070 |
| BOOT@2014-10-30 | BOOT | -0.076% | 17.1% | 1471 |
| GME@2004-01-02 | GME | 0.061% | -13.6% | 2285 |
| MHO@2004-01-02 | MHO | -0.059% | 13.2% | 2517 |
| NVDA@2004-01-02 | NVDA | 0.051% | -11.5% | 2517 |
| ROKU@2017-09-28 | ROKU | -0.051% | 11.4% | 819 |
| CDLX@2018-02-09 | CDLX | -0.049% | 11.0% | 588 |
| GPAC@2015-10-29 | PRPL | -0.048% | 10.8% | 442 |
| PLUG@2004-01-02 | PLUG | -0.047% | 10.6% | 442 |
| APH@2004-01-02 | APH | -0.045% | 10.2% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00100 | 295.4% | 0.2949% | -6.6% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | -0.00182 | 146.0% | -0.2656% | 6.0% |  |
| 2015-01-20 | FXCM@2010-12-02 | FXCM | -0.00287 | -87.3% | 0.2508% | -5.6% | yes |
| 2016-12-12 | OPHT@2013-09-25 | OPHT | -0.00271 | -86.4% | 0.2341% | -5.3% | yes |
| 2017-08-30 | OTIC@2014-08-13 | OTIC | -0.00261 | -82.8% | 0.2160% | -4.9% | yes |
| 2013-02-25 | AFFY@2006-12-15 | AFFY | -0.00236 | -85.4% | 0.2013% | -4.5% | yes |
| 2019-11-08 | ANAB@2017-01-26 | ANAB | -0.00274 | -71.8% | 0.1969% | -4.4% |  |
| 2018-04-23 | PRTA@2012-12-21 | PRTA | -0.00253 | -68.8% | 0.1737% | -3.9% |  |
| 2016-09-16 | NVAX@2004-01-02 | NVAX | -0.00192 | -84.5% | 0.1622% | -3.7% | yes |
| 2021-07-22 | MCRB@2015-06-26 | MCRB | -0.00254 | -61.8% | 0.1569% | -3.5% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.24

- Top 1% of name-days: -11% of the gross P&L (15% of the absolute contributions); top 10 names: 46%.
- Returns clipped at ±30%: gross Sharpe -0.37 (return a year -0.81% against -0.54%).
- Against the market: long side -0.10% a year (Sharpe -0.11), short side -0.46% (Sharpe -0.20; positive = its names lagged the market); long share 17%. Raw: long 7.77%, short -8.31%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -103% | 0.56% | 0.56 | 0.28 |
| mid | 153% | -0.83% | -0.71 | 0.33 |
| high | 50% | -0.27% | -0.23 | 0.38 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| TTD@2016-09-21 | TTD | -0.075% | 13.9% | 1070 |
| BOOT@2014-10-30 | BOOT | -0.069% | 12.8% | 1471 |
| MHO@2004-01-02 | MHO | -0.057% | 10.5% | 2517 |
| GPAC@2015-10-29 | PRPL | -0.051% | 9.4% | 442 |
| NVDA@2004-01-02 | NVDA | 0.050% | -9.2% | 2517 |
| ROKU@2017-09-28 | ROKU | -0.049% | 9.1% | 819 |
| GPRO@2014-06-26 | GPRO | 0.047% | -8.7% | 1244 |
| CDLX@2018-02-09 | CDLX | -0.047% | 8.6% | 588 |
| GME@2004-01-02 | GME | 0.046% | -8.4% | 2285 |
| SCST@2004-01-02 | SAIA | -0.044% | 8.1% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00098 | 295.4% | 0.2907% | -5.4% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | -0.00199 | 146.0% | -0.2902% | 5.4% |  |
| 2015-01-20 | FXCM@2010-12-02 | FXCM | -0.00274 | -87.3% | 0.2392% | -4.4% | yes |
| 2016-12-12 | OPHT@2013-09-25 | OPHT | -0.00266 | -86.4% | 0.2298% | -4.3% | yes |
| 2017-08-30 | OTIC@2014-08-13 | OTIC | -0.00260 | -82.8% | 0.2151% | -4.0% | yes |
| 2013-02-25 | AFFY@2006-12-15 | AFFY | -0.00235 | -85.4% | 0.2003% | -3.7% | yes |
| 2019-11-08 | ANAB@2017-01-26 | ANAB | -0.00268 | -71.8% | 0.1925% | -3.6% |  |
| 2016-09-16 | NVAX@2004-01-02 | NVAX | -0.00207 | -84.5% | 0.1752% | -3.2% | yes |
| 2018-04-23 | PRTA@2012-12-21 | PRTA | -0.00244 | -68.8% | 0.1680% | -3.1% |  |
| 2020-08-19 | MNTA@2004-06-22 | MNTA | -0.00233 | 69.2% | -0.1612% | 3.0% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.41 | -0.43 | -0.41 |

## Trials

Trials in this window, every evaluation counted: **64,878**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
