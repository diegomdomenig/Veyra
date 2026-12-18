# r2_pm64_dividend_month_premium__hiyld_w30_payers

Top-third yield payers only (others out of the book), window 1-30 sessions.

Family PM, catalogue idea PM64; neutralisation: industry+style; window cf (2022-01-03 to 2023-12-29); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=20)** | **0.09** |
| Sharpe, gross, unsmoothed | 0.08 |
| Sharpe, gross, after momentum and reversal (h=20 / h0) | 0.09 / 0.07 |
| Sharpe, gross, returns clipped at ±30% (h=20 / h0) | 0.09 / 0.02 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -15% / 15% / 915% |
| rank IC (1 session ahead), mean | -0.0013 |
| IC information ratio, annualised | -0.56 |
| IC t-stat (Newey-West, 10 lags) | -0.82 |
| years with positive IC | 0% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | -0.0002 / -0.07 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.12 |
| best-net smoothing half-life (sessions) | 40 |
| Sharpe, gross, best-net half-life | 0.02 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.82 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.84 |
| Sharpe, net, traded one session later | -0.84 |
| Sharpe, net of the cost model ($100M) | -1.55 |
| annual return, net of 5 bps | -1.40% |
| daily turnover | 9.4% |
| cost-model cost a year | 2.46% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 2.19% / -2.20% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.88.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.09 | 0.02 |
| best-gross half-life | 20 | 0 |
| Sharpe, gross, unsmoothed | 0.08 | 0.02 |
| residual Sharpe after momentum and reversal | 0.09 | -0.03 |
| Sharpe, gross, returns clipped at ±30% | 0.09 | -0.06 |
| rank IC x 100 | -0.13 | -0.08 |
| IC t-stat | -0.82 | -0.46 |
| P&L t-stat, gross, unsmoothed | 0.12 | 0.03 |
| Sharpe, gross, best-net half-life | 0.02 | -0.08 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.82 | -0.74 |
| best-net half-life | 40 | 60 |
| style R² | 0.04 | 0.16 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=20) | 0.09 | **0.09** | 0.01 | -0.02 | 0.01 |
| unsmoothed (h0) | 0.08 | 0.07 | 0.01 | 0.01 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.09 | -0.11 | -0.01 | -0.05 | 0.08 | -0.07 | 0.09 | 0.10 | -0.02 | 0.02 | 0.02 | 0.01 | -0.04 | 0.05 | 0.01 | 0.04 | -0.88 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.34 | 0.08 | -2.06% | 1.93% | 15.3% |
| 2 | -1.08 | 0.02 | -1.67% | 1.45% | 11.5% |
| 5 | -0.93 | 0.05 | -1.52% | 1.35% | 10.7% |
| 10 | -0.87 | 0.08 | -1.47% | 1.36% | 10.8% |
| 20 | -0.84 | 0.09 | -1.42% | 1.31% | 10.4% |
| 40 | -0.82 | 0.02 | -1.40% | 1.19% | 9.4% |
| 60 | -0.84 | -0.08 | -1.47% | 1.08% | 8.5% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.13 | -0.09 | -0.08 | -0.08 | -0.07 | -0.09 | -0.12 | -0.09 | 0.04 | 0.02 | 0.01 | 0.01 | -0.01 | 0.04 | 0.03 | -0.06 | -0.07 | 0.02 | 0.05 | 0.10 |

## By year

Sharpe gross / net at the best-gross half-life (h=20), unsmoothed (h0) and at the best-net half-life (h=40).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2022 | -0.25 | -0.72 | -1.70 | -0.43 | -1.92 | -0.67 | -1.54 |
| 2023 | -0.01 | 0.82 | -0.07 | 0.54 | -0.82 | 0.66 | -0.15 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=20), gross Sharpe 0.09

- Top 1% of name-days: -15% of the gross P&L (15% of the absolute contributions); top 10 names: 915%.
- Returns clipped at ±30%: gross Sharpe 0.09 (return a year 0.14% against 0.15%).
- Against the market: long side 1.86% a year (Sharpe 0.33), short side -1.75% (Sharpe -0.32; positive = its names lagged the market); long share 1818%. Raw: long 2.82%, short -2.67%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 336% | 0.49% | 0.37 | 0.32 |
| mid | 5% | 0.01% | 0.01 | 0.30 |
| high | -242% | -0.36% | -0.33 | 0.38 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| RCII@2004-01-02 | UPBD | -0.306% | -207.8% | 501 |
| LNC@2004-01-02 | LNC | 0.267% | 181.5% | 501 |
| FCBP@2004-01-02 |  | 0.266% | 180.8% | 501 |
| UNM@2004-01-02 | UNM | 0.245% | 166.5% | 501 |
| MAN@2004-01-02 | MAN | 0.243% | 165.2% | 501 |
| BLI@2004-01-02 | BIG | 0.221% | 150.5% | 461 |
| ALLY@2014-04-10 | ALLY | 0.211% | 143.6% | 501 |
| COLB@2004-01-02 | COLB | 0.203% | 137.7% | 501 |
| TDS@2004-01-02 | TDS | -0.202% | -137.4% | 501 |
| CBRL@2004-01-02 | CBRL | 0.198% | 134.5% | 501 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2023-05-05 | FCBP@2004-01-02 | PACW | 0.00500 | 81.7% | 0.4082% | 139.7% |  |
| 2023-08-04 | TDS@2004-01-02 | TDS | -0.00348 | 87.8% | -0.3058% | -104.6% |  |
| 2023-05-04 | FCBP@2004-01-02 | PACW | 0.00477 | -50.6% | -0.2413% | -82.6% |  |
| 2023-05-04 | FTN@2004-01-02 | FHN | -0.00673 | -33.2% | 0.2232% | 76.4% |  |
| 2023-05-31 | AAP@2004-01-02 | AAP | -0.00584 | -35.0% | 0.2045% | 70.0% |  |
| 2023-05-05 | RILY@2015-07-16 | RILY | -0.00661 | 30.6% | -0.2020% | -69.1% |  |
| 2023-02-28 | TTEC@2004-01-02 | TTEC | -0.01264 | -15.9% | 0.2010% | 68.8% |  |
| 2023-04-25 | HMST@2012-02-10 | HMST | 0.00546 | -35.2% | -0.1924% | -65.8% |  |
| 2023-08-29 | BLI@2004-01-02 | BIG | -0.00707 | 26.8% | -0.1892% | -64.7% |  |
| 2023-03-13 | CMA@2004-01-02 | CMA | 0.00619 | -27.7% | -0.1713% | -58.6% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.08

- Top 1% of name-days: 1000% of the gross P&L (8% of the absolute contributions); top 10 names: -761%.
- Returns clipped at ±30%: gross Sharpe 0.02 (return a year 0.02% against 0.12%).
- Against the market: long side 2.64% a year (Sharpe 0.46), short side -2.61% (Sharpe -0.46; positive = its names lagged the market); long share 8075%. Raw: long 3.63%, short -3.51%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 321% | 0.39% | 0.33 | 0.31 |
| mid | -172% | -0.21% | -0.18 | 0.30 |
| high | -49% | -0.06% | -0.06 | 0.39 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| RCII@2004-01-02 | UPBD | -0.338% | -280.8% | 389 |
| JW.A@2004-01-02 | WLY | -0.210% | -174.6% | 422 |
| FCBP@2004-01-02 | PACW | 0.210% | 174.2% | 250 |
| SWBI@2020-06-01 | SWBI | -0.196% | -163.1% | 370 |
| PKG@2004-01-02 | PKG | -0.193% | -160.5% | 492 |
| GPS@2004-01-02 | GPS | -0.190% | -157.9% | 499 |
| GES@2004-01-02 | GES | 0.180% | 149.7% | 501 |
| CVBF@2004-01-02 | CVBF | -0.180% | -149.2% | 501 |
| KMT@2004-01-02 | KMT | 0.172% | 143.2% | 240 |
| SSW@2005-08-09 |  | -0.171% | -142.5% | 314 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2022-02-24 | SJI@2004-01-02 | SJI | 0.00501 | 39.9% | 0.1996% | 83.5% |  |
| 2023-08-04 | TDS@2004-01-02 | TDS | 0.00225 | 87.8% | 0.1976% | 82.6% |  |
| 2022-11-03 | LNC@2004-01-02 | LNC | -0.00525 | -33.1% | 0.1740% | 72.7% |  |
| 2023-11-09 | TTEC@2004-01-02 | TTEC | -0.00590 | -29.4% | 0.1734% | 72.5% |  |
| 2023-05-05 | FCBP@2004-01-02 | PACW | 0.00207 | 81.7% | 0.1688% | 70.6% |  |
| 2023-03-01 | BGS@2007-05-23 | BGS | 0.00554 | 28.5% | 0.1578% | 66.0% |  |
| 2023-03-13 | CMA@2004-01-02 | CMA | 0.00565 | -27.7% | -0.1564% | -65.4% |  |
| 2022-08-05 | SSW@2005-08-09 | ATCO | -0.00637 | 22.9% | -0.1460% | -61.0% |  |
| 2023-09-20 | SCS@2004-01-02 | SCS | 0.00729 | 19.3% | 0.1407% | 58.8% |  |
| 2023-05-31 | AAP@2004-01-02 | AAP | -0.00396 | -35.0% | 0.1389% | 58.1% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.05 | -0.17 | -0.18 |

## Trials

Trials in this window, every evaluation counted: **4,138**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
