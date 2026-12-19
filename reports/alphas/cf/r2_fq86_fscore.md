# r2_fq86_fscore

Piotroski F-score: nine yes/no checks (positive NI and CFO, rising ROA, CFO > NI, falling leverage, rising current ratio, no equity issued, rising gross margin, rising asset turnover), changes against 4 quarters earlier; missing check 0.5, at least 6 computable; ex-financials (variant a).

Family FU-Q, catalogue idea FQ86; neutralisation: industry+style; window cf (2022-01-03 to 2023-12-29); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.81** |
| Sharpe, gross, unsmoothed | 0.81 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.81 / 0.81 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.86 / 0.86 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -54% / 10% / 19% |
| rank IC (1 session ahead), mean | 0.0083 |
| IC information ratio, annualised | 2.18 |
| IC t-stat (Newey-West, 10 lags) | 3.00 |
| years with positive IC | 100% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0083 / 3.00 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.08 |
| best-net smoothing half-life (sessions) | 5 |
| Sharpe, gross, best-net half-life | 0.80 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.58 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.56 |
| Sharpe, net, traded one session later | 0.54 |
| Sharpe, net of the cost model ($100M) | 0.38 |
| annual return, net of 5 bps | 1.71% |
| daily turnover | 3.1% |
| cost-model cost a year | 0.99% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.79% / 1.52% |
| beta to the equal-weighted market | -0.02 |
| universe coverage | 78% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.80.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.81 | 0.57 |
| best-gross half-life | 0 | 2 |
| Sharpe, gross, unsmoothed | 0.81 | 0.56 |
| residual Sharpe after momentum and reversal | 0.81 | 0.77 |
| Sharpe, gross, returns clipped at ±30% | 0.86 | 0.61 |
| rank IC x 100 | 0.83 | 1.36 |
| IC t-stat | 3.00 | 3.26 |
| P&L t-stat, gross, unsmoothed | 1.08 | 0.85 |
| Sharpe, gross, best-net half-life | 0.80 | 0.55 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.58 | 0.46 |
| best-net half-life | 5 | 60 |
| style R² | 0.72 | 0.92 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.81 | **0.81** | 0.31 | 0.02 | 0.30 |
| unsmoothed (h0) | 0.81 | 0.81 | 0.31 | 0.02 | 0.30 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.17 | -0.30 | -0.33 | -0.05 | -0.13 | -0.30 | 0.50 | 0.00 | -0.02 | 0.32 | 0.15 | 0.28 | 0.68 | 0.29 | 0.04 | 0.72 | -0.40 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.56 | 0.81 | 1.61% | 0.49% | 3.9% |
| 2 | 0.58 | 0.81 | 1.69% | 0.42% | 3.3% |
| 5 | 0.58 | 0.80 | 1.71% | 0.39% | 3.1% |
| 10 | 0.55 | 0.76 | 1.66% | 0.37% | 3.0% |
| 20 | 0.53 | 0.73 | 1.62% | 0.35% | 2.8% |
| 40 | 0.54 | 0.73 | 1.71% | 0.34% | 2.7% |
| 60 | 0.55 | 0.73 | 1.77% | 0.34% | 2.7% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.83 | 0.77 | 0.76 | 0.77 | 0.78 | 0.79 | 0.80 | 0.79 | 0.75 | 0.76 | 0.75 | 0.76 | 0.80 | 0.78 | 0.76 | 0.74 | 0.71 | 0.69 | 0.72 | 0.75 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=5).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2022 | 0.81 | 0.61 | 0.39 | 0.61 | 0.39 | 0.51 | 0.33 |
| 2023 | 0.84 | 1.20 | 0.87 | 1.20 | 0.87 | 1.31 | 1.04 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.81

- Top 1% of name-days: -54% of the gross P&L (10% of the absolute contributions); top 10 names: 19%.
- Returns clipped at ±30%: gross Sharpe 0.86 (return a year 2.45% against 2.35%).
- Against the market: long side 0.86% a year (Sharpe 0.54), short side 1.44% (Sharpe 0.73; positive = its names lagged the market); long share 37%. Raw: long 1.78%, short 0.57%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 80% | 1.88% | 1.54 | 0.32 |
| mid | 10% | 0.23% | 0.19 | 0.33 |
| high | 10% | 0.24% | 0.20 | 0.35 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| CVNA@2017-04-28 | CVNA | 0.154% | 6.5% | 481 |
| AEHR@2004-01-02 | AEHR | 0.142% | 6.0% | 501 |
| SNTA@2007-02-06 | MDGL | -0.135% | -5.7% | 501 |
| ELF@2016-09-22 | ELF | 0.129% | 5.5% | 501 |
| SNAP@2017-03-02 | SNAP | -0.122% | -5.2% | 501 |
| EVA@2015-04-29 | EVA | 0.116% | 4.9% | 378 |
| ARCT@2017-11-16 | ARCT | 0.087% | 3.7% | 501 |
| CRNCV@2019-09-16 | CRNC | -0.086% | -3.6% | 501 |
| SMCI@2007-03-29 | SMCI | 0.083% | 3.5% | 376 |
| CUTR@2004-03-31 | CUTR | 0.081% | 3.5% | 461 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2022-12-19 | SNTA@2007-02-06 | MDGL | -0.00092 | 268.1% | -0.2470% | -5.3% |  |
| 2022-12-16 | MAXR@2017-10-10 | MAXR | 0.00130 | 124.8% | 0.1627% | 3.5% |  |
| 2023-01-10 | SHC@2020-11-20 | SHC | 0.00136 | 99.7% | 0.1356% | 2.9% |  |
| 2022-09-28 | PRTA@2012-12-21 | PRTA | 0.00142 | 87.5% | 0.1243% | 2.7% |  |
| 2023-03-01 | RETA@2016-05-26 | RETA | -0.00056 | 198.9% | -0.1112% | -2.4% |  |
| 2023-05-03 | IMGN@2004-01-02 | IMGN | -0.00081 | 135.8% | -0.1093% | -2.3% |  |
| 2023-05-04 | EVA@2015-04-29 | EVA | -0.00144 | -67.2% | 0.0970% | 2.1% |  |
| 2022-02-23 | TEN@2004-01-02 | TEN | 0.00095 | 93.9% | 0.0890% | 1.9% |  |
| 2022-12-07 | RXDX@2021-03-12 | RXDX | -0.00053 | 165.7% | -0.0873% | -1.9% |  |
| 2022-03-28 | PLT@2004-01-02 | POLY | 0.00160 | 52.6% | 0.0842% | 1.8% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 1.13 | 0.74 | 0.72 |

## Trials

Trials in this window, every evaluation counted: **6,462**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
