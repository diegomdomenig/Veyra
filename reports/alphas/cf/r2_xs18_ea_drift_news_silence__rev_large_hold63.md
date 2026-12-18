# r2_xs18_ea_drift_news_silence__rev_large_hold63

As __rev_large, held flat 63 sessions.

Family XS, catalogue idea XS18; neutralisation: industry+style; window cf (2022-01-03 to 2023-12-29); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **-0.26** |
| Sharpe, gross, unsmoothed | -0.26 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | -0.32 / -0.32 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | -0.25 / -0.25 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 272% / 14% / 51% |
| rank IC (1 session ahead), mean | 0.0004 |
| IC information ratio, annualised | 0.18 |
| IC t-stat (Newey-West, 10 lags) | 0.24 |
| years with positive IC | 100% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0043 / 1.25 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.35 |
| best-net smoothing half-life (sessions) | 2 |
| Sharpe, gross, best-net half-life | -0.32 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.54 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.55 |
| Sharpe, net, traded one session later | -0.56 |
| Sharpe, net of the cost model ($100M) | -0.59 |
| annual return, net of 5 bps | -1.96% |
| daily turnover | 4.3% |
| cost-model cost a year | 0.74% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -1.44% / 0.22% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.84.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | -0.26 | -0.43 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | -0.26 | -0.43 |
| residual Sharpe after momentum and reversal | -0.32 | -0.56 |
| Sharpe, gross, returns clipped at ±30% | -0.25 | -0.42 |
| rank IC x 100 | 0.04 | -0.09 |
| IC t-stat | 0.24 | -0.41 |
| P&L t-stat, gross, unsmoothed | -0.35 | -0.63 |
| Sharpe, gross, best-net half-life | -0.32 | -0.46 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.54 | -0.59 |
| best-net half-life | 2 | 5 |
| style R² | 0.57 | 0.72 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | -0.26 | **-0.32** | 0.16 | 0.00 | 0.05 |
| unsmoothed (h0) | -0.26 | -0.32 | 0.16 | 0.00 | 0.05 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.03 | 0.12 | 0.32 | 0.20 | 0.02 | -0.02 | 0.18 | 0.04 | 0.18 | -0.07 | -0.42 | -0.56 | -0.35 | -0.43 | 0.39 | 0.57 | 0.13 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.55 | -0.26 | -1.99% | 0.79% | 6.3% |
| 2 | -0.54 | -0.32 | -1.96% | 0.54% | 4.3% |
| 5 | -0.55 | -0.35 | -1.99% | 0.45% | 3.5% |
| 10 | -0.62 | -0.44 | -2.24% | 0.40% | 3.1% |
| 20 | -0.73 | -0.57 | -2.67% | 0.36% | 2.9% |
| 40 | -0.83 | -0.67 | -3.04% | 0.34% | 2.7% |
| 60 | -0.88 | -0.72 | -3.22% | 0.33% | 2.6% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.04 | 0.04 | 0.04 | -0.01 | -0.01 | 0.02 | 0.01 | 0.02 | 0.02 | 0.03 | 0.00 | 0.01 | 0.01 | 0.05 | 0.05 | 0.04 | 0.06 | 0.05 | 0.03 | 0.04 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=2).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2022 | 0.08 | -0.26 | -0.53 | -0.26 | -0.53 | -0.38 | -0.58 |
| 2023 | 0.01 | -0.27 | -0.59 | -0.27 | -0.59 | -0.25 | -0.50 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe -0.26

- Top 1% of name-days: 272% of the gross P&L (14% of the absolute contributions); top 10 names: 51%.
- Returns clipped at ±30%: gross Sharpe -0.25 (return a year -0.91% against -0.95%).
- Against the market: long side -1.63% a year (Sharpe -0.43), short side 0.64% (Sharpe 0.30; positive = its names lagged the market); long share 165%. Raw: long -0.73%, short -0.22%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -33% | 0.31% | 0.90 | 0.03 |
| mid | 15% | -0.14% | -0.11 | 0.31 |
| high | 118% | -1.11% | -0.40 | 0.66 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| RNG@2013-09-27 | RNG | -0.224% | 23.6% | 204 |
| Z@2011-07-20 | Z | -0.222% | 23.4% | 486 |
| SEDG@2015-03-26 | SEDG | -0.205% | 21.7% | 482 |
| DXC@2017-04-03 | DXC | 0.195% | -20.6% | 409 |
| ENPH@2012-03-30 | ENPH | -0.178% | 18.9% | 481 |
| AVII@2004-01-02 | SRPT | 0.177% | -18.7% | 465 |
| BEAM@2020-02-06 | BEAM | -0.177% | 18.7% | 112 |
| NVDA@2004-01-02 | NVDA | -0.174% | 18.4% | 493 |
| NVAX@2004-01-02 | NVAX | 0.165% | -17.5% | 77 |
| CVNA@2017-04-28 | CVNA | 0.163% | -17.2% | 254 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2022-02-04 | BILL@2019-12-12 | BILL | 0.00609 | 36.1% | 0.2195% | -11.7% |  |
| 2023-11-02 | CFLT@2021-06-24 | CFLT | 0.00462 | -42.1% | -0.1946% | 10.3% |  |
| 2023-10-27 | GTLS@2006-07-26 | GTLS | 0.00629 | -24.9% | -0.1565% | 8.3% |  |
| 2022-04-20 | NFLX@2004-01-02 | NFLX | 0.00429 | -35.1% | -0.1508% | 8.0% |  |
| 2022-01-28 | PODD@2007-05-15 | PODD | 0.00810 | 18.4% | 0.1488% | -7.9% |  |
| 2023-02-09 | APP@2021-04-15 | APP | -0.00518 | 27.1% | -0.1401% | 7.4% |  |
| 2022-05-13 | AFRM@2021-01-13 | AFRM | 0.00428 | 31.4% | 0.1346% | -7.2% |  |
| 2022-02-08 | PTON@2019-09-26 | PTON | -0.00492 | 25.3% | -0.1243% | 6.6% |  |
| 2023-08-03 | DXC@2017-04-03 | DXC | -0.00421 | -29.4% | 0.1239% | -6.6% |  |
| 2023-02-16 | TOST@2021-09-22 | TOST | 0.00536 | -22.8% | -0.1224% | 6.5% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.33 | -0.22 | 0.38 |

## Trials

Trials in this window, every evaluation counted: **1,856**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
