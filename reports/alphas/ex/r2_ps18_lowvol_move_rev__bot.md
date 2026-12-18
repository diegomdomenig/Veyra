# r2_ps18_lowvol_move_rev__bot

PS18 main within the less liquid half.

Family PS, catalogue idea PS18; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.80** |
| Sharpe, gross, unsmoothed | 0.80 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.29 / 0.29 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.81 / 0.81 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 69% / 11% / -3% |
| rank IC (1 session ahead), mean | -0.0006 |
| IC information ratio, annualised | -0.22 |
| IC t-stat (Newey-West, 10 lags) | -0.61 |
| years with positive IC | 60% |
| share of names scored exactly 0 (sparse above 50%) | 1% |
| event IC (scored names only), mean / t-stat | -0.0009 / -0.66 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.06 |
| best-net smoothing half-life (sessions) | 40 |
| Sharpe, gross, best-net half-life | 0.39 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.13 |
| Sharpe, net of 5 bps/side, best-gross half-life | -2.36 |
| Sharpe, net, traded one session later | -0.23 |
| Sharpe, net of the cost model ($100M) | -1.45 |
| annual return, net of 5 bps | -0.46% |
| daily turnover | 12.3% |
| cost-model cost a year | 6.08% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.26% / 0.08% |
| beta to the equal-weighted market | 0.05 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.86.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.80 | 0.69 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.80 | 0.69 |
| residual Sharpe after momentum and reversal | 0.29 | 0.28 |
| Sharpe, gross, returns clipped at ±30% | 0.81 | 0.71 |
| rank IC x 100 | -0.06 | -0.04 |
| IC t-stat | -0.61 | -0.31 |
| P&L t-stat, gross, unsmoothed | 2.06 | 2.00 |
| Sharpe, gross, best-net half-life | 0.39 | 0.47 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.13 | -0.03 |
| best-net half-life | 40 | 20 |
| style R² | 0.57 | 0.59 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.80 | **0.29** | 0.01 | 0.68 | 0.63 |
| unsmoothed (h0) | 0.80 | 0.29 | 0.01 | 0.68 | 0.63 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.29 | 0.34 | 0.05 | -0.10 | 0.03 | 0.21 | -0.51 | -0.44 | -0.17 | -0.31 | 0.20 | 0.31 | 0.17 | 0.22 | -0.09 | 0.57 | -0.71 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -2.36 | 0.80 | -7.50% | 9.80% | 77.8% |
| 2 | -1.13 | 0.60 | -3.89% | 5.73% | 45.5% |
| 5 | -0.65 | 0.57 | -2.25% | 3.97% | 31.5% |
| 10 | -0.32 | 0.61 | -1.08% | 2.91% | 23.1% |
| 20 | -0.15 | 0.54 | -0.51% | 2.11% | 16.7% |
| 40 | -0.13 | 0.39 | -0.46% | 1.55% | 12.3% |
| 60 | -0.16 | 0.29 | -0.56% | 1.32% | 10.5% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.06 | -0.15 | -0.25 | -0.26 | -0.21 | -0.04 | -0.19 | -0.20 | -0.18 | 0.03 | 0.17 | 0.13 | -0.05 | -0.08 | -0.04 | -0.01 | -0.03 | 0.04 | -0.06 | -0.09 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=40).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.18 | 3.10 | -3.00 | 3.10 | -3.00 | 1.73 | 0.95 |
| 2013 | -0.15 | 1.19 | -5.79 | 1.19 | -5.79 | 0.38 | -0.57 |
| 2014 | 0.09 | 0.81 | -4.06 | 0.81 | -4.06 | -0.01 | -0.64 |
| 2015 | 0.24 | 0.85 | -3.21 | 0.85 | -3.21 | -1.33 | -1.82 |
| 2016 | -0.48 | -0.59 | -4.86 | -0.59 | -4.86 | 1.14 | 0.45 |
| 2017 | 0.06 | 0.50 | -4.27 | 0.50 | -4.27 | 0.68 | -0.09 |
| 2018 | 0.15 | 1.04 | -3.87 | 1.04 | -3.87 | -0.40 | -1.10 |
| 2019 | -0.66 | -1.37 | -6.16 | -1.37 | -6.16 | 1.58 | 0.95 |
| 2020 | 0.39 | 2.16 | 0.78 | 2.16 | 0.78 | 0.62 | 0.37 |
| 2021 | -0.41 | -0.01 | -2.86 | -0.01 | -2.86 | 0.29 | -0.20 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.80

- Top 1% of name-days: 69% of the gross P&L (11% of the absolute contributions); top 10 names: -3%.
- Returns clipped at ±30%: gross Sharpe 0.81 (return a year 2.46% against 2.55%).
- Against the market: long side 1.59% a year (Sharpe 0.62), short side 0.97% (Sharpe 0.43; positive = its names lagged the market); long share 62%. Raw: long 9.46%, short -6.92%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 55% | 1.41% | 0.63 | 0.67 |
| mid | 45% | 1.14% | 0.76 | 0.33 |
| high | -0% | -0.00% | -0.33 | 0.00 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| QUAD@2010-07-06 | QUAD | -0.046% | -1.8% | 1972 |
| BZH@2004-01-02 | BZH | 0.046% | 1.8% | 2135 |
| GCO@2004-01-02 | GCO | 0.046% | 1.8% | 2249 |
| ZAGG@2009-11-10 | ZAGG | 0.044% | 1.7% | 1085 |
| FRGIV@2012-04-26 | FRGI | -0.043% | -1.7% | 1699 |
| ITCI@2014-01-31 | ITCI | -0.040% | -1.6% | 1395 |
| CENX@2004-01-02 | CENX | 0.040% | 1.6% | 1423 |
| AIR@2004-01-02 | AIR | -0.038% | -1.5% | 2517 |
| GGC@2004-01-02 | AXLL | -0.037% | -1.5% | 213 |
| ARVN@2018-09-27 | ARVN | -0.037% | -1.5% | 427 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00127 | 230.9% | -0.2941% | -1.2% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00152 | 171.6% | 0.2613% | 1.0% |  |
| 2021-07-26 | DNJR@2018-03-20 | BTBT | 0.00207 | 109.7% | 0.2270% | 0.9% |  |
| 2020-12-14 | ARVN@2018-09-27 | ARVN | -0.00224 | 95.1% | -0.2130% | -0.8% |  |
| 2019-08-05 | ALLK@2018-07-19 | ALLK | 0.00187 | 110.5% | 0.2072% | 0.8% |  |
| 2014-01-07 | NBIX@2004-01-02 | NBIX | -0.00223 | 89.7% | -0.1996% | -0.8% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | -0.00152 | 130.0% | -0.1977% | -0.8% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | 0.00127 | 146.0% | 0.1862% | 0.7% |  |
| 2016-01-29 | GGC@2004-01-02 | AXLL | -0.00219 | 83.0% | -0.1815% | -0.7% |  |
| 2020-03-02 | KPTI@2013-11-06 | KPTI | -0.00259 | 69.6% | -0.1805% | -0.7% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.12 | -0.05 | -1.93 |

## Trials

Trials in this window, every evaluation counted: **17,936**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
