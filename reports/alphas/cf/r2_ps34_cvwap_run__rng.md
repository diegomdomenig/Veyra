# r2_ps34_cvwap_run__rng

Main with c replaced by the range-normalised ln(close/VWAP) / ln(high/low), industry-relative.

Family PS, catalogue idea PS34; neutralisation: industry+style; window cf (2022-01-03 to 2023-12-29); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.71** |
| Sharpe, gross, unsmoothed | 0.71 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.78 / 0.78 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.61 / 0.61 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 59% / 10% / 1% |
| rank IC (1 session ahead), mean | -0.0021 |
| IC information ratio, annualised | -0.67 |
| IC t-stat (Newey-West, 10 lags) | -0.99 |
| years with positive IC | 0% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | -0.0021 / -0.99 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.01 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.70 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.17 |
| Sharpe, net of 5 bps/side, best-gross half-life | -3.13 |
| Sharpe, net, traded one session later | 0.06 |
| Sharpe, net of the cost model ($100M) | -0.64 |
| annual return, net of 5 bps | 0.42% |
| daily turnover | 8.5% |
| cost-model cost a year | 3.06% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.13% / 1.62% |
| beta to the equal-weighted market | 0.04 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.78.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.71 | 0.63 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.71 | 0.63 |
| residual Sharpe after momentum and reversal | 0.78 | 0.03 |
| Sharpe, gross, returns clipped at ±30% | 0.61 | 0.58 |
| rank IC x 100 | -0.21 | -0.25 |
| IC t-stat | -0.99 | -0.89 |
| P&L t-stat, gross, unsmoothed | 1.01 | 1.05 |
| Sharpe, gross, best-net half-life | 0.70 | 0.40 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.17 | 0.02 |
| best-net half-life | 60 | 40 |
| style R² | 0.50 | 0.50 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.71 | **0.78** | 0.02 | 0.37 | 0.45 |
| unsmoothed (h0) | 0.71 | 0.78 | 0.02 | 0.37 | 0.45 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.36 | 0.35 | -0.07 | 0.08 | -0.04 | 0.44 | -0.52 | -0.24 | -0.08 | -0.40 | 0.08 | 0.08 | -0.06 | 0.08 | -0.03 | 0.50 | -0.06 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -3.13 | 0.71 | -6.97% | 8.30% | 65.8% |
| 2 | -1.68 | 0.22 | -4.06% | 4.36% | 34.6% |
| 5 | -1.04 | 0.29 | -2.57% | 3.04% | 24.2% |
| 10 | -0.51 | 0.49 | -1.28% | 2.26% | 17.9% |
| 20 | -0.13 | 0.63 | -0.33% | 1.66% | 13.2% |
| 40 | 0.06 | 0.65 | 0.15% | 1.25% | 9.9% |
| 60 | 0.17 | 0.70 | 0.42% | 1.07% | 8.5% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.21 | -0.36 | -0.41 | -0.33 | -0.28 | -0.12 | -0.15 | -0.15 | -0.12 | -0.12 | -0.19 | -0.04 | 0.05 | 0.05 | 0.16 | 0.12 | 0.01 | 0.02 | 0.12 | 0.05 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2022 | -0.34 | 0.50 | -2.74 | 0.50 | -2.74 | 0.54 | 0.10 |
| 2023 | -0.08 | 1.06 | -3.88 | 1.06 | -3.88 | 1.02 | 0.30 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.71

- Top 1% of name-days: 59% of the gross P&L (10% of the absolute contributions); top 10 names: 1%.
- Returns clipped at ±30%: gross Sharpe 0.61 (return a year 1.35% against 1.58%).
- Against the market: long side 1.15% a year (Sharpe 1.00), short side 0.44% (Sharpe 0.35; positive = its names lagged the market); long share 72%. Raw: long 2.07%, short -0.49%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -16% | -0.25% | -0.23 | 0.34 |
| mid | 141% | 2.22% | 2.08 | 0.34 |
| high | -25% | -0.39% | -0.33 | 0.32 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| MARA@2014-07-28 | MARA | -0.128% | -8.1% | 481 |
| AEHR@2004-01-02 | AEHR | 0.104% | 6.6% | 501 |
| PRVB@2018-07-24 |  | 0.098% | 6.2% | 80 |
| BBIO@2019-06-27 | BBIO | 0.096% | 6.1% | 501 |
| XP@2019-12-11 | XP | 0.086% | 5.4% | 501 |
| TGTX@2013-05-30 | TGTX | 0.085% | 5.4% | 416 |
| APLS@2017-11-09 | APLS | -0.084% | -5.3% | 501 |
| BTAI@2018-03-08 | BTAI | -0.082% | -5.2% | 419 |
| COIN@2021-04-14 | COIN | -0.080% | -5.1% | 438 |
| GH@2018-10-04 | GH | -0.074% | -4.7% | 501 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2023-03-13 | PRVB@2018-07-24 | PRVB | 0.00082 | 259.7% | 0.2130% | 6.8% |  |
| 2022-12-07 | RXDX@2021-03-12 | RXDX | 0.00060 | 165.7% | 0.0996% | 3.2% |  |
| 2023-05-03 | IMGN@2004-01-02 | IMGN | -0.00069 | 135.8% | -0.0937% | -3.0% |  |
| 2022-07-25 | SGAM@2020-12-10 | RDBX | 0.00105 | 82.0% | 0.0863% | 2.7% |  |
| 2023-03-02 | SI@2019-11-07 | SI | 0.00143 | -57.7% | -0.0828% | -2.6% |  |
| 2022-09-28 | PRTA@2012-12-21 | PRTA | -0.00093 | 87.5% | -0.0812% | -2.6% |  |
| 2022-12-16 | MAXR@2017-10-10 | MAXR | 0.00063 | 124.8% | 0.0781% | 2.5% |  |
| 2023-07-17 | BBIO@2019-06-27 | BBIO | 0.00094 | 75.9% | 0.0712% | 2.3% |  |
| 2022-02-09 | ECOL@2004-01-02 | ECOL | 0.00102 | 67.7% | 0.0691% | 2.2% |  |
| 2023-04-17 | RXDX@2021-03-12 | RXDX | 0.00093 | 69.7% | 0.0646% | 2.1% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.46 | 0.28 | -0.53 |

## Trials

Trials in this window, every evaluation counted: **6,126**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
