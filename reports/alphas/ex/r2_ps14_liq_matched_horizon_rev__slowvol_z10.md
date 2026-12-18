# r2_ps14_liq_matched_horizon_rev__slowvol_z10

-Z_10 to t-1 only in the third with the lowest volatility.

Family PS, catalogue idea PS14; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.83** |
| Sharpe, gross, unsmoothed | 0.83 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.39 / 0.39 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.84 / 0.84 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 52% / 11% / 11% |
| rank IC (1 session ahead), mean | 0.0003 |
| IC information ratio, annualised | 0.16 |
| IC t-stat (Newey-West, 10 lags) | 0.48 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0007 / 0.45 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.17 |
| best-net smoothing half-life (sessions) | 20 |
| Sharpe, gross, best-net half-life | 0.58 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.04 |
| Sharpe, net of 5 bps/side, best-gross half-life | -1.72 |
| Sharpe, net, traded one session later | -0.11 |
| Sharpe, net of the cost model ($100M) | -0.29 |
| annual return, net of 5 bps | -0.09% |
| daily turnover | 8.8% |
| cost-model cost a year | 1.64% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.18% / 0.11% |
| beta to the equal-weighted market | 0.03 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.90.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.83 | 0.62 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.83 | 0.62 |
| residual Sharpe after momentum and reversal | 0.39 | 0.19 |
| Sharpe, gross, returns clipped at ±30% | 0.84 | 0.63 |
| rank IC x 100 | 0.03 | 0.05 |
| IC t-stat | 0.48 | 0.64 |
| P&L t-stat, gross, unsmoothed | 2.17 | 1.71 |
| Sharpe, gross, best-net half-life | 0.58 | 0.51 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.04 | 0.06 |
| best-net half-life | 20 | 20 |
| style R² | 0.50 | 0.50 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.83 | **0.39** | -0.03 | 0.49 | 0.58 |
| unsmoothed (h0) | 0.83 | 0.39 | -0.03 | 0.49 | 0.58 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.24 | 0.28 | -0.09 | -0.12 | 0.08 | 0.20 | -0.47 | -0.37 | -0.18 | -0.25 | 0.24 | 0.30 | 0.26 | 0.25 | -0.13 | 0.50 | -0.65 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.72 | 0.83 | -4.11% | 5.83% | 46.3% |
| 2 | -0.63 | 0.79 | -1.39% | 2.88% | 22.9% |
| 5 | -0.31 | 0.76 | -0.66% | 2.05% | 16.3% |
| 10 | -0.11 | 0.72 | -0.23% | 1.53% | 12.1% |
| 20 | -0.04 | 0.58 | -0.09% | 1.11% | 8.8% |
| 40 | -0.09 | 0.38 | -0.20% | 0.79% | 6.3% |
| 60 | -0.14 | 0.25 | -0.33% | 0.66% | 5.3% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.03 | 0.10 | 0.04 | 0.01 | -0.01 | -0.01 | 0.01 | 0.05 | 0.07 | 0.08 | 0.05 | -0.03 | -0.11 | -0.05 | -0.06 | -0.02 | -0.02 | -0.01 | -0.01 | 0.04 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=20).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.06 | 0.95 | -4.26 | 0.95 | -4.26 | 2.32 | 1.40 |
| 2013 | 0.20 | 2.11 | -3.81 | 2.11 | -3.81 | 1.42 | 0.33 |
| 2014 | -0.01 | 0.31 | -3.84 | 0.31 | -3.84 | 0.51 | -0.51 |
| 2015 | -0.04 | 0.38 | -3.79 | 0.38 | -3.79 | -1.87 | -2.57 |
| 2016 | 0.21 | -0.07 | -4.04 | -0.07 | -4.04 | 1.17 | 0.30 |
| 2017 | -0.01 | 0.76 | -3.97 | 0.76 | -3.97 | 0.25 | -0.67 |
| 2018 | 0.04 | 1.32 | -2.44 | 1.32 | -2.44 | -0.08 | -0.80 |
| 2019 | -0.10 | 0.45 | -3.36 | 0.45 | -3.36 | 1.68 | 0.89 |
| 2020 | 0.17 | 1.77 | 0.69 | 1.77 | 0.69 | 0.59 | 0.29 |
| 2021 | -0.20 | 0.51 | -2.14 | 0.51 | -2.14 | 1.16 | 0.51 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.83

- Top 1% of name-days: 52% of the gross P&L (11% of the absolute contributions); top 10 names: 11%.
- Returns clipped at ±30%: gross Sharpe 0.84 (return a year 1.99% against 1.97%).
- Against the market: long side 1.43% a year (Sharpe 0.51), short side 0.55% (Sharpe 0.16; positive = its names lagged the market); long share 72%. Raw: long 9.31%, short -7.33%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 11% | 0.22% | 0.22 | 0.26 |
| mid | 46% | 0.90% | 0.80 | 0.33 |
| high | 43% | 0.85% | 0.66 | 0.41 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| AMG@2004-01-02 | AMG | 0.047% | 2.4% | 2022 |
| HBAN@2004-01-02 | HBAN | 0.039% | 2.0% | 2401 |
| WDR@2004-01-02 |  | 0.038% | 1.9% | 1193 |
| OFIX@2004-01-02 | OFIX | 0.036% | 1.8% | 521 |
| WERN@2004-01-02 | WERN | 0.035% | 1.8% | 2395 |
| NI@2004-01-02 | NI | 0.035% | 1.7% | 2450 |
| WAL@2005-06-30 | WAL | -0.033% | -1.7% | 1877 |
| TYL@2004-01-02 | TYL | -0.033% | -1.7% | 1496 |
| CEY@2004-01-02 | FIS | 0.032% | 1.6% | 1987 |
| SYK@2004-01-02 | SYK | 0.031% | 1.6% | 2306 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-06-02 | OIS@2004-01-02 | OIS | -0.00445 | -42.7% | 0.1901% | 1.0% |  |
| 2019-08-01 | TCB@2004-01-02 | TCF | -0.00182 | 92.6% | -0.1684% | -0.9% |  |
| 2015-07-01 | BAX@2004-01-02 | BAX | -0.00329 | -44.4% | 0.1461% | 0.7% |  |
| 2018-10-22 | ARII@2006-01-20 | ARII | -0.00276 | 51.2% | -0.1412% | -0.7% |  |
| 2020-05-14 | ALLO@2018-10-11 | ALLO | -0.00373 | 36.0% | -0.1340% | -0.7% |  |
| 2020-03-18 | WEN@2004-01-02 | WEN | -0.00461 | -28.9% | 0.1329% | 0.7% |  |
| 2020-03-18 | IBOC@2004-01-02 | IBOC | -0.00348 | -32.8% | 0.1142% | 0.6% |  |
| 2020-03-16 | MPWR@2004-11-19 | MPWR | -0.00553 | -20.3% | 0.1122% | 0.6% |  |
| 2015-11-17 | ARG@2004-01-02 | ARG | -0.00381 | 29.4% | -0.1120% | -0.6% |  |
| 2021-01-05 | BPFH@2004-01-02 | BPFH | -0.00294 | 35.9% | -0.1053% | -0.5% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.08 | 0.00 | 0.12 |

## Trials

Trials in this window, every evaluation counted: **11,076**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
