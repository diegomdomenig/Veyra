# r2_fc22_profit_crossing__fcf

cfo_ttm - capex_ttm crossing zero (x > 0 > x[1] or x < 0 < x[1]), dated at the 10-Q; score +-min(|x| / assets[1] / 0.04, 1); held 120 sessions; other universe names 0; no position on sessions with fewer than 30 live events (FC22 d).

Family FU-C, catalogue idea FC22; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **1.10** |
| Sharpe, gross, unsmoothed | 1.10 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 1.01 / 1.01 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 1.09 / 1.09 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 25% / 31% / 4% |
| rank IC (1 session ahead), mean | 0.0018 |
| IC information ratio, annualised | 0.43 |
| IC t-stat (Newey-West, 10 lags) | 1.43 |
| years with positive IC | 60% |
| share of names scored exactly 0 (sparse above 50%) | 92% |
| event IC (scored names only), mean / t-stat | 0.0098 / 5.50 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 3.50 |
| best-net smoothing half-life (sessions) | 0 |
| Sharpe, gross, best-net half-life | 1.10 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.72 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.72 |
| Sharpe, net, traded one session later | 0.49 |
| Sharpe, net of the cost model ($100M) | -0.19 |
| annual return, net of 5 bps | 1.83% |
| daily turnover | 5.5% |
| cost-model cost a year | 3.01% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 2.07% / 0.71% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.97.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.10 | 0.83 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 1.10 | 0.83 |
| residual Sharpe after momentum and reversal | 1.01 | 0.78 |
| Sharpe, gross, returns clipped at ±30% | 1.09 | 0.81 |
| rank IC x 100 | 0.18 | -0.06 |
| IC t-stat | 1.43 | -0.51 |
| P&L t-stat, gross, unsmoothed | 3.50 | 2.60 |
| Sharpe, gross, best-net half-life | 1.10 | 0.83 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.72 | 0.52 |
| best-net half-life | 0 | 0 |
| style R² | 0.15 | 0.17 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 1.10 | **1.01** | 0.17 | 0.02 | 0.10 |
| unsmoothed (h0) | 1.10 | 1.01 | 0.17 | 0.02 | 0.10 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.11 | -0.17 | 0.03 | -0.04 | 0.00 | -0.06 | 0.27 | -0.06 | 0.01 | 0.13 | -0.11 | -0.11 | 0.04 | -0.11 | 0.15 | 0.15 | 0.69 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.72 | 1.10 | 1.83% | 0.70% | 5.5% |
| 2 | 0.50 | 0.82 | 1.27% | 0.56% | 4.4% |
| 5 | 0.41 | 0.71 | 1.02% | 0.50% | 4.0% |
| 10 | 0.35 | 0.64 | 0.86% | 0.47% | 3.7% |
| 20 | 0.27 | 0.55 | 0.65% | 0.43% | 3.4% |
| 40 | 0.13 | 0.41 | 0.29% | 0.40% | 3.2% |
| 60 | 0.02 | 0.30 | 0.04% | 0.38% | 3.0% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.18 | 0.15 | 0.14 | 0.17 | 0.17 | 0.17 | 0.16 | 0.14 | 0.13 | 0.10 | 0.11 | 0.10 | 0.09 | 0.10 | 0.07 | 0.05 | 0.09 | 0.05 | 0.03 | 0.01 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=0).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.12 | 1.35 | 0.85 | 1.35 | 0.85 | 1.35 | 0.85 |
| 2013 | -0.03 | 1.80 | 1.31 | 1.80 | 1.31 | 1.80 | 1.31 |
| 2014 | -0.25 | 1.97 | 1.49 | 1.97 | 1.49 | 1.97 | 1.49 |
| 2015 | 0.24 | 2.03 | 1.59 | 2.03 | 1.59 | 2.03 | 1.59 |
| 2016 | 0.54 | 0.83 | 0.41 | 0.83 | 0.41 | 0.83 | 0.41 |
| 2017 | 0.24 | 3.21 | 2.78 | 3.21 | 2.78 | 3.21 | 2.78 |
| 2018 | -0.32 | 1.68 | 1.28 | 1.68 | 1.28 | 1.68 | 1.28 |
| 2019 | -0.26 | 0.90 | 0.51 | 0.90 | 0.51 | 0.90 | 0.51 |
| 2020 | 0.57 | -0.61 | -0.85 | -0.61 | -0.85 | -0.61 | -0.85 |
| 2021 | 0.94 | 0.75 | 0.39 | 0.75 | 0.39 | 0.75 | 0.39 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 1.10

- Top 1% of name-days: 25% of the gross P&L (31% of the absolute contributions); top 10 names: 4%.
- Returns clipped at ±30%: gross Sharpe 1.09 (return a year 2.60% against 2.77%).
- Against the market: long side 2.07% a year (Sharpe 1.03), short side 0.71% (Sharpe 0.33; positive = its names lagged the market); long share 74%. Raw: long 9.93%, short -7.16%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 58% | 1.62% | 0.96 | 0.39 |
| mid | 30% | 0.83% | 0.49 | 0.33 |
| high | 12% | 0.32% | 0.23 | 0.28 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| CRC@2014-12-01 | CRC | -0.136% | -4.9% | 943 |
| CDE@2004-01-02 | CDE | 0.124% | 4.5% | 1968 |
| MDCA@2004-01-02 | MDCA | 0.120% | 4.3% | 692 |
| RUBI@2014-04-02 | MGNI | -0.119% | -4.3% | 944 |
| MWK@2019-06-12 | ATER | -0.104% | -3.8% | 169 |
| ADNT@2016-10-31 | ADNT | -0.100% | -3.6% | 1048 |
| BLI@2004-01-02 | BIG | 0.083% | 3.0% | 2517 |
| DXCM@2005-04-14 | DXCM | 0.081% | 2.9% | 2517 |
| ARC@2004-02-12 | HTH | 0.076% | 2.7% | 2517 |
| NVAX@2004-01-02 | NVAX | 0.076% | 2.7% | 985 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-03-19 | GES@2004-01-02 | GES | 0.00510 | 124.5% | 0.6347% | 2.3% |  |
| 2016-11-02 | ADPT@2014-06-25 | ADPT | -0.00604 | -68.0% | 0.4104% | 1.5% |  |
| 2016-12-20 | FRED@2004-01-02 | FRED | -0.00468 | 81.1% | -0.3794% | -1.4% |  |
| 2016-11-04 | MDCA@2004-01-02 | MDCA | -0.00609 | -59.5% | 0.3624% | 1.3% |  |
| 2021-11-18 | DRNA@2014-01-30 | DRNA | 0.00460 | 78.7% | 0.3619% | 1.3% |  |
| 2015-01-20 | FXCM@2010-12-02 | FXCM | -0.00405 | -87.3% | 0.3534% | 1.3% | yes |
| 2020-03-19 | PCR@2004-01-02 | TPC | 0.00530 | 65.2% | 0.3451% | 1.2% |  |
| 2021-01-29 | NVAX@2004-01-02 | NVAX | 0.00527 | 64.9% | 0.3421% | 1.2% |  |
| 2012-05-07 | VRTX@2004-01-02 | VRTX | 0.00612 | 55.4% | 0.3389% | 1.2% |  |
| 2020-03-19 | ANK@2004-01-02 | ATNI | 0.00537 | 62.9% | 0.3380% | 1.2% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.31 | 0.04 | 0.13 |

## Trials

Trials in this window, every evaluation counted: **68,063**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
