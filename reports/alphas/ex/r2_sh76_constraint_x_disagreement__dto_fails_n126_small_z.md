# r2_sh76_constraint_x_disagreement__dto_fails_n126_small_z

SH76: overpricing needs both a short-sale constraint and disagreement: DIS = xr(xz(ln M_63(V / sh)) + xz(sd of the abnormal short ratio a over 63 sessions)), FINRA files and bars through t-1; CI = SH77's constraint index known at t; raw = -max(xr(CI), 0) * max(DIS, 0); DIS from turnover only, CI = fails-only index over 126 dates, the less liquid half only (gated), z transform.

Family SH, catalogue idea SH76; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.42** |
| Sharpe, gross, unsmoothed | 0.42 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.45 / 0.45 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.52 / 0.52 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -207% / 17% / -68% |
| rank IC (1 session ahead), mean | 0.0004 |
| IC information ratio, annualised | 0.11 |
| IC t-stat (Newey-West, 10 lags) | 0.36 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 70% |
| event IC (scored names only), mean / t-stat | 0.0052 / 3.53 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.31 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.35 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.15 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.12 |
| Sharpe, net, traded one session later | 0.13 |
| Sharpe, net of the cost model ($100M) | -0.26 |
| annual return, net of 5 bps | 0.50% |
| daily turnover | 3.1% |
| cost-model cost a year | 1.74% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.71% / 0.41% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.79.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.42 | 0.23 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.42 | 0.23 |
| residual Sharpe after momentum and reversal | 0.45 | 0.37 |
| Sharpe, gross, returns clipped at ±30% | 0.52 | 0.36 |
| rank IC x 100 | 0.04 | 0.27 |
| IC t-stat | 0.36 | 1.83 |
| P&L t-stat, gross, unsmoothed | 1.31 | 0.70 |
| Sharpe, gross, best-net half-life | 0.35 | 0.22 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.15 | 0.12 |
| best-net half-life | 60 | 60 |
| style R² | 0.50 | 0.71 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.42 | **0.45** | -0.07 | 0.01 | 0.01 |
| unsmoothed (h0) | 0.42 | 0.45 | -0.07 | 0.01 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.01 | -0.05 | -0.36 | -0.04 | 0.15 | -0.64 | -0.12 | 0.04 | -0.02 | 0.12 | 0.11 | 0.13 | 0.24 | 0.08 | -0.19 | 0.50 | 0.37 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.12 | 0.42 | 0.42% | 0.78% | 6.2% |
| 2 | 0.14 | 0.38 | 0.48% | 0.57% | 4.5% |
| 5 | 0.15 | 0.37 | 0.51% | 0.50% | 3.9% |
| 10 | 0.15 | 0.36 | 0.50% | 0.45% | 3.6% |
| 20 | 0.15 | 0.35 | 0.48% | 0.41% | 3.3% |
| 40 | 0.15 | 0.34 | 0.48% | 0.39% | 3.1% |
| 60 | 0.15 | 0.35 | 0.50% | 0.38% | 3.1% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.04 | 0.02 | 0.02 | 0.01 | 0.02 | 0.03 | 0.06 | 0.06 | 0.06 | 0.05 | 0.05 | 0.04 | 0.02 | 0.03 | 0.04 | 0.04 | 0.03 | 0.01 | 0.02 | 0.01 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.27 | 1.88 | 1.51 | 1.88 | 1.51 | 1.56 | 1.34 |
| 2013 | 0.33 | 0.43 | 0.09 | 0.43 | 0.09 | 0.17 | -0.05 |
| 2014 | -0.28 | 1.69 | 1.35 | 1.69 | 1.35 | 1.63 | 1.43 |
| 2015 | -0.20 | 0.64 | 0.32 | 0.64 | 0.32 | 1.18 | 0.97 |
| 2016 | 0.75 | 1.35 | 1.02 | 1.35 | 1.02 | 0.97 | 0.75 |
| 2017 | -0.20 | -0.04 | -0.36 | -0.04 | -0.36 | 0.22 | 0.01 |
| 2018 | -0.15 | -0.31 | -0.65 | -0.31 | -0.65 | 0.54 | 0.31 |
| 2019 | 0.07 | 0.44 | 0.10 | 0.44 | 0.10 | -0.07 | -0.29 |
| 2020 | -0.36 | -1.89 | -2.12 | -1.89 | -2.12 | -2.12 | -2.28 |
| 2021 | 0.17 | 1.23 | 1.01 | 1.23 | 1.01 | 0.99 | 0.84 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.42

- Top 1% of name-days: -207% of the gross P&L (17% of the absolute contributions); top 10 names: -68%.
- Returns clipped at ±30%: gross Sharpe 0.52 (return a year 1.73% against 1.45%).
- Against the market: long side 0.87% a year (Sharpe 0.30), short side 0.57% (Sharpe 0.15; positive = its names lagged the market); long share 60%. Raw: long 8.74%, short -7.29%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 279% | 4.03% | 0.80 | 0.62 |
| mid | -180% | -2.61% | -0.57 | 0.38 |
| high | 1% | 0.02% | 0.47 | 0.00 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| STRP@2013-08-01 |  | -0.126% | -8.7% | 495 |
| PTCT@2013-06-20 | PTCT | -0.111% | -7.7% | 1203 |
| PTC@2004-01-02 | PAR | -0.100% | -6.9% | 441 |
| AXSM@2015-11-19 | AXSM | -0.095% | -6.6% | 477 |
| HA@2004-01-02 | HA | -0.095% | -6.5% | 1546 |
| GES@2004-01-02 | GES | -0.094% | -6.5% | 1789 |
| UNT@2004-01-02 | UNT | -0.092% | -6.3% | 1929 |
| BOOT@2014-10-30 | BOOT | -0.092% | -6.3% | 1413 |
| MAXR@2017-10-10 | MAXR | -0.090% | -6.2% | 389 |
| CCXI@2012-02-08 | CCXI | -0.087% | -6.0% | 283 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00523 | 171.6% | -0.8981% | -6.2% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00353 | 193.5% | -0.6832% | -4.7% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | -0.00397 | 168.1% | -0.6675% | -4.6% |  |
| 2014-01-09 | ICPT@2012-10-11 | ICPT | 0.00223 | 281.1% | 0.6261% | 4.3% |  |
| 2013-07-15 | LEAP@2005-06-29 | LEAP | -0.00526 | 112.4% | -0.5917% | -4.1% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | -0.00437 | 130.0% | -0.5679% | -3.9% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | 0.00379 | 146.0% | 0.5539% | 3.8% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | -0.00339 | 151.2% | -0.5131% | -3.5% |  |
| 2021-10-08 | CCXI@2012-02-08 | CCXI | -0.00503 | 96.0% | -0.4831% | -3.3% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00193 | 230.9% | 0.4453% | 3.1% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.08 | 0.23 | 0.62 |

## Trials

Trials in this window, every evaluation counted: **80,012**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
