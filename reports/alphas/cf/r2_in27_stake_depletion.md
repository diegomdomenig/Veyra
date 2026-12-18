# r2_in27_stake_depletion

IN27: how much of their stakes insiders sold over the year. DEP = shares sold (code S, plans and exercise-linked sales included, sell-to-cover excluded) by officers and directors who are people on the roster with a known stake, with K in the last W sessions, over the sum of (stake + those sales); stake = the latest shares after of each common-stock account reported on a Form 3/4/5 in the last 400 days, split-adjusted; score -DEP, carried (0 where no counted owner sold; no score where none counts); W = 252 sessions.

Family IN, catalogue idea IN27; neutralisation: industry+style; window cf (2022-01-03 to 2023-12-29); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **1.32** |
| Sharpe, gross, unsmoothed | 0.96 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 1.34 / 1.08 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.93 / 0.63 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 57% / 10% / 6% |
| rank IC (1 session ahead), mean | -0.0016 |
| IC information ratio, annualised | -0.64 |
| IC t-stat (Newey-West, 10 lags) | -0.93 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 14% |
| event IC (scored names only), mean / t-stat | 0.0009 / 0.60 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.21 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 1.32 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.97 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.97 |
| Sharpe, net, traded one session later | 0.96 |
| Sharpe, net of the cost model ($100M) | 0.65 |
| annual return, net of 5 bps | 1.54% |
| daily turnover | 2.4% |
| cost-model cost a year | 0.81% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.64% / 1.49% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 93% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.84.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.32 | 1.00 |
| best-gross half-life | 60 | 40 |
| Sharpe, gross, unsmoothed | 0.96 | 0.73 |
| residual Sharpe after momentum and reversal | 1.34 | 1.11 |
| Sharpe, gross, returns clipped at ±30% | 0.93 | 0.68 |
| rank IC x 100 | -0.16 | -0.33 |
| IC t-stat | -0.93 | -1.50 |
| P&L t-stat, gross, unsmoothed | 1.21 | 0.98 |
| Sharpe, gross, best-net half-life | 1.32 | 1.00 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.97 | 0.75 |
| best-net half-life | 60 | 40 |
| style R² | 0.41 | 0.60 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 1.32 | **1.34** | -0.01 | -0.02 | 0.00 |
| unsmoothed (h0) | 0.96 | 1.08 | -0.09 | -0.02 | 0.08 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.14 | -0.19 | -0.17 | -0.14 | -0.04 | -0.05 | 0.01 | 0.03 | -0.31 | 0.15 | 0.36 | 0.50 | 0.22 | 0.43 | -0.21 | 0.41 | 0.43 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.55 | 0.96 | 0.89% | 0.41% | 3.3% |
| 2 | 0.61 | 0.98 | 0.98% | 0.35% | 2.8% |
| 5 | 0.67 | 1.04 | 1.09% | 0.33% | 2.7% |
| 10 | 0.78 | 1.13 | 1.25% | 0.32% | 2.5% |
| 20 | 0.90 | 1.25 | 1.43% | 0.31% | 2.5% |
| 40 | 0.96 | 1.31 | 1.52% | 0.30% | 2.4% |
| 60 | 0.97 | 1.32 | 1.54% | 0.30% | 2.4% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.16 | -0.18 | -0.21 | -0.22 | -0.24 | -0.23 | -0.24 | -0.25 | -0.26 | -0.26 | -0.26 | -0.26 | -0.26 | -0.26 | -0.23 | -0.24 | -0.24 | -0.26 | -0.24 | -0.22 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2022 | 0.04 | 1.94 | 1.62 | 1.78 | 1.37 | 1.94 | 1.62 |
| 2023 | -0.35 | 0.51 | 0.14 | 0.02 | -0.39 | 0.51 | 0.14 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 1.32

- Top 1% of name-days: 57% of the gross P&L (10% of the absolute contributions); top 10 names: 6%.
- Returns clipped at ±30%: gross Sharpe 0.93 (return a year 1.44% against 2.09%).
- Against the market: long side 0.64% a year (Sharpe 0.78), short side 1.49% (Sharpe 1.37; positive = its names lagged the market); long share 30%. Raw: long 1.51%, short 0.58%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 8% | 0.17% | 0.21 | 0.33 |
| mid | 46% | 0.96% | 1.03 | 0.34 |
| high | 46% | 0.96% | 1.27 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| SNTA@2007-02-06 | MDGL | 0.164% | 7.8% | 501 |
| SI@2019-11-07 | SI | 0.121% | 5.8% | 314 |
| RETA@2016-05-26 |  | 0.117% | 5.6% | 439 |
| CUTR@2004-03-31 | CUTR | -0.102% | -4.9% | 461 |
| HYFM@2020-12-10 | HYFM | -0.099% | -4.7% | 125 |
| RDFN@2017-07-28 | RDFN | 0.097% | 4.6% | 420 |
| ELF@2016-09-22 | ELF | -0.091% | -4.4% | 501 |
| LPG@2014-05-08 | LPG | -0.086% | -4.1% | 501 |
| MRVI@2020-11-20 | MRVI | -0.085% | -4.0% | 501 |
| AMC@2013-12-18 | AMC | 0.084% | 4.0% | 417 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2022-12-19 | SNTA@2007-02-06 | MDGL | 0.00113 | 268.1% | 0.3032% | 7.3% |  |
| 2022-12-07 | RXDX@2021-03-12 | RXDX | 0.00124 | 165.7% | 0.2048% | 4.9% |  |
| 2023-03-01 | RETA@2016-05-26 | RETA | 0.00096 | 198.9% | 0.1901% | 4.6% |  |
| 2023-05-03 | IMGN@2004-01-02 | IMGN | 0.00118 | 135.8% | 0.1608% | 3.9% |  |
| 2023-08-04 | USM@2004-01-02 | USM | -0.00117 | 92.9% | -0.1083% | -2.6% |  |
| 2022-09-28 | PRTA@2012-12-21 | PRTA | -0.00115 | 87.5% | -0.1009% | -2.4% |  |
| 2022-12-16 | MAXR@2017-10-10 | MAXR | 0.00078 | 124.8% | 0.0973% | 2.3% |  |
| 2023-01-10 | SHC@2020-11-20 | SHC | 0.00096 | 99.7% | 0.0958% | 2.3% |  |
| 2022-02-23 | TEN@2004-01-02 | TEN | 0.00092 | 93.9% | 0.0866% | 2.1% |  |
| 2023-09-26 | ICPT@2012-10-11 | ICPT | 0.00109 | 79.2% | 0.0860% | 2.1% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.96

- Top 1% of name-days: 92% of the gross P&L (10% of the absolute contributions); top 10 names: 5%.
- Returns clipped at ±30%: gross Sharpe 0.63 (return a year 0.98% against 1.55%).
- Against the market: long side 0.66% a year (Sharpe 0.77), short side 0.94% (Sharpe 0.89; positive = its names lagged the market); long share 41%. Raw: long 1.54%, short 0.01%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 12% | 0.19% | 0.22 | 0.33 |
| mid | 36% | 0.55% | 0.59 | 0.34 |
| high | 52% | 0.81% | 1.09 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| SNTA@2007-02-06 | MDGL | 0.147% | 9.5% | 501 |
| RYTM@2017-10-05 | RYTM | -0.103% | -6.6% | 437 |
| RETA@2016-05-26 |  | 0.097% | 6.3% | 439 |
| FHC@2007-07-09 | VERU | 0.092% | 6.0% | 187 |
| RDFN@2017-07-28 | RDFN | 0.089% | 5.8% | 420 |
| ELF@2016-09-22 | ELF | -0.089% | -5.7% | 501 |
| AMC@2013-12-18 | AMC | 0.085% | 5.5% | 417 |
| ANF@2004-01-02 | ANF | -0.084% | -5.4% | 501 |
| CUTR@2004-03-31 | CUTR | -0.084% | -5.4% | 461 |
| MRVI@2020-11-20 | MRVI | -0.079% | -5.1% | 501 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2022-12-19 | SNTA@2007-02-06 | MDGL | 0.00098 | 268.1% | 0.2617% | 8.5% |  |
| 2023-03-01 | RETA@2016-05-26 | RETA | 0.00101 | 198.9% | 0.1999% | 6.5% |  |
| 2022-12-07 | RXDX@2021-03-12 | RXDX | 0.00106 | 165.7% | 0.1755% | 5.7% |  |
| 2023-05-03 | IMGN@2004-01-02 | IMGN | 0.00107 | 135.8% | 0.1453% | 4.7% |  |
| 2022-09-28 | PRTA@2012-12-21 | PRTA | -0.00109 | 87.5% | -0.0958% | -3.1% |  |
| 2023-01-10 | SHC@2020-11-20 | SHC | 0.00094 | 99.7% | 0.0937% | 3.0% |  |
| 2023-08-04 | USM@2004-01-02 | USM | -0.00097 | 92.9% | -0.0904% | -2.9% |  |
| 2023-03-13 | PRVB@2018-07-24 | PRVB | -0.00034 | 259.7% | -0.0878% | -2.8% |  |
| 2023-11-30 | IMGN@2004-01-02 | IMGN | -0.00104 | 82.8% | -0.0857% | -2.8% |  |
| 2022-12-16 | MAXR@2017-10-10 | MAXR | 0.00067 | 124.8% | 0.0842% | 2.7% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.47 | 0.06 | -0.03 |

## Trials

Trials in this window, every evaluation counted: **4,670**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
