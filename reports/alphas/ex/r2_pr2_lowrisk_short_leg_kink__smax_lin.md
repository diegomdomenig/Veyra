# r2_pr2_lowrisk_short_leg_kink__smax_lin

Control: minus the SMAX percentile, linear (the old max5 as a rank).

Family PX-R, catalogue idea PR2; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=5)** | **0.84** |
| Sharpe, gross, unsmoothed | 0.67 |
| Sharpe, gross, after momentum and reversal (h=5 / h0) | 0.67 / 0.22 |
| Sharpe, gross, returns clipped at ±30% (h=5 / h0) | 0.88 / 0.74 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 41% / 12% / -4% |
| rank IC (1 session ahead), mean | 0.0022 |
| IC information ratio, annualised | 0.68 |
| IC t-stat (Newey-West, 10 lags) | 2.01 |
| years with positive IC | 70% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0022 / 2.04 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.75 |
| best-net smoothing half-life (sessions) | 10 |
| Sharpe, gross, best-net half-life | 0.80 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.23 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.19 |
| Sharpe, net, traded one session later | 0.20 |
| Sharpe, net of the cost model ($100M) | -0.43 |
| annual return, net of 5 bps | 0.52% |
| daily turnover | 8.3% |
| cost-model cost a year | 2.55% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.86% / 1.01% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.88.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.84 | 0.49 |
| best-gross half-life | 5 | 5 |
| Sharpe, gross, unsmoothed | 0.67 | 0.46 |
| residual Sharpe after momentum and reversal | 0.67 | 0.20 |
| Sharpe, gross, returns clipped at ±30% | 0.88 | 0.49 |
| rank IC x 100 | 0.22 | 0.08 |
| IC t-stat | 2.01 | 0.59 |
| P&L t-stat, gross, unsmoothed | 1.75 | 1.33 |
| Sharpe, gross, best-net half-life | 0.80 | 0.47 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.23 | 0.07 |
| best-net half-life | 10 | 10 |
| style R² | 0.39 | 0.40 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=5) | 0.84 | **0.67** | -0.13 | 0.28 | 0.27 |
| unsmoothed (h0) | 0.67 | 0.22 | -0.04 | 0.50 | 0.47 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.00 | 0.06 | -0.13 | -0.04 | 0.04 | 0.21 | -0.35 | -0.30 | -0.02 | -0.25 | 0.15 | 0.19 | 0.21 | 0.14 | -0.03 | 0.39 | -0.11 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.45 | 0.67 | -1.24% | 2.83% | 22.5% |
| 2 | 0.02 | 0.77 | 0.05% | 1.60% | 12.7% |
| 5 | 0.19 | 0.84 | 0.43% | 1.25% | 9.9% |
| 10 | 0.23 | 0.80 | 0.52% | 1.05% | 8.3% |
| 20 | 0.12 | 0.58 | 0.29% | 0.87% | 6.9% |
| 40 | -0.10 | 0.26 | -0.26% | 0.73% | 5.8% |
| 60 | -0.23 | 0.08 | -0.68% | 0.66% | 5.2% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.22 | 0.20 | 0.18 | 0.21 | 0.22 | 0.19 | 0.16 | 0.17 | 0.17 | 0.12 | 0.12 | 0.03 | 0.01 | 0.00 | 0.02 | 0.03 | 0.02 | -0.02 | -0.06 | -0.10 |

## By year

Sharpe gross / net at the best-gross half-life (h=5), unsmoothed (h0) and at the best-net half-life (h=10).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.30 | 1.65 | 0.60 | 1.48 | -0.88 | 1.82 | 1.01 |
| 2013 | 0.13 | -0.76 | -1.79 | -0.50 | -2.96 | -0.83 | -1.64 |
| 2014 | 0.46 | 1.17 | 0.11 | 1.04 | -1.20 | 0.83 | 0.02 |
| 2015 | -0.16 | 0.78 | -0.13 | 0.60 | -1.31 | 0.62 | -0.10 |
| 2016 | 0.72 | 1.88 | 1.01 | 1.78 | -0.03 | 1.56 | 0.85 |
| 2017 | 0.22 | -0.48 | -1.41 | -0.36 | -2.37 | -0.44 | -1.17 |
| 2018 | -0.36 | -0.45 | -1.25 | -0.57 | -2.41 | -0.33 | -0.95 |
| 2019 | 0.25 | 1.47 | 0.60 | 0.64 | -1.26 | 1.13 | 0.41 |
| 2020 | 0.77 | 1.80 | 1.49 | 1.70 | 1.24 | 1.90 | 1.60 |
| 2021 | -0.15 | 0.64 | -0.01 | -0.00 | -1.24 | 0.74 | 0.21 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=5), gross Sharpe 0.84

- Top 1% of name-days: 41% of the gross P&L (12% of the absolute contributions); top 10 names: -4%.
- Returns clipped at ±30%: gross Sharpe 0.88 (return a year 2.00% against 1.93%).
- Against the market: long side 0.90% a year (Sharpe 0.75), short side 1.08% (Sharpe 0.80; positive = its names lagged the market); long share 45%. Raw: long 8.72%, short -6.79%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 38% | 0.72% | 0.74 | 0.34 |
| mid | 39% | 0.76% | 0.78 | 0.34 |
| high | 23% | 0.44% | 0.35 | 0.32 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| TDSC@2004-01-02 | DDD | -0.042% | -2.2% | 2434 |
| ICPT@2012-10-11 | ICPT | -0.040% | -2.1% | 2014 |
| SRNE@2013-10-25 | SRNE | 0.038% | 2.0% | 885 |
| PTCT@2013-06-20 | PTCT | 0.036% | 1.9% | 1826 |
| GME@2004-01-02 | GME | -0.036% | -1.9% | 2285 |
| OSTK@2004-01-02 | OSTK | -0.036% | -1.9% | 2181 |
| TGI@2004-01-02 | TGI | 0.033% | 1.7% | 2517 |
| WTW@2004-01-02 | WW | -0.031% | -1.6% | 2411 |
| LXU@2004-01-02 | LXU | -0.030% | -1.6% | 1592 |
| AVII@2004-01-02 | SRPT | 0.029% | 1.5% | 2328 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00106 | 281.1% | -0.2988% | -1.6% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | -0.00133 | 172.2% | -0.2290% | -1.2% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00105 | 193.5% | -0.2033% | -1.1% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00093 | 171.6% | 0.1602% | 0.8% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | 0.00102 | 151.2% | 0.1544% | 0.8% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | -0.00098 | 146.0% | -0.1429% | -0.7% |  |
| 2012-01-09 | INHX@2004-06-04 | INHX | 0.00093 | 140.1% | 0.1298% | 0.7% |  |
| 2017-12-07 | SAGE@2014-07-18 | SAGE | -0.00175 | 70.0% | -0.1228% | -0.6% |  |
| 2018-02-14 | FOSL@2004-01-02 | FOSL | -0.00139 | 87.7% | -0.1219% | -0.6% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | -0.00125 | 95.2% | -0.1193% | -0.6% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.67

- Top 1% of name-days: 10% of the gross P&L (12% of the absolute contributions); top 10 names: -7%.
- Returns clipped at ±30%: gross Sharpe 0.74 (return a year 1.99% against 1.85%).
- Against the market: long side 0.87% a year (Sharpe 0.62), short side 1.03% (Sharpe 0.66; positive = its names lagged the market); long share 46%. Raw: long 8.69%, short -6.85%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 26% | 0.49% | 0.46 | 0.34 |
| mid | 54% | 1.00% | 0.90 | 0.34 |
| high | 19% | 0.36% | 0.27 | 0.32 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| OSTK@2004-01-02 | OSTK | -0.041% | -2.2% | 2181 |
| TDSC@2004-01-02 | DDD | -0.041% | -2.2% | 2434 |
| PTCT@2013-06-20 | PTCT | 0.037% | 2.0% | 1826 |
| SRNE@2013-10-25 | SRNE | 0.035% | 1.9% | 885 |
| ICPT@2012-10-11 | ICPT | -0.034% | -1.8% | 2014 |
| GME@2004-01-02 | GME | -0.030% | -1.6% | 2285 |
| MED@2004-01-02 | MED | -0.028% | -1.5% | 2517 |
| ANGI@2011-11-17 | ANGI | -0.026% | -1.4% | 2034 |
| ARRY@2004-01-02 |  | -0.026% | -1.4% | 1023 |
| VSTO@2015-02-10 | VSTO | 0.025% | 1.4% | 1491 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00107 | 281.1% | -0.3011% | -1.6% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | -0.00138 | 172.2% | -0.2374% | -1.3% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00107 | 193.5% | -0.2075% | -1.1% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00080 | 171.6% | 0.1378% | 0.7% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00059 | 230.9% | -0.1361% | -0.7% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | -0.00134 | 95.2% | -0.1272% | -0.7% |  |
| 2017-12-07 | SAGE@2014-07-18 | SAGE | -0.00171 | 70.0% | -0.1201% | -0.7% |  |
| 2018-02-14 | FOSL@2004-01-02 | FOSL | -0.00133 | 87.7% | -0.1168% | -0.6% |  |
| 2020-03-13 | EXTN@2015-11-04 | EXTN | -0.00209 | 55.7% | -0.1164% | -0.6% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | 0.00075 | 151.2% | 0.1136% | 0.6% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.26 | 0.20 | 0.17 |

## Trials

Trials in this window, every evaluation counted: **8,808**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
