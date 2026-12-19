# r2_fq88_qmj_legs__big

The total in the 1,000 largest names by previous-close market cap only.

Family FU-Q, catalogue idea FQ88; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.21** |
| Sharpe, gross, unsmoothed | 0.21 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.43 / 0.43 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.25 / 0.25 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -244% / 11% / 22% |
| rank IC (1 session ahead), mean | 0.0026 |
| IC information ratio, annualised | 1.29 |
| IC t-stat (Newey-West, 10 lags) | 3.83 |
| years with positive IC | 70% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0047 / 4.26 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.57 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.13 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.13 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.20 |
| Sharpe, net, traded one session later | -0.13 |
| Sharpe, net of the cost model ($100M) | -0.18 |
| annual return, net of 5 bps | -0.24% |
| daily turnover | 1.8% |
| cost-model cost a year | 0.31% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.20% / 0.03% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.64.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.21 | -0.01 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.21 | -0.01 |
| residual Sharpe after momentum and reversal | 0.43 | 0.23 |
| Sharpe, gross, returns clipped at ±30% | 0.25 | 0.04 |
| rank IC x 100 | 0.26 | 0.35 |
| IC t-stat | 3.83 | 3.21 |
| P&L t-stat, gross, unsmoothed | 0.57 | -0.03 |
| Sharpe, gross, best-net half-life | 0.13 | -0.04 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.13 | -0.21 |
| best-net half-life | 60 | 2 |
| style R² | 0.31 | 0.71 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.21 | **0.43** | -0.10 | -0.07 | 0.08 |
| unsmoothed (h0) | 0.21 | 0.43 | -0.10 | -0.07 | 0.08 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.10 | -0.07 | -0.24 | 0.07 | 0.02 | -0.22 | -0.24 | 0.26 | -0.17 | 0.08 | 0.17 | -0.00 | 0.30 | -0.14 | -0.23 | 0.31 | 0.20 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.20 | 0.21 | -0.38% | 0.53% | 4.2% |
| 2 | -0.14 | 0.16 | -0.27% | 0.34% | 2.7% |
| 5 | -0.17 | 0.11 | -0.32% | 0.29% | 2.3% |
| 10 | -0.18 | 0.09 | -0.34% | 0.26% | 2.1% |
| 20 | -0.17 | 0.09 | -0.33% | 0.24% | 1.9% |
| 40 | -0.16 | 0.10 | -0.29% | 0.23% | 1.8% |
| 60 | -0.13 | 0.13 | -0.24% | 0.23% | 1.8% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.26 | 0.25 | 0.24 | 0.23 | 0.23 | 0.22 | 0.22 | 0.22 | 0.20 | 0.20 | 0.21 | 0.21 | 0.20 | 0.19 | 0.18 | 0.18 | 0.19 | 0.19 | 0.20 | 0.19 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.16 | -1.60 | -2.06 | -1.60 | -2.06 | -2.18 | -2.47 |
| 2013 | -0.09 | -2.88 | -3.44 | -2.88 | -3.44 | -2.83 | -3.18 |
| 2014 | 0.22 | -0.06 | -0.54 | -0.06 | -0.54 | -0.12 | -0.43 |
| 2015 | 0.03 | -0.60 | -1.00 | -0.60 | -1.00 | -0.65 | -0.90 |
| 2016 | 0.51 | 2.84 | 2.42 | 2.84 | 2.42 | 2.43 | 2.16 |
| 2017 | 0.48 | 0.87 | 0.31 | 0.87 | 0.31 | 0.63 | 0.29 |
| 2018 | 0.54 | 1.64 | 1.20 | 1.64 | 1.20 | 1.66 | 1.37 |
| 2019 | -0.07 | -0.95 | -1.41 | -0.95 | -1.41 | -1.35 | -1.65 |
| 2020 | -0.13 | -0.73 | -1.05 | -0.73 | -1.05 | -0.15 | -0.36 |
| 2021 | 0.98 | 2.55 | 2.18 | 2.55 | 2.18 | 2.32 | 2.10 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.21

- Top 1% of name-days: -244% of the gross P&L (11% of the absolute contributions); top 10 names: 22%.
- Returns clipped at ±30%: gross Sharpe 0.25 (return a year 0.47% against 0.40%).
- Against the market: long side 0.13% a year (Sharpe 0.05), short side 0.26% (Sharpe 0.10; positive = its names lagged the market); long share 34%. Raw: long 8.02%, short -7.62%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 69% | 0.27% | 1.03 | 0.04 |
| mid | -14% | -0.05% | -0.06 | 0.34 |
| high | 44% | 0.18% | 0.13 | 0.62 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| TSLA@2010-06-29 | TSLA | -0.166% | -41.9% | 2478 |
| NVDA@2004-01-02 | NVDA | 0.091% | 23.0% | 2517 |
| SWKS@2004-01-02 | SWKS | 0.085% | 21.6% | 2517 |
| IDXX@2004-01-02 | IDXX | 0.083% | 21.0% | 2517 |
| BSX@2004-01-02 | BSX | -0.078% | -19.8% | 2517 |
| TER@2004-01-02 | TER | 0.077% | 19.6% | 2517 |
| NFLX@2004-01-02 | NFLX | -0.072% | -18.2% | 2507 |
| MPWR@2004-11-19 | MPWR | 0.067% | 17.1% | 1543 |
| FLT@2010-12-15 | FLT | -0.064% | -16.1% | 2476 |
| MANH@2004-01-02 | MANH | 0.063% | 16.0% | 1773 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2015-12-07 | GMCR@2004-01-02 | GMCR | 0.00376 | 71.9% | 0.2703% | 6.8% |  |
| 2021-01-27 | GME@2004-01-02 | GME | -0.00188 | 134.8% | -0.2528% | -6.4% |  |
| 2020-03-09 | OXY@2004-01-02 | OXY | -0.00368 | -50.5% | 0.1860% | 4.7% |  |
| 2012-09-19 | QSC@2004-01-02 | QCOR | 0.00362 | -47.8% | -0.1732% | -4.4% |  |
| 2021-01-26 | GME@2004-01-02 | GME | -0.00186 | 92.7% | -0.1727% | -4.4% |  |
| 2021-12-22 | ALLK@2018-07-19 | ALLK | -0.00154 | -89.9% | 0.1382% | 3.5% | yes |
| 2012-09-24 | QSC@2004-01-02 | QCOR | 0.00375 | -36.7% | -0.1376% | -3.5% |  |
| 2021-01-29 | GME@2004-01-02 | GME | -0.00199 | 67.9% | -0.1352% | -3.4% |  |
| 2021-02-02 | GME@2004-01-02 | GME | -0.00221 | -60.0% | 0.1324% | 3.4% |  |
| 2020-11-04 | BIIB@2004-01-02 | BIIB | 0.00299 | 44.0% | 0.1314% | 3.3% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.15 | 0.25 | 0.39 |

## Trials

Trials in this window, every evaluation counted: **86,809**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
