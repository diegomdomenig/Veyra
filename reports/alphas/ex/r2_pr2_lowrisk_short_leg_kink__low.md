# r2_pr2_lowrisk_short_leg_kink__low

Mirror: the bottom-quintile hinges (kink at 0.2), summed: long the safest.

Family PX-R, catalogue idea PR2; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=2)** | **0.30** |
| Sharpe, gross, unsmoothed | 0.30 |
| Sharpe, gross, after momentum and reversal (h=2 / h0) | 0.19 / 0.04 |
| Sharpe, gross, returns clipped at ±30% (h=2 / h0) | 0.26 / 0.28 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 388% / 12% / 41% |
| rank IC (1 session ahead), mean | -0.0020 |
| IC information ratio, annualised | -0.83 |
| IC t-stat (Newey-West, 10 lags) | -2.52 |
| years with positive IC | 20% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | -0.0020 / -2.52 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.73 |
| best-net smoothing half-life (sessions) | 10 |
| Sharpe, gross, best-net half-life | 0.22 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.35 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.58 |
| Sharpe, net, traded one session later | -0.36 |
| Sharpe, net of the cost model ($100M) | -0.96 |
| annual return, net of 5 bps | -0.53% |
| daily turnover | 4.8% |
| cost-model cost a year | 1.51% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.62% / -0.27% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 89% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.53.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.30 | -0.05 |
| best-gross half-life | 2 | 0 |
| Sharpe, gross, unsmoothed | 0.30 | -0.05 |
| residual Sharpe after momentum and reversal | 0.19 | -0.14 |
| Sharpe, gross, returns clipped at ±30% | 0.26 | -0.03 |
| rank IC x 100 | -0.20 | -0.07 |
| IC t-stat | -2.52 | -0.56 |
| P&L t-stat, gross, unsmoothed | 0.73 | -0.15 |
| Sharpe, gross, best-net half-life | 0.22 | -0.15 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.35 | -0.44 |
| best-net half-life | 10 | 10 |
| style R² | 0.33 | 0.75 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=2) | 0.30 | **0.19** | -0.08 | 0.12 | 0.15 |
| unsmoothed (h0) | 0.30 | 0.04 | -0.07 | 0.19 | 0.23 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.13 | -0.08 | -0.04 | -0.24 | 0.21 | -0.25 | -0.36 | 0.01 | -0.17 | -0.14 | 0.21 | 0.16 | 0.09 | 0.04 | -0.18 | 0.33 | 0.09 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.09 | 0.30 | -1.78% | 2.03% | 16.1% |
| 2 | -0.58 | 0.30 | -0.88% | 1.10% | 8.7% |
| 5 | -0.41 | 0.29 | -0.60% | 0.79% | 6.2% |
| 10 | -0.35 | 0.22 | -0.53% | 0.61% | 4.8% |
| 20 | -0.40 | 0.06 | -0.63% | 0.47% | 3.8% |
| 40 | -0.48 | -0.09 | -0.79% | 0.38% | 3.0% |
| 60 | -0.51 | -0.15 | -0.86% | 0.35% | 2.8% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.20 | -0.22 | -0.21 | -0.16 | -0.19 | -0.18 | -0.19 | -0.19 | -0.20 | -0.24 | -0.24 | -0.25 | -0.23 | -0.22 | -0.21 | -0.23 | -0.25 | -0.25 | -0.24 | -0.27 |

## By year

Sharpe gross / net at the best-gross half-life (h=2), unsmoothed (h0) and at the best-net half-life (h=10).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.23 | -0.47 | -1.36 | -0.47 | -2.00 | -0.27 | -0.81 |
| 2013 | -0.19 | -1.68 | -2.87 | -1.33 | -3.37 | -1.86 | -2.58 |
| 2014 | -0.00 | 0.72 | -0.50 | 0.17 | -1.96 | 0.55 | -0.15 |
| 2015 | 0.02 | 1.02 | -0.01 | 0.70 | -1.10 | 1.60 | 0.95 |
| 2016 | 0.37 | 2.20 | 1.13 | 2.17 | 0.27 | 1.91 | 1.29 |
| 2017 | -0.65 | -0.49 | -1.61 | -0.64 | -2.58 | -0.37 | -1.03 |
| 2018 | -0.42 | -0.43 | -1.35 | -0.69 | -2.32 | -0.06 | -0.60 |
| 2019 | -0.21 | 0.69 | -0.45 | 0.63 | -1.35 | 0.34 | -0.40 |
| 2020 | -0.26 | 1.15 | 0.62 | 1.41 | 0.70 | 0.67 | 0.24 |
| 2021 | -0.49 | -0.37 | -1.18 | -0.41 | -1.81 | -0.52 | -0.99 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=2), gross Sharpe 0.30

- Top 1% of name-days: 388% of the gross P&L (12% of the absolute contributions); top 10 names: 41%.
- Returns clipped at ±30%: gross Sharpe 0.26 (return a year 0.38% against 0.46%).
- Against the market: long side 0.74% a year (Sharpe 0.64), short side -0.26% (Sharpe -0.31; positive = its names lagged the market); long share 154%. Raw: long 8.56%, short -8.10%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 316% | 1.45% | 0.78 | 0.34 |
| mid | -133% | -0.61% | -0.50 | 0.32 |
| high | -83% | -0.38% | -0.39 | 0.34 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| PTCT@2013-06-20 | PTCT | 0.035% | 7.6% | 1780 |
| CMN@2004-01-02 |  | 0.033% | 7.2% | 2390 |
| LOGI@2004-01-02 | LOGI | 0.032% | 7.0% | 2517 |
| WTW@2004-01-02 | WW | -0.031% | -6.7% | 2411 |
| VSTO@2015-02-10 | VSTO | 0.030% | 6.6% | 1445 |
| TTEC@2004-01-02 | TTEC | 0.030% | 6.4% | 2517 |
| PEGA@2004-01-02 | PEGA | 0.029% | 6.4% | 2517 |
| AMKR@2004-01-02 | AMKR | 0.029% | 6.3% | 1912 |
| AVII@2004-01-02 | SRPT | 0.028% | 6.2% | 2328 |
| INGN@2014-02-14 | INGN | -0.028% | -6.1% | 1570 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00125 | 199.7% | 0.2493% | 5.4% |  |
| 2021-08-23 | TRIL@2014-12-19 | TRIL | 0.00084 | 188.8% | 0.1581% | 3.4% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | 0.00100 | 151.2% | 0.1516% | 3.3% |  |
| 2020-03-19 | GES@2004-01-02 | GES | 0.00119 | 124.5% | 0.1483% | 3.2% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.00107 | 130.4% | 0.1400% | 3.0% |  |
| 2012-05-31 | END@2004-06-15 | END | 0.00195 | 70.5% | 0.1371% | 3.0% |  |
| 2016-01-20 | ZFGN@2014-06-19 | ZFGN | 0.00171 | 78.6% | 0.1348% | 2.9% |  |
| 2015-12-02 | ZFGN@2014-06-19 | ZFGN | 0.00198 | -60.6% | -0.1199% | -2.6% |  |
| 2016-08-08 | MFRM@2011-11-18 | MFRM | 0.00104 | 114.4% | 0.1192% | 2.6% |  |
| 2014-05-02 | ECYT@2011-02-04 | ECYT | 0.00177 | -61.9% | -0.1099% | -2.4% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.30

- Top 1% of name-days: 387% of the gross P&L (12% of the absolute contributions); top 10 names: 22%.
- Returns clipped at ±30%: gross Sharpe 0.28 (return a year 0.43% against 0.49%).
- Against the market: long side 0.77% a year (Sharpe 0.62), short side -0.26% (Sharpe -0.31; positive = its names lagged the market); long share 150%. Raw: long 8.58%, short -8.09%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 274% | 1.35% | 0.75 | 0.34 |
| mid | -106% | -0.52% | -0.45 | 0.32 |
| high | -68% | -0.33% | -0.35 | 0.34 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| WTW@2004-01-02 | WW | -0.037% | -7.5% | 2411 |
| NVAX@2004-01-02 | NVAX | 0.036% | 7.3% | 985 |
| MED@2004-01-02 | MED | -0.031% | -6.3% | 2517 |
| CMN@2004-01-02 |  | 0.030% | 6.2% | 2389 |
| LOGI@2004-01-02 | LOGI | 0.030% | 6.1% | 2517 |
| PEGA@2004-01-02 | PEGA | 0.029% | 5.9% | 2517 |
| PTCT@2013-06-20 | PTCT | 0.028% | 5.6% | 1780 |
| SIVB@2004-01-02 | SIVB | -0.028% | -5.6% | 2517 |
| VSTO@2015-02-10 | VSTO | 0.027% | 5.4% | 1445 |
| TTEC@2004-01-02 | TTEC | 0.026% | 5.3% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00128 | 199.7% | 0.2553% | 5.2% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | 0.00087 | 151.2% | 0.1315% | 2.7% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.00100 | 130.4% | 0.1308% | 2.7% |  |
| 2012-05-31 | END@2004-06-15 | END | 0.00185 | 70.5% | 0.1301% | 2.6% |  |
| 2021-08-23 | TRIL@2014-12-19 | TRIL | 0.00067 | 188.8% | 0.1274% | 2.6% |  |
| 2020-03-19 | GES@2004-01-02 | GES | 0.00095 | 124.5% | 0.1183% | 2.4% |  |
| 2021-11-29 | KRYS@2017-09-20 | KRYS | 0.00097 | 121.7% | 0.1179% | 2.4% |  |
| 2016-01-20 | ZFGN@2014-06-19 | ZFGN | 0.00149 | 78.6% | 0.1171% | 2.4% |  |
| 2014-05-02 | ECYT@2011-02-04 | ECYT | 0.00186 | -61.9% | -0.1153% | -2.3% |  |
| 2015-12-02 | ZFGN@2014-06-19 | ZFGN | 0.00184 | -60.6% | -0.1112% | -2.3% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.13 | -0.27 | -0.03 |

## Trials

Trials in this window, every evaluation counted: **2,004**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
