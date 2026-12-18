# r2_ps18_lowvol_move_rev

Minus the sum over the last 3 days (to t-1) of z weighted by clip(1 - av, 0, 2), over sqrt 3: the part of the move made on below-normal dollar volume weighs more (catalogue main, k = 3).

Family PS, catalogue idea PS18; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.94** |
| Sharpe, gross, unsmoothed | 0.94 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.53 / 0.53 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.96 / 0.96 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 61% / 12% / 3% |
| rank IC (1 session ahead), mean | 0.0004 |
| IC information ratio, annualised | 0.09 |
| IC t-stat (Newey-West, 10 lags) | 0.25 |
| years with positive IC | 60% |
| share of names scored exactly 0 (sparse above 50%) | 1% |
| event IC (scored names only), mean / t-stat | 0.0004 / 0.25 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.40 |
| best-net smoothing half-life (sessions) | 20 |
| Sharpe, gross, best-net half-life | 0.57 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.07 |
| Sharpe, net of 5 bps/side, best-gross half-life | -2.20 |
| Sharpe, net, traded one session later | -0.23 |
| Sharpe, net of the cost model ($100M) | -0.97 |
| annual return, net of 5 bps | -0.26% |
| daily turnover | 17.0% |
| cost-model cost a year | 5.49% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.26% / 0.88% |
| beta to the equal-weighted market | 0.06 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.89.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.94 | 0.74 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.94 | 0.74 |
| residual Sharpe after momentum and reversal | 0.53 | 0.35 |
| Sharpe, gross, returns clipped at ±30% | 0.96 | 0.76 |
| rank IC x 100 | 0.04 | 0.17 |
| IC t-stat | 0.25 | 0.88 |
| P&L t-stat, gross, unsmoothed | 2.40 | 2.18 |
| Sharpe, gross, best-net half-life | 0.57 | 0.42 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.07 | -0.01 |
| best-net half-life | 20 | 20 |
| style R² | 0.62 | 0.63 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.94 | **0.53** | -0.01 | 0.71 | 0.70 |
| unsmoothed (h0) | 0.94 | 0.53 | -0.01 | 0.71 | 0.70 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.33 | 0.37 | 0.05 | -0.12 | 0.07 | 0.25 | -0.42 | -0.55 | -0.15 | -0.31 | 0.21 | 0.31 | 0.21 | 0.22 | -0.08 | 0.62 | -0.97 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -2.20 | 0.94 | -6.99% | 9.74% | 77.3% |
| 2 | -0.84 | 0.89 | -2.91% | 5.72% | 45.4% |
| 5 | -0.37 | 0.82 | -1.32% | 4.00% | 31.7% |
| 10 | -0.12 | 0.76 | -0.45% | 2.94% | 23.3% |
| 20 | -0.07 | 0.57 | -0.26% | 2.14% | 17.0% |
| 40 | -0.15 | 0.32 | -0.57% | 1.57% | 12.5% |
| 60 | -0.21 | 0.18 | -0.84% | 1.33% | 10.6% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.04 | -0.04 | -0.13 | -0.20 | -0.09 | 0.01 | -0.19 | -0.22 | -0.17 | 0.05 | 0.17 | 0.06 | -0.13 | -0.15 | -0.06 | 0.03 | 0.00 | 0.01 | -0.19 | -0.18 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=20).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.51 | 3.42 | -3.19 | 3.42 | -3.19 | 1.81 | 0.78 |
| 2013 | 0.16 | 2.37 | -5.64 | 2.37 | -5.64 | 0.66 | -0.64 |
| 2014 | -0.13 | -0.05 | -5.11 | -0.05 | -5.11 | -0.55 | -1.34 |
| 2015 | 0.29 | 1.00 | -3.23 | 1.00 | -3.23 | -1.09 | -1.73 |
| 2016 | -0.49 | 0.03 | -4.42 | 0.03 | -4.42 | 1.26 | 0.35 |
| 2017 | 0.17 | 1.23 | -4.47 | 1.23 | -4.47 | 0.79 | -0.27 |
| 2018 | 0.03 | 0.75 | -4.31 | 0.75 | -4.31 | -0.08 | -0.99 |
| 2019 | -0.68 | -0.88 | -5.55 | -0.88 | -5.55 | 2.15 | 1.25 |
| 2020 | 0.87 | 2.36 | 0.98 | 2.36 | 0.98 | 0.85 | 0.55 |
| 2021 | -0.36 | 0.10 | -2.38 | 0.10 | -2.38 | 0.98 | 0.38 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.94

- Top 1% of name-days: 61% of the gross P&L (12% of the absolute contributions); top 10 names: 3%.
- Returns clipped at ±30%: gross Sharpe 0.96 (return a year 2.93% against 3.00%).
- Against the market: long side 1.64% a year (Sharpe 0.91), short side 1.37% (Sharpe 0.92; positive = its names lagged the market); long share 55%. Raw: long 9.52%, short -6.52%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 24% | 0.72% | 0.57 | 0.34 |
| mid | 41% | 1.24% | 0.92 | 0.33 |
| high | 35% | 1.04% | 0.83 | 0.32 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| SLCA@2012-02-01 | SLCA | 0.031% | 1.0% | 1740 |
| CLVS@2011-11-16 | CLVS | 0.029% | 1.0% | 1913 |
| GME@2004-01-02 | GME | -0.029% | -1.0% | 2285 |
| QUAD@2010-07-06 | QUAD | -0.027% | -0.9% | 1972 |
| GCO@2004-01-02 | GCO | 0.025% | 0.8% | 2517 |
| PTEN@2004-01-02 | PTEN | 0.025% | 0.8% | 2096 |
| AEOS@2004-01-02 | AEO | 0.025% | 0.8% | 2517 |
| WYNw@2006-07-19 | TNL | 0.024% | 0.8% | 2516 |
| LCI@2004-01-02 | LCI | 0.023% | 0.8% | 1639 |
| FRGIV@2012-04-26 | FRGI | -0.023% | -0.8% | 1700 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00090 | 295.4% | 0.2664% | 0.9% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00070 | 230.9% | -0.1624% | -0.5% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00080 | 171.6% | 0.1371% | 0.5% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | 0.00075 | 146.0% | 0.1089% | 0.4% |  |
| 2019-08-05 | ALLK@2018-07-19 | ALLK | 0.00092 | 110.5% | 0.1018% | 0.3% |  |
| 2014-01-07 | NBIX@2004-01-02 | NBIX | -0.00112 | 89.7% | -0.1005% | -0.3% |  |
| 2012-06-22 | HNR@2004-01-02 | HNR | 0.00114 | 86.9% | 0.0991% | 0.3% |  |
| 2021-07-26 | DNJR@2018-03-20 | BTBT | 0.00089 | 109.7% | 0.0977% | 0.3% |  |
| 2020-12-14 | ARVN@2018-09-27 | ARVN | -0.00102 | 95.1% | -0.0965% | -0.3% |  |
| 2021-02-24 | GME@2004-01-02 | GME | -0.00092 | 103.9% | -0.0955% | -0.3% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.18 | 0.07 | 0.17 |

## Trials

Trials in this window, every evaluation counted: **16,942**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
