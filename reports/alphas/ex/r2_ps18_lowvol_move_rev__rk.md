# r2_ps18_lowvol_move_rev__rk

PS18 main with a rank weight 1 - 2 R(av) in [0, 2] (relative to the other names that day) instead of clip(1 - av, 0, 2).

Family PS, catalogue idea PS18; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.91** |
| Sharpe, gross, unsmoothed | 0.91 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.47 / 0.47 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.92 / 0.92 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 61% / 12% / 2% |
| rank IC (1 session ahead), mean | 0.0001 |
| IC information ratio, annualised | 0.02 |
| IC t-stat (Newey-West, 10 lags) | 0.06 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0001 / 0.06 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.32 |
| best-net smoothing half-life (sessions) | 20 |
| Sharpe, gross, best-net half-life | 0.56 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.11 |
| Sharpe, net of 5 bps/side, best-gross half-life | -2.38 |
| Sharpe, net, traded one session later | -0.27 |
| Sharpe, net of the cost model ($100M) | -1.06 |
| annual return, net of 5 bps | -0.39% |
| daily turnover | 16.8% |
| cost-model cost a year | 5.45% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.18% / 0.80% |
| beta to the equal-weighted market | 0.06 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.89.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.91 | 0.73 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.91 | 0.73 |
| residual Sharpe after momentum and reversal | 0.47 | 0.32 |
| Sharpe, gross, returns clipped at ±30% | 0.92 | 0.74 |
| rank IC x 100 | 0.01 | 0.14 |
| IC t-stat | 0.06 | 0.75 |
| P&L t-stat, gross, unsmoothed | 2.32 | 2.13 |
| Sharpe, gross, best-net half-life | 0.56 | 0.42 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.11 | -0.02 |
| best-net half-life | 20 | 20 |
| style R² | 0.62 | 0.63 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.91 | **0.47** | -0.01 | 0.67 | 0.68 |
| unsmoothed (h0) | 0.91 | 0.47 | -0.01 | 0.67 | 0.68 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.33 | 0.36 | 0.06 | -0.13 | 0.07 | 0.24 | -0.43 | -0.55 | -0.15 | -0.31 | 0.20 | 0.31 | 0.20 | 0.22 | -0.09 | 0.62 | -1.00 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -2.38 | 0.91 | -7.18% | 9.67% | 76.7% |
| 2 | -0.96 | 0.86 | -3.17% | 5.73% | 45.5% |
| 5 | -0.46 | 0.79 | -1.55% | 3.99% | 31.7% |
| 10 | -0.18 | 0.74 | -0.63% | 2.93% | 23.2% |
| 20 | -0.11 | 0.56 | -0.39% | 2.12% | 16.8% |
| 40 | -0.17 | 0.31 | -0.64% | 1.55% | 12.3% |
| 60 | -0.23 | 0.18 | -0.88% | 1.31% | 10.4% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.01 | -0.06 | -0.16 | -0.22 | -0.10 | -0.02 | -0.20 | -0.23 | -0.18 | 0.04 | 0.15 | 0.04 | -0.14 | -0.16 | -0.07 | 0.02 | 0.01 | 0.01 | -0.17 | -0.17 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=20).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.46 | 3.28 | -3.50 | 3.28 | -3.50 | 1.72 | 0.66 |
| 2013 | 0.13 | 2.25 | -5.94 | 2.25 | -5.94 | 0.66 | -0.66 |
| 2014 | -0.16 | -0.13 | -5.40 | -0.13 | -5.40 | -0.42 | -1.24 |
| 2015 | 0.27 | 0.93 | -3.43 | 0.93 | -3.43 | -1.23 | -1.88 |
| 2016 | -0.47 | 0.02 | -4.59 | 0.02 | -4.59 | 1.23 | 0.28 |
| 2017 | 0.15 | 1.23 | -4.73 | 1.23 | -4.73 | 0.85 | -0.26 |
| 2018 | -0.02 | 0.64 | -4.55 | 0.64 | -4.55 | -0.05 | -0.99 |
| 2019 | -0.73 | -1.05 | -5.93 | -1.05 | -5.93 | 2.03 | 1.10 |
| 2020 | 0.85 | 2.35 | 0.91 | 2.35 | 0.91 | 0.88 | 0.57 |
| 2021 | -0.38 | 0.11 | -2.47 | 0.11 | -2.47 | 0.91 | 0.29 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.91

- Top 1% of name-days: 61% of the gross P&L (12% of the absolute contributions); top 10 names: 2%.
- Returns clipped at ±30%: gross Sharpe 0.92 (return a year 2.66% against 2.74%).
- Against the market: long side 1.53% a year (Sharpe 0.87), short side 1.21% (Sharpe 0.86; positive = its names lagged the market); long share 56%. Raw: long 9.41%, short -6.67%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 23% | 0.62% | 0.50 | 0.34 |
| mid | 42% | 1.15% | 0.89 | 0.33 |
| high | 35% | 0.97% | 0.83 | 0.32 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| CLVS@2011-11-16 | CLVS | 0.031% | 1.1% | 1913 |
| SLCA@2012-02-01 | SLCA | 0.030% | 1.1% | 1740 |
| QUAD@2010-07-06 | QUAD | -0.028% | -1.0% | 1972 |
| GME@2004-01-02 | GME | -0.026% | -1.0% | 2285 |
| FRGIV@2012-04-26 | FRGI | -0.026% | -1.0% | 1700 |
| PTEN@2004-01-02 | PTEN | 0.025% | 0.9% | 2096 |
| AEOS@2004-01-02 | AEO | 0.023% | 0.8% | 2517 |
| RETA@2016-05-26 | RETA | 0.023% | 0.8% | 837 |
| XONE@2013-02-07 |  | -0.023% | -0.8% | 1185 |
| CVNA@2017-04-28 | CVNA | 0.023% | 0.8% | 903 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00095 | 295.4% | 0.2796% | 1.0% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00086 | 230.9% | -0.1975% | -0.7% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00075 | 171.6% | 0.1292% | 0.5% |  |
| 2021-07-26 | DNJR@2018-03-20 | BTBT | 0.00116 | 109.7% | 0.1267% | 0.5% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | 0.00080 | 146.0% | 0.1163% | 0.4% |  |
| 2019-08-05 | ALLK@2018-07-19 | ALLK | 0.00100 | 110.5% | 0.1106% | 0.4% |  |
| 2014-01-07 | NBIX@2004-01-02 | NBIX | -0.00115 | 89.7% | -0.1027% | -0.4% |  |
| 2012-06-22 | HNR@2004-01-02 | HNR | 0.00118 | 86.9% | 0.1021% | 0.4% |  |
| 2020-03-19 | GES@2004-01-02 | GES | 0.00082 | 124.5% | 0.1017% | 0.4% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | -0.00077 | 130.0% | -0.0999% | -0.4% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.20 | 0.03 | 0.13 |

## Trials

Trials in this window, every evaluation counted: **17,278**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
