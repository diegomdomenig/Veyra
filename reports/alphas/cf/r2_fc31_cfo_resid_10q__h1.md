# r2_fc31_cfo_resid_10q__h1

r = SUR(cfo_q / assets[1]) minus its cross-sectional OLS fit on SUR(net_income_q / assets[1]), each session over names whose 10-Q became usable in the last 63 sessions; the 10-Q's first session only (DECAY 1); other names neutral; no position on sessions with fewer than 50 live names.

Family FU-C, catalogue idea FC31; neutralisation: industry+style; window cf (2022-01-03 to 2023-12-29); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **2.32** |
| Sharpe, gross, unsmoothed | 2.32 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 2.31 / 2.31 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 2.31 / 2.31 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 8% / 12% / -7% |
| rank IC (1 session ahead), mean | 0.0094 |
| IC information ratio, annualised | 6.44 |
| IC t-stat (Newey-West, 10 lags) | 3.31 |
| years with positive IC | 100% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0440 / 3.61 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.79 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.85 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.53 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.35 |
| Sharpe, net, traded one session later | 0.57 |
| Sharpe, net of the cost model ($100M) | -0.05 |
| annual return, net of 5 bps | 1.15% |
| daily turnover | 3.7% |
| cost-model cost a year | 1.72% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.79% / 1.08% |
| beta to the equal-weighted market | -0.02 |
| universe coverage | 16% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.86.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 2.32 | 2.05 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 2.32 | 2.05 |
| residual Sharpe after momentum and reversal | 2.31 | 1.97 |
| Sharpe, gross, returns clipped at ±30% | 2.31 | 2.05 |
| rank IC x 100 | 0.94 | 0.68 |
| IC t-stat | 3.31 | 2.37 |
| P&L t-stat, gross, unsmoothed | 2.79 | 2.52 |
| Sharpe, gross, best-net half-life | 0.85 | 0.79 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.53 | 0.50 |
| best-net half-life | 60 | 60 |
| style R² | 0.24 | 0.32 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 2.32 | **2.31** | 0.03 | -0.01 | 0.01 |
| unsmoothed (h0) | 2.32 | 2.31 | 0.03 | -0.01 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.22 | -0.15 | 0.12 | 0.08 | -0.02 | -0.13 | 0.41 | 0.04 | 0.07 | 0.10 | -0.10 | -0.12 | 0.06 | -0.07 | 0.15 | 0.24 | 0.70 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.35 | 2.32 | 0.68% | 4.02% | 31.9% |
| 2 | -0.20 | 0.52 | -0.58% | 2.03% | 16.1% |
| 5 | -0.31 | 0.28 | -0.92% | 1.68% | 13.4% |
| 10 | -0.15 | 0.42 | -0.46% | 1.62% | 12.8% |
| 20 | -0.22 | 0.32 | -0.63% | 1.38% | 11.0% |
| 40 | -0.39 | -0.25 | -2.01% | 0.47% | 3.7% |
| 60 | 0.53 | 0.85 | 1.15% | 0.46% | 3.7% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.94 | 0.33 | -0.12 | 0.18 | -0.02 | -0.12 | 0.13 | 0.59 | 0.27 | 0.32 | -0.16 | 0.40 | -0.05 | 0.14 | 0.52 | 0.32 | -0.07 | 0.21 | -0.04 | -0.21 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2022 | 0.98 | 2.74 | 0.87 | 2.74 | 0.87 | 1.22 | 0.86 |
| 2023 | 0.90 | 1.88 | -0.16 | 1.88 | -0.16 | 0.53 | 0.23 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 2.32

- Top 1% of name-days: 8% of the gross P&L (12% of the absolute contributions); top 10 names: -7%.
- Returns clipped at ±30%: gross Sharpe 2.31 (return a year 4.73% against 4.74%).
- Against the market: long side 1.09% a year (Sharpe 0.63), short side 3.70% (Sharpe 2.37; positive = its names lagged the market); long share 23%. Raw: long 2.20%, short 2.55%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 67% | 3.18% | 2.33 | 0.05 |
| mid | -7% | -0.33% | -0.24 | 0.05 |
| high | 40% | 1.90% | 1.57 | 0.05 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ARCT@2017-11-16 | ARCT | 0.465% | 9.8% | 6 |
| RYTM@2017-10-05 | RYTM | -0.395% | -8.3% | 7 |
| MSTR@2004-01-02 | MSTR | 0.308% | 6.5% | 7 |
| RCUS@2018-03-15 | RCUS | -0.293% | -6.2% | 8 |
| AR@2013-10-10 | AR | -0.286% | -6.0% | 7 |
| AMBC@2013-05-01 | AMBC | 0.278% | 5.9% | 8 |
| CVNA@2017-04-28 | CVNA | 0.237% | 5.0% | 5 |
| AXSM@2015-11-19 | AXSM | -0.229% | -4.8% | 8 |
| ALEC@2019-02-07 | ALEC | -0.200% | -4.2% | 8 |
| TXG@2019-09-12 | TXG | -0.194% | -4.1% | 8 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2022-05-11 | RCUS@2018-03-15 | RCUS | 0.02080 | -28.2% | -0.5873% | -6.2% |  |
| 2023-05-02 | CMA@2004-01-02 | CMA | 0.03798 | -12.4% | -0.4719% | -5.0% |  |
| 2022-02-24 | SEDG@2015-03-26 | SEDG | 0.02979 | 14.9% | 0.4426% | 4.7% |  |
| 2023-08-09 | ARCT@2017-11-16 | ARCT | 0.04188 | 10.5% | 0.4378% | 4.6% |  |
| 2022-05-04 | TCMD@2016-07-28 | TCMD | 0.04171 | -8.0% | -0.3355% | -3.6% |  |
| 2023-07-28 | AR@2013-10-10 | AR | -0.06562 | 5.0% | -0.3307% | -3.5% |  |
| 2022-05-12 | CVNA@2017-04-28 | CVNA | 0.01308 | 24.7% | 0.3225% | 3.4% |  |
| 2022-05-05 | FRPT@2014-11-07 | FRPT | -0.02184 | -14.5% | 0.3170% | 3.4% |  |
| 2022-02-24 | MAXR@2017-10-10 | MAXR | 0.02152 | 14.3% | 0.3083% | 3.3% |  |
| 2022-11-10 | ALEC@2019-02-07 | ALEC | -0.01554 | 19.6% | -0.3049% | -3.2% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 1.28 | 0.55 | 1.10 |

## Trials

Trials in this window, every evaluation counted: **5,580**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
