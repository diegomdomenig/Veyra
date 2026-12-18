# r2_xs18_ea_drift_news_silence__large_a0

Large half, entry at a, catalogue multiplier (SIL by 15:30 of a).

Family XS, catalogue idea XS18; neutralisation: industry+style; window cf (2022-01-03 to 2023-12-29); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.17** |
| Sharpe, gross, unsmoothed | 0.17 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.09 / 0.09 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.18 / 0.18 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -408% / 18% / -448% |
| rank IC (1 session ahead), mean | 0.0018 |
| IC information ratio, annualised | 0.90 |
| IC t-stat (Newey-West, 10 lags) | 1.23 |
| years with positive IC | 100% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0043 / 1.12 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.20 |
| best-net smoothing half-life (sessions) | 10 |
| Sharpe, gross, best-net half-life | 0.00 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.29 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.55 |
| Sharpe, net, traded one session later | -0.32 |
| Sharpe, net of the cost model ($100M) | -0.36 |
| annual return, net of 5 bps | -0.91% |
| daily turnover | 5.3% |
| cost-model cost a year | 0.88% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -0.64% / 0.58% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.87.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.17 | -0.18 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.17 | -0.18 |
| residual Sharpe after momentum and reversal | 0.09 | -0.34 |
| Sharpe, gross, returns clipped at ±30% | 0.18 | -0.16 |
| rank IC x 100 | 0.18 | 0.07 |
| IC t-stat | 1.23 | 0.49 |
| P&L t-stat, gross, unsmoothed | 0.20 | -0.23 |
| Sharpe, gross, best-net half-life | 0.00 | -0.34 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.29 | -0.57 |
| best-net half-life | 10 | 10 |
| style R² | 0.55 | 0.65 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.17 | **0.09** | 0.24 | 0.01 | 0.12 |
| unsmoothed (h0) | 0.17 | 0.09 | 0.24 | 0.01 | 0.12 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.11 | 0.03 | 0.26 | 0.17 | 0.01 | -0.10 | 0.33 | 0.08 | 0.14 | 0.05 | -0.37 | -0.51 | -0.27 | -0.36 | 0.36 | 0.55 | 0.26 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.55 | 0.17 | -1.95% | 2.30% | 18.2% |
| 2 | -0.47 | 0.03 | -1.60% | 1.47% | 11.6% |
| 5 | -0.29 | 0.09 | -0.94% | 0.99% | 7.9% |
| 10 | -0.29 | 0.00 | -0.91% | 0.67% | 5.3% |
| 20 | -0.46 | -0.22 | -1.42% | 0.48% | 3.8% |
| 40 | -0.68 | -0.48 | -2.15% | 0.39% | 3.1% |
| 60 | -0.79 | -0.60 | -2.55% | 0.36% | 2.8% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.18 | 0.18 | 0.20 | 0.15 | 0.15 | 0.19 | 0.15 | 0.15 | 0.11 | 0.17 | 0.15 | 0.04 | 0.06 | 0.07 | 0.10 | 0.09 | 0.04 | 0.00 | 0.02 | 0.02 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=10).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2022 | 0.24 | 0.58 | -0.11 | 0.58 | -0.11 | 0.09 | -0.19 |
| 2023 | 0.13 | -0.30 | -1.05 | -0.30 | -1.05 | -0.11 | -0.42 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.17

- Top 1% of name-days: -408% of the gross P&L (18% of the absolute contributions); top 10 names: -448%.
- Returns clipped at ±30%: gross Sharpe 0.18 (return a year 0.64% against 0.59%).
- Against the market: long side -0.01% a year (Sharpe -0.00), short side 0.57% (Sharpe 0.19; positive = its names lagged the market); long share -2%. Raw: long 0.91%, short -0.32%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 35% | 0.21% | 0.46 | 0.03 |
| mid | 149% | 0.88% | 0.59 | 0.30 |
| high | -84% | -0.50% | -0.17 | 0.68 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| MU@2004-01-02 | MU | -0.449% | -75.7% | 318 |
| SNAP@2017-03-02 | SNAP | -0.420% | -70.8% | 320 |
| ASAN@2020-09-30 | ASAN | -0.365% | -61.5% | 197 |
| SMAR@2018-04-27 | SMAR | -0.324% | -54.7% | 235 |
| MDB@2017-10-19 | MDB | -0.281% | -47.5% | 319 |
| NCNO@2020-07-14 | NCNO | -0.280% | -47.3% | 20 |
| LEVI@2019-03-21 | LEVI | -0.273% | -46.1% | 320 |
| BEAM@2020-02-06 | BEAM | -0.270% | -45.5% | 43 |
| ZM@2019-04-18 | ZM | 0.265% | 44.7% | 320 |
| BLK@2004-01-02 | BLK | -0.261% | -44.1% | 320 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2022-10-25 | SNAP@2017-03-02 | SNAP | -0.02615 | 15.5% | -0.4060% | -34.4% |  |
| 2022-01-18 | AVII@2004-01-02 | SRPT | 0.03805 | -7.0% | -0.2665% | -22.6% |  |
| 2022-01-05 | ASAN@2020-09-30 | ASAN | 0.02075 | -12.2% | -0.2523% | -21.4% |  |
| 2023-10-12 | LW@2016-11-10 | LW | 0.02760 | -8.4% | -0.2326% | -19.7% |  |
| 2022-04-26 | TSLA@2010-06-29 | TSLA | 0.01908 | -12.2% | -0.2325% | -19.7% |  |
| 2022-02-28 | EPAM@2012-02-08 | EPAM | 0.00471 | -45.7% | -0.2152% | -18.3% |  |
| 2022-10-24 | SNAP@2017-03-02 | SNAP | -0.03022 | 7.1% | -0.2142% | -18.2% |  |
| 2022-10-14 | MU@2004-01-02 | MU | -0.05338 | -3.9% | 0.2082% | 17.7% |  |
| 2023-10-20 | KEY@2004-01-02 | KEY | -0.03240 | -6.3% | 0.2056% | 17.4% |  |
| 2023-01-23 | MU@2004-01-02 | MU | -0.03562 | 5.7% | -0.2047% | -17.4% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.03 | 0.10 | 0.48 |

## Trials

Trials in this window, every evaluation counted: **1,870**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
