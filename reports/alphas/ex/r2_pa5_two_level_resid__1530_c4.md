# r2_pa5_two_level_resid__1530_c4

PA5 (lambda 0.5) with the partial day t and clusters of about 4 names.

Family PX-A, catalogue idea PA5; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **1.65** |
| Sharpe, gross, unsmoothed | 1.65 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 1.50 / 1.50 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 1.70 / 1.70 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 53% / 11% / -5% |
| rank IC (1 session ahead), mean | 0.0035 |
| IC information ratio, annualised | 1.31 |
| IC t-stat (Newey-West, 10 lags) | 3.22 |
| years with positive IC | 80% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0035 / 3.22 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 4.13 |
| best-net smoothing half-life (sessions) | 20 |
| Sharpe, gross, best-net half-life | 1.42 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.44 |
| Sharpe, net of 5 bps/side, best-gross half-life | -2.12 |
| Sharpe, net, traded one session later | 0.26 |
| Sharpe, net of the cost model ($100M) | -0.81 |
| annual return, net of 5 bps | 0.84% |
| daily turnover | 12.7% |
| cost-model cost a year | 3.97% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.47% / 1.23% |
| beta to the equal-weighted market | 0.03 |
| universe coverage | 41% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.94.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.65 | 1.39 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 1.65 | 1.39 |
| residual Sharpe after momentum and reversal | 1.50 | 1.28 |
| Sharpe, gross, returns clipped at ±30% | 1.70 | 1.44 |
| rank IC x 100 | 0.35 | 0.32 |
| IC t-stat | 3.22 | 2.90 |
| P&L t-stat, gross, unsmoothed | 4.13 | 3.61 |
| Sharpe, gross, best-net half-life | 1.42 | 1.20 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.44 | 0.40 |
| best-net half-life | 20 | 20 |
| style R² | 0.37 | 0.48 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 1.65 | **1.50** | 0.01 | 0.38 | 0.44 |
| unsmoothed (h0) | 1.65 | 1.50 | 0.01 | 0.38 | 0.44 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.27 | 0.24 | 0.01 | -0.09 | 0.06 | 0.22 | -0.32 | -0.44 | -0.08 | -0.21 | 0.13 | 0.22 | 0.13 | 0.16 | -0.00 | 0.37 | -0.13 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -2.12 | 1.65 | -4.53% | 7.81% | 62.0% |
| 2 | -0.73 | 1.40 | -1.56% | 4.32% | 34.3% |
| 5 | -0.17 | 1.51 | -0.34% | 3.18% | 25.3% |
| 10 | 0.15 | 1.51 | 0.30% | 2.44% | 19.4% |
| 20 | 0.44 | 1.42 | 0.84% | 1.60% | 12.7% |
| 40 | 0.21 | 1.06 | 0.37% | 1.28% | 10.2% |
| 60 | 0.21 | 0.89 | 0.39% | 1.01% | 8.0% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.35 | 0.06 | 0.05 | 0.06 | 0.02 | 0.06 | 0.07 | 0.13 | 0.09 | 0.07 | 0.04 | 0.04 | 0.07 | 0.08 | 0.10 | 0.06 | 0.11 | -0.01 | -0.15 | -0.14 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=20).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 1.08 | 3.05 | -3.00 | 3.05 | -3.00 | 2.04 | 0.75 |
| 2013 | 0.54 | 2.37 | -5.42 | 2.37 | -5.42 | 0.93 | -0.47 |
| 2014 | 0.28 | 0.51 | -5.16 | 0.51 | -5.16 | -0.18 | -1.34 |
| 2015 | 0.60 | 2.49 | -3.00 | 2.49 | -3.00 | -0.37 | -1.45 |
| 2016 | -0.10 | 1.08 | -4.14 | 1.08 | -4.14 | 2.47 | 1.36 |
| 2017 | 0.52 | 3.06 | -4.04 | 3.06 | -4.04 | 0.46 | -0.79 |
| 2018 | -0.41 | 0.60 | -5.29 | 0.60 | -5.29 | 1.07 | -0.21 |
| 2019 | 0.05 | 1.38 | -4.12 | 1.38 | -4.12 | 2.23 | 1.14 |
| 2020 | 0.75 | 2.43 | 0.83 | 2.43 | 0.83 | 2.78 | 2.24 |
| 2021 | 0.17 | 1.98 | -2.24 | 1.98 | -2.24 | 1.88 | 0.84 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 1.65

- Top 1% of name-days: 53% of the gross P&L (11% of the absolute contributions); top 10 names: -5%.
- Returns clipped at ±30%: gross Sharpe 1.70 (return a year 3.51% against 3.53%).
- Against the market: long side 1.80% a year (Sharpe 0.94), short side 1.74% (Sharpe 1.00; positive = its names lagged the market); long share 51%. Raw: long 9.68%, short -6.15%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 35% | 1.24% | 1.38 | 0.22 |
| mid | 32% | 1.13% | 1.05 | 0.33 |
| high | 33% | 1.16% | 1.03 | 0.45 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| SAVE@2011-05-26 | SAVE | -0.059% | -1.7% | 2155 |
| WYNw@2006-07-19 | TNL | 0.049% | 1.4% | 2268 |
| PAAS@2004-01-02 | PAAS | 0.046% | 1.3% | 2426 |
| OSG@2004-01-02 | OSG | -0.046% | -1.3% | 210 |
| WLT@2004-01-02 | WLT | -0.046% | -1.3% | 627 |
| LRN@2007-12-13 | LRN | -0.045% | -1.3% | 1006 |
| DB@2004-01-02 | DB | -0.045% | -1.3% | 1649 |
| SCTY@2012-12-13 |  | -0.044% | -1.2% | 602 |
| UNFI@2004-01-02 | UNFI | 0.043% | 1.2% | 1281 |
| FII@2004-01-02 | FHI | -0.041% | -1.1% | 1689 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-12-05 | MMR@2004-01-02 | MMR | -0.00238 | 87.0% | -0.2069% | -0.6% |  |
| 2012-08-02 | NITE@2004-01-02 | KCG | 0.00275 | -62.8% | -0.1725% | -0.5% |  |
| 2020-12-10 | SGMO@2004-01-02 | SGMO | 0.00309 | 53.0% | 0.1636% | 0.5% |  |
| 2015-07-29 | RJET@2004-05-27 | RJET | 0.00307 | 52.9% | 0.1623% | 0.5% |  |
| 2014-10-07 | SOLR@2008-07-24 | GTAT | 0.00310 | 51.2% | 0.1588% | 0.5% |  |
| 2012-10-22 | OSG@2004-01-02 | OSG | 0.00255 | -62.2% | -0.1586% | -0.4% |  |
| 2012-08-03 | NITE@2004-01-02 | KCG | 0.00278 | 57.0% | 0.1586% | 0.4% |  |
| 2021-02-11 | TLRY@2018-07-19 | TLRY | -0.00302 | -49.7% | 0.1502% | 0.4% |  |
| 2013-10-21 | XTXI@2004-01-13 | XTXI | 0.00198 | 71.5% | 0.1415% | 0.4% |  |
| 2016-06-27 | HTWR@2009-02-25 | HTWR | 0.00150 | 92.8% | 0.1390% | 0.4% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.34 | 0.32 | 0.35 |

## Trials

Trials in this window, every evaluation counted: **13,498**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
