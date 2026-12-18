# r2_ea5_surp_rev_margin_split__h63vs

EA5: the EPS surprise split into a revenue part, actual EPS x (1 - consensus / actual revenue) / close[a-1], and a margin part, (actual EPS x consensus / actual revenue - consensus EPS) / close[a-1], each clipped at +-0.1 and z-scored over the releases of the trailing 252 sessions; only where actual and consensus EPS and revenue are positive; from the release's known session; score z(rev) + 0.25 z(margin), held 63 sessions, inverse-volatility sizing.

Family EA, catalogue idea EA5; neutralisation: industry+style; window cf (2022-01-03 to 2023-12-29); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.24** |
| Sharpe, gross, unsmoothed | 0.24 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.12 / 0.12 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.21 / 0.21 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -298% / 8% / -42% |
| rank IC (1 session ahead), mean | 0.0031 |
| IC information ratio, annualised | 1.17 |
| IC t-stat (Newey-West, 10 lags) | 1.50 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0031 / 1.37 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.29 |
| best-net smoothing half-life (sessions) | 0 |
| Sharpe, gross, best-net half-life | 0.24 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.48 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.48 |
| Sharpe, net, traded one session later | -0.82 |
| Sharpe, net of the cost model ($100M) | -1.15 |
| annual return, net of 5 bps | -0.69% |
| daily turnover | 6.2% |
| cost-model cost a year | 1.74% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.27% / -0.94% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.95.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.24 | 0.25 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.24 | 0.25 |
| residual Sharpe after momentum and reversal | 0.12 | 0.02 |
| Sharpe, gross, returns clipped at ±30% | 0.21 | 0.21 |
| rank IC x 100 | 0.31 | 0.27 |
| IC t-stat | 1.50 | 1.33 |
| P&L t-stat, gross, unsmoothed | 0.29 | 0.30 |
| Sharpe, gross, best-net half-life | 0.24 | 0.25 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.48 | -0.46 |
| best-net half-life | 0 | 0 |
| style R² | 0.48 | 0.43 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.24 | **0.12** | 0.17 | 0.00 | 0.36 |
| unsmoothed (h0) | 0.24 | 0.12 | 0.17 | 0.00 | 0.36 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.15 | -0.19 | -0.07 | -0.03 | -0.09 | -0.22 | 0.57 | 0.03 | -0.08 | 0.31 | 0.17 | 0.26 | 0.26 | 0.28 | 0.11 | 0.48 | -1.49 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.48 | 0.24 | -0.69% | 0.78% | 6.2% |
| 2 | -0.65 | -0.08 | -0.95% | 0.57% | 4.5% |
| 5 | -0.69 | -0.19 | -1.03% | 0.50% | 4.0% |
| 10 | -0.74 | -0.27 | -1.11% | 0.45% | 3.6% |
| 20 | -0.73 | -0.30 | -1.13% | 0.41% | 3.3% |
| 40 | -0.65 | -0.26 | -1.04% | 0.37% | 3.0% |
| 60 | -0.58 | -0.21 | -0.95% | 0.35% | 2.8% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.31 | 0.28 | 0.23 | 0.26 | 0.28 | 0.29 | 0.28 | 0.24 | 0.24 | 0.24 | 0.25 | 0.24 | 0.25 | 0.23 | 0.23 | 0.22 | 0.22 | 0.19 | 0.21 | 0.21 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=0).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2022 | 0.73 | 1.25 | 0.63 | 1.25 | 0.63 | 1.25 | 0.63 |
| 2023 | -0.13 | -1.24 | -2.14 | -1.24 | -2.14 | -1.24 | -2.14 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.24

- Top 1% of name-days: -298% of the gross P&L (8% of the absolute contributions); top 10 names: -42%.
- Returns clipped at ±30%: gross Sharpe 0.21 (return a year 0.29% against 0.34%).
- Against the market: long side 1.27% a year (Sharpe 0.36), short side -0.94% (Sharpe -0.32; positive = its names lagged the market); long share 386%. Raw: long 2.21%, short -1.87%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 220% | 0.75% | 1.08 | 0.32 |
| mid | -95% | -0.32% | -0.47 | 0.33 |
| high | -26% | -0.09% | -0.11 | 0.35 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| CWK@2018-08-02 | CWK | -0.088% | -25.7% | 415 |
| GFF@2004-01-02 | GFF | 0.088% | 25.7% | 473 |
| CG@2012-05-03 | CG | -0.073% | -21.5% | 483 |
| HMST@2012-02-10 | HMST | 0.070% | 20.4% | 453 |
| XOM@2004-01-02 | XOM | -0.066% | -19.2% | 498 |
| CLF@2004-01-02 | CLF | -0.065% | -19.1% | 360 |
| FAF@2010-06-02 | FAF | -0.062% | -18.1% | 477 |
| RMBS@2004-01-02 | RMBS | -0.060% | -17.5% | 492 |
| PFSI@2013-05-09 | PFSI | 0.058% | 16.9% | 497 |
| SWK@2004-01-02 | SWK | 0.056% | 16.3% | 310 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2023-08-04 | USM@2004-01-02 | USM | -0.00065 | 92.9% | -0.0604% | -8.9% |  |
| 2022-11-02 | ROG@2004-01-02 | ROG | -0.00122 | -44.3% | 0.0538% | 7.9% |  |
| 2023-03-27 | FCNCA@2004-01-02 | FCNCA | -0.00092 | 53.7% | -0.0492% | -7.2% |  |
| 2023-11-09 | JRVR@2014-12-12 | JRVR | -0.00145 | -32.8% | 0.0474% | 7.0% |  |
| 2022-12-13 | VNDA@2006-04-12 | VNDA | -0.00146 | -31.1% | 0.0454% | 6.7% |  |
| 2022-09-28 | BIIB@2004-01-02 | BIIB | 0.00110 | 39.9% | 0.0440% | 6.5% |  |
| 2023-08-14 | HE@2004-01-02 | HE | 0.00128 | -33.8% | -0.0431% | -6.3% |  |
| 2022-05-10 | VRX@2004-01-02 | BHC | -0.00153 | -27.1% | 0.0416% | 6.1% |  |
| 2023-11-30 | IMGN@2004-01-02 | IMGN | 0.00049 | 82.8% | 0.0403% | 5.9% |  |
| 2022-11-10 | EBIX@2004-01-02 | EBIX | 0.00095 | 42.1% | 0.0400% | 5.9% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.52 | 0.13 | 0.29 |

## Trials

Trials in this window, every evaluation counted: **3,088**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
