# r2_ps18_lowvol_move_rev__ctrl_top_k2

Plain control, k = 2, more liquid half.

Family PS, catalogue idea PS18; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=5)** | **0.99** |
| Sharpe, gross, unsmoothed | 0.60 |
| Sharpe, gross, after momentum and reversal (h=5 / h0) | 0.76 / 0.08 |
| Sharpe, gross, returns clipped at ±30% (h=5 / h0) | 1.03 / 0.66 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 63% / 15% / -6% |
| rank IC (1 session ahead), mean | 0.0015 |
| IC information ratio, annualised | 0.48 |
| IC t-stat (Newey-West, 10 lags) | 1.38 |
| years with positive IC | 70% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0017 / 1.06 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.63 |
| best-net smoothing half-life (sessions) | 20 |
| Sharpe, gross, best-net half-life | 0.60 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.05 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.28 |
| Sharpe, net, traded one session later | -0.10 |
| Sharpe, net of the cost model ($100M) | -0.31 |
| annual return, net of 5 bps | -0.20% |
| daily turnover | 20.3% |
| cost-model cost a year | 3.71% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.49% / 1.13% |
| beta to the equal-weighted market | 0.07 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.88.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.99 | 0.74 |
| best-gross half-life | 5 | 2 |
| Sharpe, gross, unsmoothed | 0.60 | 0.38 |
| residual Sharpe after momentum and reversal | 0.76 | 0.33 |
| Sharpe, gross, returns clipped at ±30% | 1.03 | 0.77 |
| rank IC x 100 | 0.15 | 0.22 |
| IC t-stat | 1.38 | 1.56 |
| P&L t-stat, gross, unsmoothed | 1.63 | 1.19 |
| Sharpe, gross, best-net half-life | 0.60 | 0.39 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.05 | -0.06 |
| best-net half-life | 20 | 20 |
| style R² | 0.61 | 0.60 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=5) | 0.99 | **0.76** | -0.15 | 0.92 | 0.74 |
| unsmoothed (h0) | 0.60 | 0.08 | -0.03 | 0.68 | 0.51 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.31 | 0.35 | -0.02 | -0.09 | 0.09 | 0.20 | -0.46 | -0.52 | -0.16 | -0.29 | 0.23 | 0.32 | 0.25 | 0.22 | -0.11 | 0.61 | -0.87 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -2.85 | 0.60 | -10.04% | 11.92% | 94.6% |
| 2 | -0.92 | 0.98 | -3.58% | 7.13% | 56.6% |
| 5 | -0.28 | 0.99 | -1.14% | 4.89% | 38.8% |
| 10 | -0.05 | 0.87 | -0.19% | 3.56% | 28.3% |
| 20 | -0.05 | 0.60 | -0.20% | 2.55% | 20.3% |
| 40 | -0.15 | 0.30 | -0.71% | 1.83% | 14.5% |
| 60 | -0.24 | 0.13 | -1.16% | 1.51% | 12.0% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.15 | 0.16 | 0.12 | 0.03 | 0.11 | 0.07 | 0.05 | -0.01 | -0.11 | 0.05 | 0.11 | 0.05 | -0.10 | -0.17 | -0.05 | -0.01 | 0.06 | -0.01 | -0.05 | -0.14 |

## By year

Sharpe gross / net at the best-gross half-life (h=5), unsmoothed (h0) and at the best-net half-life (h=20).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.41 | 2.24 | -0.01 | 2.17 | -4.89 | 2.14 | 1.23 |
| 2013 | 0.37 | 2.37 | -0.21 | 1.29 | -6.22 | 0.94 | -0.16 |
| 2014 | 0.06 | -0.15 | -1.89 | -0.92 | -6.27 | -0.72 | -1.52 |
| 2015 | 0.23 | 0.07 | -1.53 | 0.60 | -4.22 | -0.85 | -1.52 |
| 2016 | -0.06 | 1.03 | -0.85 | 0.59 | -4.01 | 1.61 | 0.63 |
| 2017 | 0.11 | 1.68 | -0.68 | 0.89 | -5.52 | 0.63 | -0.42 |
| 2018 | 0.11 | 0.77 | -1.23 | 0.68 | -4.70 | 0.02 | -0.89 |
| 2019 | -0.26 | 1.30 | -0.49 | -0.56 | -5.23 | 2.04 | 1.15 |
| 2020 | 0.90 | 1.58 | 0.99 | 2.30 | 0.71 | 0.64 | 0.33 |
| 2021 | -0.38 | 0.75 | -0.16 | -1.05 | -3.55 | 0.81 | 0.24 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=5), gross Sharpe 0.99

- Top 1% of name-days: 63% of the gross P&L (15% of the absolute contributions); top 10 names: -6%.
- Returns clipped at ±30%: gross Sharpe 1.03 (return a year 4.10% against 4.01%).
- Against the market: long side 2.14% a year (Sharpe 0.80), short side 1.86% (Sharpe 0.69; positive = its names lagged the market); long share 53%. Raw: long 10.01%, short -6.00%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 1% | 0.03% | 0.47 | 0.00 |
| mid | 42% | 1.69% | 1.11 | 0.35 |
| high | 57% | 2.29% | 0.76 | 0.65 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| AMC@2013-12-18 | AMC | -0.072% | -1.8% | 1007 |
| GME@2004-01-02 | GME | -0.059% | -1.5% | 2283 |
| AVII@2004-01-02 | SRPT | -0.059% | -1.5% | 2327 |
| IPOA@2017-09-29 | SPCE | -0.054% | -1.3% | 518 |
| TDSC@2004-01-02 | DDD | -0.051% | -1.3% | 2433 |
| SPN@2004-01-02 | SPN | 0.051% | 1.3% | 1761 |
| INHX@2004-06-04 |  | 0.049% | 1.2% | 39 |
| DXC@2017-04-03 | DXC | -0.043% | -1.1% | 945 |
| PCG@2004-01-02 | PCG | 0.041% | 1.0% | 2517 |
| CLF@2004-01-02 | CLF | -0.041% | -1.0% | 2219 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-10-03 | AVII@2004-01-02 | SRPT | -0.00250 | 199.7% | -0.4988% | -1.2% |  |
| 2012-01-09 | INHX@2004-06-04 | INHX | 0.00334 | 140.1% | 0.4674% | 1.2% |  |
| 2021-01-27 | GME@2004-01-02 | GME | -0.00320 | 134.8% | -0.4320% | -1.1% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | -0.00439 | 95.2% | -0.4184% | -1.0% |  |
| 2021-02-02 | GME@2004-01-02 | GME | -0.00534 | -60.0% | 0.3203% | 0.8% |  |
| 2021-01-29 | GME@2004-01-02 | GME | -0.00416 | 67.9% | -0.2821% | -0.7% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00094 | 295.4% | 0.2763% | 0.7% |  |
| 2021-01-26 | GME@2004-01-02 | GME | -0.00275 | 92.7% | -0.2552% | -0.6% |  |
| 2016-09-16 | NVAX@2004-01-02 | NVAX | -0.00294 | -84.5% | 0.2487% | 0.6% | yes |
| 2021-06-08 | IPOC@2020-06-12 | CLOV | -0.00252 | 85.8% | -0.2163% | -0.5% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.60

- Top 1% of name-days: 48% of the gross P&L (12% of the absolute contributions); top 10 names: -9%.
- Returns clipped at ±30%: gross Sharpe 0.66 (return a year 2.25% against 2.12%).
- Against the market: long side 0.94% a year (Sharpe 0.38), short side 1.19% (Sharpe 0.48; positive = its names lagged the market); long share 44%. Raw: long 8.82%, short -6.69%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 0% | 0.00% | n/a | 0.00 |
| mid | 43% | 0.92% | 0.64 | 0.34 |
| high | 57% | 1.20% | 0.48 | 0.66 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | -0.162% | -7.6% | 2249 |
| CAKE@2004-01-02 | CAKE | 0.054% | 2.5% | 2445 |
| AVII@2004-01-02 | SRPT | -0.053% | -2.5% | 2224 |
| PBCT@2007-05-14 | PBCT | 0.048% | 2.2% | 2517 |
| IPOA@2017-09-29 | SPCE | -0.047% | -2.2% | 518 |
| FB@2012-05-18 | FB | 0.046% | 2.2% | 2161 |
| AMC@2013-12-18 | AMC | -0.045% | -2.1% | 559 |
| CRZO@2004-01-02 |  | 0.044% | 2.0% | 2008 |
| HLF@2004-12-16 | HLF | -0.043% | -2.0% | 2483 |
| AVAN@2008-04-07 | CLDX | -0.042% | -2.0% | 659 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00179 | 295.4% | 0.5287% | 2.5% |  |
| 2021-01-27 | GME@2004-01-02 | GME | -0.00239 | 134.8% | -0.3226% | -1.5% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | -0.00336 | 95.2% | -0.3200% | -1.5% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | -0.00156 | 199.7% | -0.3120% | -1.5% |  |
| 2015-05-06 | GEVA@2011-11-04 | GEVA | -0.00224 | 112.2% | -0.2510% | -1.2% |  |
| 2021-02-24 | GME@2004-01-02 | GME | -0.00235 | 103.9% | -0.2448% | -1.2% |  |
| 2019-01-24 | PCG@2004-01-02 | PCG | -0.00316 | 74.6% | -0.2358% | -1.1% |  |
| 2021-01-26 | GME@2004-01-02 | GME | -0.00199 | 92.7% | -0.1845% | -0.9% |  |
| 2021-01-29 | GME@2004-01-02 | GME | -0.00268 | 67.9% | -0.1821% | -0.9% |  |
| 2020-03-10 | CY@2004-01-02 | CY | 0.00369 | 48.9% | 0.1802% | 0.8% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| nan | 0.12 | 0.18 |

## Trials

Trials in this window, every evaluation counted: **18,958**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
