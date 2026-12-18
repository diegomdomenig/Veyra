# r2_pm64_dividend_month_premium__hiyld_w30_yld

Top-third yield payers, window 1-30 sessions, scaled by the yield.

Family PM, catalogue idea PM64; neutralisation: industry+style; window cf (2022-01-03 to 2023-12-29); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.24** |
| Sharpe, gross, unsmoothed | 0.24 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.22 / 0.22 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.18 / 0.18 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 4% / 19% / -88% |
| rank IC (1 session ahead), mean | 0.0014 |
| IC information ratio, annualised | 0.45 |
| IC t-stat (Newey-West, 10 lags) | 0.62 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 83% |
| event IC (scored names only), mean / t-stat | -0.0008 / -0.27 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.35 |
| best-net smoothing half-life (sessions) | 2 |
| Sharpe, gross, best-net half-life | 0.08 |
| Sharpe, net of 5 bps/side, best-net half-life | -1.06 |
| Sharpe, net of 5 bps/side, best-gross half-life | -1.15 |
| Sharpe, net, traded one session later | -1.14 |
| Sharpe, net of the cost model ($100M) | -2.34 |
| annual return, net of 5 bps | -1.47% |
| daily turnover | 10.5% |
| cost-model cost a year | 3.08% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 2.07% / -2.01% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.33.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.24 | 0.28 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.24 | 0.28 |
| residual Sharpe after momentum and reversal | 0.22 | 0.19 |
| Sharpe, gross, returns clipped at ±30% | 0.18 | 0.25 |
| rank IC x 100 | 0.14 | 0.04 |
| IC t-stat | 0.62 | 0.21 |
| P&L t-stat, gross, unsmoothed | 0.35 | 0.40 |
| Sharpe, gross, best-net half-life | 0.08 | -0.33 |
| Sharpe, net of 5 bps/side, best-net half-life | -1.06 | -0.92 |
| best-net half-life | 2 | 60 |
| style R² | 0.06 | 0.45 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.24 | **0.22** | 0.01 | 0.02 | 0.00 |
| unsmoothed (h0) | 0.24 | 0.22 | 0.01 | 0.02 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.05 | -0.07 | 0.07 | -0.01 | 0.04 | -0.02 | 0.03 | -0.02 | 0.12 | -0.06 | 0.03 | -0.08 | 0.02 | -0.03 | 0.00 | 0.06 | -0.92 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.15 | 0.24 | -1.59% | 1.67% | 13.2% |
| 2 | -1.06 | 0.08 | -1.47% | 1.32% | 10.5% |
| 5 | -1.26 | -0.18 | -1.79% | 1.28% | 10.2% |
| 10 | -1.38 | -0.30 | -2.00% | 1.32% | 10.5% |
| 20 | -1.28 | -0.26 | -1.92% | 1.28% | 10.1% |
| 40 | -1.12 | -0.27 | -1.80% | 1.11% | 8.8% |
| 60 | -1.09 | -0.36 | -1.82% | 0.97% | 7.7% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.14 | 0.23 | 0.15 | 0.28 | 0.30 | 0.27 | 0.10 | 0.17 | -0.04 | -0.01 | 0.06 | 0.01 | 0.05 | -0.04 | 0.01 | 0.00 | -0.08 | -0.20 | -0.16 | -0.23 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=2).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2022 | 0.55 | 0.26 | -1.28 | 0.26 | -1.28 | -0.32 | -1.50 |
| 2023 | -0.27 | 0.22 | -1.05 | 0.22 | -1.05 | 0.45 | -0.65 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.24

- Top 1% of name-days: 4% of the gross P&L (19% of the absolute contributions); top 10 names: -88%.
- Returns clipped at ±30%: gross Sharpe 0.18 (return a year 0.24% against 0.33%).
- Against the market: long side 2.40% a year (Sharpe 0.54), short side -2.12% (Sharpe -0.48; positive = its names lagged the market); long share 859%. Raw: long 3.36%, short -3.03%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 204% | 0.67% | 0.67 | 0.33 |
| mid | -39% | -0.13% | -0.14 | 0.31 |
| high | -66% | -0.22% | -0.24 | 0.37 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| SWBI@2020-06-01 | SWBI | -0.180% | -54.6% | 501 |
| GPS@2004-01-02 | GPS | -0.173% | -52.6% | 501 |
| RILY@2015-07-16 | RILY | 0.167% | 50.5% | 397 |
| FCBP@2004-01-02 |  | 0.166% | 50.5% | 501 |
| FRG@2019-11-15 |  | -0.159% | -48.3% | 294 |
| EGLE@2005-06-23 | EGLE | 0.154% | 46.7% | 418 |
| JW.A@2004-01-02 | WLY | -0.150% | -45.6% | 501 |
| ETH@2004-01-02 | ETD | 0.144% | 43.8% | 501 |
| RCII@2004-01-02 | UPBD | -0.139% | -42.0% | 501 |
| PKG@2004-01-02 | PKG | -0.120% | -36.5% | 501 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2023-08-04 | TDS@2004-01-02 | TDS | 0.00360 | 87.8% | 0.3161% | 48.2% |  |
| 2023-05-04 | EVA@2015-04-29 | EVA | 0.00296 | -67.2% | -0.1989% | -30.4% |  |
| 2022-02-24 | SJI@2004-01-02 | SJI | 0.00394 | 39.9% | 0.1569% | 23.9% |  |
| 2023-05-05 | FCBP@2004-01-02 | PACW | 0.00173 | 81.7% | 0.1415% | 21.6% |  |
| 2022-11-03 | LNC@2004-01-02 | LNC | -0.00344 | -33.1% | 0.1140% | 17.4% |  |
| 2023-03-13 | CMA@2004-01-02 | CMA | 0.00403 | -27.7% | -0.1115% | -17.0% |  |
| 2023-08-08 | TDS@2004-01-02 | TDS | 0.00365 | 28.7% | 0.1048% | 16.0% |  |
| 2023-02-02 | HBI@2006-09-06 | HBI | 0.00362 | -27.9% | -0.1010% | -15.4% |  |
| 2023-03-01 | BGS@2007-05-23 | BGS | 0.00354 | 28.5% | 0.1009% | 15.4% |  |
| 2023-05-03 | RUTH@2005-08-09 | RUTH | -0.00296 | 34.0% | -0.1007% | -15.4% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.43 | 0.37 | -0.23 |

## Trials

Trials in this window, every evaluation counted: **4,152**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
