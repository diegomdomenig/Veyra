# r2_fc31_cfo_resid_10q__h60

r = SUR(cfo_q / assets[1]) minus its cross-sectional OLS fit on SUR(net_income_q / assets[1]), each session over names whose 10-Q became usable in the last 63 sessions; DECAY(r, 60) from the 10-Q; other names neutral; no position on sessions with fewer than 50 live names (FC31 c).

Family FU-C, catalogue idea FC31; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.93** |
| Sharpe, gross, unsmoothed | 0.93 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.88 / 0.88 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 1.05 / 1.05 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -24% / 12% / 6% |
| rank IC (1 session ahead), mean | 0.0036 |
| IC information ratio, annualised | 2.29 |
| IC t-stat (Newey-West, 10 lags) | 6.42 |
| years with positive IC | 80% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0047 / 6.97 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.83 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.53 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.06 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.17 |
| Sharpe, net, traded one session later | 0.04 |
| Sharpe, net of the cost model ($100M) | -0.30 |
| annual return, net of 5 bps | 0.08% |
| daily turnover | 2.9% |
| cost-model cost a year | 0.84% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.51% / 0.17% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.94.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.93 | 0.75 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.93 | 0.75 |
| residual Sharpe after momentum and reversal | 0.88 | 0.76 |
| Sharpe, gross, returns clipped at ±30% | 1.05 | 0.86 |
| rank IC x 100 | 0.36 | 0.35 |
| IC t-stat | 6.42 | 6.09 |
| P&L t-stat, gross, unsmoothed | 2.83 | 2.29 |
| Sharpe, gross, best-net half-life | 0.53 | 0.32 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.06 | -0.10 |
| best-net half-life | 60 | 60 |
| style R² | 0.19 | 0.20 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.93 | **0.88** | 0.09 | -0.01 | 0.12 |
| unsmoothed (h0) | 0.93 | 0.88 | 0.09 | -0.01 | 0.12 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.03 | -0.08 | 0.00 | -0.01 | -0.02 | -0.13 | 0.37 | 0.03 | 0.09 | 0.06 | -0.09 | -0.13 | -0.01 | -0.09 | 0.19 | 0.19 | 0.08 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.17 | 0.93 | -0.20% | 1.04% | 8.3% |
| 2 | -0.42 | 0.42 | -0.49% | 0.74% | 5.8% |
| 5 | -0.40 | 0.32 | -0.47% | 0.59% | 4.7% |
| 10 | -0.28 | 0.35 | -0.33% | 0.50% | 4.0% |
| 20 | -0.11 | 0.45 | -0.14% | 0.43% | 3.5% |
| 40 | 0.03 | 0.53 | 0.04% | 0.38% | 3.0% |
| 60 | 0.06 | 0.53 | 0.08% | 0.36% | 2.9% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.36 | 0.27 | 0.23 | 0.22 | 0.23 | 0.21 | 0.20 | 0.20 | 0.20 | 0.21 | 0.21 | 0.20 | 0.22 | 0.22 | 0.21 | 0.22 | 0.22 | 0.21 | 0.21 | 0.22 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.29 | 2.57 | 1.52 | 2.57 | 1.52 | 2.70 | 2.28 |
| 2013 | 0.22 | 0.20 | -1.37 | 0.20 | -1.37 | 0.77 | 0.13 |
| 2014 | 0.44 | 1.59 | 0.32 | 1.59 | 0.32 | 0.42 | -0.17 |
| 2015 | 0.56 | 2.83 | 1.55 | 2.83 | 1.55 | 1.43 | 0.88 |
| 2016 | 0.47 | 1.06 | -0.16 | 1.06 | -0.16 | 0.33 | -0.20 |
| 2017 | 0.53 | 0.74 | -0.57 | 0.74 | -0.57 | 0.69 | 0.24 |
| 2018 | 0.63 | 2.82 | 1.57 | 2.82 | 1.57 | 1.87 | 1.37 |
| 2019 | -0.03 | -0.64 | -1.92 | -0.64 | -1.92 | -1.68 | -2.19 |
| 2020 | -0.15 | -2.10 | -2.82 | -2.10 | -2.82 | -2.11 | -2.47 |
| 2021 | 0.60 | 2.38 | 1.34 | 2.38 | 1.34 | 2.09 | 1.67 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.93

- Top 1% of name-days: -24% of the gross P&L (12% of the absolute contributions); top 10 names: 6%.
- Returns clipped at ±30%: gross Sharpe 1.05 (return a year 1.20% against 1.09%).
- Against the market: long side 0.45% a year (Sharpe 0.44), short side 0.64% (Sharpe 0.63; positive = its names lagged the market); long share 41%. Raw: long 8.32%, short -7.23%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 42% | 0.46% | 0.71 | 0.30 |
| mid | 17% | 0.19% | 0.28 | 0.32 |
| high | 40% | 0.44% | 0.62 | 0.39 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| NVAX@2004-01-02 | NVAX | 0.046% | 4.2% | 878 |
| GME@2004-01-02 | GME | -0.043% | -3.9% | 2087 |
| ANR@2005-02-15 | ANR | 0.036% | 3.3% | 503 |
| TSRO@2012-06-28 |  | -0.036% | -3.3% | 1026 |
| CD@2004-01-02 | CAR | -0.033% | -3.0% | 2172 |
| BKS@2004-01-02 | BKS | 0.032% | 2.9% | 1492 |
| BZH@2004-01-02 | BZH | 0.032% | 2.9% | 1965 |
| PRTA@2012-12-21 | PRTA | -0.030% | -2.7% | 1519 |
| DV@2004-01-02 | ATGE | 0.029% | 2.6% | 2262 |
| IMGN@2004-01-02 | IMGN | 0.029% | 2.6% | 933 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-01-27 | GME@2004-01-02 | GME | -0.00158 | 134.8% | -0.2124% | -1.9% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00094 | 193.5% | -0.1828% | -1.7% |  |
| 2012-07-12 | SVU@2004-01-02 | SVU | 0.00306 | -49.1% | -0.1502% | -1.4% |  |
| 2021-01-26 | GME@2004-01-02 | GME | -0.00153 | 92.7% | -0.1421% | -1.3% |  |
| 2021-02-24 | GME@2004-01-02 | GME | -0.00124 | 103.9% | -0.1291% | -1.2% |  |
| 2021-02-02 | GME@2004-01-02 | GME | -0.00204 | -60.0% | 0.1226% | 1.1% |  |
| 2021-01-29 | GME@2004-01-02 | GME | -0.00178 | 67.9% | -0.1206% | -1.1% |  |
| 2012-02-14 | BKS@2004-01-02 | BKS | 0.01279 | 9.3% | 0.1186% | 1.1% |  |
| 2013-11-12 | VNDA@2006-04-12 | VNDA | -0.00116 | 95.9% | -0.1115% | -1.0% |  |
| 2021-11-05 | DCPH@2017-09-28 | DCPH | -0.00144 | -75.5% | 0.1089% | 1.0% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.41 | 0.32 | 0.39 |

## Trials

Trials in this window, every evaluation counted: **73,369**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
