# r2_fs42_bb_price_anchor__int_near

Blend: mean of the cross-sectional ranks of buyback_ttm / mcap and of -|gap|, among anchor names.

Family FU-S, catalogue idea FS42; neutralisation: industry+style; window cf (2022-01-03 to 2023-12-29); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.79** |
| Sharpe, gross, unsmoothed | 0.79 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.80 / 0.80 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.79 / 0.79 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 13% / 10% / 49% |
| rank IC (1 session ahead), mean | 0.0012 |
| IC information ratio, annualised | 0.77 |
| IC t-stat (Newey-West, 10 lags) | 1.01 |
| years with positive IC | 100% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0027 / 0.84 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.11 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.19 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.08 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.19 |
| Sharpe, net, traded one session later | -0.08 |
| Sharpe, net of the cost model ($100M) | -0.22 |
| annual return, net of 5 bps | -0.18% |
| daily turnover | 2.8% |
| cost-model cost a year | 0.67% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 2.03% / -1.60% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.79.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.79 | 0.31 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.79 | 0.31 |
| residual Sharpe after momentum and reversal | 0.80 | 0.40 |
| Sharpe, gross, returns clipped at ±30% | 0.79 | 0.31 |
| rank IC x 100 | 0.12 | 0.07 |
| IC t-stat | 1.01 | 0.61 |
| P&L t-stat, gross, unsmoothed | 1.11 | 0.43 |
| Sharpe, gross, best-net half-life | 0.19 | 0.18 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.08 | -0.01 |
| best-net half-life | 60 | 60 |
| style R² | 0.30 | 0.51 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.79 | **0.80** | -0.03 | 0.02 | 0.00 |
| unsmoothed (h0) | 0.79 | 0.80 | -0.03 | 0.02 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.03 | -0.10 | -0.18 | -0.09 | -0.05 | 0.11 | -0.02 | -0.06 | -0.23 | 0.00 | 0.23 | 0.37 | 0.30 | 0.33 | -0.06 | 0.30 | -0.90 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.19 | 0.79 | -0.50% | 2.32% | 18.4% |
| 2 | -0.16 | 0.35 | -0.42% | 1.06% | 8.4% |
| 5 | -0.35 | 0.05 | -0.87% | 0.74% | 5.9% |
| 10 | -0.42 | -0.08 | -1.03% | 0.57% | 4.5% |
| 20 | -0.36 | -0.07 | -0.87% | 0.46% | 3.7% |
| 40 | -0.20 | 0.08 | -0.45% | 0.38% | 3.0% |
| 60 | -0.08 | 0.19 | -0.18% | 0.35% | 2.8% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.12 | 0.07 | 0.06 | 0.05 | 0.04 | 0.02 | 0.04 | 0.07 | 0.03 | 0.00 | -0.02 | -0.01 | 0.06 | 0.03 | 0.04 | -0.01 | -0.03 | -0.01 | -0.05 | 0.02 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2022 | 0.17 | 0.71 | -0.27 | 0.71 | -0.27 | 0.90 | 0.63 |
| 2023 | 0.06 | 0.89 | -0.10 | 0.89 | -0.10 | -0.57 | -0.84 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.79

- Top 1% of name-days: 13% of the gross P&L (10% of the absolute contributions); top 10 names: 49%.
- Returns clipped at ±30%: gross Sharpe 0.79 (return a year 2.05% against 2.08%).
- Against the market: long side 2.83% a year (Sharpe 0.87), short side -0.76% (Sharpe -0.26; positive = its names lagged the market); long share 136%. Raw: long 3.76%, short -1.69%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -26% | -0.54% | -0.35 | 0.24 |
| mid | 51% | 1.06% | 0.56 | 0.34 |
| high | 75% | 1.55% | 0.86 | 0.43 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| WIRE@2004-01-02 | WIRE | 0.489% | 23.6% | 486 |
| DDS@2004-01-02 | DDS | 0.458% | 22.1% | 426 |
| SONO@2018-08-02 | SONO | 0.435% | 21.0% | 477 |
| DXC@2017-04-03 | DXC | -0.398% | -19.2% | 423 |
| HEES@2006-01-31 | HEES | -0.322% | -15.5% | 279 |
| CUBI@2013-05-16 | CUBI | 0.314% | 15.1% | 237 |
| EXLS@2006-10-20 | EXLS | 0.304% | 14.6% | 434 |
| FMC@2004-01-02 | FMC | 0.280% | 13.5% | 254 |
| ORCL@2004-01-02 | ORCL | -0.273% | -13.2% | 501 |
| FPTB@2004-01-02 | BANC | -0.264% | -12.7% | 303 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2023-02-09 | SONO@2018-08-02 | SONO | 0.03596 | 16.5% | 0.5920% | 14.3% |  |
| 2023-08-03 | DXC@2017-04-03 | DXC | 0.00818 | -29.4% | -0.2409% | -5.8% |  |
| 2022-11-03 | PLMR@2019-04-17 | PLMR | -0.00939 | -24.5% | 0.2304% | 5.6% |  |
| 2022-02-11 | AMD@2004-01-02 | AMD | -0.02231 | -10.0% | 0.2233% | 5.4% |  |
| 2023-08-14 | X@2004-01-02 | X | 0.00586 | 36.8% | 0.2156% | 5.2% |  |
| 2022-02-03 | FB@2012-05-18 | FB | 0.00808 | -26.4% | -0.2132% | -5.2% |  |
| 2023-07-27 | EYE@2017-10-26 | EYE | 0.00961 | -22.0% | -0.2116% | -5.1% |  |
| 2023-03-10 | DOCU@2018-04-27 | DOCU | -0.00839 | -22.9% | 0.1917% | 4.6% |  |
| 2022-05-24 | CRMT@2004-01-02 | CRMT | -0.00621 | 30.8% | -0.1910% | -4.6% |  |
| 2023-03-27 | FCNCA@2004-01-02 | FCNCA | 0.00343 | 53.7% | 0.1843% | 4.5% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.06 | 0.24 | 0.16 |

## Trials

Trials in this window, every evaluation counted: **1,450**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
