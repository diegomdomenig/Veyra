# r2_fl18_accountability_cluster__b_first_hl42

FL18 accountability cluster: minus the decayed sum of clusters, each an officer change (non-annual-meeting 8-K item 5.02) and an accounting warning (4.02 non-reliance, NT 10-K/10-Q, 10-Q/A, 4.01 auditor change) known within 63 sessions of each other, dated at the later one and weighted by the number of distinct warning kinds in the 126 sessions to it; only pairs where the 5.02 came strictly before the warning; half-life 42 sessions, cut at 168.

Family FL, catalogue idea FL18; neutralisation: industry+style; window cf (2022-01-03 to 2023-12-29); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **1.32** |
| Sharpe, gross, unsmoothed | 1.04 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 1.31 / 1.04 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 1.50 / 1.22 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 100% / 34% / 51% |
| rank IC (1 session ahead), mean | -0.0111 |
| IC information ratio, annualised | -1.19 |
| IC t-stat (Newey-West, 10 lags) | -1.83 |
| years with positive IC | 0% |
| share of names scored exactly 0 (sparse above 50%) | 98% |
| event IC (scored names only), mean / t-stat | -0.0088 / -1.05 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.36 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 1.32 |
| Sharpe, net of 5 bps/side, best-net half-life | 1.12 |
| Sharpe, net of 5 bps/side, best-gross half-life | 1.12 |
| Sharpe, net, traded one session later | 1.07 |
| Sharpe, net of the cost model ($100M) | 0.76 |
| annual return, net of 5 bps | 3.82% |
| daily turnover | 3.2% |
| cost-model cost a year | 1.63% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -1.29% / 5.77% |
| beta to the equal-weighted market | -0.02 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.77.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.32 | 1.19 |
| best-gross half-life | 60 | 10 |
| Sharpe, gross, unsmoothed | 1.04 | 1.14 |
| residual Sharpe after momentum and reversal | 1.31 | 1.39 |
| Sharpe, gross, returns clipped at ±30% | 1.50 | 1.33 |
| rank IC x 100 | -1.11 | -0.09 |
| IC t-stat | -1.83 | -0.24 |
| P&L t-stat, gross, unsmoothed | 1.36 | 1.39 |
| Sharpe, gross, best-net half-life | 1.32 | 1.19 |
| Sharpe, net of 5 bps/side, best-net half-life | 1.12 | 1.08 |
| best-net half-life | 60 | 10 |
| style R² | 0.19 | 0.50 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 1.32 | **1.31** | 0.06 | -0.02 | 0.01 |
| unsmoothed (h0) | 1.04 | 1.04 | -0.00 | 0.02 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.14 | -0.18 | -0.21 | -0.09 | -0.06 | -0.31 | 0.05 | -0.01 | -0.16 | 0.23 | 0.05 | 0.09 | 0.23 | 0.16 | -0.02 | 0.19 | 0.93 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.81 | 1.04 | 3.04% | 0.61% | 4.9% |
| 2 | 0.86 | 1.06 | 3.22% | 0.52% | 4.1% |
| 5 | 0.94 | 1.13 | 3.49% | 0.48% | 3.8% |
| 10 | 0.99 | 1.18 | 3.64% | 0.45% | 3.6% |
| 20 | 1.06 | 1.25 | 3.79% | 0.43% | 3.4% |
| 40 | 1.10 | 1.29 | 3.83% | 0.41% | 3.3% |
| 60 | 1.12 | 1.32 | 3.82% | 0.40% | 3.2% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -1.11 | -1.08 | -1.02 | -0.99 | -1.00 | -1.01 | -1.05 | -1.03 | -1.03 | -0.93 | -0.90 | -0.86 | -0.87 | -0.86 | -0.94 | -0.93 | -0.96 | -0.92 | -0.91 | -0.98 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2022 | -2.06 | 1.88 | 1.68 | 1.15 | 0.91 | 1.88 | 1.68 |
| 2023 | -0.16 | 0.69 | 0.49 | 0.94 | 0.71 | 0.69 | 0.49 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 1.32

- Top 1% of name-days: 100% of the gross P&L (34% of the absolute contributions); top 10 names: 51%.
- Returns clipped at ±30%: gross Sharpe 1.50 (return a year 4.91% against 4.47%).
- Against the market: long side -1.29% a year (Sharpe -0.42), short side 5.77% (Sharpe 1.18; positive = its names lagged the market); long share -29%. Raw: long -0.40%, short 4.87%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 54% | 2.43% | 1.23 | 0.43 |
| mid | 20% | 0.89% | 0.43 | 0.33 |
| high | 26% | 1.15% | 0.46 | 0.24 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| PSAC@2020-09-02 | FFIE | 0.796% | 17.8% | 20 |
| BLNK@2018-02-14 | BLNK | 0.571% | 12.8% | 419 |
| ARRY@2020-10-15 | ARRY | -0.488% | -10.9% | 501 |
| LOKB@2021-01-25 | NVTS | 0.479% | 10.7% | 229 |
| PTAC@2020-01-13 | PRCH | 0.440% | 9.8% | 83 |
| FMCI@2018-09-12 | TTCF | 0.417% | 9.3% | 189 |
| VIH@2020-11-19 | BKKT | 0.397% | 8.9% | 64 |
| EBIX@2004-01-02 | EBIX | 0.394% | 8.8% | 482 |
| SMCI@2007-03-29 | SMCI | -0.363% | -8.1% | 376 |
| ALGM@2020-10-29 | ALGM | -0.353% | -7.9% | 500 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2022-07-25 | SGAM@2020-12-10 | RDBX | -0.00980 | 82.0% | -0.8035% | -9.0% |  |
| 2022-11-07 | DWAC@2021-09-30 | DWAC | -0.01125 | 66.5% | -0.7478% | -8.4% |  |
| 2023-07-21 | DWAC@2021-09-30 | DWAC | -0.01240 | 50.3% | -0.6235% | -7.0% |  |
| 2023-11-15 | EBIX@2004-01-02 | EBIX | -0.00912 | 57.7% | -0.5259% | -5.9% |  |
| 2023-09-27 | PSAC@2020-09-02 | FFIE | -0.01069 | -44.3% | 0.4736% | 5.3% |  |
| 2023-11-02 | LMND@2020-07-02 | LMND | -0.00972 | 47.0% | -0.4569% | -5.1% |  |
| 2022-08-12 | OLO@2021-03-17 | OLO | -0.01156 | -36.4% | 0.4209% | 4.7% |  |
| 2022-07-19 | MARA@2014-07-28 | MARA | -0.01255 | 32.2% | -0.4038% | -4.5% |  |
| 2023-09-13 | PSAC@2020-09-02 | FFIE | -0.01086 | 32.0% | -0.3471% | -3.9% |  |
| 2022-02-23 | VSPR@2020-11-24 | SKIN | -0.01197 | 28.8% | -0.3451% | -3.9% |  |

### Book at the unsmoothed (h=0), gross Sharpe 1.04

- Top 1% of name-days: 127% of the gross P&L (41% of the absolute contributions); top 10 names: -24%.
- Returns clipped at ±30%: gross Sharpe 1.22 (return a year 4.31% against 3.90%).
- Against the market: long side -1.33% a year (Sharpe -0.42), short side 5.26% (Sharpe 1.07; positive = its names lagged the market); long share -34%. Raw: long -0.43%, short 4.33%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 89% | 3.47% | 1.34 | 0.43 |
| mid | 8% | 0.31% | 0.12 | 0.31 |
| high | 3% | 0.12% | 0.05 | 0.25 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| MARA@2014-07-28 | MARA | -1.135% | -29.1% | 481 |
| SMCI@2007-03-29 | SMCI | -0.749% | -19.2% | 376 |
| TGI@2004-01-02 | TGI | -0.716% | -18.3% | 501 |
| PSAC@2020-09-02 | FFIE | 0.684% | 17.5% | 20 |
| ARRY@2020-10-15 | ARRY | -0.580% | -14.9% | 501 |
| BLNK@2018-02-14 | BLNK | 0.575% | 14.7% | 419 |
| ALGM@2020-10-29 | ALGM | -0.572% | -14.7% | 500 |
| EBIX@2004-01-02 | EBIX | 0.558% | 14.3% | 482 |
| CCC@2018-11-02 | CLVT | 0.497% | 12.7% | 501 |
| APPY@2007-08-28 | RIOT | 0.487% | 12.5% | 421 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2022-11-07 | DWAC@2021-09-30 | DWAC | -0.01379 | 66.5% | -0.9164% | -11.8% |  |
| 2023-11-15 | EBIX@2004-01-02 | EBIX | -0.01542 | 57.7% | -0.8890% | -11.5% |  |
| 2022-07-25 | SGAM@2020-12-10 | RDBX | -0.01001 | 82.0% | -0.8204% | -10.6% |  |
| 2023-07-21 | DWAC@2021-09-30 | DWAC | -0.01148 | 50.3% | -0.5776% | -7.4% |  |
| 2023-03-16 | LPSN@2004-01-02 | LPSN | -0.00977 | -57.7% | 0.5640% | 7.3% |  |
| 2023-12-21 | TGI@2004-01-02 | TGI | -0.01711 | 32.9% | -0.5632% | -7.3% |  |
| 2022-02-23 | VSPR@2020-11-24 | SKIN | -0.01811 | 28.8% | -0.5219% | -6.7% |  |
| 2023-03-24 | SI@2019-11-07 | SI | -0.00968 | 52.2% | -0.5054% | -6.5% |  |
| 2023-11-07 | ADTN@2004-01-02 | ADTN | -0.01738 | -26.5% | 0.4599% | 5.9% |  |
| 2023-03-09 | SI@2019-11-07 | SI | -0.01040 | -42.2% | 0.4383% | 5.6% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -1.29 | -1.07 | -0.62 |

## Trials

Trials in this window, every evaluation counted: **848**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
