# r2_ma63_subindustry_etf_momentum__oos_ind1

Sub-industry ETF momentum (MA63): the stock's joint ridge loadings of its SIC2-residual 5-session returns on the industry ETFs' spreads (purged of SPY and the closest sector SPDR), times each spread's recent sum: as __oos, one ETF per industry code (the most liquid at the refit).

Family MA, catalogue idea MA63; neutralisation: industry+style; window cf (2022-01-03 to 2023-12-29); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.63** |
| Sharpe, gross, unsmoothed | 0.36 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.61 / 0.35 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.56 / 0.31 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 1% / 11% / 44% |
| rank IC (1 session ahead), mean | 0.0020 |
| IC information ratio, annualised | 0.63 |
| IC t-stat (Newey-West, 10 lags) | 0.85 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0020 / 0.85 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.55 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.63 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.35 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.35 |
| Sharpe, net, traded one session later | 0.33 |
| Sharpe, net of the cost model ($100M) | 0.16 |
| annual return, net of 5 bps | 0.76% |
| daily turnover | 2.8% |
| cost-model cost a year | 0.77% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 2.20% / -0.85% |
| beta to the equal-weighted market | -0.02 |
| universe coverage | 82% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.66.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.63 | 0.59 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | 0.36 | 0.50 |
| residual Sharpe after momentum and reversal | 0.61 | 0.88 |
| Sharpe, gross, returns clipped at ±30% | 0.56 | 0.58 |
| rank IC x 100 | 0.20 | 0.63 |
| IC t-stat | 0.85 | 1.56 |
| P&L t-stat, gross, unsmoothed | 0.55 | 0.83 |
| Sharpe, gross, best-net half-life | 0.63 | 0.59 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.35 | 0.46 |
| best-net half-life | 60 | 60 |
| style R² | 0.32 | 0.54 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.63 | **0.61** | 0.15 | -0.04 | 0.15 |
| unsmoothed (h0) | 0.36 | 0.35 | 0.09 | -0.09 | 0.08 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.23 | -0.25 | -0.03 | -0.17 | 0.02 | -0.26 | 0.37 | 0.12 | -0.05 | 0.31 | 0.20 | 0.30 | -0.02 | 0.19 | -0.12 | 0.32 | 0.40 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.44 | 0.36 | -0.99% | 1.53% | 12.2% |
| 2 | -0.13 | 0.31 | -0.29% | 0.74% | 5.9% |
| 5 | -0.04 | 0.31 | -0.09% | 0.55% | 4.4% |
| 10 | 0.01 | 0.32 | 0.02% | 0.46% | 3.7% |
| 20 | 0.09 | 0.38 | 0.19% | 0.40% | 3.2% |
| 40 | 0.25 | 0.53 | 0.53% | 0.36% | 2.9% |
| 60 | 0.35 | 0.63 | 0.76% | 0.35% | 2.8% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.20 | 0.15 | 0.09 | 0.13 | 0.18 | 0.17 | 0.12 | 0.15 | 0.15 | 0.15 | 0.12 | 0.09 | 0.07 | 0.09 | 0.10 | 0.11 | 0.09 | 0.08 | 0.12 | 0.14 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2022 | 0.46 | 1.22 | 0.98 | 0.71 | -0.02 | 1.22 | 0.98 |
| 2023 | -0.06 | -0.16 | -0.49 | -0.14 | -1.05 | -0.16 | -0.49 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.63

- Top 1% of name-days: 1% of the gross P&L (11% of the absolute contributions); top 10 names: 44%.
- Returns clipped at ±30%: gross Sharpe 0.56 (return a year 1.18% against 1.35%).
- Against the market: long side 2.20% a year (Sharpe 1.16), short side -0.85% (Sharpe -0.63; positive = its names lagged the market); long share 163%. Raw: long 3.12%, short -1.76%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -5% | -0.07% | -0.07 | 0.31 |
| mid | 75% | 1.02% | 0.99 | 0.31 |
| high | 30% | 0.40% | 0.30 | 0.37 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| SI@2019-11-07 | SI | 0.232% | 17.2% | 101 |
| SIVB@2004-01-02 |  | 0.124% | 9.2% | 314 |
| RDFN@2017-07-28 | RDFN | 0.121% | 8.9% | 420 |
| SEDG@2015-03-26 | SEDG | 0.109% | 8.1% | 501 |
| RETA@2016-05-26 |  | 0.109% | 8.1% | 439 |
| SNTA@2007-02-06 | MDGL | -0.101% | -7.5% | 501 |
| CVNA@2017-04-28 | CVNA | -0.100% | -7.4% | 481 |
| TNDM@2013-11-14 | TNDM | 0.100% | 7.4% | 501 |
| NEO@2012-12-10 | NEO | 0.094% | 6.9% | 501 |
| EHTH@2006-10-13 | EHTH | -0.088% | -6.5% | 189 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2022-12-19 | SNTA@2007-02-06 | MDGL | -0.00080 | 268.1% | -0.2151% | -8.0% |  |
| 2023-05-03 | IMGN@2004-01-02 | IMGN | -0.00116 | 135.8% | -0.1576% | -5.9% |  |
| 2023-03-13 | PRVB@2018-07-24 | PRVB | 0.00057 | 259.7% | 0.1474% | 5.5% |  |
| 2023-03-02 | SI@2019-11-07 | SI | -0.00238 | -57.7% | 0.1373% | 5.1% |  |
| 2023-03-24 | SI@2019-11-07 | SI | -0.00233 | 52.2% | -0.1214% | -4.5% |  |
| 2022-08-04 | CCXI@2012-02-08 | CCXI | 0.00103 | 109.2% | 0.1121% | 4.2% |  |
| 2022-09-28 | PRTA@2012-12-21 | PRTA | 0.00124 | 87.5% | 0.1088% | 4.0% |  |
| 2023-03-01 | RETA@2016-05-26 | RETA | 0.00053 | 198.9% | 0.1053% | 3.9% |  |
| 2023-03-09 | SIVB@2004-01-02 | SIVB | -0.00174 | -60.4% | 0.1051% | 3.9% |  |
| 2023-03-09 | SI@2019-11-07 | SI | -0.00229 | -42.2% | 0.0966% | 3.6% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.36

- Top 1% of name-days: -42% of the gross P&L (11% of the absolute contributions); top 10 names: 67%.
- Returns clipped at ±30%: gross Sharpe 0.31 (return a year 0.68% against 0.80%).
- Against the market: long side 1.31% a year (Sharpe 0.69), short side -0.51% (Sharpe -0.35; positive = its names lagged the market); long share 163%. Raw: long 2.23%, short -1.44%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 7% | 0.06% | 0.05 | 0.31 |
| mid | 107% | 0.85% | 0.78 | 0.31 |
| high | -13% | -0.11% | -0.08 | 0.38 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| SNTA@2007-02-06 | MDGL | -0.193% | -24.3% | 501 |
| SI@2019-11-07 | SI | 0.139% | 17.5% | 101 |
| SEDG@2015-03-26 | SEDG | 0.118% | 14.8% | 501 |
| NEO@2012-12-10 | NEO | 0.108% | 13.6% | 501 |
| SPWRA@2008-09-30 | SPWR | 0.099% | 12.5% | 461 |
| EHTH@2006-10-13 | EHTH | -0.094% | -11.9% | 189 |
| ETSY@2015-04-16 | ETSY | 0.094% | 11.8% | 501 |
| FOXF@2013-08-08 | FOXF | 0.088% | 11.1% | 501 |
| FSLR@2006-11-17 | FSLR | 0.088% | 11.1% | 501 |
| RDFN@2017-07-28 | RDFN | 0.084% | 10.5% | 420 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2022-12-19 | SNTA@2007-02-06 | MDGL | -0.00134 | 268.1% | -0.3588% | -22.7% |  |
| 2023-03-13 | PRVB@2018-07-24 | PRVB | 0.00064 | 259.7% | 0.1652% | 10.4% |  |
| 2022-02-09 | ECOL@2004-01-02 | ECOL | 0.00147 | 67.7% | 0.0996% | 6.3% |  |
| 2023-12-08 | MBI@2004-01-02 | MBI | -0.00108 | 81.8% | -0.0880% | -5.6% |  |
| 2023-08-04 | TDS@2004-01-02 | TDS | 0.00096 | 87.8% | 0.0844% | 5.3% |  |
| 2022-08-04 | CCXI@2012-02-08 | CCXI | 0.00076 | 109.2% | 0.0824% | 5.2% |  |
| 2023-12-27 | CYTK@2004-04-29 | CYTK | 0.00091 | 82.5% | 0.0749% | 4.7% |  |
| 2023-11-10 | PLUG@2004-01-02 | PLUG | -0.00184 | -40.5% | 0.0745% | 4.7% |  |
| 2023-03-24 | SI@2019-11-07 | SI | -0.00139 | 52.2% | -0.0724% | -4.6% |  |
| 2023-05-09 | PRAA@2004-01-02 | PRAA | 0.00238 | -30.4% | -0.0721% | -4.6% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.08 | 0.49 | -0.13 |

## Trials

Trials in this window, every evaluation counted: **6,518**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
