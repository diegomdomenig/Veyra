# r2_fl49_shelf_runup_hazard__shelf252_used

FL49 used shelves: -1 for a firm whose latest non-automatic shelf (known in the last 252 sessions) has an offering prospectus known since (the complement of the open flag among shelf filers); others 0, sessions with none NaN.

Family FL, catalogue idea FL49; neutralisation: industry+style; window cf (2022-01-03 to 2023-12-29); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=2)** | **1.34** |
| Sharpe, gross, unsmoothed | 1.29 |
| Sharpe, gross, after momentum and reversal (h=2 / h0) | 1.34 / 1.29 |
| Sharpe, gross, returns clipped at ±30% (h=2 / h0) | 1.29 / 1.24 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 152% / 50% / 60% |
| rank IC (1 session ahead), mean | -0.0172 |
| IC information ratio, annualised | -1.52 |
| IC t-stat (Newey-West, 10 lags) | -2.35 |
| years with positive IC | 0% |
| share of names scored exactly 0 (sparse above 50%) | 99% |
| event IC (scored names only), mean / t-stat | 0.0065 / 0.40 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.65 |
| best-net smoothing half-life (sessions) | 2 |
| Sharpe, gross, best-net half-life | 1.34 |
| Sharpe, net of 5 bps/side, best-net half-life | 1.20 |
| Sharpe, net of 5 bps/side, best-gross half-life | 1.20 |
| Sharpe, net, traded one session later | 1.39 |
| Sharpe, net of the cost model ($100M) | 0.65 |
| annual return, net of 5 bps | 7.94% |
| daily turnover | 5.1% |
| cost-model cost a year | 4.26% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -1.62% / 10.46% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 92% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.82.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.34 | 1.24 |
| best-gross half-life | 2 | 2 |
| Sharpe, gross, unsmoothed | 1.29 | 1.21 |
| residual Sharpe after momentum and reversal | 1.34 | 1.43 |
| Sharpe, gross, returns clipped at ±30% | 1.29 | 1.22 |
| rank IC x 100 | -1.72 | -0.45 |
| IC t-stat | -2.35 | -1.34 |
| P&L t-stat, gross, unsmoothed | 1.65 | 1.60 |
| Sharpe, gross, best-net half-life | 1.34 | 1.24 |
| Sharpe, net of 5 bps/side, best-net half-life | 1.20 | 1.17 |
| best-net half-life | 2 | 2 |
| style R² | 0.11 | 0.51 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=2) | 1.34 | **1.34** | -0.01 | 0.04 | 0.00 |
| unsmoothed (h0) | 1.29 | 1.29 | -0.02 | 0.05 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.03 | -0.16 | -0.12 | 0.01 | -0.03 | -0.18 | -0.01 | -0.05 | 0.05 | 0.03 | 0.01 | 0.08 | 0.25 | 0.08 | -0.08 | 0.11 | 1.18 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 1.14 | 1.29 | 7.58% | 0.78% | 6.2% |
| 2 | 1.20 | 1.34 | 7.94% | 0.65% | 5.1% |
| 5 | 1.19 | 1.32 | 7.76% | 0.61% | 4.8% |
| 10 | 1.15 | 1.28 | 7.34% | 0.58% | 4.6% |
| 20 | 1.07 | 1.20 | 6.61% | 0.56% | 4.5% |
| 40 | 1.00 | 1.13 | 5.90% | 0.54% | 4.3% |
| 60 | 1.02 | 1.16 | 5.74% | 0.53% | 4.2% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -1.72 | -1.70 | -1.61 | -1.56 | -1.54 | -1.59 | -1.61 | -1.52 | -1.48 | -1.56 | -1.45 | -1.41 | -1.33 | -1.28 | -1.39 | -1.32 | -1.21 | -1.16 | -1.22 | -1.27 |

## By year

Sharpe gross / net at the best-gross half-life (h=2), unsmoothed (h0) and at the best-net half-life (h=2).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2022 | -2.46 | 1.10 | 0.97 | 1.11 | 0.96 | 1.10 | 0.97 |
| 2023 | -0.97 | 1.65 | 1.50 | 1.54 | 1.38 | 1.65 | 1.50 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=2), gross Sharpe 1.34

- Top 1% of name-days: 152% of the gross P&L (50% of the absolute contributions); top 10 names: 60%.
- Returns clipped at ±30%: gross Sharpe 1.29 (return a year 8.38% against 8.84%).
- Against the market: long side -1.62% a year (Sharpe -0.39), short side 10.46% (Sharpe 1.25; positive = its names lagged the market); long share -18%. Raw: long -0.71%, short 9.55%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 67% | 5.88% | 1.03 | 0.40 |
| mid | 25% | 2.22% | 0.45 | 0.33 |
| high | 8% | 0.73% | 0.24 | 0.27 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| AMTX@2014-06-06 | AMTX | 1.719% | 19.5% | 125 |
| ZNTL@2020-04-03 | ZNTL | 1.383% | 15.7% | 438 |
| CLII@2020-11-20 | EVGO | 1.250% | 14.1% | 272 |
| BTU@2017-04-04 | BTU | -1.205% | -13.6% | 501 |
| GMHI@2019-03-25 | LAZR | 1.032% | 11.7% | 400 |
| NINE@2018-01-19 | NINE | 0.989% | 11.2% | 39 |
| VERV@2021-06-17 | VERV | 0.920% | 10.4% | 291 |
| ALEC@2019-02-07 | ALEC | -0.764% | -8.6% | 501 |
| AAOI@2013-09-26 | AAOI | -0.738% | -8.3% | 82 |
| GPAC@2015-10-29 | PRPL | 0.696% | 7.9% | 83 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2023-01-27 | LCID@2021-07-26 | LCID | -0.03513 | 43.0% | -1.5106% | -8.6% |  |
| 2022-11-07 | VERV@2021-06-17 | VERV | -0.04936 | -30.5% | 1.5048% | 8.6% |  |
| 2022-04-08 | ZNTL@2020-04-03 | ZNTL | -0.04449 | -30.0% | 1.3355% | 7.6% |  |
| 2022-07-20 | AEHR@2004-01-02 | AEHR | -0.04570 | 28.7% | -1.3114% | -7.5% |  |
| 2022-05-02 | FUV@2017-09-21 | FUV | -0.04479 | 22.9% | -1.0264% | -5.8% |  |
| 2022-11-10 | SPAQ@2018-10-02 | FSR | -0.04386 | 22.9% | -1.0038% | -5.7% |  |
| 2023-10-10 | ETNB@2019-11-11 | ETNB | -0.02537 | -37.1% | 0.9403% | 5.4% |  |
| 2023-05-04 | FARO@2004-01-02 | FARO | -0.02129 | -43.5% | 0.9263% | 5.3% |  |
| 2022-03-08 | AMTX@2014-06-06 | AMTX | -0.04348 | 20.7% | -0.9017% | -5.1% |  |
| 2022-11-10 | VERV@2021-06-17 | VERV | -0.04598 | 18.6% | -0.8561% | -4.9% |  |

### Book at the unsmoothed (h=0), gross Sharpe 1.29

- Top 1% of name-days: 155% of the gross P&L (50% of the absolute contributions); top 10 names: 80%.
- Returns clipped at ±30%: gross Sharpe 1.24 (return a year 8.15% against 8.61%).
- Against the market: long side -1.52% a year (Sharpe -0.37), short side 10.15% (Sharpe 1.21; positive = its names lagged the market); long share -18%. Raw: long -0.62%, short 9.23%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 67% | 5.75% | 1.00 | 0.40 |
| mid | 27% | 2.34% | 0.48 | 0.32 |
| high | 6% | 0.53% | 0.17 | 0.27 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| AMTX@2014-06-06 | AMTX | 1.722% | 20.0% | 125 |
| CLII@2020-11-20 | EVGO | 1.254% | 14.6% | 272 |
| BTU@2017-04-04 | BTU | -1.236% | -14.4% | 501 |
| GMHI@2019-03-25 | LAZR | 1.188% | 13.8% | 400 |
| ZNTL@2020-04-03 | ZNTL | 1.102% | 12.8% | 438 |
| VERV@2021-06-17 | VERV | 1.100% | 12.8% | 291 |
| NINE@2018-01-19 | NINE | 0.978% | 11.4% | 39 |
| GPAC@2015-10-29 | PRPL | 0.744% | 8.6% | 83 |
| BBT@2004-01-02 | TFC | 0.712% | 8.3% | 501 |
| AAOI@2013-09-26 | AAOI | -0.700% | -8.1% | 82 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2022-11-07 | VERV@2021-06-17 | VERV | -0.05243 | -30.5% | 1.5987% | 9.3% |  |
| 2023-01-27 | LCID@2021-07-26 | LCID | -0.03473 | 43.0% | -1.4934% | -8.7% |  |
| 2022-04-08 | ZNTL@2020-04-03 | ZNTL | -0.04569 | -30.0% | 1.3715% | 8.0% |  |
| 2022-07-20 | AEHR@2004-01-02 | AEHR | -0.04393 | 28.7% | -1.2607% | -7.4% |  |
| 2022-05-02 | FUV@2017-09-21 | FUV | -0.04479 | 22.9% | -1.0263% | -6.0% |  |
| 2022-03-08 | AMTX@2014-06-06 | AMTX | -0.04813 | 20.7% | -0.9982% | -5.8% |  |
| 2023-05-04 | FARO@2004-01-02 | FARO | -0.02134 | -43.5% | 0.9284% | 5.4% |  |
| 2023-10-10 | ETNB@2019-11-11 | ETNB | -0.02492 | -37.1% | 0.9233% | 5.4% |  |
| 2022-11-10 | SPAQ@2018-10-02 | FSR | -0.03699 | 22.9% | -0.8465% | -4.9% |  |
| 2022-05-09 | AMTX@2014-06-06 | AMTX | -0.07230 | -11.3% | 0.8173% | 4.8% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -1.84 | -1.48 | -1.49 |

## Trials

Trials in this window, every evaluation counted: **3,872**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
