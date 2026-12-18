# r2_ps18_lowvol_move_rev__ctrl_top_k5

Plain control, k = 5, more liquid half.

Family PS, catalogue idea PS18; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=2)** | **0.86** |
| Sharpe, gross, unsmoothed | 0.80 |
| Sharpe, gross, after momentum and reversal (h=2 / h0) | 0.40 / 0.16 |
| Sharpe, gross, returns clipped at ±30% (h=2 / h0) | 0.88 / 0.83 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 51% / 14% / 1% |
| rank IC (1 session ahead), mean | 0.0015 |
| IC information ratio, annualised | 0.46 |
| IC t-stat (Newey-West, 10 lags) | 1.37 |
| years with positive IC | 70% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0024 / 1.40 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.05 |
| best-net smoothing half-life (sessions) | 10 |
| Sharpe, gross, best-net half-life | 0.76 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.13 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.35 |
| Sharpe, net, traded one session later | 0.05 |
| Sharpe, net of the cost model ($100M) | -0.09 |
| annual return, net of 5 bps | 0.51% |
| daily turnover | 17.7% |
| cost-model cost a year | 3.10% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.41% / 1.58% |
| beta to the equal-weighted market | 0.07 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.88.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.86 | 0.63 |
| best-gross half-life | 2 | 0 |
| Sharpe, gross, unsmoothed | 0.80 | 0.63 |
| residual Sharpe after momentum and reversal | 0.40 | -0.05 |
| Sharpe, gross, returns clipped at ±30% | 0.88 | 0.64 |
| rank IC x 100 | 0.15 | 0.25 |
| IC t-stat | 1.37 | 1.68 |
| P&L t-stat, gross, unsmoothed | 2.05 | 1.69 |
| Sharpe, gross, best-net half-life | 0.76 | 0.31 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.13 | -0.00 |
| best-net half-life | 10 | 20 |
| style R² | 0.51 | 0.54 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=2) | 0.86 | **0.40** | -0.04 | 0.85 | 0.74 |
| unsmoothed (h0) | 0.80 | 0.16 | 0.01 | 0.91 | 0.88 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.33 | 0.34 | 0.00 | -0.10 | 0.08 | 0.23 | -0.29 | -0.55 | -0.07 | -0.27 | 0.17 | 0.26 | 0.20 | 0.19 | -0.05 | 0.51 | -0.71 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.35 | 0.80 | -4.87% | 7.49% | 59.4% |
| 2 | -0.35 | 0.86 | -1.28% | 4.19% | 33.3% |
| 5 | -0.01 | 0.85 | -0.02% | 2.99% | 23.7% |
| 10 | 0.13 | 0.76 | 0.51% | 2.23% | 17.7% |
| 20 | 0.08 | 0.54 | 0.34% | 1.63% | 13.0% |
| 40 | -0.06 | 0.27 | -0.26% | 1.20% | 9.5% |
| 60 | -0.16 | 0.11 | -0.74% | 1.01% | 8.0% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.15 | 0.18 | 0.12 | 0.16 | 0.14 | -0.00 | 0.02 | 0.02 | 0.01 | 0.01 | -0.03 | -0.04 | -0.07 | -0.08 | -0.02 | 0.03 | 0.02 | -0.04 | -0.06 | 0.01 |

## By year

Sharpe gross / net at the best-gross half-life (h=2), unsmoothed (h0) and at the best-net half-life (h=10).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.22 | 1.82 | -0.40 | 1.61 | -2.75 | 2.29 | 1.31 |
| 2013 | 0.61 | 2.35 | -0.18 | 2.79 | -2.12 | 1.27 | 0.18 |
| 2014 | 0.02 | 0.08 | -1.57 | -0.57 | -3.88 | -0.74 | -1.52 |
| 2015 | -0.12 | -0.32 | -1.83 | 0.03 | -2.91 | -0.99 | -1.69 |
| 2016 | -0.03 | 0.58 | -1.16 | 0.37 | -2.50 | 1.64 | 0.74 |
| 2017 | 0.34 | 1.79 | -0.39 | 1.68 | -2.15 | 1.23 | 0.13 |
| 2018 | 0.06 | 0.88 | -1.01 | 0.65 | -2.75 | 0.21 | -0.69 |
| 2019 | -0.32 | 0.68 | -0.86 | -0.34 | -3.16 | 2.04 | 1.18 |
| 2020 | 0.40 | 1.30 | 0.72 | 1.78 | 0.77 | 0.81 | 0.49 |
| 2021 | 0.33 | 0.99 | 0.14 | 0.74 | -0.82 | 1.28 | 0.78 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=2), gross Sharpe 0.86

- Top 1% of name-days: 51% of the gross P&L (14% of the absolute contributions); top 10 names: 1%.
- Returns clipped at ±30%: gross Sharpe 0.88 (return a year 3.21% against 3.17%).
- Against the market: long side 1.54% a year (Sharpe 0.60), short side 1.62% (Sharpe 0.65; positive = its names lagged the market); long share 49%. Raw: long 9.42%, short -6.25%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 0% | 0.00% | 0.28 | 0.00 |
| mid | 40% | 1.27% | 0.91 | 0.34 |
| high | 60% | 1.90% | 0.69 | 0.66 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | -0.085% | -2.7% | 2283 |
| TDSC@2004-01-02 | DDD | -0.050% | -1.6% | 2270 |
| IPOA@2017-09-29 | SPCE | -0.049% | -1.6% | 518 |
| NBL@2004-01-02 |  | 0.044% | 1.4% | 2224 |
| PCG@2004-01-02 | PCG | 0.043% | 1.4% | 2517 |
| PLNT@2015-08-06 | PLNT | 0.043% | 1.3% | 1158 |
| LBTYK@2005-09-07 | LBTYK | 0.040% | 1.3% | 1822 |
| HOC@2004-01-02 | HFC | -0.040% | -1.2% | 2517 |
| MOH@2004-01-02 | MOH | 0.038% | 1.2% | 2475 |
| SPN@2004-01-02 | SPN | 0.037% | 1.2% | 1761 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-01-27 | GME@2004-01-02 | GME | -0.00295 | 134.8% | -0.3978% | -1.3% |  |
| 2012-12-05 | MMR@2004-01-02 | MMR | 0.00326 | 87.0% | 0.2835% | 0.9% |  |
| 2021-01-26 | GME@2004-01-02 | GME | -0.00288 | 92.7% | -0.2673% | -0.8% |  |
| 2012-01-09 | INHX@2004-06-04 | INHX | 0.00189 | 140.1% | 0.2654% | 0.8% |  |
| 2019-01-24 | PCG@2004-01-02 | PCG | 0.00353 | 74.6% | 0.2634% | 0.8% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | -0.00258 | 95.2% | -0.2460% | -0.8% |  |
| 2016-09-16 | NVAX@2004-01-02 | NVAX | -0.00276 | -84.5% | 0.2333% | 0.7% | yes |
| 2012-10-03 | AVII@2004-01-02 | SRPT | -0.00112 | 199.7% | -0.2244% | -0.7% |  |
| 2021-01-29 | GME@2004-01-02 | GME | -0.00328 | 67.9% | -0.2227% | -0.7% |  |
| 2016-06-29 | TSRO@2012-06-28 | TSRO | -0.00205 | 108.0% | -0.2210% | -0.7% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.80

- Top 1% of name-days: 45% of the gross P&L (12% of the absolute contributions); top 10 names: -9%.
- Returns clipped at ±30%: gross Sharpe 0.83 (return a year 2.93% against 2.87%).
- Against the market: long side 1.40% a year (Sharpe 0.55), short side 1.46% (Sharpe 0.60; positive = its names lagged the market); long share 49%. Raw: long 9.28%, short -6.42%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 0% | 0.00% | n/a | 0.00 |
| mid | 38% | 1.08% | 0.78 | 0.34 |
| high | 62% | 1.79% | 0.68 | 0.66 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | -0.132% | -4.6% | 2249 |
| AVII@2004-01-02 | SRPT | -0.049% | -1.7% | 2224 |
| CLVS@2011-11-16 | CLVS | 0.043% | 1.5% | 1619 |
| CLF@2004-01-02 | CLF | -0.041% | -1.4% | 2219 |
| PLNT@2015-08-06 | PLNT | 0.041% | 1.4% | 1105 |
| TDSC@2004-01-02 | DDD | -0.040% | -1.4% | 1798 |
| DB@2004-01-02 | DB | -0.039% | -1.4% | 2435 |
| SCTY@2012-12-13 |  | -0.039% | -1.3% | 750 |
| BMRN@2004-01-02 | BMRN | 0.038% | 1.3% | 2515 |
| W@2014-10-02 | W | -0.038% | -1.3% | 1573 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-01-27 | GME@2004-01-02 | GME | -0.00230 | 134.8% | -0.3104% | -1.1% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | -0.00316 | 95.2% | -0.3013% | -1.1% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | -0.00131 | 199.7% | -0.2625% | -0.9% |  |
| 2012-01-09 | INHX@2004-06-04 | INHX | 0.00181 | 140.1% | 0.2541% | 0.9% |  |
| 2021-01-26 | GME@2004-01-02 | GME | -0.00267 | 92.7% | -0.2477% | -0.9% |  |
| 2016-09-16 | NVAX@2004-01-02 | NVAX | -0.00278 | -84.5% | 0.2351% | 0.8% | yes |
| 2016-06-29 | TSRO@2012-06-28 | TSRO | -0.00189 | 108.0% | -0.2043% | -0.7% |  |
| 2019-01-14 | PCG@2004-01-02 | PCG | 0.00383 | -52.4% | -0.2004% | -0.7% |  |
| 2012-02-23 | VVUS@2004-01-02 | VVUS | 0.00227 | 77.5% | 0.1758% | 0.6% |  |
| 2021-02-02 | GME@2004-01-02 | GME | -0.00287 | -60.0% | 0.1720% | 0.6% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| nan | 0.13 | 0.24 |

## Trials

Trials in this window, every evaluation counted: **19,014**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
