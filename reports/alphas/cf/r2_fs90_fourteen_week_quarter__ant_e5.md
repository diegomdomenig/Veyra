# r2_fs90_fourteen_week_quarter__ant_e5

Anticipation leg alone, entry 5 sessions before the expected release.

Family FU-S, catalogue idea FS90; neutralisation: industry+style; window cf (2022-01-03 to 2023-12-29); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **1.40** |
| Sharpe, gross, unsmoothed | 1.40 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 1.42 / 1.42 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 1.41 / 1.41 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 76% / 62% / 88% |
| rank IC (1 session ahead), mean | 0.0276 |
| IC information ratio, annualised | 2.80 |
| IC t-stat (Newey-West, 10 lags) | 1.83 |
| years with positive IC | 100% |
| share of names scored exactly 0 (sparse above 50%) | 100% |
| event IC (scored names only), mean / t-stat | 0.1328 / 3.90 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.02 |
| best-net smoothing half-life (sessions) | 0 |
| Sharpe, gross, best-net half-life | 1.40 |
| Sharpe, net of 5 bps/side, best-net half-life | 1.27 |
| Sharpe, net of 5 bps/side, best-gross half-life | 1.27 |
| Sharpe, net, traded one session later | 0.73 |
| Sharpe, net of the cost model ($100M) | -0.19 |
| annual return, net of 5 bps | 8.20% |
| daily turnover | 6.8% |
| cost-model cost a year | 10.27% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 7.07% / 2.02% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 17% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.96.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.40 | 1.25 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 1.40 | 1.25 |
| residual Sharpe after momentum and reversal | 1.42 | 1.25 |
| Sharpe, gross, returns clipped at ±30% | 1.41 | 1.23 |
| rank IC x 100 | 2.76 | 1.06 |
| IC t-stat | 1.83 | 1.84 |
| P&L t-stat, gross, unsmoothed | 2.02 | 1.76 |
| Sharpe, gross, best-net half-life | 1.40 | 1.25 |
| Sharpe, net of 5 bps/side, best-net half-life | 1.27 | 1.15 |
| best-net half-life | 0 | 0 |
| style R² | 0.03 | 0.02 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 1.40 | **1.42** | -0.00 | -0.11 | 0.00 |
| unsmoothed (h0) | 1.40 | 1.42 | -0.00 | -0.11 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.01 | -0.04 | -0.00 | 0.03 | -0.08 | -0.13 | -0.01 | 0.03 | -0.02 | 0.05 | -0.05 | 0.01 | 0.06 | 0.01 | 0.01 | 0.03 | 1.41 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 1.27 | 1.40 | 8.20% | 0.85% | 6.8% |
| 2 | 0.70 | 0.82 | 4.13% | 0.71% | 5.6% |
| 5 | 0.50 | 0.61 | 2.98% | 0.62% | 5.0% |
| 10 | 0.22 | 0.34 | 1.41% | 0.65% | 5.1% |
| 20 | 0.24 | 0.36 | 1.65% | 0.67% | 5.3% |
| 40 | -0.27 | -0.12 | -1.49% | 0.60% | 4.7% |
| 60 | 0.05 | 0.21 | 0.27% | 0.53% | 4.2% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 2.76 | 1.53 | 1.36 | 1.05 | -0.99 | -0.50 | -0.30 | -0.24 | 0.66 | 0.95 | -0.82 | -1.57 | -1.98 | -0.82 | -0.30 | -0.79 | -0.97 | -0.60 | 0.32 | -0.44 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=0).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2022 | 3.95 | 0.37 | 0.26 | 0.37 | 0.26 | 0.37 | 0.26 |
| 2023 | 1.83 | 2.15 | 2.00 | 2.15 | 2.00 | 2.15 | 2.00 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 1.40

- Top 1% of name-days: 76% of the gross P&L (62% of the absolute contributions); top 10 names: 88%.
- Returns clipped at ±30%: gross Sharpe 1.41 (return a year 8.22% against 9.09%).
- Against the market: long side 7.07% a year (Sharpe 1.07), short side 2.02% (Sharpe 0.93; positive = its names lagged the market); long share 78%. Raw: long 5.49%, short 3.59%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 9% | 0.80% | 0.16 | 0.06 |
| mid | 96% | 8.76% | 1.43 | 0.05 |
| high | -5% | -0.47% | -0.26 | 0.04 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| SVFC@2021-03-09 | SYM | 3.374% | 37.1% | 12 |
| UCTT@2004-03-25 | UCTT | -1.498% | -16.5% | 82 |
| SAM@2004-01-02 | SAM | 1.378% | 15.2% | 82 |
| ALGM@2020-10-29 | ALGM | 1.103% | 12.1% | 82 |
| MLI@2004-01-02 | MLI | 1.093% | 12.0% | 82 |
| ODP@2004-01-02 | ODP | 1.039% | 11.4% | 56 |
| LZB@2004-01-02 | LZB | 0.957% | 10.5% | 82 |
| CENTA@2007-02-06 | CENTA | -0.865% | -9.5% | 82 |
| FORM@2004-01-02 | FORM | 0.772% | 8.5% | 82 |
| LSTR@2004-01-02 | LSTR | 0.667% | 7.3% | 82 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2023-11-21 | SVFC@2021-03-09 | SYM | 0.16692 | 40.2% | 6.7020% | 37.1% |  |
| 2022-06-22 | LZB@2004-01-02 | LZB | 0.39862 | 7.9% | 3.1392% | 17.4% |  |
| 2023-03-01 | ODP@2004-01-02 | ODP | 0.31787 | 8.8% | 2.7940% | 15.5% |  |
| 2022-06-16 | LZB@2004-01-02 | LZB | 0.38705 | -6.9% | -2.6710% | -14.8% |  |
| 2022-01-18 | ICHR@2016-12-09 | ICHR | 0.27855 | -9.1% | -2.5343% | -14.0% |  |
| 2022-11-02 | TEL@2007-07-02 | TEL | 0.30609 | -7.9% | -2.4301% | -13.5% |  |
| 2023-02-09 | FORM@2004-01-02 | FORM | 0.19204 | 12.0% | 2.3093% | 12.8% |  |
| 2022-01-31 | ICHR@2016-12-09 | ICHR | 0.20398 | 11.2% | 2.2831% | 12.6% |  |
| 2022-01-27 | ICHR@2016-12-09 | ICHR | 0.19889 | -10.1% | -2.0170% | -11.2% |  |
| 2023-11-21 | CENTA@2007-02-06 | CENTA | 0.16130 | -10.7% | -1.7216% | -9.5% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 2.28 | 3.74 | 2.43 |

## Trials

Trials in this window, every evaluation counted: **4,446**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
