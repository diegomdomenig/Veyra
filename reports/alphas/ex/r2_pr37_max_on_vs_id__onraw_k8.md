# r2_pr37_max_on_vs_id__onraw_k8

Minus overnight MAX from the 8 largest in 21 sessions (plateau).

Family PX-R, catalogue idea PR37; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=5)** | **0.85** |
| Sharpe, gross, unsmoothed | 0.78 |
| Sharpe, gross, after momentum and reversal (h=5 / h0) | 0.97 / 0.79 |
| Sharpe, gross, returns clipped at ±30% (h=5 / h0) | 0.81 / 0.80 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 48% / 12% / 8% |
| rank IC (1 session ahead), mean | 0.0009 |
| IC information ratio, annualised | 0.35 |
| IC t-stat (Newey-West, 10 lags) | 1.10 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0009 / 1.10 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.33 |
| best-net smoothing half-life (sessions) | 10 |
| Sharpe, gross, best-net half-life | 0.79 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.19 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.11 |
| Sharpe, net, traded one session later | 0.19 |
| Sharpe, net of the cost model ($100M) | -0.46 |
| annual return, net of 5 bps | 0.36% |
| daily turnover | 6.8% |
| cost-model cost a year | 2.07% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.70% / 0.82% |
| beta to the equal-weighted market | -0.02 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.79.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.85 | 0.28 |
| best-gross half-life | 5 | 2 |
| Sharpe, gross, unsmoothed | 0.78 | 0.27 |
| residual Sharpe after momentum and reversal | 0.97 | 0.24 |
| Sharpe, gross, returns clipped at ±30% | 0.81 | 0.24 |
| rank IC x 100 | 0.09 | -0.11 |
| IC t-stat | 1.10 | -1.00 |
| P&L t-stat, gross, unsmoothed | 2.33 | 0.88 |
| Sharpe, gross, best-net half-life | 0.79 | 0.23 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.19 | -0.17 |
| best-net half-life | 10 | 10 |
| style R² | 0.25 | 0.22 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=5) | 0.85 | **0.97** | -0.09 | -0.01 | 0.05 |
| unsmoothed (h0) | 0.78 | 0.79 | -0.07 | 0.04 | 0.04 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.23 | -0.15 | -0.11 | 0.10 | -0.03 | 0.14 | -0.30 | 0.08 | 0.03 | -0.16 | -0.00 | -0.03 | 0.01 | -0.03 | 0.02 | 0.25 | 0.46 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.77 | 0.78 | -1.28% | 2.33% | 18.5% |
| 2 | -0.11 | 0.83 | -0.18% | 1.33% | 10.6% |
| 5 | 0.11 | 0.85 | 0.19% | 1.04% | 8.3% |
| 10 | 0.19 | 0.79 | 0.36% | 0.86% | 6.8% |
| 20 | 0.16 | 0.64 | 0.31% | 0.70% | 5.5% |
| 40 | 0.07 | 0.46 | 0.14% | 0.56% | 4.4% |
| 60 | 0.01 | 0.37 | 0.03% | 0.49% | 3.9% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.09 | 0.08 | 0.06 | 0.06 | 0.06 | 0.06 | 0.05 | 0.10 | 0.11 | 0.04 | 0.04 | 0.02 | 0.01 | 0.01 | 0.01 | 0.01 | 0.00 | -0.03 | -0.04 | -0.06 |

## By year

Sharpe gross / net at the best-gross half-life (h=5), unsmoothed (h0) and at the best-net half-life (h=10).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.25 | 0.62 | -0.40 | 0.89 | -1.23 | 0.68 | -0.15 |
| 2013 | 0.10 | 0.80 | -0.31 | 0.60 | -1.74 | 0.63 | -0.27 |
| 2014 | 0.30 | 2.53 | 1.50 | 2.13 | -0.15 | 2.36 | 1.54 |
| 2015 | -0.14 | 0.56 | -0.45 | 0.48 | -1.59 | 0.39 | -0.43 |
| 2016 | -0.11 | 0.12 | -0.69 | 0.32 | -1.46 | 0.02 | -0.63 |
| 2017 | -0.05 | 0.37 | -0.58 | -0.07 | -2.06 | 0.49 | -0.28 |
| 2018 | 0.20 | 2.78 | 1.84 | 2.72 | 0.74 | 2.75 | 1.98 |
| 2019 | -0.16 | 0.58 | -0.38 | -0.75 | -2.75 | 1.21 | 0.41 |
| 2020 | 1.01 | 1.71 | 1.27 | 2.60 | 1.70 | 1.29 | 0.92 |
| 2021 | -0.51 | -0.55 | -1.07 | -1.16 | -2.31 | -0.45 | -0.87 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=5), gross Sharpe 0.85

- Top 1% of name-days: 48% of the gross P&L (12% of the absolute contributions); top 10 names: 8%.
- Returns clipped at ±30%: gross Sharpe 0.81 (return a year 1.39% against 1.48%).
- Against the market: long side 0.67% a year (Sharpe 0.66), short side 0.86% (Sharpe 0.80; positive = its names lagged the market); long share 44%. Raw: long 8.50%, short -7.01%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 12% | 0.18% | 0.18 | 0.34 |
| mid | 53% | 0.78% | 0.85 | 0.34 |
| high | 35% | 0.53% | 0.58 | 0.32 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | -0.057% | -3.9% | 2285 |
| STMP@2004-01-02 |  | 0.045% | 3.0% | 2475 |
| TDSC@2004-01-02 | DDD | -0.039% | -2.6% | 2434 |
| MGNX@2013-10-10 | MGNX | 0.039% | 2.6% | 1742 |
| PBYI@2012-10-19 | PBYI | 0.033% | 2.2% | 1951 |
| AERI@2013-10-25 | AERI | 0.033% | 2.2% | 1723 |
| WFR@2004-01-02 | SUNE | 0.029% | 2.0% | 671 |
| AVII@2004-01-02 | SRPT | 0.029% | 2.0% | 2328 |
| UBNT@2011-10-14 | UI | 0.028% | 1.9% | 2307 |
| ZGNX@2010-11-23 | ZGNX | -0.026% | -1.8% | 1574 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00092 | 295.4% | 0.2732% | 1.8% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | -0.00148 | 172.2% | -0.2557% | -1.7% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00081 | 193.5% | -0.1562% | -1.1% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | -0.00091 | 170.8% | -0.1555% | -1.0% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | 0.00096 | 151.2% | 0.1457% | 1.0% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00062 | 230.9% | 0.1435% | 1.0% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | -0.00092 | 146.0% | -0.1337% | -0.9% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.00099 | 130.4% | 0.1297% | 0.9% |  |
| 2018-09-27 | GERN@2004-01-02 | GERN | -0.00191 | -62.9% | 0.1204% | 0.8% |  |
| 2021-11-29 | KRYS@2017-09-20 | KRYS | -0.00096 | 121.7% | -0.1173% | -0.8% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.78

- Top 1% of name-days: 31% of the gross P&L (12% of the absolute contributions); top 10 names: -1%.
- Returns clipped at ±30%: gross Sharpe 0.80 (return a year 1.30% against 1.30%).
- Against the market: long side 0.59% a year (Sharpe 0.61), short side 0.75% (Sharpe 0.70; positive = its names lagged the market); long share 44%. Raw: long 8.43%, short -7.13%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 7% | 0.09% | 0.09 | 0.34 |
| mid | 49% | 0.64% | 0.72 | 0.34 |
| high | 44% | 0.57% | 0.67 | 0.32 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | -0.046% | -3.6% | 2285 |
| STMP@2004-01-02 |  | 0.037% | 2.8% | 2469 |
| TDSC@2004-01-02 | DDD | -0.035% | -2.7% | 2434 |
| MGNX@2013-10-10 | MGNX | 0.033% | 2.6% | 1742 |
| OSTK@2004-01-02 | OSTK | -0.030% | -2.3% | 2181 |
| ASF@2004-01-02 | NSP | -0.029% | -2.2% | 2517 |
| AERI@2013-10-25 | AERI | 0.028% | 2.1% | 1723 |
| PTCT@2013-06-20 | PTCT | 0.027% | 2.1% | 1826 |
| PBYI@2012-10-19 | PBYI | 0.027% | 2.1% | 1951 |
| ESPR@2013-06-26 | ESPR | -0.025% | -2.0% | 1762 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | -0.00145 | 172.2% | -0.2501% | -1.9% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00120 | 193.5% | -0.2326% | -1.8% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00068 | 295.4% | 0.2008% | 1.5% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | -0.00097 | 146.0% | -0.1416% | -1.1% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | -0.00139 | 95.2% | -0.1324% | -1.0% |  |
| 2021-10-08 | CCXI@2012-02-08 | CCXI | -0.00123 | 96.0% | -0.1182% | -0.9% |  |
| 2021-02-24 | GME@2004-01-02 | GME | -0.00110 | 103.9% | -0.1145% | -0.9% |  |
| 2021-06-08 | IPOC@2020-06-12 | CLOV | -0.00133 | 85.8% | -0.1138% | -0.9% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00049 | 230.9% | 0.1137% | 0.9% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | -0.00066 | 170.8% | -0.1129% | -0.9% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.11 | 0.06 | 0.07 |

## Trials

Trials in this window, every evaluation counted: **19,896**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
