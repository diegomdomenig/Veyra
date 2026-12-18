# r2_ps18_lowvol_move_rev__ctrl

Control: plain -sum z / sqrt 3 over the same days (weight 1).

Family PS, catalogue idea PS18; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.96** |
| Sharpe, gross, unsmoothed | 0.96 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.58 / 0.58 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 1.00 / 1.00 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 53% / 12% / 2% |
| rank IC (1 session ahead), mean | 0.0015 |
| IC information ratio, annualised | 0.37 |
| IC t-stat (Newey-West, 10 lags) | 1.02 |
| years with positive IC | 60% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0015 / 1.02 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.40 |
| best-net smoothing half-life (sessions) | 20 |
| Sharpe, gross, best-net half-life | 0.59 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.00 |
| Sharpe, net of 5 bps/side, best-gross half-life | -1.96 |
| Sharpe, net, traded one session later | -0.14 |
| Sharpe, net of the cost model ($100M) | -0.82 |
| annual return, net of 5 bps | -0.02% |
| daily turnover | 17.3% |
| cost-model cost a year | 5.54% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.50% / 0.92% |
| beta to the equal-weighted market | 0.07 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.91.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.96 | 0.76 |
| best-gross half-life | 0 | 2 |
| Sharpe, gross, unsmoothed | 0.96 | 0.76 |
| residual Sharpe after momentum and reversal | 0.58 | 0.45 |
| Sharpe, gross, returns clipped at ±30% | 1.00 | 0.79 |
| rank IC x 100 | 0.15 | 0.29 |
| IC t-stat | 1.02 | 1.49 |
| P&L t-stat, gross, unsmoothed | 2.40 | 2.21 |
| Sharpe, gross, best-net half-life | 0.59 | 0.43 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.00 | 0.01 |
| best-net half-life | 20 | 20 |
| style R² | 0.64 | 0.62 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.96 | **0.58** | -0.01 | 0.78 | 0.75 |
| unsmoothed (h0) | 0.96 | 0.58 | -0.01 | 0.78 | 0.75 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.34 | 0.37 | 0.01 | -0.11 | 0.07 | 0.24 | -0.44 | -0.54 | -0.13 | -0.33 | 0.22 | 0.32 | 0.23 | 0.23 | -0.09 | 0.64 | -0.91 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.96 | 0.96 | -6.58% | 9.56% | 75.8% |
| 2 | -0.67 | 0.93 | -2.49% | 5.68% | 45.1% |
| 5 | -0.24 | 0.86 | -0.93% | 3.99% | 31.7% |
| 10 | -0.03 | 0.79 | -0.10% | 2.96% | 23.5% |
| 20 | -0.00 | 0.59 | -0.02% | 2.18% | 17.3% |
| 40 | -0.12 | 0.31 | -0.51% | 1.62% | 12.9% |
| 60 | -0.20 | 0.15 | -0.94% | 1.39% | 11.0% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.15 | 0.08 | -0.04 | -0.12 | -0.05 | 0.05 | -0.13 | -0.18 | -0.13 | 0.06 | 0.22 | 0.07 | -0.07 | -0.11 | -0.05 | 0.04 | 0.03 | 0.07 | -0.12 | -0.15 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=20).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.81 | 3.93 | -2.32 | 3.93 | -2.32 | 2.14 | 1.24 |
| 2013 | 0.32 | 2.20 | -5.31 | 2.20 | -5.31 | 0.18 | -0.96 |
| 2014 | -0.09 | -0.33 | -5.03 | -0.33 | -5.03 | -0.69 | -1.41 |
| 2015 | 0.28 | 0.99 | -3.17 | 0.99 | -3.17 | -0.99 | -1.60 |
| 2016 | -0.44 | 0.06 | -4.26 | 0.06 | -4.26 | 1.17 | 0.32 |
| 2017 | 0.27 | 0.98 | -4.28 | 0.98 | -4.28 | 0.63 | -0.29 |
| 2018 | 0.34 | 1.70 | -3.17 | 1.70 | -3.17 | -0.03 | -0.89 |
| 2019 | -0.60 | -0.78 | -5.30 | -0.78 | -5.30 | 1.98 | 1.14 |
| 2020 | 0.82 | 2.20 | 0.92 | 2.20 | 0.92 | 0.91 | 0.64 |
| 2021 | -0.17 | 0.16 | -2.12 | 0.16 | -2.12 | 1.13 | 0.59 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.96

- Top 1% of name-days: 53% of the gross P&L (12% of the absolute contributions); top 10 names: 2%.
- Returns clipped at ±30%: gross Sharpe 1.00 (return a year 3.22% against 3.23%).
- Against the market: long side 1.74% a year (Sharpe 0.98), short side 1.49% (Sharpe 0.90; positive = its names lagged the market); long share 54%. Raw: long 9.62%, short -6.40%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 32% | 1.05% | 0.83 | 0.34 |
| mid | 40% | 1.29% | 0.92 | 0.34 |
| high | 28% | 0.89% | 0.65 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | -0.054% | -1.7% | 2285 |
| SLCA@2012-02-01 | SLCA | 0.033% | 1.0% | 1740 |
| GCO@2004-01-02 | GCO | 0.029% | 0.9% | 2517 |
| AVII@2004-01-02 | SRPT | -0.029% | -0.9% | 2327 |
| QSII@2004-01-02 | NXGN | 0.026% | 0.8% | 2517 |
| XONE@2013-02-07 |  | -0.026% | -0.8% | 1185 |
| INSM@2004-01-02 | INSM | 0.026% | 0.8% | 2054 |
| CAKE@2004-01-02 | CAKE | 0.025% | 0.8% | 2517 |
| WYNw@2006-07-19 | TNL | 0.024% | 0.8% | 2516 |
| VRX@2004-01-02 | BHC | 0.024% | 0.7% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00081 | 295.4% | 0.2392% | 0.7% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | 0.00090 | 193.5% | 0.1750% | 0.5% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00074 | 230.9% | -0.1719% | -0.5% |  |
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00061 | 281.1% | -0.1702% | -0.5% |  |
| 2021-01-27 | GME@2004-01-02 | GME | -0.00113 | 134.8% | -0.1517% | -0.5% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | 0.00086 | 172.2% | 0.1481% | 0.5% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | -0.00155 | 95.2% | -0.1474% | -0.5% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00096 | 145.0% | 0.1394% | 0.4% |  |
| 2012-01-09 | INHX@2004-06-04 | INHX | 0.00093 | 140.1% | 0.1304% | 0.4% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00075 | 171.6% | 0.1279% | 0.4% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.01 | 0.20 | 0.20 |

## Trials

Trials in this window, every evaluation counted: **17,054**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
