# r2_xs23_ea_surprise_x_cgo__xlt_inter_o50vs

SURP (mean of EA1's own-scaled EPS surprise and EA4's own-scaled revenue surprise) at the release; CGO = OW38's institutional cost-basis gain 1 - RP / P(a-1) (ACT 13F filers, 13-quarter average cost, ROLL); m = 1[sign CGO = sign SURP]; pure interaction with the clean CGO (as __xlt_inter) on own-scale SURP; held flat from a to a+50 (51 sessions: the drift window the event study shows), inverse-volatility sizing.

Family XS, catalogue idea XS23; neutralisation: industry+style; window cf (2022-01-03 to 2023-12-29); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.80** |
| Sharpe, gross, unsmoothed | 0.80 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.79 / 0.79 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.91 / 0.91 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 7% / 13% / -32% |
| rank IC (1 session ahead), mean | 0.0015 |
| IC information ratio, annualised | 1.01 |
| IC t-stat (Newey-West, 10 lags) | 1.74 |
| years with positive IC | 100% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0020 / 1.87 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.14 |
| best-net smoothing half-life (sessions) | 5 |
| Sharpe, gross, best-net half-life | 0.59 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.30 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.72 |
| Sharpe, net, traded one session later | -0.42 |
| Sharpe, net of the cost model ($100M) | -1.00 |
| annual return, net of 5 bps | -0.33% |
| daily turnover | 5.7% |
| cost-model cost a year | 1.47% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.45% / -0.85% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.76.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.80 | 0.26 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.80 | 0.26 |
| residual Sharpe after momentum and reversal | 0.79 | 0.19 |
| Sharpe, gross, returns clipped at ±30% | 0.91 | 0.34 |
| rank IC x 100 | 0.15 | 0.10 |
| IC t-stat | 1.74 | 1.06 |
| P&L t-stat, gross, unsmoothed | 1.14 | 0.37 |
| Sharpe, gross, best-net half-life | 0.59 | 0.13 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.30 | -0.53 |
| best-net half-life | 5 | 5 |
| style R² | 0.09 | 0.27 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.80 | **0.79** | -0.00 | 0.02 | 0.00 |
| unsmoothed (h0) | 0.80 | 0.79 | -0.00 | 0.02 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.01 | -0.04 | -0.18 | 0.07 | -0.14 | -0.04 | -0.05 | -0.03 | 0.04 | -0.01 | -0.07 | -0.08 | 0.12 | 0.01 | -0.09 | 0.09 | -0.17 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.72 | 0.80 | -0.87% | 1.59% | 12.6% |
| 2 | -0.35 | 0.78 | -0.39% | 1.00% | 8.0% |
| 5 | -0.30 | 0.59 | -0.33% | 0.71% | 5.7% |
| 10 | -0.51 | 0.23 | -0.56% | 0.56% | 4.5% |
| 20 | -0.60 | 0.04 | -0.68% | 0.47% | 3.8% |
| 40 | -0.62 | -0.05 | -0.72% | 0.41% | 3.3% |
| 60 | -0.66 | -0.12 | -0.78% | 0.38% | 3.0% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.15 | 0.13 | 0.11 | 0.12 | 0.15 | 0.18 | 0.13 | 0.07 | 0.12 | 0.13 | 0.15 | 0.14 | 0.08 | 0.07 | 0.05 | 0.07 | 0.06 | 0.01 | -0.02 | -0.04 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=5).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2022 | 0.17 | 0.09 | -1.37 | 0.09 | -1.37 | -0.32 | -1.16 |
| 2023 | 0.12 | 1.62 | 0.01 | 1.62 | 0.01 | 1.67 | 0.70 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.80

- Top 1% of name-days: 7% of the gross P&L (13% of the absolute contributions); top 10 names: -32%.
- Returns clipped at ±30%: gross Sharpe 0.91 (return a year 1.08% against 0.97%).
- Against the market: long side 2.03% a year (Sharpe 0.94), short side -1.09% (Sharpe -0.51; positive = its names lagged the market); long share 217%. Raw: long 2.94%, short -1.97%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -2% | -0.02% | -0.02 | 0.31 |
| mid | 53% | 0.52% | 0.65 | 0.31 |
| high | 49% | 0.47% | 0.60 | 0.38 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| SNTA@2007-02-06 | MDGL | -0.166% | -17.2% | 406 |
| MDB@2017-10-19 | MDB | -0.148% | -15.3% | 407 |
| FCBP@2004-01-02 |  | -0.125% | -12.9% | 403 |
| EVA@2015-04-29 | EVA | 0.120% | 12.4% | 300 |
| CYRX@2015-07-24 | CYRX | 0.110% | 11.4% | 400 |
| BLNK@2018-02-14 | BLNK | -0.101% | -10.4% | 329 |
| BLK@2004-01-02 | BLK | 0.096% | 9.9% | 408 |
| PTGX@2016-08-11 | PTGX | -0.096% | -9.9% | 374 |
| OKTA@2017-04-07 | OKTA | -0.094% | -9.7% | 409 |
| APAT@2004-01-02 | CLFD | 0.093% | 9.6% | 237 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2022-12-19 | SNTA@2007-02-06 | MDGL | -0.00110 | 268.1% | -0.2962% | -15.4% |  |
| 2023-07-20 | VIR@2019-10-11 | VIR | -0.00327 | -44.9% | 0.1470% | 7.6% |  |
| 2023-05-04 | EVA@2015-04-29 | EVA | -0.00200 | -67.2% | 0.1344% | 7.0% |  |
| 2023-03-27 | FCNCA@2004-01-02 | FCNCA | 0.00228 | 53.7% | 0.1226% | 6.4% |  |
| 2023-01-23 | AQUA@2017-11-02 | AQUA | 0.00724 | 15.2% | 0.1103% | 5.7% |  |
| 2023-09-26 | ICPT@2012-10-11 | ICPT | 0.00133 | 79.2% | 0.1050% | 5.5% |  |
| 2023-03-10 | FCBP@2004-01-02 | PACW | 0.00264 | -37.9% | -0.1002% | -5.2% |  |
| 2022-10-21 | WABC@2004-01-02 | WABC | -0.01367 | 7.0% | -0.0959% | -5.0% |  |
| 2022-10-19 | FGEN@2014-11-14 | FGEN | 0.01016 | -9.4% | -0.0954% | -5.0% |  |
| 2023-07-17 | BBIO@2019-06-27 | BBIO | 0.00117 | 75.9% | 0.0890% | 4.6% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.01 | 0.07 | 0.41 |

## Trials

Trials in this window, every evaluation counted: **4,348**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
