# r2_fc32_cash_confirmation__fade_h5

__fade (e x conf = |e| c) held 5 sessions from the 10-Q; other names neutral; no position on sessions with fewer than 50 live names.

Family FU-C, catalogue idea FC32; neutralisation: industry+style; window cf (2022-01-03 to 2023-12-29); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.45** |
| Sharpe, gross, unsmoothed | 0.45 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.42 / 0.42 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.54 / 0.54 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -94% / 20% / -170% |
| rank IC (1 session ahead), mean | 0.0048 |
| IC information ratio, annualised | 2.94 |
| IC t-stat (Newey-West, 10 lags) | 3.00 |
| years with positive IC | 100% |
| share of names scored exactly 0 (sparse above 50%) | 1% |
| event IC (scored names only), mean / t-stat | 0.0129 / 2.10 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.64 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.44 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.10 |
| Sharpe, net of 5 bps/side, best-gross half-life | -1.17 |
| Sharpe, net, traded one session later | 0.14 |
| Sharpe, net of the cost model ($100M) | -0.27 |
| annual return, net of 5 bps | 0.20% |
| daily turnover | 3.5% |
| cost-model cost a year | 1.19% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.96% / -0.06% |
| beta to the equal-weighted market | -0.02 |
| universe coverage | 41% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.82.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.45 | 0.33 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.45 | 0.33 |
| residual Sharpe after momentum and reversal | 0.42 | 0.26 |
| Sharpe, gross, returns clipped at ±30% | 0.54 | 0.40 |
| rank IC x 100 | 0.48 | 0.43 |
| IC t-stat | 3.00 | 2.51 |
| P&L t-stat, gross, unsmoothed | 0.64 | 0.45 |
| Sharpe, gross, best-net half-life | 0.44 | 0.26 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.10 | -0.03 |
| best-net half-life | 60 | 60 |
| style R² | 0.47 | 0.48 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.45 | **0.42** | 0.10 | -0.01 | 0.04 |
| unsmoothed (h0) | 0.45 | 0.42 | 0.10 | -0.01 | 0.04 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.24 | -0.21 | 0.10 | 0.03 | -0.01 | -0.16 | 0.63 | 0.04 | 0.09 | 0.18 | -0.04 | -0.03 | 0.17 | -0.03 | 0.24 | 0.47 | -0.04 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.17 | 0.45 | -2.99% | 4.05% | 32.1% |
| 2 | -1.23 | -0.20 | -3.13% | 2.49% | 19.7% |
| 5 | -0.60 | 0.26 | -1.36% | 1.77% | 14.1% |
| 10 | -1.02 | -0.19 | -2.07% | 1.48% | 11.7% |
| 20 | 0.02 | 0.41 | 0.04% | 0.56% | 4.4% |
| 40 | -0.13 | 0.19 | -0.29% | 0.47% | 3.7% |
| 60 | 0.10 | 0.44 | 0.20% | 0.44% | 3.5% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.48 | 0.18 | 0.18 | 0.18 | 0.21 | 0.24 | 0.39 | 0.45 | 0.45 | 0.40 | 0.40 | 0.43 | 0.28 | 0.10 | 0.12 | 0.22 | 0.14 | -0.03 | 0.04 | 0.03 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2022 | 0.41 | 0.11 | -1.31 | 0.11 | -1.31 | 0.10 | -0.24 |
| 2023 | 0.55 | 0.85 | -1.01 | 0.85 | -1.01 | 0.82 | 0.48 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.45

- Top 1% of name-days: -94% of the gross P&L (20% of the absolute contributions); top 10 names: -170%.
- Returns clipped at ±30%: gross Sharpe 0.54 (return a year 1.33% against 1.16%).
- Against the market: long side 1.57% a year (Sharpe 0.64), short side -0.43% (Sharpe -0.18; positive = its names lagged the market); long share 137%. Raw: long 1.99%, short -0.84%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 78% | 0.90% | 0.61 | 0.12 |
| mid | 1% | 0.01% | 0.00 | 0.12 |
| high | 21% | 0.25% | 0.15 | 0.16 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| DDS@2004-01-02 | DDS | -0.587% | -50.8% | 26 |
| DOMO@2018-06-29 | DOMO | -0.551% | -47.6% | 15 |
| COUP@2016-10-06 | COUP | -0.473% | -40.9% | 7 |
| SMAR@2018-04-27 | SMAR | 0.466% | 40.2% | 15 |
| DOCU@2018-04-27 | DOCU | -0.417% | -36.0% | 14 |
| SMTC@2004-01-02 | SMTC | -0.387% | -33.4% | 15 |
| JWN@2004-01-02 | JWN | -0.377% | -32.6% | 23 |
| ZS@2018-03-16 | ZS | 0.364% | 31.5% | 15 |
| IMGN@2004-01-02 | IMGN | -0.327% | -28.2% | 20 |
| MDB@2017-10-19 | MDB | 0.322% | 27.9% | 26 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2023-05-03 | IMGN@2004-01-02 | IMGN | -0.00505 | 135.8% | -0.6851% | -29.8% |  |
| 2023-03-31 | ARCT@2017-11-16 | ARCT | 0.03221 | 16.1% | 0.5196% | 22.6% |  |
| 2022-06-13 | OKTA@2017-04-07 | OKTA | -0.05402 | -9.4% | 0.5071% | 22.0% |  |
| 2022-09-13 | PD@2019-04-11 | PD | 0.05424 | -9.3% | -0.5038% | -21.9% |  |
| 2022-11-28 | APAT@2004-01-02 | CLFD | 0.06845 | -7.3% | -0.5023% | -21.8% |  |
| 2022-03-10 | BYND@2019-05-02 | BYND | -0.10310 | -4.3% | 0.4471% | 19.4% |  |
| 2022-06-13 | DOMO@2018-06-29 | DOMO | 0.04102 | -10.8% | -0.4425% | -19.2% |  |
| 2022-06-02 | WDAY@2012-10-12 | WDAY | -0.05311 | 8.2% | -0.4369% | -19.0% |  |
| 2022-12-12 | DOCU@2018-04-27 | DOCU | -0.04333 | 10.0% | -0.4328% | -18.8% |  |
| 2022-06-13 | ZS@2018-03-16 | ZS | -0.04939 | -8.2% | 0.4061% | 17.7% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.41 | 0.17 | 0.82 |

## Trials

Trials in this window, every evaluation counted: **5,860**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
