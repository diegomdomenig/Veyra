# r2_xs23_ea_surprise_x_cgo__xlt_add_o50vs

SURP (mean of EA1's own-scaled EPS surprise and EA4's own-scaled revenue surprise) at the release; CGO = OW38's institutional cost-basis gain 1 - RP / P(a-1) (ACT 13F filers, 13-quarter average cost, ROLL); m = 1[sign CGO = sign SURP]; zs(own-scale SURP) + zs(OW38 main score) among the live release names; held flat from a to a+50 (51 sessions: the drift window the event study shows), inverse-volatility sizing.

Family XS, catalogue idea XS23; neutralisation: industry+style; window cf (2022-01-03 to 2023-12-29); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.26** |
| Sharpe, gross, unsmoothed | 0.26 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.19 / 0.19 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.39 / 0.39 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -152% / 12% / -12% |
| rank IC (1 session ahead), mean | 0.0026 |
| IC information ratio, annualised | 1.08 |
| IC t-stat (Newey-West, 10 lags) | 1.59 |
| years with positive IC | 100% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0036 / 1.83 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.40 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.11 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.21 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.68 |
| Sharpe, net, traded one session later | -0.22 |
| Sharpe, net of the cost model ($100M) | -0.44 |
| annual return, net of 5 bps | -0.40% |
| daily turnover | 2.9% |
| cost-model cost a year | 0.81% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.12% / -0.91% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.75.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.26 | 0.08 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.26 | 0.08 |
| residual Sharpe after momentum and reversal | 0.19 | -0.06 |
| Sharpe, gross, returns clipped at ±30% | 0.39 | 0.19 |
| rank IC x 100 | 0.26 | 0.51 |
| IC t-stat | 1.59 | 2.28 |
| P&L t-stat, gross, unsmoothed | 0.40 | 0.12 |
| Sharpe, gross, best-net half-life | 0.11 | 0.04 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.21 | -0.16 |
| best-net half-life | 60 | 60 |
| style R² | 0.49 | 0.73 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.26 | **0.19** | 0.10 | 0.03 | 0.08 |
| unsmoothed (h0) | 0.26 | 0.19 | 0.10 | 0.03 | 0.08 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.01 | -0.06 | -0.21 | 0.18 | -0.11 | -0.31 | 0.21 | -0.06 | 0.21 | 0.20 | -0.30 | -0.22 | 0.34 | -0.06 | 0.15 | 0.49 | -0.45 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.68 | 0.26 | -1.31% | 1.56% | 12.4% |
| 2 | -0.70 | -0.02 | -1.27% | 0.99% | 7.9% |
| 5 | -0.60 | -0.07 | -1.07% | 0.70% | 5.5% |
| 10 | -0.49 | -0.05 | -0.87% | 0.53% | 4.2% |
| 20 | -0.39 | -0.01 | -0.71% | 0.44% | 3.5% |
| 40 | -0.28 | 0.06 | -0.53% | 0.39% | 3.1% |
| 60 | -0.21 | 0.11 | -0.40% | 0.37% | 2.9% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.26 | 0.29 | 0.26 | 0.22 | 0.21 | 0.26 | 0.27 | 0.28 | 0.27 | 0.28 | 0.30 | 0.27 | 0.28 | 0.31 | 0.32 | 0.36 | 0.38 | 0.39 | 0.38 | 0.37 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2022 | 0.26 | 0.25 | -0.57 | 0.25 | -0.57 | -0.43 | -0.73 |
| 2023 | 0.26 | 0.29 | -0.86 | 0.29 | -0.86 | 0.80 | 0.44 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.26

- Top 1% of name-days: -152% of the gross P&L (12% of the absolute contributions); top 10 names: -12%.
- Returns clipped at ±30%: gross Sharpe 0.39 (return a year 0.73% against 0.50%).
- Against the market: long side 1.74% a year (Sharpe 0.81), short side -1.24% (Sharpe -0.68; positive = its names lagged the market); long share 353%. Raw: long 2.65%, short -2.15%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 345% | 1.73% | 1.49 | 0.33 |
| mid | -150% | -0.75% | -0.82 | 0.31 |
| high | -95% | -0.47% | -0.41 | 0.36 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| CVNA@2017-04-28 | CVNA | 0.222% | 44.4% | 380 |
| PLUG@2004-01-02 | PLUG | 0.146% | 29.2% | 380 |
| SNTA@2007-02-06 | MDGL | -0.133% | -26.5% | 406 |
| BBIO@2019-06-27 | BBIO | -0.114% | -22.8% | 292 |
| EVA@2015-04-29 | EVA | 0.109% | 21.8% | 300 |
| FIZ@2004-01-02 | FIZZ | -0.100% | -19.9% | 367 |
| ZGNX@2010-11-23 |  | -0.099% | -19.7% | 37 |
| NVAX@2004-01-02 | NVAX | 0.096% | 19.1% | 399 |
| X@2004-01-02 | X | -0.094% | -18.7% | 408 |
| RMBS@2004-01-02 | RMBS | -0.092% | -18.4% | 408 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2022-12-19 | SNTA@2007-02-06 | MDGL | -0.00091 | 268.1% | -0.2447% | -24.6% |  |
| 2022-01-19 | ZGNX@2010-11-23 | ZGNX | -0.00308 | 65.7% | -0.2023% | -20.3% |  |
| 2023-07-20 | VIR@2019-10-11 | VIR | 0.00350 | -44.9% | -0.1571% | -15.8% |  |
| 2023-07-17 | BBIO@2019-06-27 | BBIO | -0.00190 | 75.9% | -0.1441% | -14.5% |  |
| 2023-05-04 | EVA@2015-04-29 | EVA | -0.00190 | -67.2% | 0.1275% | 12.8% |  |
| 2022-01-24 | KSS@2004-01-02 | KSS | 0.00283 | 36.0% | 0.1019% | 10.2% |  |
| 2023-09-26 | ICPT@2012-10-11 | ICPT | -0.00125 | 79.2% | -0.0990% | -10.0% |  |
| 2023-06-26 | FGEN@2014-11-14 | FGEN | -0.00118 | -83.1% | 0.0983% | 9.9% | yes |
| 2023-03-27 | FCNCA@2004-01-02 | FCNCA | -0.00176 | 53.7% | -0.0947% | -9.5% |  |
| 2022-03-14 | NKTR@2004-01-02 | NKTR | -0.00153 | -60.9% | 0.0929% | 9.3% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.72 | 0.07 | 0.06 |

## Trials

Trials in this window, every evaluation counted: **4,334**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
