# r2_pr37_max_on_vs_id__onraw_k1

Minus the single largest overnight return in 21 sessions over own std.

Family PX-R, catalogue idea PR37; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=10)** | **0.99** |
| Sharpe, gross, unsmoothed | 0.68 |
| Sharpe, gross, after momentum and reversal (h=10 / h0) | 1.13 / 0.66 |
| Sharpe, gross, returns clipped at ±30% (h=10 / h0) | 0.93 / 0.73 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 69% / 13% / 4% |
| rank IC (1 session ahead), mean | 0.0014 |
| IC information ratio, annualised | 0.59 |
| IC t-stat (Newey-West, 10 lags) | 1.94 |
| years with positive IC | 70% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0014 / 1.95 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.09 |
| best-net smoothing half-life (sessions) | 20 |
| Sharpe, gross, best-net half-life | 0.86 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.23 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.22 |
| Sharpe, net, traded one session later | 0.23 |
| Sharpe, net of the cost model ($100M) | -0.47 |
| annual return, net of 5 bps | 0.39% |
| daily turnover | 6.3% |
| cost-model cost a year | 1.98% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.81% / 0.65% |
| beta to the equal-weighted market | -0.02 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.81.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.99 | 0.40 |
| best-gross half-life | 10 | 10 |
| Sharpe, gross, unsmoothed | 0.68 | 0.18 |
| residual Sharpe after momentum and reversal | 1.13 | 0.46 |
| Sharpe, gross, returns clipped at ±30% | 0.93 | 0.33 |
| rank IC x 100 | 0.14 | -0.00 |
| IC t-stat | 1.94 | -0.02 |
| P&L t-stat, gross, unsmoothed | 2.09 | 0.60 |
| Sharpe, gross, best-net half-life | 0.86 | 0.40 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.23 | -0.16 |
| best-net half-life | 20 | 10 |
| style R² | 0.20 | 0.19 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=10) | 0.99 | **1.13** | -0.06 | -0.03 | 0.03 |
| unsmoothed (h0) | 0.68 | 0.66 | -0.03 | 0.03 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.20 | -0.14 | -0.06 | 0.09 | -0.04 | 0.10 | -0.24 | 0.14 | 0.06 | -0.16 | -0.04 | -0.05 | -0.02 | -0.05 | 0.03 | 0.20 | 0.55 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.86 | 0.68 | -1.25% | 1.98% | 15.7% |
| 2 | -0.27 | 0.87 | -0.39% | 1.38% | 10.9% |
| 5 | 0.04 | 0.99 | 0.07% | 1.15% | 9.1% |
| 10 | 0.22 | 0.99 | 0.34% | 0.97% | 7.7% |
| 20 | 0.23 | 0.86 | 0.39% | 0.80% | 6.3% |
| 40 | 0.18 | 0.68 | 0.33% | 0.64% | 5.1% |
| 60 | 0.13 | 0.57 | 0.24% | 0.57% | 4.5% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.14 | 0.14 | 0.12 | 0.12 | 0.11 | 0.13 | 0.12 | 0.15 | 0.17 | 0.10 | 0.10 | 0.07 | 0.08 | 0.09 | 0.07 | 0.07 | 0.07 | 0.05 | 0.03 | 0.02 |

## By year

Sharpe gross / net at the best-gross half-life (h=10), unsmoothed (h0) and at the best-net half-life (h=20).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.29 | 1.19 | 0.20 | 1.27 | -0.76 | 1.40 | 0.64 |
| 2013 | 0.05 | 0.15 | -0.94 | 0.16 | -1.96 | -0.10 | -0.96 |
| 2014 | 0.19 | 1.62 | 0.60 | 0.90 | -1.41 | 1.63 | 0.84 |
| 2015 | -0.05 | 0.46 | -0.45 | 0.46 | -1.36 | 0.25 | -0.49 |
| 2016 | 0.08 | 0.81 | -0.03 | 0.80 | -1.07 | 1.08 | 0.40 |
| 2017 | 0.05 | 0.03 | -0.97 | -0.45 | -2.38 | -0.12 | -0.88 |
| 2018 | 0.20 | 2.01 | 1.12 | 2.45 | 0.58 | 1.82 | 1.13 |
| 2019 | -0.08 | 1.84 | 0.92 | -0.25 | -2.01 | 1.93 | 1.16 |
| 2020 | 0.84 | 1.99 | 1.51 | 2.07 | 1.15 | 1.55 | 1.15 |
| 2021 | -0.22 | -0.20 | -0.82 | -0.93 | -2.17 | -0.55 | -1.05 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=10), gross Sharpe 0.99

- Top 1% of name-days: 69% of the gross P&L (13% of the absolute contributions); top 10 names: 4%.
- Returns clipped at ±30%: gross Sharpe 0.93 (return a year 1.42% against 1.56%).
- Against the market: long side 0.86% a year (Sharpe 0.76), short side 0.74% (Sharpe 0.78; positive = its names lagged the market); long share 54%. Raw: long 8.70%, short -7.14%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 25% | 0.39% | 0.46 | 0.34 |
| mid | 48% | 0.75% | 0.85 | 0.34 |
| high | 27% | 0.42% | 0.51 | 0.32 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | -0.057% | -3.7% | 2285 |
| STMP@2004-01-02 |  | 0.046% | 2.9% | 2475 |
| MGNX@2013-10-10 | MGNX | 0.039% | 2.5% | 1742 |
| PBYI@2012-10-19 | PBYI | 0.035% | 2.3% | 1951 |
| TDSC@2004-01-02 | DDD | -0.035% | -2.2% | 2434 |
| AERI@2013-10-25 | AERI | 0.033% | 2.1% | 1723 |
| ARVN@2018-09-27 | ARVN | -0.030% | -1.9% | 525 |
| CLB@2004-01-02 | CLB | -0.029% | -1.9% | 2517 |
| AVII@2004-01-02 | SRPT | 0.029% | 1.9% | 2328 |
| WFR@2004-01-02 | SUNE | 0.028% | 1.8% | 671 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00098 | 295.4% | 0.2886% | 1.9% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | -0.00117 | 172.2% | -0.2016% | -1.3% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | 0.00120 | 151.2% | 0.1817% | 1.2% |  |
| 2012-01-09 | INHX@2004-06-04 | INHX | 0.00127 | 140.1% | 0.1785% | 1.1% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00083 | 199.7% | 0.1649% | 1.1% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00092 | 171.6% | -0.1580% | -1.0% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.00119 | 130.4% | 0.1551% | 1.0% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00063 | 230.9% | 0.1444% | 0.9% |  |
| 2021-01-27 | GME@2004-01-02 | GME | -0.00099 | 134.8% | -0.1331% | -0.9% |  |
| 2020-12-14 | ARVN@2018-09-27 | ARVN | -0.00133 | 95.1% | -0.1269% | -0.8% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.68

- Top 1% of name-days: 21% of the gross P&L (12% of the absolute contributions); top 10 names: -17%.
- Returns clipped at ±30%: gross Sharpe 0.73 (return a year 1.03% against 0.99%).
- Against the market: long side 0.56% a year (Sharpe 0.55), short side 0.45% (Sharpe 0.47; positive = its names lagged the market); long share 55%. Raw: long 8.41%, short -7.43%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 22% | 0.22% | 0.27 | 0.33 |
| mid | 41% | 0.41% | 0.48 | 0.34 |
| high | 37% | 0.36% | 0.47 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | -0.040% | -4.0% | 2285 |
| STMP@2004-01-02 |  | 0.037% | 3.7% | 2469 |
| TDSC@2004-01-02 | DDD | -0.035% | -3.5% | 2434 |
| SAGE@2014-07-18 | SAGE | -0.033% | -3.3% | 1638 |
| AERI@2013-10-25 | AERI | 0.030% | 3.0% | 1723 |
| OSTK@2004-01-02 | OSTK | -0.028% | -2.8% | 2181 |
| ARRY@2004-01-02 |  | -0.027% | -2.7% | 1023 |
| LCI@2004-01-02 | LCI | -0.026% | -2.6% | 1639 |
| PCG@2004-01-02 | PCG | -0.025% | -2.6% | 2517 |
| ESPR@2013-06-26 | ESPR | -0.025% | -2.6% | 1762 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | -0.00120 | 172.2% | -0.2069% | -2.1% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00102 | 193.5% | -0.1974% | -2.0% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00065 | 199.7% | 0.1296% | 1.3% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.00092 | 130.4% | 0.1194% | 1.2% |  |
| 2013-01-31 | CLN@2004-01-02 | CLSN | -0.00145 | -81.2% | 0.1179% | 1.2% | yes |
| 2012-01-09 | INHX@2004-06-04 | INHX | 0.00083 | 140.1% | 0.1168% | 1.2% |  |
| 2021-06-08 | IPOC@2020-06-12 | CLOV | -0.00136 | 85.8% | -0.1163% | -1.2% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | 0.00077 | 151.2% | 0.1160% | 1.2% |  |
| 2012-04-19 | HGSI@2004-01-02 | HGSI | -0.00117 | 97.6% | -0.1144% | -1.2% |  |
| 2021-10-08 | CCXI@2012-02-08 | CCXI | -0.00118 | 96.0% | -0.1133% | -1.2% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.13 | 0.13 | 0.16 |

## Trials

Trials in this window, every evaluation counted: **19,154**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
