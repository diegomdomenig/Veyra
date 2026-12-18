# r2_pa20_midspectrum_pc_flow__k2_15_1530

Continuation of PCs 2-15 (market factor out) with the partial day t to 15:30 as the newer of the 2 days.

Family PX-A, catalogue idea PA20; neutralisation: industry+style; window cf (2022-01-03 to 2023-12-29); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.09** |
| Sharpe, gross, unsmoothed | 0.09 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.20 / 0.20 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.11 / 0.11 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 455% / 12% / -5% |
| rank IC (1 session ahead), mean | -0.0032 |
| IC information ratio, annualised | -0.61 |
| IC t-stat (Newey-West, 10 lags) | -0.88 |
| years with positive IC | 0% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | -0.0032 / -0.88 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.13 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.08 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.31 |
| Sharpe, net of 5 bps/side, best-gross half-life | -3.09 |
| Sharpe, net, traded one session later | -0.32 |
| Sharpe, net of the cost model ($100M) | -1.08 |
| annual return, net of 5 bps | -1.41% |
| daily turnover | 12.1% |
| cost-model cost a year | 5.02% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -0.11% / 0.48% |
| beta to the equal-weighted market | -0.06 |
| universe coverage | 99% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.85.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.09 | 0.04 |
| best-gross half-life | 0 | 60 |
| Sharpe, gross, unsmoothed | 0.09 | -0.22 |
| residual Sharpe after momentum and reversal | 0.20 | 0.18 |
| Sharpe, gross, returns clipped at ±30% | 0.11 | 0.05 |
| rank IC x 100 | -0.32 | -0.54 |
| IC t-stat | -0.88 | -1.09 |
| P&L t-stat, gross, unsmoothed | 0.13 | -0.33 |
| Sharpe, gross, best-net half-life | 0.08 | 0.04 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.31 | -0.15 |
| best-net half-life | 60 | 60 |
| style R² | 0.62 | 0.87 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.09 | **0.20** | -0.11 | -0.33 | 0.12 |
| unsmoothed (h0) | 0.09 | 0.20 | -0.11 | -0.33 | 0.12 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.33 | -0.41 | -0.20 | -0.06 | -0.08 | -0.38 | 0.56 | 0.17 | -0.11 | 0.43 | 0.17 | 0.33 | 0.48 | 0.31 | -0.08 | 0.62 | -1.48 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -3.09 | 0.09 | -12.41% | 12.53% | 99.4% |
| 2 | -1.88 | -0.08 | -7.91% | 7.31% | 58.0% |
| 5 | -1.18 | 0.07 | -4.90% | 4.93% | 39.1% |
| 10 | -0.87 | 0.04 | -3.62% | 3.55% | 28.2% |
| 20 | -0.73 | -0.08 | -3.14% | 2.54% | 20.2% |
| 40 | -0.51 | -0.04 | -2.26% | 1.82% | 14.4% |
| 60 | -0.31 | 0.08 | -1.41% | 1.52% | 12.1% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.32 | -0.52 | 0.34 | 0.33 | -0.14 | -0.18 | 0.28 | 0.44 | -0.16 | 0.03 | -0.13 | 0.20 | 0.40 | 0.19 | -0.33 | -0.39 | -0.21 | 0.04 | -0.11 | -0.46 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2022 | -0.22 | 0.57 | -2.15 | 0.57 | -2.15 | 0.40 | 0.07 |
| 2023 | -0.43 | -0.61 | -4.57 | -0.61 | -4.57 | -0.46 | -0.98 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.09

- Top 1% of name-days: 455% of the gross P&L (12% of the absolute contributions); top 10 names: -5%.
- Returns clipped at ±30%: gross Sharpe 0.11 (return a year 0.44% against 0.36%).
- Against the market: long side -0.85% a year (Sharpe -0.39), short side 1.21% (Sharpe 0.48; positive = its names lagged the market); long share -232%. Raw: long 0.08%, short 0.28%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -407% | -1.48% | -0.93 | 0.34 |
| mid | 325% | 1.18% | 0.72 | 0.34 |
| high | 182% | 0.66% | 0.37 | 0.32 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ICPT@2012-10-11 | ICPT | -0.127% | -35.0% | 443 |
| ACMR@2017-11-03 | ACMR | 0.119% | 32.6% | 501 |
| AEHR@2004-01-02 | AEHR | 0.116% | 32.0% | 501 |
| SI@2019-11-07 | SI | -0.116% | -32.0% | 314 |
| PRVB@2018-07-24 | PRVB | -0.109% | -29.9% | 57 |
| WRLD@2004-01-02 | WRLD | 0.098% | 27.0% | 501 |
| CVAC@2020-08-14 | CVAC | 0.095% | 26.2% | 501 |
| UUUU@2013-12-04 | UUUU | -0.095% | -26.1% | 476 |
| TRUP@2014-07-18 | TRUP | -0.094% | -25.8% | 501 |
| WFRD@2021-06-02 | WFRD | 0.093% | 25.7% | 393 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2023-03-13 | PRVB@2018-07-24 | PRVB | -0.00083 | 259.7% | -0.2167% | -30.0% |  |
| 2022-12-19 | SNTA@2007-02-06 | MDGL | 0.00077 | 268.1% | 0.2065% | 28.6% |  |
| 2023-01-10 | SHC@2020-11-20 | SHC | 0.00157 | 99.7% | 0.1565% | 21.7% |  |
| 2022-12-07 | RXDX@2021-03-12 | RXDX | -0.00093 | 165.7% | -0.1546% | -21.4% |  |
| 2023-06-26 | FGEN@2014-11-14 | FGEN | 0.00169 | -83.1% | -0.1401% | -19.4% | yes |
| 2023-05-04 | EVA@2015-04-29 | EVA | -0.00165 | -67.2% | 0.1108% | 15.3% |  |
| 2023-06-08 | CVNA@2017-04-28 | CVNA | -0.00189 | 56.0% | -0.1057% | -14.6% |  |
| 2022-06-03 | TPTX@2019-04-17 | TPTX | -0.00076 | 118.4% | -0.0903% | -12.5% |  |
| 2022-11-10 | RUBI@2014-04-02 | MGNI | -0.00137 | 65.6% | -0.0896% | -12.4% |  |
| 2023-11-30 | IMGN@2004-01-02 | IMGN | -0.00107 | 82.8% | -0.0884% | -12.2% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.82 | -0.16 | -0.24 |

## Trials

Trials in this window, every evaluation counted: **2,696**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
