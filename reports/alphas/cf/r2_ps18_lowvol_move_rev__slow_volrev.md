# r2_ps18_lowvol_move_rev__slow_volrev

Interaction with its paying sign: - sum clip(av, -1, 1) z / sqrt 3 over the last 3 days (fade the heavy-volume part, follow the thin part), slowest third.

Family PS, catalogue idea PS18; neutralisation: industry+style; window cf (2022-01-03 to 2023-12-29); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.38** |
| Sharpe, gross, unsmoothed | 0.38 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.34 / 0.34 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.34 / 0.34 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -55% / 9% / -30% |
| rank IC (1 session ahead), mean | 0.0004 |
| IC information ratio, annualised | 0.32 |
| IC t-stat (Newey-West, 10 lags) | 0.39 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0012 / 0.58 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.49 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.31 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.60 |
| Sharpe, net of 5 bps/side, best-gross half-life | -7.29 |
| Sharpe, net, traded one session later | -0.60 |
| Sharpe, net of the cost model ($100M) | -1.16 |
| annual return, net of 5 bps | -0.89% |
| daily turnover | 8.7% |
| cost-model cost a year | 1.93% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.57% / -0.11% |
| beta to the equal-weighted market | 0.02 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.91.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.38 | 0.61 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.38 | 0.61 |
| residual Sharpe after momentum and reversal | 0.34 | 0.19 |
| Sharpe, gross, returns clipped at ±30% | 0.34 | 0.57 |
| rank IC x 100 | 0.04 | 0.05 |
| IC t-stat | 0.39 | 0.43 |
| P&L t-stat, gross, unsmoothed | 0.49 | 0.79 |
| Sharpe, gross, best-net half-life | 0.31 | 0.41 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.60 | -0.41 |
| best-net half-life | 60 | 60 |
| style R² | 0.41 | 0.39 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.38 | **0.34** | -0.01 | 0.15 | 0.24 |
| unsmoothed (h0) | 0.38 | 0.34 | -0.01 | 0.15 | 0.24 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.36 | 0.26 | -0.13 | -0.03 | 0.01 | 0.20 | -0.50 | -0.29 | 0.00 | -0.28 | 0.10 | 0.16 | 0.03 | 0.11 | -0.03 | 0.41 | -1.06 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -7.29 | 0.38 | -9.14% | 9.37% | 74.4% |
| 2 | -4.00 | 0.17 | -5.59% | 5.58% | 44.3% |
| 5 | -2.61 | 0.17 | -3.82% | 3.81% | 30.3% |
| 10 | -1.73 | 0.26 | -2.60% | 2.73% | 21.7% |
| 20 | -1.14 | 0.30 | -1.72% | 1.91% | 15.2% |
| 40 | -0.77 | 0.29 | -1.15% | 1.34% | 10.6% |
| 60 | -0.60 | 0.31 | -0.89% | 1.10% | 8.7% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.04 | 0.04 | -0.14 | -0.01 | -0.10 | -0.07 | -0.06 | 0.12 | 0.00 | -0.04 | 0.02 | 0.09 | 0.07 | -0.01 | -0.06 | -0.02 | -0.01 | 0.02 | 0.02 | -0.05 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2022 | -0.09 | -0.55 | -7.88 | -0.55 | -7.88 | -0.15 | -1.00 |
| 2023 | 0.16 | 1.39 | -6.66 | 1.39 | -6.66 | 0.85 | -0.13 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.38

- Top 1% of name-days: -55% of the gross P&L (9% of the absolute contributions); top 10 names: -30%.
- Returns clipped at ±30%: gross Sharpe 0.34 (return a year 0.42% against 0.47%).
- Against the market: long side 1.47% a year (Sharpe 0.32), short side -0.99% (Sharpe -0.21; positive = its names lagged the market); long share 308%. Raw: long 2.40%, short -1.92%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 90% | 0.43% | 0.48 | 0.39 |
| mid | -87% | -0.41% | -0.53 | 0.26 |
| high | 97% | 0.46% | 0.61 | 0.35 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| HE@2004-01-02 | HE | -0.152% | -31.9% | 406 |
| FRHC@2019-10-15 | FRHC | 0.149% | 31.3% | 337 |
| CR@2004-01-02 | CR | 0.141% | 29.7% | 397 |
| TW@2019-04-04 | TW | -0.103% | -21.6% | 457 |
| CGT@2004-01-02 | CAE | 0.101% | 21.4% | 409 |
| NEU@2004-06-21 | NEU | 0.101% | 21.3% | 447 |
| ALTR@2017-11-01 | ALTR | -0.097% | -20.4% | 465 |
| ANSS@2004-01-02 | ANSS | -0.096% | -20.2% | 482 |
| SSD@2004-01-02 | SSD | -0.095% | -20.0% | 501 |
| ALGM@2020-10-29 | ALGM | -0.093% | -19.7% | 272 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2022-11-01 | ABMD@2004-01-02 | ABMD | 0.00299 | 49.9% | 0.1492% | 15.8% |  |
| 2023-08-14 | HE@2004-01-02 | HE | 0.00387 | -33.8% | -0.1305% | -13.8% |  |
| 2023-11-09 | WOW@2017-05-25 | WOW | -0.00229 | -56.9% | 0.1304% | 13.8% |  |
| 2023-10-23 | TGH@2007-10-10 | TGH | 0.00286 | 44.7% | 0.1276% | 13.5% |  |
| 2022-11-02 | KAMNA@2004-01-02 | KAMN | 0.00365 | -32.8% | -0.1197% | -12.7% |  |
| 2023-08-15 | HE@2004-01-02 | HE | 0.00365 | -31.1% | -0.1133% | -12.0% |  |
| 2022-02-24 | LNTH@2015-06-25 | LNTH | -0.00278 | 39.1% | -0.1089% | -11.5% |  |
| 2022-08-04 | USPH@2004-01-02 | USPH | 0.00404 | -26.9% | -0.1087% | -11.5% |  |
| 2023-12-07 | CXM@2021-06-23 | CXM | -0.00310 | -33.5% | 0.1037% | 11.0% |  |
| 2023-10-27 | B@2004-01-02 | B | 0.00297 | -32.8% | -0.0976% | -10.3% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.09 | -0.00 | 0.27 |

## Trials

Trials in this window, every evaluation counted: **1,408**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
