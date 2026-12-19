# r2_ps33_clv_resid__perp_z

Diagnostic: minus the kernel (k = 3) of CLV net of z alone.

Family PS, catalogue idea PS33; neutralisation: industry+style; window cf (2022-01-03 to 2023-12-29); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.89** |
| Sharpe, gross, unsmoothed | 0.89 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.87 / 0.87 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.92 / 0.92 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 54% / 11% / -10% |
| rank IC (1 session ahead), mean | -0.0008 |
| IC information ratio, annualised | -0.29 |
| IC t-stat (Newey-West, 10 lags) | -0.37 |
| years with positive IC | 0% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | -0.0008 / -0.37 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.21 |
| best-net smoothing half-life (sessions) | 40 |
| Sharpe, gross, best-net half-life | 0.62 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.21 |
| Sharpe, net of 5 bps/side, best-gross half-life | -4.98 |
| Sharpe, net, traded one session later | -0.46 |
| Sharpe, net of the cost model ($100M) | -1.43 |
| annual return, net of 5 bps | -0.43% |
| daily turnover | 11.6% |
| cost-model cost a year | 3.99% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.19% / 1.11% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.83.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.89 | 0.20 |
| best-gross half-life | 0 | 20 |
| Sharpe, gross, unsmoothed | 0.89 | -0.22 |
| residual Sharpe after momentum and reversal | 0.87 | 0.40 |
| Sharpe, gross, returns clipped at ±30% | 0.92 | 0.01 |
| rank IC x 100 | -0.08 | -0.42 |
| IC t-stat | -0.37 | -1.39 |
| P&L t-stat, gross, unsmoothed | 1.21 | -0.34 |
| Sharpe, gross, best-net half-life | 0.62 | 0.15 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.21 | -0.43 |
| best-net half-life | 40 | 40 |
| style R² | 0.23 | 0.25 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.89 | **0.87** | 0.01 | 0.07 | 0.02 |
| unsmoothed (h0) | 0.89 | 0.87 | 0.01 | 0.07 | 0.02 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.00 | 0.12 | 0.01 | 0.08 | 0.01 | 0.34 | -0.24 | 0.01 | -0.22 | -0.19 | -0.01 | -0.08 | -0.16 | -0.05 | -0.09 | 0.23 | -0.35 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -4.98 | 0.89 | -9.10% | 10.46% | 83.0% |
| 2 | -2.79 | 0.36 | -5.18% | 5.60% | 44.4% |
| 5 | -1.72 | 0.42 | -3.23% | 3.77% | 30.0% |
| 10 | -1.06 | 0.49 | -2.04% | 2.73% | 21.7% |
| 20 | -0.56 | 0.56 | -1.12% | 1.97% | 15.7% |
| 40 | -0.21 | 0.62 | -0.43% | 1.46% | 11.6% |
| 60 | -0.42 | 0.31 | -0.86% | 1.25% | 9.9% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.08 | -0.28 | -0.33 | -0.32 | -0.15 | -0.13 | 0.01 | 0.02 | -0.06 | -0.12 | -0.29 | -0.15 | -0.11 | -0.13 | -0.04 | 0.10 | 0.09 | -0.05 | -0.18 | -0.17 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=40).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2022 | -0.02 | 0.77 | -4.31 | 0.77 | -4.31 | 0.55 | -0.27 |
| 2023 | -0.14 | 1.08 | -6.06 | 1.08 | -6.06 | 0.69 | -0.15 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.89

- Top 1% of name-days: 54% of the gross P&L (11% of the absolute contributions); top 10 names: -10%.
- Returns clipped at ±30%: gross Sharpe 0.92 (return a year 1.63% against 1.62%).
- Against the market: long side 0.96% a year (Sharpe 0.93), short side 0.67% (Sharpe 0.63; positive = its names lagged the market); long share 59%. Raw: long 1.87%, short -0.26%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 4% | 0.07% | 0.07 | 0.34 |
| mid | 100% | 1.61% | 1.54 | 0.34 |
| high | -4% | -0.06% | -0.07 | 0.32 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GRPN@2011-11-04 | GRPN | -0.112% | -6.9% | 375 |
| AEHR@2004-01-02 | AEHR | 0.100% | 6.2% | 501 |
| IMGN@2004-01-02 | IMGN | 0.099% | 6.1% | 208 |
| CUTR@2004-03-31 | CUTR | -0.095% | -5.9% | 461 |
| MARA@2014-07-28 | MARA | -0.083% | -5.1% | 480 |
| SHOP@2015-05-21 | SHOP | 0.082% | 5.1% | 501 |
| CHRS@2014-11-06 | CHRS | -0.081% | -5.0% | 374 |
| MYOV@2016-10-27 |  | 0.077% | 4.7% | 299 |
| MYGN@2004-01-02 | MYGN | -0.076% | -4.7% | 501 |
| FCBP@2004-01-02 |  | -0.076% | -4.7% | 483 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2023-03-01 | RETA@2016-05-26 | RETA | -0.00127 | 198.9% | -0.2529% | -7.9% |  |
| 2023-05-03 | IMGN@2004-01-02 | IMGN | 0.00116 | 135.8% | 0.1578% | 4.9% |  |
| 2022-12-19 | SNTA@2007-02-06 | MDGL | -0.00052 | 268.1% | -0.1387% | -4.3% |  |
| 2022-12-07 | RXDX@2021-03-12 | RXDX | -0.00077 | 165.7% | -0.1280% | -4.0% |  |
| 2022-12-16 | MAXR@2017-10-10 | MAXR | 0.00089 | 124.8% | 0.1107% | 3.4% |  |
| 2022-02-09 | ECOL@2004-01-02 | ECOL | 0.00142 | 67.7% | 0.0959% | 3.0% |  |
| 2023-06-26 | FGEN@2014-11-14 | FGEN | 0.00106 | -83.1% | -0.0883% | -2.7% | yes |
| 2023-10-13 | OM@2020-09-15 | OM | -0.00173 | -49.9% | 0.0863% | 2.7% |  |
| 2023-12-27 | CYTK@2004-04-29 | CYTK | 0.00094 | 82.5% | 0.0777% | 2.4% |  |
| 2023-03-13 | FRC@2010-12-09 | FRC | -0.00120 | -61.8% | 0.0745% | 2.3% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.14 | 0.23 | -0.36 |

## Trials

Trials in this window, every evaluation counted: **5,986**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
