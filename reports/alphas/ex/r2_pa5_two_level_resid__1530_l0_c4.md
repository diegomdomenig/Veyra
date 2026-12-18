# r2_pa5_two_level_resid__1530_l0_c4

__1530_l0 with clusters of about 4 names.

Family PX-A, catalogue idea PA5; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **1.45** |
| Sharpe, gross, unsmoothed | 1.45 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 1.30 / 1.30 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 1.49 / 1.49 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 48% / 11% / -2% |
| rank IC (1 session ahead), mean | 0.0043 |
| IC information ratio, annualised | 1.35 |
| IC t-stat (Newey-West, 10 lags) | 3.31 |
| years with positive IC | 90% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0043 / 3.31 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 3.57 |
| best-net smoothing half-life (sessions) | 20 |
| Sharpe, gross, best-net half-life | 1.24 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.45 |
| Sharpe, net of 5 bps/side, best-gross half-life | -1.50 |
| Sharpe, net, traded one session later | 0.31 |
| Sharpe, net of the cost model ($100M) | -0.56 |
| annual return, net of 5 bps | 1.04% |
| daily turnover | 12.7% |
| cost-model cost a year | 3.95% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.57% / 1.33% |
| beta to the equal-weighted market | 0.04 |
| universe coverage | 41% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.94.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.45 | 1.21 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 1.45 | 1.21 |
| residual Sharpe after momentum and reversal | 1.30 | 1.09 |
| Sharpe, gross, returns clipped at ±30% | 1.49 | 1.26 |
| rank IC x 100 | 0.43 | 0.42 |
| IC t-stat | 3.31 | 3.03 |
| P&L t-stat, gross, unsmoothed | 3.57 | 3.12 |
| Sharpe, gross, best-net half-life | 1.24 | 1.03 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.45 | 0.42 |
| best-net half-life | 20 | 20 |
| style R² | 0.49 | 0.58 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 1.45 | **1.30** | 0.01 | 0.55 | 0.57 |
| unsmoothed (h0) | 1.45 | 1.30 | 0.01 | 0.55 | 0.57 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.32 | 0.31 | 0.00 | -0.10 | 0.06 | 0.24 | -0.35 | -0.51 | -0.07 | -0.26 | 0.16 | 0.25 | 0.16 | 0.18 | -0.02 | 0.49 | -0.26 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.50 | 1.45 | -4.06% | 7.75% | 61.5% |
| 2 | -0.38 | 1.27 | -1.05% | 4.31% | 34.2% |
| 5 | 0.10 | 1.40 | 0.27% | 3.18% | 25.2% |
| 10 | 0.29 | 1.37 | 0.73% | 2.43% | 19.3% |
| 20 | 0.45 | 1.24 | 1.04% | 1.60% | 12.7% |
| 40 | 0.26 | 0.98 | 0.54% | 1.28% | 10.1% |
| 60 | 0.15 | 0.74 | 0.33% | 1.01% | 8.0% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.43 | 0.13 | 0.09 | 0.10 | 0.04 | 0.09 | 0.08 | 0.16 | 0.16 | 0.15 | 0.09 | 0.05 | 0.08 | 0.07 | 0.07 | 0.09 | 0.15 | 0.04 | -0.12 | -0.10 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=20).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.88 | 2.70 | -3.01 | 2.70 | -3.01 | 1.94 | 0.86 |
| 2013 | 0.35 | 1.35 | -5.36 | 1.35 | -5.36 | 0.75 | -0.42 |
| 2014 | 0.39 | 0.81 | -4.26 | 0.81 | -4.26 | 0.07 | -0.89 |
| 2015 | 0.65 | 2.07 | -2.70 | 2.07 | -2.70 | -0.64 | -1.52 |
| 2016 | 0.06 | 1.60 | -2.65 | 1.60 | -2.65 | 2.41 | 1.42 |
| 2017 | 0.68 | 3.08 | -3.31 | 3.08 | -3.31 | 0.75 | -0.37 |
| 2018 | -0.16 | 0.86 | -4.06 | 0.86 | -4.06 | 0.52 | -0.54 |
| 2019 | 0.10 | 0.87 | -4.11 | 0.87 | -4.11 | 2.13 | 1.10 |
| 2020 | 1.13 | 2.39 | 1.20 | 2.39 | 1.20 | 2.48 | 2.08 |
| 2021 | 0.23 | 1.26 | -2.06 | 1.26 | -2.06 | 1.42 | 0.55 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 1.45

- Top 1% of name-days: 48% of the gross P&L (11% of the absolute contributions); top 10 names: -2%.
- Returns clipped at ±30%: gross Sharpe 1.49 (return a year 3.92% against 3.95%).
- Against the market: long side 1.95% a year (Sharpe 0.92), short side 2.00% (Sharpe 1.05; positive = its names lagged the market); long share 49%. Raw: long 9.84%, short -5.89%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 31% | 1.22% | 1.21 | 0.21 |
| mid | 35% | 1.37% | 1.10 | 0.33 |
| high | 35% | 1.36% | 0.99 | 0.45 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| SAVE@2011-05-26 | SAVE | -0.055% | -1.4% | 2155 |
| WYNw@2006-07-19 | TNL | 0.051% | 1.3% | 2268 |
| DB@2004-01-02 | DB | -0.049% | -1.3% | 1649 |
| PAAS@2004-01-02 | PAAS | 0.048% | 1.2% | 2426 |
| WLT@2004-01-02 | WLT | -0.042% | -1.1% | 627 |
| LRN@2007-12-13 | LRN | -0.042% | -1.1% | 1006 |
| OSG@2004-01-02 | OSG | -0.041% | -1.0% | 210 |
| GCO@2004-01-02 | GCO | 0.040% | 1.0% | 1125 |
| SCTY@2012-12-13 |  | -0.039% | -1.0% | 602 |
| AMG@2004-01-02 | AMG | 0.039% | 1.0% | 2225 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-10-07 | SOLR@2008-07-24 | GTAT | 0.00334 | 51.2% | 0.1713% | 0.4% |  |
| 2012-08-02 | NITE@2004-01-02 | KCG | 0.00266 | -62.8% | -0.1674% | -0.4% |  |
| 2013-10-21 | XTXI@2004-01-13 | XTXI | 0.00223 | 71.5% | 0.1592% | 0.4% |  |
| 2012-08-03 | NITE@2004-01-02 | KCG | 0.00266 | 57.0% | 0.1515% | 0.4% |  |
| 2021-02-10 | TLRY@2018-07-19 | TLRY | -0.00297 | 50.9% | -0.1512% | -0.4% |  |
| 2020-12-10 | SGMO@2004-01-02 | SGMO | 0.00278 | 53.0% | 0.1475% | 0.4% |  |
| 2021-02-11 | TLRY@2018-07-19 | TLRY | -0.00295 | -49.7% | 0.1467% | 0.4% |  |
| 2015-07-29 | RJET@2004-05-27 | RJET | 0.00274 | 52.9% | 0.1447% | 0.4% |  |
| 2016-04-04 | VA@2014-11-14 | VA | -0.00337 | 41.7% | -0.1406% | -0.4% |  |
| 2020-09-16 | GEB@2004-01-02 | INO | -0.00389 | 35.9% | -0.1395% | -0.4% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.41 | 0.34 | 0.48 |

## Trials

Trials in this window, every evaluation counted: **13,246**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
