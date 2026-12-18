# r2_ea5_surp_rev_margin_split__pm_o63vs

EA5 blend: this release's percent split (rz + 0.25 msz, own scales) plus 0.5 x the previous release's own-scaled margin surprise (0 where it has none), held 63 sessions, inverse-volatility sizing.

Family EA, catalogue idea EA5; neutralisation: industry+style; window cf (2022-01-03 to 2023-12-29); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **-0.24** |
| Sharpe, gross, unsmoothed | -0.24 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | -0.43 / -0.43 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | -0.22 / -0.22 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 125% / 8% / -7% |
| rank IC (1 session ahead), mean | 0.0015 |
| IC information ratio, annualised | 0.59 |
| IC t-stat (Newey-West, 10 lags) | 0.76 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0019 / 0.80 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.30 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | -0.41 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.81 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.95 |
| Sharpe, net, traded one session later | -0.82 |
| Sharpe, net of the cost model ($100M) | -0.97 |
| annual return, net of 5 bps | -1.21% |
| daily turnover | 2.7% |
| cost-model cost a year | 0.59% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.47% / -1.11% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.93.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | -0.24 | -0.23 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | -0.24 | -0.23 |
| residual Sharpe after momentum and reversal | -0.43 | -0.47 |
| Sharpe, gross, returns clipped at ±30% | -0.22 | -0.21 |
| rank IC x 100 | 0.15 | 0.18 |
| IC t-stat | 0.76 | 0.90 |
| P&L t-stat, gross, unsmoothed | -0.30 | -0.30 |
| Sharpe, gross, best-net half-life | -0.41 | -0.41 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.81 | -0.72 |
| best-net half-life | 60 | 60 |
| style R² | 0.52 | 0.60 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | -0.24 | **-0.43** | 0.15 | 0.01 | 0.29 |
| unsmoothed (h0) | -0.24 | -0.43 | 0.15 | 0.01 | 0.29 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.02 | 0.06 | 0.08 | 0.22 | -0.03 | -0.12 | 0.44 | -0.03 | 0.20 | 0.07 | -0.32 | -0.40 | -0.05 | -0.22 | 0.29 | 0.52 | -1.00 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.95 | -0.24 | -1.35% | 0.77% | 6.1% |
| 2 | -0.92 | -0.36 | -1.31% | 0.55% | 4.4% |
| 5 | -0.91 | -0.40 | -1.29% | 0.48% | 3.8% |
| 10 | -0.90 | -0.43 | -1.29% | 0.44% | 3.5% |
| 20 | -0.90 | -0.46 | -1.31% | 0.40% | 3.1% |
| 40 | -0.87 | -0.46 | -1.29% | 0.36% | 2.9% |
| 60 | -0.81 | -0.41 | -1.21% | 0.34% | 2.7% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.15 | 0.16 | 0.15 | 0.16 | 0.19 | 0.19 | 0.22 | 0.20 | 0.21 | 0.20 | 0.21 | 0.18 | 0.22 | 0.19 | 0.19 | 0.22 | 0.22 | 0.18 | 0.17 | 0.17 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2022 | 0.35 | 0.47 | -0.24 | 0.47 | -0.24 | -0.26 | -0.65 |
| 2023 | -0.06 | -0.97 | -1.69 | -0.97 | -1.69 | -0.57 | -0.97 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe -0.24

- Top 1% of name-days: 125% of the gross P&L (8% of the absolute contributions); top 10 names: -7%.
- Returns clipped at ±30%: gross Sharpe -0.22 (return a year -0.32% against -0.33%).
- Against the market: long side 0.33% a year (Sharpe 0.10), short side -0.67% (Sharpe -0.21; positive = its names lagged the market); long share -95%. Raw: long 1.26%, short -1.59%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -249% | 0.83% | 1.27 | 0.29 |
| mid | 141% | -0.47% | -0.69 | 0.31 |
| high | 208% | -0.70% | -0.82 | 0.40 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ELF@2016-09-22 | ELF | 0.078% | -23.3% | 468 |
| RMBS@2004-01-02 | RMBS | -0.075% | 22.4% | 492 |
| TW@2019-04-04 | TW | 0.060% | -17.9% | 490 |
| VRX@2004-01-02 | BHC | 0.060% | -17.8% | 395 |
| JDSU@2004-01-02 | VIAV | -0.055% | 16.6% | 489 |
| HMST@2012-02-10 | HMST | 0.055% | -16.4% | 453 |
| BGS@2007-05-23 | BGS | 0.054% | -16.3% | 464 |
| TPX@2004-01-02 | TPX | -0.052% | 15.5% | 474 |
| CWK@2018-08-02 | CWK | -0.051% | 15.4% | 415 |
| AMD@2004-01-02 | AMD | -0.051% | 15.3% | 495 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2022-03-11 | POSTw@2012-01-27 | POST | -0.00191 | -33.5% | 0.0640% | -9.6% |  |
| 2023-04-12 | TRTN@2016-07-13 | TRTN | -0.00159 | 32.3% | -0.0513% | 7.7% |  |
| 2023-03-27 | FCNCA@2004-01-02 | FCNCA | -0.00095 | 53.7% | -0.0510% | 7.7% |  |
| 2022-01-10 | ZNGA@2011-12-16 | ZNGA | -0.00122 | 40.7% | -0.0496% | 7.5% |  |
| 2022-12-13 | VNDA@2006-04-12 | VNDA | -0.00149 | -31.1% | 0.0464% | -7.0% |  |
| 2023-07-26 | VICR@2004-01-02 | VICR | -0.00079 | 57.7% | -0.0453% | 6.8% |  |
| 2023-08-04 | DEPO@2004-01-02 | ASRT | 0.00094 | -45.6% | -0.0431% | 6.5% |  |
| 2023-08-04 | USM@2004-01-02 | USM | -0.00046 | 92.9% | -0.0427% | 6.4% |  |
| 2022-08-04 | ECPG@2004-01-02 | ECPG | 0.00220 | -19.3% | -0.0425% | 6.4% |  |
| 2023-03-10 | FCBP@2004-01-02 | PACW | -0.00105 | -37.9% | 0.0397% | -6.0% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.37 | 0.02 | 0.08 |

## Trials

Trials in this window, every evaluation counted: **3,046**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
