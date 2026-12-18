# r2_ps18_lowvol_move_rev__nt

PS18 main with the weight from the trade count (nt) instead of dollar volume.

Family PS, catalogue idea PS18; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.94** |
| Sharpe, gross, unsmoothed | 0.94 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.53 / 0.53 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.96 / 0.96 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 59% / 11% / 2% |
| rank IC (1 session ahead), mean | 0.0005 |
| IC information ratio, annualised | 0.12 |
| IC t-stat (Newey-West, 10 lags) | 0.32 |
| years with positive IC | 60% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0005 / 0.32 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.42 |
| best-net smoothing half-life (sessions) | 20 |
| Sharpe, gross, best-net half-life | 0.54 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.09 |
| Sharpe, net of 5 bps/side, best-gross half-life | -2.19 |
| Sharpe, net, traded one session later | -0.24 |
| Sharpe, net of the cost model ($100M) | -0.96 |
| annual return, net of 5 bps | -0.34% |
| daily turnover | 17.0% |
| cost-model cost a year | 5.47% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.22% / 0.84% |
| beta to the equal-weighted market | 0.06 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.90.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.94 | 0.74 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.94 | 0.74 |
| residual Sharpe after momentum and reversal | 0.53 | 0.35 |
| Sharpe, gross, returns clipped at ±30% | 0.96 | 0.76 |
| rank IC x 100 | 0.05 | 0.19 |
| IC t-stat | 0.32 | 0.96 |
| P&L t-stat, gross, unsmoothed | 2.42 | 2.19 |
| Sharpe, gross, best-net half-life | 0.54 | 0.40 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.09 | -0.03 |
| best-net half-life | 20 | 20 |
| style R² | 0.62 | 0.62 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.94 | **0.53** | -0.01 | 0.72 | 0.71 |
| unsmoothed (h0) | 0.94 | 0.53 | -0.01 | 0.72 | 0.71 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.33 | 0.36 | 0.03 | -0.12 | 0.07 | 0.24 | -0.44 | -0.54 | -0.16 | -0.32 | 0.22 | 0.32 | 0.22 | 0.22 | -0.10 | 0.62 | -0.98 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -2.19 | 0.94 | -7.02% | 9.78% | 77.6% |
| 2 | -0.83 | 0.87 | -2.91% | 5.72% | 45.4% |
| 5 | -0.37 | 0.80 | -1.34% | 3.99% | 31.7% |
| 10 | -0.13 | 0.73 | -0.48% | 2.94% | 23.3% |
| 20 | -0.09 | 0.54 | -0.34% | 2.14% | 17.0% |
| 40 | -0.17 | 0.28 | -0.67% | 1.57% | 12.5% |
| 60 | -0.23 | 0.15 | -0.97% | 1.33% | 10.6% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.05 | -0.04 | -0.14 | -0.20 | -0.10 | 0.00 | -0.20 | -0.22 | -0.17 | 0.05 | 0.18 | 0.06 | -0.12 | -0.15 | -0.05 | 0.03 | -0.01 | -0.00 | -0.20 | -0.17 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=20).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.53 | 3.41 | -3.11 | 3.41 | -3.11 | 1.93 | 0.93 |
| 2013 | 0.19 | 2.46 | -5.42 | 2.46 | -5.42 | 0.59 | -0.67 |
| 2014 | -0.12 | -0.08 | -5.19 | -0.08 | -5.19 | -0.51 | -1.30 |
| 2015 | 0.33 | 0.97 | -3.24 | 0.97 | -3.24 | -1.11 | -1.74 |
| 2016 | -0.49 | 0.02 | -4.45 | 0.02 | -4.45 | 1.13 | 0.24 |
| 2017 | 0.14 | 1.09 | -4.54 | 1.09 | -4.54 | 0.73 | -0.29 |
| 2018 | 0.01 | 0.73 | -4.26 | 0.73 | -4.26 | -0.19 | -1.05 |
| 2019 | -0.67 | -0.79 | -5.39 | -0.79 | -5.39 | 2.08 | 1.22 |
| 2020 | 0.86 | 2.32 | 0.94 | 2.32 | 0.94 | 0.75 | 0.46 |
| 2021 | -0.30 | 0.18 | -2.27 | 0.18 | -2.27 | 0.97 | 0.39 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.94

- Top 1% of name-days: 59% of the gross P&L (11% of the absolute contributions); top 10 names: 2%.
- Returns clipped at ±30%: gross Sharpe 0.96 (return a year 2.98% against 3.01%).
- Against the market: long side 1.53% a year (Sharpe 0.91), short side 1.49% (Sharpe 0.93; positive = its names lagged the market); long share 51%. Raw: long 9.41%, short -6.40%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 24% | 0.73% | 0.57 | 0.34 |
| mid | 41% | 1.24% | 0.91 | 0.34 |
| high | 34% | 1.04% | 0.84 | 0.32 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| SLCA@2012-02-01 | SLCA | 0.032% | 1.1% | 1740 |
| CLVS@2011-11-16 | CLVS | 0.032% | 1.1% | 1913 |
| GME@2004-01-02 | GME | -0.026% | -0.9% | 2285 |
| PTEN@2004-01-02 | PTEN | 0.026% | 0.9% | 2096 |
| CVNA@2017-04-28 | CVNA | 0.025% | 0.8% | 903 |
| XONE@2013-02-07 |  | -0.025% | -0.8% | 1185 |
| QUAD@2010-07-06 | QUAD | -0.025% | -0.8% | 1972 |
| GCO@2004-01-02 | GCO | 0.025% | 0.8% | 2517 |
| AEOS@2004-01-02 | AEO | 0.024% | 0.8% | 2517 |
| SCTY@2012-12-13 |  | -0.024% | -0.8% | 751 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00102 | 230.9% | -0.2354% | -0.8% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00079 | 295.4% | 0.2340% | 0.8% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00076 | 171.6% | 0.1301% | 0.4% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | 0.00050 | 193.5% | 0.0974% | 0.3% |  |
| 2014-01-07 | NBIX@2004-01-02 | NBIX | -0.00107 | 89.7% | -0.0964% | -0.3% |  |
| 2020-12-14 | ARVN@2018-09-27 | ARVN | -0.00101 | 95.1% | -0.0963% | -0.3% |  |
| 2012-06-22 | HNR@2004-01-02 | HNR | 0.00110 | 86.9% | 0.0956% | 0.3% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | -0.00070 | 130.0% | -0.0906% | -0.3% |  |
| 2021-02-24 | GME@2004-01-02 | GME | -0.00087 | 103.9% | -0.0905% | -0.3% |  |
| 2020-03-02 | KPTI@2013-11-06 | KPTI | -0.00129 | 69.6% | -0.0901% | -0.3% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.18 | 0.08 | 0.18 |

## Trials

Trials in this window, every evaluation counted: **17,152**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
