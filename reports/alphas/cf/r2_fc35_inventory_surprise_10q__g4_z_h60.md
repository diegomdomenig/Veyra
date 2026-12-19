# r2_fc35_inventory_surprise_10q__g4_z_h60

__g4_h60 with a winsorised z-score instead of rank.

Family FU-C, catalogue idea FC35; neutralisation: industry+style; window cf (2022-01-03 to 2023-12-29); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=40)** | **1.10** |
| Sharpe, gross, unsmoothed | 0.91 |
| Sharpe, gross, after momentum and reversal (h=40 / h0) | 1.27 / 0.98 |
| Sharpe, gross, returns clipped at ±30% (h=40 / h0) | 1.03 / 0.84 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 12% / 15% / 31% |
| rank IC (1 session ahead), mean | 0.0050 |
| IC information ratio, annualised | 2.27 |
| IC t-stat (Newey-West, 10 lags) | 3.57 |
| years with positive IC | 100% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0077 / 2.68 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.28 |
| best-net smoothing half-life (sessions) | 40 |
| Sharpe, gross, best-net half-life | 1.10 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.92 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.92 |
| Sharpe, net, traded one session later | 0.95 |
| Sharpe, net of the cost model ($100M) | 0.70 |
| annual return, net of 5 bps | 3.22% |
| daily turnover | 3.0% |
| cost-model cost a year | 1.14% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 2.25% / 1.65% |
| beta to the equal-weighted market | -0.03 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.95.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.10 | 1.08 |
| best-gross half-life | 40 | 40 |
| Sharpe, gross, unsmoothed | 0.91 | 0.97 |
| residual Sharpe after momentum and reversal | 1.27 | 1.10 |
| Sharpe, gross, returns clipped at ±30% | 1.03 | 1.03 |
| rank IC x 100 | 0.50 | 0.60 |
| IC t-stat | 3.57 | 3.67 |
| P&L t-stat, gross, unsmoothed | 1.28 | 1.42 |
| Sharpe, gross, best-net half-life | 1.10 | 1.08 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.92 | 0.93 |
| best-net half-life | 40 | 40 |
| style R² | 0.51 | 0.59 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=40) | 1.10 | **1.27** | 0.46 | 0.04 | 0.46 |
| unsmoothed (h0) | 0.91 | 0.98 | 0.40 | -0.02 | 0.37 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.22 | -0.22 | 0.10 | -0.01 | -0.04 | -0.22 | 0.64 | -0.02 | -0.12 | 0.26 | -0.07 | 0.07 | 0.06 | 0.06 | 0.22 | 0.51 | 0.91 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.44 | 0.91 | 1.52% | 1.35% | 10.7% |
| 2 | 0.39 | 0.74 | 1.34% | 0.90% | 7.2% |
| 5 | 0.56 | 0.83 | 1.92% | 0.68% | 5.4% |
| 10 | 0.73 | 0.96 | 2.55% | 0.53% | 4.2% |
| 20 | 0.87 | 1.06 | 3.04% | 0.43% | 3.4% |
| 40 | 0.92 | 1.10 | 3.22% | 0.38% | 3.0% |
| 60 | 0.87 | 1.05 | 3.05% | 0.37% | 2.9% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.50 | 0.43 | 0.39 | 0.41 | 0.43 | 0.43 | 0.45 | 0.45 | 0.45 | 0.45 | 0.49 | 0.49 | 0.48 | 0.47 | 0.48 | 0.48 | 0.47 | 0.41 | 0.41 | 0.44 |

## By year

Sharpe gross / net at the best-gross half-life (h=40), unsmoothed (h0) and at the best-net half-life (h=40).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2022 | 0.66 | 0.63 | 0.46 | 0.99 | 0.55 | 0.63 | 0.46 |
| 2023 | 0.33 | 1.68 | 1.49 | 0.83 | 0.31 | 1.68 | 1.49 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=40), gross Sharpe 1.10

- Top 1% of name-days: 12% of the gross P&L (15% of the absolute contributions); top 10 names: 31%.
- Returns clipped at ±30%: gross Sharpe 1.03 (return a year 3.54% against 3.85%).
- Against the market: long side 2.25% a year (Sharpe 0.87), short side 1.65% (Sharpe 0.52; positive = its names lagged the market); long share 58%. Raw: long 3.15%, short 0.70%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 46% | 1.75% | 0.94 | 0.34 |
| mid | 23% | 0.90% | 0.55 | 0.33 |
| high | 31% | 1.20% | 0.69 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| CVNA@2017-04-28 | CVNA | 1.015% | 26.4% | 481 |
| SIGA@2004-01-02 | SIGA | -0.506% | -13.1% | 274 |
| EVA@2015-04-29 | EVA | 0.383% | 9.9% | 169 |
| NVDA@2004-01-02 | NVDA | -0.350% | -9.1% | 501 |
| CUTR@2004-03-31 | CUTR | 0.326% | 8.5% | 461 |
| SMCI@2007-03-29 | SMCI | 0.321% | 8.3% | 376 |
| OM@2020-09-15 | OM | -0.299% | -7.8% | 147 |
| TMDX@2019-05-02 | TMDX | 0.287% | 7.4% | 501 |
| HYFM@2020-12-10 | HYFM | 0.282% | 7.3% | 84 |
| SILK@2019-04-04 | SILK | -0.276% | -7.2% | 501 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2022-05-10 | BHVN@2017-05-04 | BHVN | 0.00705 | 68.4% | 0.4823% | 6.3% |  |
| 2023-05-04 | EVA@2015-04-29 | EVA | -0.00476 | -67.2% | 0.3198% | 4.2% |  |
| 2023-01-03 | AUPH@2014-09-02 | AUPH | 0.00826 | 37.5% | 0.3098% | 4.0% |  |
| 2023-06-08 | CVNA@2017-04-28 | CVNA | 0.00530 | 56.0% | 0.2967% | 3.9% |  |
| 2023-10-13 | OM@2020-09-15 | OM | 0.00526 | -49.9% | -0.2625% | -3.4% |  |
| 2023-07-19 | CVNA@2017-04-28 | CVNA | 0.00620 | 40.2% | 0.2493% | 3.3% |  |
| 2022-11-03 | AUPH@2014-09-02 | AUPH | 0.00692 | -31.9% | -0.2211% | -2.9% |  |
| 2023-10-11 | SILK@2019-04-04 | SILK | 0.00440 | -49.0% | -0.2158% | -2.8% |  |
| 2023-11-24 | IRBT@2005-11-09 | IRBT | 0.00462 | 39.1% | 0.1807% | 2.4% |  |
| 2022-11-07 | EGRX@2014-02-12 | EGRX | -0.00676 | 25.9% | -0.1752% | -2.3% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.91

- Top 1% of name-days: -33% of the gross P&L (14% of the absolute contributions); top 10 names: 54%.
- Returns clipped at ±30%: gross Sharpe 0.84 (return a year 2.85% against 3.12%).
- Against the market: long side 2.38% a year (Sharpe 0.97), short side 0.76% (Sharpe 0.23; positive = its names lagged the market); long share 76%. Raw: long 3.29%, short -0.18%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -5% | -0.14% | -0.08 | 0.34 |
| mid | 72% | 2.26% | 1.33 | 0.33 |
| high | 32% | 1.00% | 0.55 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| CVNA@2017-04-28 | CVNA | 1.238% | 39.7% | 431 |
| EVA@2015-04-29 | EVA | 0.516% | 16.5% | 165 |
| OM@2020-09-15 | OM | -0.396% | -12.7% | 143 |
| TMDX@2019-05-02 | TMDX | 0.385% | 12.3% | 392 |
| SIGA@2004-01-02 | SIGA | -0.310% | -9.9% | 243 |
| HYFM@2020-12-10 | HYFM | 0.276% | 8.8% | 84 |
| NVDA@2004-01-02 | NVDA | -0.275% | -8.8% | 464 |
| FHC@2007-07-09 | VERU | 0.240% | 7.7% | 57 |
| WGO@2004-01-02 | WGO | -0.234% | -7.5% | 442 |
| CHRS@2014-11-06 | CHRS | 0.228% | 7.3% | 334 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2023-06-08 | CVNA@2017-04-28 | CVNA | 0.00720 | 56.0% | 0.4036% | 6.5% |  |
| 2023-05-04 | EVA@2015-04-29 | EVA | -0.00471 | -67.2% | 0.3163% | 5.1% |  |
| 2023-02-09 | FHC@2007-07-09 | VERU | -0.01379 | -22.6% | 0.3119% | 5.0% |  |
| 2023-01-03 | AUPH@2014-09-02 | AUPH | 0.00763 | 37.5% | 0.2860% | 4.6% |  |
| 2023-06-26 | FGEN@2014-11-14 | FGEN | -0.00332 | -83.1% | 0.2757% | 4.4% | yes |
| 2023-10-13 | OM@2020-09-15 | OM | 0.00514 | -49.9% | -0.2565% | -4.1% |  |
| 2022-05-10 | BHVN@2017-05-04 | BHVN | 0.00347 | 68.4% | 0.2370% | 3.8% |  |
| 2023-08-23 | APLS@2017-11-09 | APLS | 0.00694 | 30.2% | 0.2094% | 3.4% |  |
| 2023-04-12 | CUTR@2004-03-31 | CUTR | -0.00733 | -28.2% | 0.2066% | 3.3% |  |
| 2023-07-19 | CVNA@2017-04-28 | CVNA | 0.00509 | 40.2% | 0.2045% | 3.3% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.53 | 0.55 | 0.48 |

## Trials

Trials in this window, every evaluation counted: **6,560**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
