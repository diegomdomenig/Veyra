# r2_ps14_liq_matched_horizon_rev__slow_z3_vol

__slow_z3 sized by inverse volatility (scale='vol').

Family PS, catalogue idea PS14; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **1.24** |
| Sharpe, gross, unsmoothed | 1.24 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.97 / 0.97 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 1.23 / 1.23 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 55% / 11% / 3% |
| rank IC (1 session ahead), mean | 0.0011 |
| IC information ratio, annualised | 0.56 |
| IC t-stat (Newey-West, 10 lags) | 1.55 |
| years with positive IC | 80% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0017 / 1.19 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 3.29 |
| best-net smoothing half-life (sessions) | 40 |
| Sharpe, gross, best-net half-life | 0.66 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.07 |
| Sharpe, net of 5 bps/side, best-gross half-life | -3.55 |
| Sharpe, net, traded one session later | -0.17 |
| Sharpe, net of the cost model ($100M) | -0.60 |
| annual return, net of 5 bps | -0.17% |
| daily turnover | 11.6% |
| cost-model cost a year | 2.71% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.07% / 0.48% |
| beta to the equal-weighted market | 0.03 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.92.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.24 | 1.02 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 1.24 | 1.02 |
| residual Sharpe after momentum and reversal | 0.97 | 0.79 |
| Sharpe, gross, returns clipped at ±30% | 1.23 | 1.02 |
| rank IC x 100 | 0.11 | 0.17 |
| IC t-stat | 1.55 | 1.91 |
| P&L t-stat, gross, unsmoothed | 3.29 | 2.84 |
| Sharpe, gross, best-net half-life | 0.66 | 0.57 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.07 | 0.11 |
| best-net half-life | 40 | 60 |
| style R² | 0.58 | 0.62 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 1.24 | **0.97** | 0.00 | 0.44 | 0.56 |
| unsmoothed (h0) | 1.24 | 0.97 | 0.00 | 0.44 | 0.56 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.22 | 0.26 | -0.11 | -0.16 | 0.11 | 0.13 | -0.55 | -0.39 | -0.22 | -0.25 | 0.27 | 0.33 | 0.27 | 0.25 | -0.17 | 0.58 | -0.66 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -3.55 | 1.24 | -7.71% | 10.14% | 80.5% |
| 2 | -1.57 | 1.08 | -3.56% | 5.75% | 45.6% |
| 5 | -0.88 | 0.94 | -2.02% | 3.94% | 31.2% |
| 10 | -0.43 | 0.92 | -0.99% | 2.85% | 22.6% |
| 20 | -0.16 | 0.83 | -0.36% | 2.03% | 16.1% |
| 40 | -0.07 | 0.66 | -0.17% | 1.46% | 11.6% |
| 60 | -0.08 | 0.53 | -0.20% | 1.21% | 9.6% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.11 | 0.05 | -0.02 | -0.05 | -0.01 | 0.03 | -0.04 | -0.05 | -0.03 | 0.04 | 0.08 | 0.03 | -0.07 | -0.00 | 0.01 | 0.08 | -0.00 | 0.00 | -0.08 | -0.04 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=40).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.34 | 2.95 | -6.01 | 2.95 | -6.01 | 2.40 | 1.20 |
| 2013 | 0.18 | 3.68 | -7.09 | 3.68 | -7.09 | 1.81 | 0.47 |
| 2014 | 0.21 | 1.06 | -6.45 | 1.06 | -6.45 | 1.15 | -0.09 |
| 2015 | 0.02 | 1.70 | -6.57 | 1.70 | -6.57 | -0.91 | -1.76 |
| 2016 | -0.08 | 0.27 | -6.10 | 0.27 | -6.10 | 1.74 | 0.58 |
| 2017 | 0.12 | 0.68 | -7.97 | 0.68 | -7.97 | 0.18 | -0.90 |
| 2018 | 0.14 | 0.88 | -5.80 | 0.88 | -5.80 | -0.29 | -1.17 |
| 2019 | 0.02 | 1.24 | -6.65 | 1.24 | -6.65 | 1.73 | 0.83 |
| 2020 | 0.25 | 2.17 | 0.15 | 2.17 | 0.15 | 0.37 | 0.05 |
| 2021 | -0.15 | 0.26 | -4.27 | 0.26 | -4.27 | 0.87 | 0.17 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 1.24

- Top 1% of name-days: 55% of the gross P&L (11% of the absolute contributions); top 10 names: 3%.
- Returns clipped at ±30%: gross Sharpe 1.23 (return a year 2.67% against 2.68%).
- Against the market: long side 1.44% a year (Sharpe 0.46), short side 1.26% (Sharpe 0.34; positive = its names lagged the market); long share 53%. Raw: long 9.31%, short -6.63%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 44% | 1.18% | 1.00 | 0.38 |
| mid | 24% | 0.63% | 0.61 | 0.29 |
| high | 33% | 0.87% | 0.88 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ROLL@2005-08-10 | ROLL | 0.042% | 1.6% | 2206 |
| USM@2004-01-02 | USM | 0.041% | 1.5% | 1833 |
| MORN@2005-05-03 | MORN | -0.039% | -1.5% | 2517 |
| COKE@2004-01-02 | COKE | -0.039% | -1.5% | 1339 |
| CME@2004-01-02 | CME | -0.039% | -1.5% | 2185 |
| ITT@2004-01-02 | ITT | 0.037% | 1.4% | 1363 |
| FULT@2004-01-02 | FULT | 0.036% | 1.4% | 2454 |
| TDS@2004-01-02 | TDS | 0.036% | 1.3% | 730 |
| SBCF@2004-01-02 | SBCF | 0.036% | 1.3% | 1078 |
| CVI@2007-10-23 | CVI | -0.034% | -1.3% | 835 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-08-01 | TCB@2004-01-02 | TCF | 0.00228 | 92.6% | 0.2110% | 0.8% |  |
| 2020-03-19 | ANK@2004-01-02 | ATNI | -0.00293 | 62.9% | -0.1842% | -0.7% |  |
| 2013-10-21 | XTXI@2004-01-13 | XTXI | 0.00255 | 71.5% | 0.1824% | 0.7% |  |
| 2020-05-20 | KRNT@2015-04-02 | KRNT | -0.00460 | 33.8% | -0.1555% | -0.6% |  |
| 2016-05-25 | CSC@2004-01-02 | CSC | -0.00365 | 42.1% | -0.1536% | -0.6% |  |
| 2020-03-18 | ANK@2004-01-02 | ATNI | -0.00375 | -38.6% | 0.1447% | 0.5% |  |
| 2020-07-08 | NGHC@2014-02-20 | NGHC | 0.00213 | 65.8% | 0.1401% | 0.5% |  |
| 2021-01-14 | AVAV@2007-01-23 | AVAV | -0.00413 | 30.3% | -0.1250% | -0.5% |  |
| 2015-08-24 | ATG@2004-01-02 | GAS | 0.00393 | 28.3% | 0.1112% | 0.4% |  |
| 2014-08-20 | IRF@2004-01-02 | IRF | -0.00233 | 47.2% | -0.1101% | -0.4% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.12 | 0.10 | 0.07 |

## Trials

Trials in this window, every evaluation counted: **12,294**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
