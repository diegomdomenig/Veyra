# r2_pr2_lowrisk_short_leg_kink__smax_k70

Only the SMAX hinge, kink at 0.7.

Family PX-R, catalogue idea PR2; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=5)** | **0.93** |
| Sharpe, gross, unsmoothed | 0.76 |
| Sharpe, gross, after momentum and reversal (h=5 / h0) | 0.78 / 0.36 |
| Sharpe, gross, returns clipped at ±30% (h=5 / h0) | 0.95 / 0.83 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -9% / 12% / -6% |
| rank IC (1 session ahead), mean | 0.0027 |
| IC information ratio, annualised | 1.01 |
| IC t-stat (Newey-West, 10 lags) | 2.94 |
| years with positive IC | 80% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0027 / 2.94 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.99 |
| best-net smoothing half-life (sessions) | 10 |
| Sharpe, gross, best-net half-life | 0.87 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.18 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.12 |
| Sharpe, net, traded one session later | 0.13 |
| Sharpe, net of the cost model ($100M) | -0.58 |
| annual return, net of 5 bps | 0.35% |
| daily turnover | 8.9% |
| cost-model cost a year | 2.61% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.93% / 0.82% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 90% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.90.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.93 | 0.63 |
| best-gross half-life | 5 | 5 |
| Sharpe, gross, unsmoothed | 0.76 | 0.58 |
| residual Sharpe after momentum and reversal | 0.78 | 0.38 |
| Sharpe, gross, returns clipped at ±30% | 0.95 | 0.65 |
| rank IC x 100 | 0.27 | 0.20 |
| IC t-stat | 2.94 | 2.02 |
| P&L t-stat, gross, unsmoothed | 1.99 | 1.70 |
| Sharpe, gross, best-net half-life | 0.87 | 0.61 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.18 | 0.11 |
| best-net half-life | 10 | 10 |
| style R² | 0.37 | 0.41 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=5) | 0.93 | **0.78** | -0.11 | 0.24 | 0.26 |
| unsmoothed (h0) | 0.76 | 0.36 | -0.03 | 0.38 | 0.44 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.15 | 0.17 | -0.05 | -0.06 | 0.02 | 0.22 | -0.31 | -0.33 | -0.02 | -0.34 | 0.14 | 0.22 | 0.17 | 0.14 | -0.02 | 0.37 | -0.22 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.72 | 0.76 | -1.54% | 2.93% | 23.3% |
| 2 | -0.08 | 0.88 | -0.18% | 1.74% | 13.8% |
| 5 | 0.12 | 0.93 | 0.24% | 1.35% | 10.7% |
| 10 | 0.18 | 0.87 | 0.35% | 1.13% | 8.9% |
| 20 | 0.09 | 0.65 | 0.20% | 0.93% | 7.4% |
| 40 | -0.08 | 0.35 | -0.20% | 0.77% | 6.1% |
| 60 | -0.20 | 0.17 | -0.50% | 0.69% | 5.5% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.27 | 0.26 | 0.25 | 0.27 | 0.25 | 0.21 | 0.20 | 0.19 | 0.22 | 0.20 | 0.13 | 0.08 | 0.08 | 0.06 | 0.08 | 0.08 | 0.07 | 0.04 | 0.01 | -0.02 |

## By year

Sharpe gross / net at the best-gross half-life (h=5), unsmoothed (h0) and at the best-net half-life (h=10).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.55 | 1.97 | 0.79 | 1.61 | -1.13 | 2.02 | 1.09 |
| 2013 | 0.30 | -0.63 | -1.99 | -1.03 | -4.20 | -0.47 | -1.55 |
| 2014 | 0.19 | 1.29 | -0.04 | 0.73 | -2.05 | 1.02 | -0.01 |
| 2015 | 0.02 | -0.11 | -1.20 | -0.33 | -2.59 | -0.08 | -0.93 |
| 2016 | -0.04 | 2.40 | 1.35 | 1.78 | -0.39 | 2.08 | 1.21 |
| 2017 | 0.59 | -0.33 | -1.39 | 0.01 | -2.33 | -0.39 | -1.23 |
| 2018 | 0.06 | -0.56 | -1.56 | -0.21 | -2.49 | -0.49 | -1.27 |
| 2019 | 0.21 | 1.43 | 0.46 | 0.75 | -1.43 | 1.14 | 0.33 |
| 2020 | 0.99 | 2.13 | 1.74 | 2.17 | 1.51 | 2.11 | 1.73 |
| 2021 | -0.16 | 0.62 | -0.18 | 0.16 | -1.35 | 0.71 | 0.06 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=5), gross Sharpe 0.93

- Top 1% of name-days: -9% of the gross P&L (12% of the absolute contributions); top 10 names: -6%.
- Returns clipped at ±30%: gross Sharpe 0.95 (return a year 1.88% against 1.84%).
- Against the market: long side 0.92% a year (Sharpe 1.19), short side 0.96% (Sharpe 0.58; positive = its names lagged the market); long share 49%. Raw: long 8.77%, short -6.92%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 38% | 0.71% | 0.76 | 0.33 |
| mid | 35% | 0.65% | 0.73 | 0.33 |
| high | 26% | 0.48% | 0.39 | 0.34 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | -0.049% | -2.7% | 2285 |
| TDSC@2004-01-02 | DDD | -0.047% | -2.5% | 2434 |
| OSTK@2004-01-02 | OSTK | -0.040% | -2.2% | 2181 |
| SRNE@2013-10-25 | SRNE | 0.035% | 1.9% | 839 |
| ARRY@2004-01-02 |  | -0.031% | -1.7% | 983 |
| ZGNX@2010-11-23 | ZGNX | -0.031% | -1.7% | 1528 |
| TGI@2004-01-02 | TGI | 0.029% | 1.6% | 2517 |
| PTCT@2013-06-20 | PTCT | 0.027% | 1.5% | 1780 |
| WTW@2004-01-02 | WW | -0.027% | -1.5% | 2411 |
| AVII@2004-01-02 | SRPT | 0.027% | 1.5% | 2282 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | -0.00158 | 172.2% | -0.2719% | -1.5% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00134 | 193.5% | -0.2586% | -1.4% |  |
| 2021-01-27 | GME@2004-01-02 | GME | -0.00125 | 134.8% | -0.1692% | -0.9% |  |
| 2013-04-11 | ACAD@2004-05-27 | ACAD | -0.00225 | 64.4% | -0.1445% | -0.8% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00048 | 295.4% | 0.1414% | 0.8% |  |
| 2018-09-27 | GERN@2004-01-02 | GERN | -0.00208 | -62.9% | 0.1308% | 0.7% |  |
| 2017-12-07 | SAGE@2014-07-18 | SAGE | -0.00181 | 70.0% | -0.1265% | -0.7% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | -0.00086 | 146.0% | -0.1257% | -0.7% |  |
| 2020-03-13 | EXTN@2015-11-04 | EXTN | -0.00216 | 55.7% | -0.1202% | -0.7% |  |
| 2018-02-14 | FOSL@2004-01-02 | FOSL | -0.00134 | 87.7% | -0.1173% | -0.6% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.76

- Top 1% of name-days: -50% of the gross P&L (12% of the absolute contributions); top 10 names: -2%.
- Returns clipped at ±30%: gross Sharpe 0.83 (return a year 1.78% against 1.64%).
- Against the market: long side 0.78% a year (Sharpe 1.05), short side 0.90% (Sharpe 0.44; positive = its names lagged the market); long share 46%. Raw: long 8.63%, short -6.99%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 29% | 0.47% | 0.53 | 0.33 |
| mid | 51% | 0.84% | 0.88 | 0.33 |
| high | 20% | 0.33% | 0.27 | 0.34 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| TDSC@2004-01-02 | DDD | -0.044% | -2.7% | 2434 |
| ZGNX@2010-11-23 | ZGNX | -0.036% | -2.2% | 1528 |
| OSTK@2004-01-02 | OSTK | -0.035% | -2.1% | 2181 |
| GME@2004-01-02 | GME | -0.035% | -2.1% | 2285 |
| ARRY@2004-01-02 |  | -0.033% | -2.0% | 983 |
| PTCT@2013-06-20 | PTCT | 0.032% | 1.9% | 1780 |
| PCR@2004-01-02 | TPC | 0.031% | 1.9% | 2517 |
| GBX@2004-01-02 | GBX | 0.031% | 1.9% | 2517 |
| CARA@2014-01-31 | CARA | 0.029% | 1.8% | 1336 |
| THC@2004-01-02 | THC | 0.027% | 1.6% | 2472 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00132 | 193.5% | -0.2555% | -1.6% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | -0.00145 | 172.2% | -0.2490% | -1.5% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00087 | 230.9% | -0.2008% | -1.2% |  |
| 2021-01-27 | GME@2004-01-02 | GME | -0.00108 | 134.8% | -0.1460% | -0.9% |  |
| 2020-03-13 | EXTN@2015-11-04 | EXTN | -0.00224 | 55.7% | -0.1248% | -0.8% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | -0.00130 | 95.2% | -0.1237% | -0.8% |  |
| 2013-07-15 | LEAP@2005-06-29 | LEAP | -0.00110 | 112.4% | -0.1231% | -0.7% |  |
| 2018-02-14 | FOSL@2004-01-02 | FOSL | -0.00134 | 87.7% | -0.1175% | -0.7% |  |
| 2013-04-11 | ACAD@2004-05-27 | ACAD | -0.00182 | 64.4% | -0.1171% | -0.7% |  |
| 2020-12-14 | ARVN@2018-09-27 | ARVN | -0.00122 | 95.1% | -0.1163% | -0.7% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.23 | 0.34 | 0.24 |

## Trials

Trials in this window, every evaluation counted: **8,682**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
