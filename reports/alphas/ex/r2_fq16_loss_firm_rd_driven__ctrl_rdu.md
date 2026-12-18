# r2_fq16_loss_firm_rd_driven__ctrl_rdu

Control: R&D / average assets, every firm (0 where untagged).

Family FU-Q, catalogue idea FQ16; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.76** |
| Sharpe, gross, unsmoothed | 0.75 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.69 / 0.68 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.76 / 0.73 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 33% / 14% / 0% |
| rank IC (1 session ahead), mean | 0.0039 |
| IC information ratio, annualised | 0.71 |
| IC t-stat (Newey-West, 10 lags) | 2.25 |
| years with positive IC | 70% |
| share of names scored exactly 0 (sparse above 50%) | 61% |
| event IC (scored names only), mean / t-stat | 0.0020 / 1.21 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.26 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.76 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.62 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.62 |
| Sharpe, net, traded one session later | 0.62 |
| Sharpe, net of the cost model ($100M) | 0.46 |
| annual return, net of 5 bps | 2.33% |
| daily turnover | 2.3% |
| cost-model cost a year | 0.90% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 2.21% / 0.68% |
| beta to the equal-weighted market | -0.03 |
| universe coverage | 71% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.89.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.76 | 0.52 |
| best-gross half-life | 60 | 0 |
| Sharpe, gross, unsmoothed | 0.75 | 0.52 |
| residual Sharpe after momentum and reversal | 0.69 | 0.47 |
| Sharpe, gross, returns clipped at ±30% | 0.76 | 0.45 |
| rank IC x 100 | 0.39 | 0.18 |
| IC t-stat | 2.25 | 0.89 |
| P&L t-stat, gross, unsmoothed | 2.26 | 1.61 |
| Sharpe, gross, best-net half-life | 0.76 | 0.52 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.62 | 0.41 |
| best-net half-life | 60 | 0 |
| style R² | 0.67 | 0.72 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.76 | **0.69** | 0.44 | -0.03 | 0.28 |
| unsmoothed (h0) | 0.75 | 0.68 | 0.46 | -0.04 | 0.28 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.13 | -0.11 | 0.35 | 0.01 | -0.01 | 0.13 | 0.47 | 0.02 | 0.47 | -0.06 | -0.45 | -0.47 | -0.53 | -0.51 | 0.40 | 0.67 | 1.31 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.58 | 0.75 | 2.26% | 0.40% | 3.2% |
| 2 | 0.59 | 0.74 | 2.29% | 0.34% | 2.7% |
| 5 | 0.59 | 0.74 | 2.29% | 0.32% | 2.5% |
| 10 | 0.60 | 0.74 | 2.31% | 0.31% | 2.4% |
| 20 | 0.61 | 0.75 | 2.34% | 0.30% | 2.4% |
| 40 | 0.62 | 0.76 | 2.35% | 0.30% | 2.3% |
| 60 | 0.62 | 0.76 | 2.33% | 0.30% | 2.3% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.39 | 0.39 | 0.39 | 0.38 | 0.38 | 0.38 | 0.37 | 0.36 | 0.37 | 0.36 | 0.36 | 0.35 | 0.35 | 0.35 | 0.34 | 0.36 | 0.36 | 0.36 | 0.35 | 0.35 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.50 | -0.98 | -1.24 | -1.05 | -1.37 | -0.98 | -1.24 |
| 2013 | -0.29 | 1.20 | 0.90 | 1.07 | 0.71 | 1.20 | 0.90 |
| 2014 | 0.85 | 1.85 | 1.67 | 1.77 | 1.56 | 1.85 | 1.67 |
| 2015 | 0.81 | 1.65 | 1.50 | 1.65 | 1.48 | 1.65 | 1.50 |
| 2016 | -0.60 | -1.77 | -1.91 | -1.85 | -2.00 | -1.77 | -1.91 |
| 2017 | 0.67 | 1.57 | 1.42 | 1.61 | 1.43 | 1.57 | 1.42 |
| 2018 | 1.09 | 2.16 | 2.00 | 2.04 | 1.85 | 2.16 | 2.00 |
| 2019 | 0.24 | 0.25 | 0.09 | 0.24 | 0.06 | 0.25 | 0.09 |
| 2020 | 1.65 | 2.05 | 1.95 | 2.16 | 2.05 | 2.05 | 1.95 |
| 2021 | 0.01 | -0.54 | -0.67 | -0.57 | -0.72 | -0.54 | -0.67 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.76

- Top 1% of name-days: 33% of the gross P&L (14% of the absolute contributions); top 10 names: 0%.
- Returns clipped at ±30%: gross Sharpe 0.76 (return a year 2.82% against 2.88%).
- Against the market: long side 2.21% a year (Sharpe 0.61), short side 0.68% (Sharpe 0.45; positive = its names lagged the market); long share 76%. Raw: long 10.06%, short -7.19%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 22% | 0.63% | 0.36 | 0.34 |
| mid | 35% | 1.00% | 0.62 | 0.34 |
| high | 43% | 1.24% | 1.04 | 0.32 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ARWR@2004-09-03 | ARWR | -0.107% | -3.7% | 1429 |
| NFLX@2004-01-02 | NFLX | 0.103% | 3.6% | 2517 |
| EXAS@2004-01-02 | EXAS | 0.068% | 2.4% | 2430 |
| MPWR@2004-11-19 | MPWR | -0.067% | -2.3% | 2428 |
| TASR@2004-01-02 | AXON | 0.067% | 2.3% | 2266 |
| TER@2004-01-02 | TER | -0.066% | -2.3% | 2517 |
| TSLA@2010-06-29 | TSLA | 0.064% | 2.2% | 2456 |
| MANH@2004-01-02 | MANH | 0.063% | 2.2% | 2480 |
| FN@2010-06-25 | FN | -0.062% | -2.2% | 2350 |
| ONNN@2004-01-02 | ON | -0.062% | -2.2% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2018-05-31 | SNTA@2007-02-06 | MDGL | -0.00285 | 145.0% | -0.4129% | -1.4% |  |
| 2021-06-02 | KOSS@2004-01-02 | KOSS | -0.00507 | 68.6% | -0.3480% | -1.2% |  |
| 2019-02-25 | ONCE@2015-01-30 | ONCE | -0.00266 | 120.1% | -0.3196% | -1.1% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00130 | 230.9% | 0.3011% | 1.0% |  |
| 2016-06-29 | TSRO@2012-06-28 | TSRO | -0.00224 | 108.0% | -0.2416% | -0.8% |  |
| 2018-02-14 | FOSL@2004-01-02 | FOSL | -0.00268 | 87.7% | -0.2354% | -0.8% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00133 | 171.6% | 0.2280% | 0.8% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | 0.00116 | 170.8% | 0.1978% | 0.7% |  |
| 2017-03-20 | ESPR@2013-06-26 | ESPR | -0.00259 | 74.1% | -0.1917% | -0.7% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | -0.00187 | 95.2% | -0.1783% | -0.6% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.75

- Top 1% of name-days: 38% of the gross P&L (14% of the absolute contributions); top 10 names: 5%.
- Returns clipped at ±30%: gross Sharpe 0.73 (return a year 2.78% against 2.91%).
- Against the market: long side 2.28% a year (Sharpe 0.63), short side 0.65% (Sharpe 0.45; positive = its names lagged the market); long share 78%. Raw: long 10.13%, short -7.22%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 19% | 0.56% | 0.32 | 0.34 |
| mid | 32% | 0.94% | 0.58 | 0.34 |
| high | 48% | 1.40% | 1.17 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ARWR@2004-09-03 | ARWR | -0.105% | -3.6% | 1408 |
| NFLX@2004-01-02 | NFLX | 0.104% | 3.6% | 2517 |
| TASR@2004-01-02 | AXON | 0.068% | 2.3% | 2266 |
| TSLA@2010-06-29 | TSLA | 0.067% | 2.3% | 2456 |
| MPWR@2004-11-19 | MPWR | -0.067% | -2.3% | 2402 |
| EXAS@2004-01-02 | EXAS | 0.066% | 2.3% | 2428 |
| STMP@2004-01-02 |  | 0.064% | 2.2% | 2362 |
| ALNY@2004-05-28 | ALNY | 0.063% | 2.2% | 2514 |
| TER@2004-01-02 | TER | -0.063% | -2.2% | 2517 |
| FN@2010-06-25 | FN | -0.061% | -2.1% | 2350 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2018-05-31 | SNTA@2007-02-06 | MDGL | -0.00249 | 145.0% | -0.3612% | -1.2% |  |
| 2019-02-25 | ONCE@2015-01-30 | ONCE | -0.00259 | 120.1% | -0.3104% | -1.1% |  |
| 2021-06-02 | KOSS@2004-01-02 | KOSS | -0.00426 | 68.6% | -0.2926% | -1.0% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | 0.00185 | 151.2% | 0.2792% | 1.0% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00120 | 230.9% | 0.2779% | 1.0% |  |
| 2018-02-14 | FOSL@2004-01-02 | FOSL | -0.00283 | 87.7% | -0.2482% | -0.9% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00131 | 171.6% | 0.2243% | 0.8% |  |
| 2016-06-29 | TSRO@2012-06-28 | TSRO | -0.00208 | 108.0% | -0.2243% | -0.8% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | 0.00113 | 193.5% | 0.2177% | 0.7% |  |
| 2017-03-20 | ESPR@2013-06-26 | ESPR | -0.00259 | 74.1% | -0.1919% | -0.7% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.07 | 0.42 | 0.84 |

## Trials

Trials in this window, every evaluation counted: **50,640**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
