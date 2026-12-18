# r2_al62_tech_peer_momentum__l126

AL62: technology peers (top 30 by cosine of patent-class vectors over 985 sessions, TECHSIM at least 0.15, rebuilt monthly, classes at issue) lead; x = TECHSIM-weighted mean of the peers' summed industry-adjusted returns over rows t-L .. t-1; E = E_pat with 5+ peers; L = 126 sessions, all peers.

Family AL, catalogue idea AL62; neutralisation: industry+style; window cf (2022-01-03 to 2023-12-29); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.26** |
| Sharpe, gross, unsmoothed | 0.26 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.22 / 0.22 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.12 / 0.12 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 1% / 11% / 116% |
| rank IC (1 session ahead), mean | 0.0015 |
| IC information ratio, annualised | 0.43 |
| IC t-stat (Newey-West, 10 lags) | 0.61 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0015 / 0.61 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.33 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.07 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.16 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.49 |
| Sharpe, net, traded one session later | -0.12 |
| Sharpe, net of the cost model ($100M) | -0.42 |
| annual return, net of 5 bps | -0.43% |
| daily turnover | 3.1% |
| cost-model cost a year | 1.13% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -1.17% / 1.36% |
| beta to the equal-weighted market | -0.02 |
| universe coverage | 35% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.61.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.26 | 0.20 |
| best-gross half-life | 0 | 2 |
| Sharpe, gross, unsmoothed | 0.26 | 0.15 |
| residual Sharpe after momentum and reversal | 0.22 | 0.33 |
| Sharpe, gross, returns clipped at ±30% | 0.12 | 0.10 |
| rank IC x 100 | 0.15 | 0.18 |
| IC t-stat | 0.61 | 0.62 |
| P&L t-stat, gross, unsmoothed | 0.33 | 0.21 |
| Sharpe, gross, best-net half-life | 0.07 | 0.20 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.16 | -0.13 |
| best-net half-life | 60 | 2 |
| style R² | 0.25 | 0.31 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.26 | **0.22** | 0.16 | -0.07 | 0.11 |
| unsmoothed (h0) | 0.26 | 0.22 | 0.16 | -0.07 | 0.11 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.17 | -0.11 | 0.05 | -0.04 | 0.01 | -0.11 | 0.43 | -0.08 | -0.02 | 0.19 | -0.09 | 0.05 | -0.02 | 0.02 | -0.00 | 0.25 | -0.19 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.49 | 0.26 | -1.30% | 1.73% | 13.8% |
| 2 | -0.22 | 0.18 | -0.60% | 0.83% | 6.6% |
| 5 | -0.23 | 0.09 | -0.63% | 0.61% | 4.9% |
| 10 | -0.26 | 0.02 | -0.71% | 0.51% | 4.0% |
| 20 | -0.19 | 0.06 | -0.52% | 0.44% | 3.5% |
| 40 | -0.18 | 0.05 | -0.51% | 0.40% | 3.2% |
| 60 | -0.16 | 0.07 | -0.43% | 0.39% | 3.1% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.15 | 0.20 | 0.17 | 0.12 | 0.15 | 0.16 | 0.14 | 0.13 | 0.16 | 0.10 | 0.06 | 0.08 | 0.08 | 0.06 | 0.04 | -0.06 | -0.03 | 0.08 | 0.08 | 0.03 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2022 | 0.38 | 0.27 | -0.35 | 0.27 | -0.35 | -0.60 | -0.82 |
| 2023 | -0.07 | 0.25 | -0.69 | 0.25 | -0.69 | 0.93 | 0.68 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.26

- Top 1% of name-days: 1% of the gross P&L (11% of the absolute contributions); top 10 names: 116%.
- Returns clipped at ±30%: gross Sharpe 0.12 (return a year 0.31% against 0.69%).
- Against the market: long side -0.79% a year (Sharpe -0.27), short side 1.45% (Sharpe 0.46; positive = its names lagged the market); long share -118%. Raw: long 0.13%, short 0.55%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 200% | 1.37% | 1.07 | 0.24 |
| mid | -62% | -0.43% | -0.27 | 0.31 |
| high | -38% | -0.26% | -0.19 | 0.45 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| PTGX@2016-08-11 | PTGX | 0.296% | 43.2% | 480 |
| OKTA@2017-04-07 | OKTA | -0.223% | -32.5% | 501 |
| FSLY@2019-05-17 | FSLY | -0.219% | -31.9% | 501 |
| BLUE@2013-06-19 | BLUE | 0.201% | 29.3% | 209 |
| KOD@2018-10-04 | KOD | 0.199% | 29.0% | 40 |
| XM@2021-01-28 |  | 0.188% | 27.4% | 355 |
| TXG@2019-09-12 | TXG | 0.188% | 27.4% | 501 |
| WFRD@2021-06-02 | WFRD | -0.179% | -26.1% | 397 |
| SNTA@2007-02-06 | MDGL | 0.172% | 25.1% | 501 |
| NVCR@2015-10-02 | NVCR | 0.170% | 24.8% | 501 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2022-06-03 | TPTX@2019-04-17 | TPTX | 0.00220 | 118.4% | 0.2606% | 19.1% |  |
| 2022-02-23 | KOD@2018-10-04 | KOD | -0.00318 | -80.4% | 0.2556% | 18.7% | yes |
| 2023-11-09 | CDLX@2018-02-09 | CDLX | -0.00354 | -54.4% | 0.1927% | 14.1% |  |
| 2022-03-28 | PLT@2004-01-02 | POLY | -0.00347 | 52.6% | -0.1827% | -13.4% |  |
| 2023-04-17 | RXDX@2021-03-12 | RXDX | 0.00249 | 69.7% | 0.1734% | 12.7% |  |
| 2023-11-21 | SVFC@2021-03-09 | SYM | -0.00393 | 40.2% | -0.1577% | -11.6% |  |
| 2023-05-03 | IMGN@2004-01-02 | IMGN | -0.00116 | 135.8% | -0.1575% | -11.6% |  |
| 2023-10-13 | SGH@2017-05-24 | SGH | -0.00326 | -44.4% | 0.1449% | 10.6% |  |
| 2023-07-26 | VICR@2004-01-02 | VICR | 0.00244 | 57.7% | 0.1406% | 10.3% |  |
| 2022-08-09 | QTRX@2017-12-07 | QTRX | -0.00256 | -54.8% | 0.1399% | 10.3% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.52 | -0.06 | 0.15 |

## Trials

Trials in this window, every evaluation counted: **4,208**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
