# r2_fq83_knn_peer_value_gap__small

The main score outside the 1,000 largest names only.

Family FU-Q, catalogue idea FQ83; neutralisation: industry+style; window cf (2022-01-03 to 2023-12-29); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.44** |
| Sharpe, gross, unsmoothed | 0.44 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.49 / 0.49 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.40 / 0.40 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -6% / 11% / -54% |
| rank IC (1 session ahead), mean | -0.0001 |
| IC information ratio, annualised | -0.06 |
| IC t-stat (Newey-West, 10 lags) | -0.08 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0017 / 0.56 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.62 |
| best-net smoothing half-life (sessions) | 2 |
| Sharpe, gross, best-net half-life | 0.41 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.18 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.10 |
| Sharpe, net, traded one session later | 0.18 |
| Sharpe, net of the cost model ($100M) | -0.33 |
| annual return, net of 5 bps | 0.66% |
| daily turnover | 4.5% |
| cost-model cost a year | 2.40% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.59% / 0.89% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.92.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.44 | -0.04 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.44 | -0.04 |
| residual Sharpe after momentum and reversal | 0.49 | 0.03 |
| Sharpe, gross, returns clipped at ±30% | 0.40 | -0.09 |
| rank IC x 100 | -0.01 | -0.07 |
| IC t-stat | -0.08 | -0.46 |
| P&L t-stat, gross, unsmoothed | 0.62 | -0.06 |
| Sharpe, gross, best-net half-life | 0.41 | -0.12 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.18 | -0.32 |
| best-net half-life | 2 | 2 |
| style R² | 0.41 | 0.51 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.44 | **0.49** | -0.16 | 0.09 | 0.06 |
| unsmoothed (h0) | 0.44 | 0.49 | -0.16 | 0.09 | 0.06 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.03 | -0.09 | -0.34 | -0.04 | -0.08 | 0.06 | -0.21 | -0.12 | -0.21 | -0.03 | 0.17 | 0.32 | 0.41 | 0.35 | -0.24 | 0.41 | -0.62 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.10 | 0.44 | 0.37% | 0.97% | 7.7% |
| 2 | 0.18 | 0.41 | 0.66% | 0.57% | 4.5% |
| 5 | 0.16 | 0.36 | 0.56% | 0.48% | 3.8% |
| 10 | 0.17 | 0.36 | 0.60% | 0.43% | 3.4% |
| 20 | 0.15 | 0.33 | 0.51% | 0.40% | 3.1% |
| 40 | 0.06 | 0.24 | 0.21% | 0.37% | 3.0% |
| 60 | -0.01 | 0.17 | -0.02% | 0.37% | 2.9% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.01 | 0.01 | -0.03 | -0.02 | 0.00 | 0.01 | 0.06 | 0.01 | 0.00 | -0.01 | -0.04 | -0.01 | 0.01 | 0.01 | -0.02 | 0.03 | -0.01 | -0.01 | -0.05 | -0.06 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=2).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2022 | -0.06 | 0.06 | -0.26 | 0.06 | -0.26 | 0.00 | -0.22 |
| 2023 | 0.03 | 0.90 | 0.55 | 0.90 | 0.55 | 0.92 | 0.68 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.44

- Top 1% of name-days: -6% of the gross P&L (11% of the absolute contributions); top 10 names: -54%.
- Returns clipped at ±30%: gross Sharpe 0.40 (return a year 1.40% against 1.59%).
- Against the market: long side 0.90% a year (Sharpe 0.23), short side 0.69% (Sharpe 0.17; positive = its names lagged the market); long share 57%. Raw: long 1.83%, short -0.24%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 43% | 0.69% | 0.29 | 0.65 |
| mid | 33% | 0.52% | 0.25 | 0.32 |
| high | 24% | 0.38% | 0.49 | 0.03 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| CVNA@2017-04-28 | CVNA | -0.558% | -35.2% | 230 |
| OM@2020-09-15 | OM | 0.381% | 24.0% | 129 |
| TMDX@2019-05-02 | TMDX | -0.340% | -21.4% | 501 |
| CUTR@2004-03-31 | CUTR | -0.319% | -20.1% | 461 |
| NSTG@2013-06-26 | NSTG | 0.299% | 18.9% | 376 |
| AEHR@2004-01-02 | AEHR | -0.289% | -18.2% | 501 |
| CYH@2004-01-02 | CYH | -0.281% | -17.7% | 125 |
| AGYS@2004-01-02 | AGYS | -0.270% | -17.0% | 501 |
| ONEM@2020-01-31 | ONEM | 0.264% | 16.6% | 212 |
| CNAC@2017-08-10 | DMTK | 0.249% | 15.7% | 189 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2022-07-21 | ONEM@2020-01-31 | ONEM | 0.00692 | 69.4% | 0.4803% | 15.2% |  |
| 2023-10-13 | OM@2020-09-15 | OM | -0.00577 | -49.9% | 0.2882% | 9.1% |  |
| 2023-07-20 | VIR@2019-10-11 | VIR | 0.00611 | -44.9% | -0.2741% | -8.7% |  |
| 2023-06-08 | CVNA@2017-04-28 | CVNA | -0.00483 | 56.0% | -0.2706% | -8.6% |  |
| 2023-07-27 | TPIC@2016-07-22 | TPIC | -0.00708 | -38.1% | 0.2695% | 8.5% |  |
| 2022-03-28 | PLT@2004-01-02 | POLY | 0.00472 | 52.6% | 0.2482% | 7.9% |  |
| 2023-03-16 | LPSN@2004-01-02 | LPSN | 0.00419 | -57.7% | -0.2419% | -7.7% |  |
| 2023-06-26 | FGEN@2014-11-14 | FGEN | -0.00269 | -83.1% | 0.2234% | 7.1% | yes |
| 2023-08-21 | NSSC@2004-02-24 | NSSC | -0.00496 | -45.0% | 0.2234% | 7.1% |  |
| 2023-07-26 | TDOC@2015-07-01 | TDOC | 0.00827 | 27.0% | 0.2230% | 7.1% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.08 | 0.02 | 0.38 |

## Trials

Trials in this window, every evaluation counted: **6,084**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
