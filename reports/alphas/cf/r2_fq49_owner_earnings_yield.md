# r2_fq49_owner_earnings_yield

Owner earnings yield: (TTM operating cash flow - stock pay - maintenance capex (min of capex and D&A) + after-tax interest expense) / enterprise value at the previous close; ex-financials (variant a).

Family FU-Q, catalogue idea FQ49; neutralisation: industry+style; window cf (2022-01-03 to 2023-12-29); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.88** |
| Sharpe, gross, unsmoothed | 0.88 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.84 / 0.84 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.95 / 0.95 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -56% / 11% / -10% |
| rank IC (1 session ahead), mean | 0.0110 |
| IC information ratio, annualised | 1.96 |
| IC t-stat (Newey-West, 10 lags) | 2.60 |
| years with positive IC | 100% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0110 / 2.60 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.15 |
| best-net smoothing half-life (sessions) | 0 |
| Sharpe, gross, best-net half-life | 0.88 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.70 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.70 |
| Sharpe, net, traded one session later | 0.61 |
| Sharpe, net of the cost model ($100M) | 0.48 |
| annual return, net of 5 bps | 2.82% |
| daily turnover | 3.9% |
| cost-model cost a year | 1.38% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 2.37% / 1.20% |
| beta to the equal-weighted market | -0.02 |
| universe coverage | 78% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.79.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.88 | 0.63 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.88 | 0.63 |
| residual Sharpe after momentum and reversal | 0.84 | 0.85 |
| Sharpe, gross, returns clipped at ±30% | 0.95 | 0.69 |
| rank IC x 100 | 1.10 | 1.76 |
| IC t-stat | 2.60 | 2.85 |
| P&L t-stat, gross, unsmoothed | 1.15 | 0.97 |
| Sharpe, gross, best-net half-life | 0.88 | 0.63 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.70 | 0.54 |
| best-net half-life | 0 | 0 |
| style R² | 0.81 | 0.93 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.88 | **0.84** | 0.19 | 0.03 | 0.06 |
| unsmoothed (h0) | 0.88 | 0.84 | 0.19 | 0.03 | 0.06 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.12 | -0.30 | -0.45 | -0.13 | -0.15 | -0.21 | 0.25 | -0.01 | -0.04 | 0.28 | 0.36 | 0.50 | 0.79 | 0.49 | -0.16 | 0.81 | -0.48 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.70 | 0.88 | 2.82% | 0.50% | 3.9% |
| 2 | 0.67 | 0.83 | 2.72% | 0.39% | 3.1% |
| 5 | 0.67 | 0.82 | 2.74% | 0.36% | 2.9% |
| 10 | 0.66 | 0.80 | 2.67% | 0.35% | 2.7% |
| 20 | 0.65 | 0.79 | 2.64% | 0.34% | 2.7% |
| 40 | 0.62 | 0.76 | 2.54% | 0.33% | 2.7% |
| 60 | 0.58 | 0.72 | 2.42% | 0.34% | 2.7% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 1.10 | 1.00 | 0.95 | 0.94 | 0.94 | 0.94 | 0.96 | 0.94 | 0.87 | 0.87 | 0.87 | 0.86 | 0.89 | 0.88 | 0.88 | 0.84 | 0.81 | 0.78 | 0.85 | 0.92 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=0).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2022 | 1.54 | 1.26 | 1.10 | 1.26 | 1.10 | 1.26 | 1.10 |
| 2023 | 0.66 | 0.34 | 0.11 | 0.34 | 0.11 | 0.34 | 0.11 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.88

- Top 1% of name-days: -56% of the gross P&L (11% of the absolute contributions); top 10 names: -10%.
- Returns clipped at ±30%: gross Sharpe 0.95 (return a year 3.78% against 3.56%).
- Against the market: long side 2.37% a year (Sharpe 1.01), short side 1.20% (Sharpe 0.48; positive = its names lagged the market); long share 66%. Raw: long 3.30%, short 0.27%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 45% | 1.62% | 0.90 | 0.37 |
| mid | 15% | 0.54% | 0.32 | 0.33 |
| high | 40% | 1.41% | 1.03 | 0.29 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| EVA@2015-04-29 | EVA | 0.186% | 5.2% | 378 |
| CVNA@2017-04-28 | CVNA | 0.157% | 4.4% | 480 |
| MRVI@2020-11-20 | MRVI | -0.130% | -3.6% | 460 |
| EBIX@2004-01-02 | EBIX | -0.126% | -3.5% | 482 |
| SNTA@2007-02-06 | MDGL | -0.120% | -3.4% | 501 |
| ALEC@2019-02-07 | ALEC | -0.120% | -3.4% | 501 |
| DISH@2004-01-02 | DISH | -0.113% | -3.2% | 461 |
| RETA@2016-05-26 |  | -0.111% | -3.1% | 436 |
| WOW@2017-05-25 | WOW | 0.104% | 2.9% | 357 |
| CTRN@2005-05-18 | CTRN | -0.097% | -2.7% | 501 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2022-12-19 | SNTA@2007-02-06 | MDGL | -0.00088 | 268.1% | -0.2360% | -3.3% |  |
| 2023-03-13 | PRVB@2018-07-24 | PRVB | -0.00082 | 259.7% | -0.2119% | -3.0% |  |
| 2023-11-15 | EBIX@2004-01-02 | EBIX | 0.00277 | 57.7% | 0.1600% | 2.3% |  |
| 2022-12-16 | MAXR@2017-10-10 | MAXR | 0.00109 | 124.8% | 0.1365% | 1.9% |  |
| 2022-12-07 | RXDX@2021-03-12 | RXDX | -0.00079 | 165.7% | -0.1302% | -1.8% |  |
| 2022-11-10 | RUBI@2014-04-02 | MGNI | 0.00191 | 65.6% | 0.1253% | 1.8% |  |
| 2023-05-04 | EVA@2015-04-29 | EVA | -0.00173 | -67.2% | 0.1162% | 1.6% |  |
| 2023-03-01 | RETA@2016-05-26 | RETA | -0.00058 | 198.9% | -0.1150% | -1.6% |  |
| 2023-08-04 | DEPO@2004-01-02 | ASRT | 0.00228 | -45.6% | -0.1041% | -1.5% |  |
| 2023-05-03 | IMGN@2004-01-02 | IMGN | -0.00076 | 135.8% | -0.1030% | -1.5% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 1.32 | 1.11 | 0.68 |

## Trials

Trials in this window, every evaluation counted: **4,236**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
