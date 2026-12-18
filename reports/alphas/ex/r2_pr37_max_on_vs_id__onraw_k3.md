# r2_pr37_max_on_vs_id__onraw_k3

Minus overnight MAX from the 3 largest in 21 sessions (plateau).

Family PX-R, catalogue idea PR37; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=5)** | **0.96** |
| Sharpe, gross, unsmoothed | 0.80 |
| Sharpe, gross, after momentum and reversal (h=5 / h0) | 1.05 / 0.78 |
| Sharpe, gross, returns clipped at ±30% (h=5 / h0) | 0.92 / 0.82 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 31% / 12% / -1% |
| rank IC (1 session ahead), mean | 0.0013 |
| IC information ratio, annualised | 0.52 |
| IC t-stat (Newey-West, 10 lags) | 1.70 |
| years with positive IC | 60% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0013 / 1.70 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.41 |
| best-net smoothing half-life (sessions) | 20 |
| Sharpe, gross, best-net half-life | 0.82 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.27 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.14 |
| Sharpe, net, traded one session later | 0.27 |
| Sharpe, net of the cost model ($100M) | -0.33 |
| annual return, net of 5 bps | 0.50% |
| daily turnover | 5.9% |
| cost-model cost a year | 1.85% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.82% / 0.71% |
| beta to the equal-weighted market | -0.02 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.79.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.96 | 0.36 |
| best-gross half-life | 5 | 5 |
| Sharpe, gross, unsmoothed | 0.80 | 0.23 |
| residual Sharpe after momentum and reversal | 1.05 | 0.36 |
| Sharpe, gross, returns clipped at ±30% | 0.92 | 0.31 |
| rank IC x 100 | 0.13 | -0.04 |
| IC t-stat | 1.70 | -0.43 |
| P&L t-stat, gross, unsmoothed | 2.41 | 0.78 |
| Sharpe, gross, best-net half-life | 0.82 | 0.35 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.27 | -0.12 |
| best-net half-life | 20 | 10 |
| style R² | 0.22 | 0.20 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=5) | 0.96 | **1.05** | -0.05 | -0.01 | 0.02 |
| unsmoothed (h0) | 0.80 | 0.78 | -0.03 | 0.03 | 0.02 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.22 | -0.15 | -0.06 | 0.09 | -0.04 | 0.13 | -0.25 | 0.12 | 0.07 | -0.16 | -0.05 | -0.07 | -0.03 | -0.06 | 0.05 | 0.22 | 0.58 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.71 | 0.80 | -1.10% | 2.09% | 16.6% |
| 2 | -0.11 | 0.90 | -0.17% | 1.33% | 10.6% |
| 5 | 0.14 | 0.96 | 0.23% | 1.09% | 8.6% |
| 10 | 0.27 | 0.95 | 0.46% | 0.92% | 7.3% |
| 20 | 0.27 | 0.82 | 0.50% | 0.75% | 5.9% |
| 40 | 0.21 | 0.65 | 0.40% | 0.60% | 4.8% |
| 60 | 0.14 | 0.54 | 0.29% | 0.53% | 4.2% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.13 | 0.13 | 0.11 | 0.12 | 0.10 | 0.11 | 0.11 | 0.15 | 0.15 | 0.09 | 0.09 | 0.06 | 0.07 | 0.07 | 0.07 | 0.07 | 0.05 | 0.02 | 0.01 | 0.00 |

## By year

Sharpe gross / net at the best-gross half-life (h=5), unsmoothed (h0) and at the best-net half-life (h=20).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.24 | 0.73 | -0.36 | 0.84 | -1.17 | 1.10 | 0.40 |
| 2013 | 0.16 | 0.90 | -0.30 | 0.84 | -1.38 | 0.37 | -0.42 |
| 2014 | 0.24 | 2.10 | 0.94 | 1.43 | -0.78 | 1.93 | 1.22 |
| 2015 | -0.08 | 0.76 | -0.30 | 0.72 | -1.22 | 0.43 | -0.29 |
| 2016 | -0.05 | 0.47 | -0.41 | 0.80 | -0.96 | 0.68 | 0.09 |
| 2017 | 0.00 | 0.03 | -1.05 | -0.32 | -2.27 | 0.10 | -0.57 |
| 2018 | 0.19 | 2.43 | 1.41 | 2.46 | 0.60 | 2.15 | 1.50 |
| 2019 | -0.10 | 0.77 | -0.21 | -0.49 | -2.27 | 1.66 | 0.95 |
| 2020 | 0.98 | 2.16 | 1.67 | 2.44 | 1.57 | 1.39 | 1.04 |
| 2021 | -0.32 | -0.45 | -1.08 | -1.01 | -2.17 | -0.65 | -1.06 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=5), gross Sharpe 0.96

- Top 1% of name-days: 31% of the gross P&L (12% of the absolute contributions); top 10 names: -1%.
- Returns clipped at ±30%: gross Sharpe 0.92 (return a year 1.47% against 1.56%).
- Against the market: long side 0.80% a year (Sharpe 0.75), short side 0.80% (Sharpe 0.80; positive = its names lagged the market); long share 50%. Raw: long 8.64%, short -7.08%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 22% | 0.34% | 0.38 | 0.34 |
| mid | 49% | 0.76% | 0.85 | 0.34 |
| high | 30% | 0.46% | 0.54 | 0.32 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | -0.059% | -3.8% | 2285 |
| STMP@2004-01-02 |  | 0.047% | 3.0% | 2475 |
| TDSC@2004-01-02 | DDD | -0.042% | -2.7% | 2434 |
| AERI@2013-10-25 | AERI | 0.035% | 2.3% | 1723 |
| MGNX@2013-10-10 | MGNX | 0.033% | 2.1% | 1742 |
| PBYI@2012-10-19 | PBYI | 0.032% | 2.0% | 1951 |
| ARVN@2018-09-27 | ARVN | -0.031% | -2.0% | 525 |
| OCN@2004-01-02 | OCN | -0.027% | -1.7% | 1125 |
| LL@2007-11-09 | LL | 0.027% | 1.7% | 2075 |
| ZGNX@2010-11-23 | ZGNX | -0.026% | -1.7% | 1574 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00090 | 295.4% | 0.2649% | 1.7% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | -0.00131 | 172.2% | -0.2252% | -1.4% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | 0.00099 | 151.2% | 0.1502% | 1.0% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00075 | 193.5% | -0.1455% | -0.9% |  |
| 2020-12-14 | ARVN@2018-09-27 | ARVN | -0.00149 | 95.1% | -0.1419% | -0.9% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.00108 | 130.4% | 0.1413% | 0.9% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | -0.00090 | 146.0% | -0.1314% | -0.8% |  |
| 2012-01-09 | INHX@2004-06-04 | INHX | 0.00089 | 140.1% | 0.1249% | 0.8% |  |
| 2021-11-29 | KRYS@2017-09-20 | KRYS | -0.00101 | 121.7% | -0.1225% | -0.8% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00060 | 199.7% | 0.1195% | 0.8% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.80

- Top 1% of name-days: 28% of the gross P&L (12% of the absolute contributions); top 10 names: -5%.
- Returns clipped at ±30%: gross Sharpe 0.82 (return a year 1.25% against 1.24%).
- Against the market: long side 0.68% a year (Sharpe 0.67), short side 0.59% (Sharpe 0.59; positive = its names lagged the market); long share 53%. Raw: long 8.53%, short -7.29%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 17% | 0.21% | 0.24 | 0.34 |
| mid | 47% | 0.59% | 0.67 | 0.34 |
| high | 36% | 0.44% | 0.53 | 0.32 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | -0.046% | -3.7% | 2285 |
| STMP@2004-01-02 |  | 0.041% | 3.3% | 2469 |
| TDSC@2004-01-02 | DDD | -0.040% | -3.3% | 2434 |
| AERI@2013-10-25 | AERI | 0.031% | 2.5% | 1723 |
| PTCT@2013-06-20 | PTCT | 0.029% | 2.4% | 1826 |
| SAGE@2014-07-18 | SAGE | -0.028% | -2.2% | 1638 |
| ARRY@2004-01-02 |  | -0.027% | -2.2% | 1023 |
| OCN@2004-01-02 | OCN | -0.027% | -2.2% | 1125 |
| ASF@2004-01-02 | NSP | -0.026% | -2.1% | 2517 |
| MGNX@2013-10-10 | MGNX | 0.025% | 2.1% | 1742 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | -0.00131 | 172.2% | -0.2261% | -1.8% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00113 | 193.5% | -0.2188% | -1.8% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00060 | 295.4% | 0.1779% | 1.4% |  |
| 2021-10-08 | CCXI@2012-02-08 | CCXI | -0.00133 | 96.0% | -0.1274% | -1.0% |  |
| 2021-06-08 | IPOC@2020-06-12 | CLOV | -0.00142 | 85.8% | -0.1215% | -1.0% |  |
| 2012-04-19 | HGSI@2004-01-02 | HGSI | -0.00123 | 97.6% | -0.1197% | -1.0% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.00087 | 130.4% | 0.1135% | 0.9% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | 0.00073 | 151.2% | 0.1103% | 0.9% |  |
| 2012-01-09 | INHX@2004-06-04 | INHX | 0.00078 | 140.1% | 0.1086% | 0.9% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00054 | 199.7% | 0.1080% | 0.9% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.15 | 0.11 | 0.09 |

## Trials

Trials in this window, every evaluation counted: **19,826**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
