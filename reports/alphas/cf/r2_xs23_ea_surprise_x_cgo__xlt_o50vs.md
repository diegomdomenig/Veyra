# r2_xs23_ea_surprise_x_cgo__xlt_o50vs

SURP (mean of EA1's own-scaled EPS surprise and EA4's own-scaled revenue surprise) at the release; CGO = OW38's institutional cost-basis gain 1 - RP / P(a-1) (ACT 13F filers, 13-quarter average cost, ROLL); m = 1[sign CGO = sign SURP]; sign and rank from OW38's main score; own-scale SURP; held flat from a to a+50 (51 sessions: the drift window the event study shows), inverse-volatility sizing.

Family XS, catalogue idea XS23; neutralisation: industry+style; window cf (2022-01-03 to 2023-12-29); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.30** |
| Sharpe, gross, unsmoothed | 0.30 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.22 / 0.22 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.43 / 0.43 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -18% / 13% / -40% |
| rank IC (1 session ahead), mean | 0.0011 |
| IC information ratio, annualised | 0.55 |
| IC t-stat (Newey-West, 10 lags) | 0.75 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0021 / 1.24 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.47 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.08 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.27 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.73 |
| Sharpe, net, traded one session later | -0.30 |
| Sharpe, net of the cost model ($100M) | -0.48 |
| annual return, net of 5 bps | -0.48% |
| daily turnover | 2.9% |
| cost-model cost a year | 0.75% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.81% / -0.71% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.80.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.30 | 0.18 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.30 | 0.18 |
| residual Sharpe after momentum and reversal | 0.22 | 0.05 |
| Sharpe, gross, returns clipped at ±30% | 0.43 | 0.31 |
| rank IC x 100 | 0.11 | 0.45 |
| IC t-stat | 0.75 | 2.17 |
| P&L t-stat, gross, unsmoothed | 0.47 | 0.28 |
| Sharpe, gross, best-net half-life | 0.08 | 0.09 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.27 | -0.14 |
| best-net half-life | 60 | 60 |
| style R² | 0.47 | 0.71 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.30 | **0.22** | 0.12 | 0.02 | 0.13 |
| unsmoothed (h0) | 0.30 | 0.22 | 0.12 | 0.02 | 0.13 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.01 | -0.08 | -0.22 | 0.17 | -0.13 | -0.28 | 0.31 | -0.05 | 0.21 | 0.21 | -0.22 | -0.19 | 0.33 | -0.02 | 0.16 | 0.47 | -0.60 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.73 | 0.30 | -1.28% | 1.55% | 12.3% |
| 2 | -0.60 | 0.14 | -1.00% | 0.98% | 7.8% |
| 5 | -0.49 | 0.08 | -0.81% | 0.69% | 5.5% |
| 10 | -0.47 | -0.00 | -0.79% | 0.54% | 4.3% |
| 20 | -0.43 | -0.02 | -0.74% | 0.45% | 3.6% |
| 40 | -0.32 | 0.05 | -0.56% | 0.40% | 3.1% |
| 60 | -0.27 | 0.08 | -0.48% | 0.37% | 2.9% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.11 | 0.14 | 0.09 | 0.08 | 0.11 | 0.11 | 0.13 | 0.15 | 0.18 | 0.17 | 0.20 | 0.17 | 0.15 | 0.17 | 0.18 | 0.19 | 0.21 | 0.18 | 0.18 | 0.17 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2022 | 0.34 | 0.34 | -0.57 | 0.34 | -0.57 | -0.30 | -0.61 |
| 2023 | -0.11 | 0.24 | -0.96 | 0.24 | -0.96 | 0.58 | 0.18 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.30

- Top 1% of name-days: -18% of the gross P&L (13% of the absolute contributions); top 10 names: -40%.
- Returns clipped at ±30%: gross Sharpe 0.43 (return a year 0.75% against 0.52%).
- Against the market: long side 1.66% a year (Sharpe 0.66), short side -1.17% (Sharpe -0.60; positive = its names lagged the market); long share 343%. Raw: long 2.59%, short -2.06%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 267% | 1.39% | 1.32 | 0.30 |
| mid | -88% | -0.46% | -0.52 | 0.31 |
| high | -79% | -0.41% | -0.37 | 0.39 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| SNTA@2007-02-06 | MDGL | -0.196% | -37.6% | 406 |
| CVNA@2017-04-28 | CVNA | 0.152% | 29.1% | 380 |
| EVA@2015-04-29 | EVA | 0.130% | 24.9% | 303 |
| DIS@2004-01-02 | DIS | -0.130% | -24.8% | 408 |
| PLUG@2004-01-02 | PLUG | 0.116% | 22.3% | 380 |
| RMBS@2004-01-02 | RMBS | -0.103% | -19.8% | 408 |
| X@2004-01-02 | X | -0.093% | -17.9% | 408 |
| BLK@2004-01-02 | BLK | 0.088% | 16.9% | 408 |
| SMTC@2004-01-02 | SMTC | -0.087% | -16.7% | 400 |
| FIZ@2004-01-02 | FIZZ | -0.085% | -16.3% | 367 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2022-12-19 | SNTA@2007-02-06 | MDGL | -0.00127 | 268.1% | -0.3397% | -32.7% |  |
| 2023-05-04 | EVA@2015-04-29 | EVA | -0.00184 | -67.2% | 0.1234% | 11.9% |  |
| 2022-01-24 | KSS@2004-01-02 | KSS | 0.00340 | 36.0% | 0.1225% | 11.8% |  |
| 2022-12-07 | RXDX@2021-03-12 | RXDX | 0.00056 | 165.7% | 0.0934% | 9.0% |  |
| 2023-01-27 | NTCT@2004-01-02 | NTCT | 0.00792 | -11.6% | -0.0920% | -8.9% |  |
| 2023-01-23 | AQUA@2017-11-02 | AQUA | 0.00593 | 15.2% | 0.0903% | 8.7% |  |
| 2022-12-16 | MAXR@2017-10-10 | MAXR | -0.00072 | 124.8% | -0.0898% | -8.7% |  |
| 2022-01-21 | DIS@2004-01-02 | DIS | 0.01259 | -6.9% | -0.0873% | -8.4% |  |
| 2022-01-19 | ZGNX@2010-11-23 | ZGNX | -0.00130 | 65.7% | -0.0852% | -8.2% |  |
| 2023-08-02 | ERIE@2004-01-02 | ERIE | 0.00498 | 17.0% | 0.0847% | 8.2% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.32 | -0.06 | 0.22 |

## Trials

Trials in this window, every evaluation counted: **4,320**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
