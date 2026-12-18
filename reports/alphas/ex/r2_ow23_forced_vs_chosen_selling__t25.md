# r2_ow23_forced_vs_chosen_selling__t25

13F implied flows of active filers (10-500 positions): forced sellers (outflow <= -15%, cut >= 60% of positions) vs chosen sales (flow >= -5%, cut <= 40%); forced threshold -25% (variant d).

Family OW, catalogue idea OW23; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **-0.04** |
| Sharpe, gross, unsmoothed | -0.04 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.01 / 0.01 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | -0.02 / -0.02 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 385% / 18% / -197% |
| rank IC (1 session ahead), mean | 0.0002 |
| IC information ratio, annualised | 0.09 |
| IC t-stat (Newey-West, 10 lags) | 0.29 |
| years with positive IC | 60% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0001 / 0.28 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.12 |
| best-net smoothing half-life (sessions) | 5 |
| Sharpe, gross, best-net half-life | -0.12 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.64 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.75 |
| Sharpe, net, traded one session later | -0.65 |
| Sharpe, net of the cost model ($100M) | -1.25 |
| annual return, net of 5 bps | -0.98% |
| daily turnover | 4.3% |
| cost-model cost a year | 1.49% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -0.10% / -0.10% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.84.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | -0.04 | 0.08 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | -0.04 | 0.08 |
| residual Sharpe after momentum and reversal | 0.01 | 0.09 |
| Sharpe, gross, returns clipped at ±30% | -0.02 | 0.08 |
| rank IC x 100 | 0.02 | -0.06 |
| IC t-stat | 0.29 | -0.96 |
| P&L t-stat, gross, unsmoothed | -0.12 | 0.26 |
| Sharpe, gross, best-net half-life | -0.12 | -0.01 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.64 | -0.43 |
| best-net half-life | 5 | 10 |
| style R² | 0.08 | 0.19 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | -0.04 | **0.01** | 0.05 | -0.05 | 0.04 |
| unsmoothed (h0) | -0.04 | 0.01 | 0.05 | -0.05 | 0.04 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.03 | 0.00 | -0.03 | 0.03 | -0.05 | -0.03 | 0.16 | 0.12 | 0.00 | 0.08 | -0.01 | 0.02 | 0.01 | 0.12 | -0.05 | 0.08 | -0.68 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.75 | -0.04 | -1.18% | 0.87% | 6.9% |
| 2 | -0.68 | -0.11 | -1.05% | 0.63% | 5.0% |
| 5 | -0.64 | -0.12 | -0.98% | 0.55% | 4.3% |
| 10 | -0.64 | -0.16 | -0.98% | 0.49% | 3.9% |
| 20 | -0.71 | -0.25 | -1.06% | 0.43% | 3.4% |
| 40 | -0.80 | -0.38 | -1.19% | 0.37% | 3.0% |
| 60 | -0.82 | -0.42 | -1.23% | 0.35% | 2.7% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.02 | 0.02 | 0.01 | 0.01 | 0.03 | 0.03 | 0.04 | 0.04 | 0.06 | 0.07 | 0.08 | 0.07 | 0.09 | 0.10 | 0.09 | 0.08 | 0.08 | 0.07 | 0.07 | 0.06 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=5).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.04 | -0.12 | -1.02 | -0.12 | -1.02 | -0.29 | -0.95 |
| 2013 | 0.02 | 1.45 | 0.37 | 1.45 | 0.37 | 0.59 | -0.12 |
| 2014 | -0.09 | -0.68 | -1.53 | -0.68 | -1.53 | -0.64 | -1.24 |
| 2015 | 0.20 | 0.51 | -0.24 | 0.51 | -0.24 | 0.66 | 0.11 |
| 2016 | -0.12 | -0.63 | -1.39 | -0.63 | -1.39 | -1.14 | -1.69 |
| 2017 | 0.18 | -1.02 | -1.77 | -1.02 | -1.77 | -0.96 | -1.50 |
| 2018 | -0.12 | 1.50 | 0.66 | 1.50 | 0.66 | 1.18 | 0.56 |
| 2019 | 0.12 | -0.06 | -0.75 | -0.06 | -0.75 | -0.13 | -0.63 |
| 2020 | 0.14 | -0.39 | -0.89 | -0.39 | -0.89 | -0.13 | -0.51 |
| 2021 | -0.23 | -0.23 | -0.82 | -0.23 | -0.82 | -0.14 | -0.57 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe -0.04

- Top 1% of name-days: 385% of the gross P&L (18% of the absolute contributions); top 10 names: -197%.
- Returns clipped at ±30%: gross Sharpe -0.02 (return a year -0.03% against -0.06%).
- Against the market: long side -0.12% a year (Sharpe -0.10), short side 0.04% (Sharpe 0.03; positive = its names lagged the market); long share 152%. Raw: long 7.74%, short -7.80%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -260% | 0.15% | 0.15 | 0.32 |
| mid | 76% | -0.04% | -0.04 | 0.36 |
| high | 284% | -0.17% | -0.19 | 0.32 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| OSTK@2004-01-02 | OSTK | 0.092% | -158.0% | 2181 |
| CCXI@2012-02-08 | CCXI | -0.055% | 94.0% | 483 |
| ATI@2004-01-02 | ATI | -0.054% | 91.7% | 2517 |
| X@2004-01-02 | X | 0.047% | -80.7% | 2517 |
| LCC@2005-09-27 | AAL | 0.047% | -80.4% | 2516 |
| REGI@2012-01-19 | REGI | 0.045% | -77.2% | 2098 |
| WVE@2015-11-11 | WVE | -0.045% | 76.7% | 632 |
| NNBR@2004-02-06 | NNBR | 0.039% | -66.9% | 1153 |
| UCTT@2004-03-25 | UCTT | -0.039% | 65.9% | 1196 |
| AVM@2004-01-02 |  | 0.037% | -62.6% | 2244 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00094 | 281.1% | -0.2652% | 45.4% |  |
| 2021-10-08 | CCXI@2012-02-08 | CCXI | -0.00269 | 96.0% | -0.2578% | 44.1% |  |
| 2019-06-06 | LJPC@2004-01-02 | LJPC | 0.00244 | 92.5% | 0.2252% | -38.5% |  |
| 2021-12-22 | ALLK@2018-07-19 | ALLK | -0.00241 | -89.9% | 0.2164% | -37.0% | yes |
| 2018-09-18 | VKTX@2015-04-29 | VKTX | -0.00241 | 87.3% | -0.2104% | 36.0% |  |
| 2019-01-24 | PCG@2004-01-02 | PCG | -0.00265 | 74.6% | -0.1973% | 33.8% |  |
| 2018-04-09 | AVXS@2016-02-11 | AVXS | -0.00241 | 81.6% | -0.1969% | 33.7% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00112 | 171.6% | -0.1914% | 32.8% |  |
| 2016-11-11 | PTCT@2013-06-20 | PTCT | 0.00212 | 88.3% | 0.1873% | -32.1% |  |
| 2020-09-09 | ITCI@2014-01-31 | ITCI | 0.00252 | 72.9% | 0.1837% | -31.4% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.02 | 0.00 | 0.01 |

## Trials

Trials in this window, every evaluation counted: **23,676**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
