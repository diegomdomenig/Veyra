# r2_pa7_resid_on_id_split__on_t

The overnight leg alone with ON-t: follow the overnight residuals of the last 4 full sessions and of t.

Family PX-A, catalogue idea PA7; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=10)** | **-0.08** |
| Sharpe, gross, unsmoothed | -0.41 |
| Sharpe, gross, after momentum and reversal (h=10 / h0) | -0.02 / -0.19 |
| Sharpe, gross, returns clipped at ±30% (h=10 / h0) | -0.16 / -0.47 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 416% / 13% / -125% |
| rank IC (1 session ahead), mean | -0.0020 |
| IC information ratio, annualised | -1.06 |
| IC t-stat (Newey-West, 10 lags) | -3.21 |
| years with positive IC | 10% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | -0.0020 / -3.21 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -1.28 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | -0.19 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.84 |
| Sharpe, net of 5 bps/side, best-gross half-life | -1.66 |
| Sharpe, net, traded one session later | -0.83 |
| Sharpe, net of the cost model ($100M) | -1.64 |
| annual return, net of 5 bps | -1.45% |
| daily turnover | 6.9% |
| cost-model cost a year | 2.25% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -0.13% / -0.20% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 98% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.89.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | -0.08 | -0.07 |
| best-gross half-life | 10 | 20 |
| Sharpe, gross, unsmoothed | -0.41 | -0.47 |
| residual Sharpe after momentum and reversal | -0.02 | 0.04 |
| Sharpe, gross, returns clipped at ±30% | -0.16 | -0.09 |
| rank IC x 100 | -0.20 | -0.21 |
| IC t-stat | -3.21 | -3.03 |
| P&L t-stat, gross, unsmoothed | -1.28 | -1.51 |
| Sharpe, gross, best-net half-life | -0.19 | -0.17 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.84 | -0.69 |
| best-net half-life | 60 | 60 |
| style R² | 0.38 | 0.55 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=10) | -0.08 | **-0.02** | 0.12 | -0.10 | 0.22 |
| unsmoothed (h0) | -0.41 | -0.19 | 0.02 | -0.11 | 0.12 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.11 | -0.16 | 0.09 | -0.03 | -0.00 | -0.05 | 0.55 | 0.06 | 0.20 | 0.26 | -0.18 | -0.22 | -0.10 | -0.17 | 0.15 | 0.38 | -1.23 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -5.83 | -0.41 | -7.42% | 6.65% | 52.8% |
| 2 | -3.38 | -0.18 | -4.36% | 3.87% | 30.7% |
| 5 | -2.32 | -0.09 | -3.11% | 2.74% | 21.7% |
| 10 | -1.66 | -0.08 | -2.37% | 2.01% | 15.9% |
| 20 | -1.18 | -0.10 | -1.85% | 1.44% | 11.4% |
| 40 | -0.89 | -0.13 | -1.50% | 1.03% | 8.2% |
| 60 | -0.84 | -0.19 | -1.45% | 0.86% | 6.9% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.20 | -0.01 | 0.04 | 0.05 | 0.09 | 0.07 | 0.07 | 0.04 | 0.03 | 0.02 | 0.11 | 0.10 | 0.14 | 0.14 | 0.21 | 0.13 | 0.10 | 0.07 | 0.09 | 0.05 |

## By year

Sharpe gross / net at the best-gross half-life (h=10), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.30 | -0.79 | -2.82 | -1.12 | -7.95 | -0.88 | -1.76 |
| 2013 | -0.13 | 2.00 | -0.15 | 1.63 | -6.01 | 0.94 | 0.08 |
| 2014 | -0.23 | -1.82 | -4.00 | -0.21 | -7.10 | -2.12 | -2.87 |
| 2015 | -0.17 | -0.01 | -1.81 | -0.22 | -6.24 | -0.51 | -1.33 |
| 2016 | -0.24 | -1.54 | -3.32 | -0.96 | -6.62 | -1.78 | -2.52 |
| 2017 | -0.06 | 1.37 | -0.54 | 0.89 | -5.84 | 0.90 | 0.13 |
| 2018 | -0.47 | -2.22 | -4.12 | -2.14 | -8.45 | -2.19 | -3.03 |
| 2019 | -0.16 | -0.45 | -2.24 | -0.69 | -7.46 | -1.93 | -2.70 |
| 2020 | -0.30 | 0.08 | -0.82 | -1.04 | -4.14 | 0.73 | 0.33 |
| 2021 | 0.08 | 1.85 | 0.39 | 0.45 | -4.46 | 2.47 | 1.92 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=10), gross Sharpe -0.08

- Top 1% of name-days: 416% of the gross P&L (13% of the absolute contributions); top 10 names: -125%.
- Returns clipped at ±30%: gross Sharpe -0.16 (return a year -0.22% against -0.12%).
- Against the market: long side -0.00% a year (Sharpe -0.01), short side -0.11% (Sharpe -0.14; positive = its names lagged the market); long share 4%. Raw: long 7.87%, short -7.99%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -259% | 0.30% | 0.37 | 0.35 |
| mid | 193% | -0.23% | -0.27 | 0.33 |
| high | 166% | -0.19% | -0.22 | 0.32 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | 0.057% | -48.5% | 2199 |
| ITCI@2014-01-31 | ITCI | 0.039% | -33.1% | 1553 |
| ZGNX@2010-11-23 | ZGNX | 0.029% | -25.0% | 1532 |
| LXU@2004-01-02 | LXU | -0.029% | 24.4% | 1592 |
| TDSC@2004-01-02 | DDD | 0.026% | -22.1% | 2390 |
| LL@2007-11-09 | LL | -0.025% | 21.2% | 2075 |
| ANGI@2011-11-17 | ANGI | 0.025% | -21.0% | 1952 |
| EXAS@2004-01-02 | EXAS | 0.024% | -21.0% | 2517 |
| YELL@2004-01-02 | YRCW | -0.024% | 20.9% | 1343 |
| SZI@2004-05-12 | XPO | 0.024% | -20.9% | 2309 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-12-23 | ITCI@2014-01-31 | ITCI | 0.00171 | 193.5% | 0.3300% | -28.3% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | 0.00141 | 172.2% | 0.2437% | -20.9% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | 0.00147 | 146.0% | 0.2144% | -18.4% |  |
| 2021-01-27 | GME@2004-01-02 | GME | 0.00138 | 134.8% | 0.1859% | -16.0% |  |
| 2020-09-08 | CRBP@2015-04-16 | CRBP | 0.00196 | -75.9% | -0.1489% | 12.8% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00047 | 295.4% | -0.1400% | 12.0% |  |
| 2017-08-30 | OTIC@2014-08-13 | OTIC | 0.00166 | -82.8% | -0.1372% | 11.8% | yes |
| 2019-02-25 | ONCE@2015-01-30 | ONCE | -0.00113 | 120.1% | -0.1362% | 11.7% |  |
| 2016-09-16 | NVAX@2004-01-02 | NVAX | 0.00158 | -84.5% | -0.1338% | 11.5% | yes |
| 2013-02-25 | AFFY@2006-12-15 | AFFY | -0.00146 | -85.4% | 0.1250% | -10.7% | yes |

### Book at the unsmoothed (h=0), gross Sharpe -0.41

- Top 1% of name-days: -48% of the gross P&L (11% of the absolute contributions); top 10 names: -7%.
- Returns clipped at ±30%: gross Sharpe -0.47 (return a year -0.58% against -0.52%).
- Against the market: long side -0.31% a year (Sharpe -0.42), short side -0.21% (Sharpe -0.28; positive = its names lagged the market); long share 60%. Raw: long 7.57%, short -8.09%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -35% | 0.18% | 0.22 | 0.34 |
| mid | 72% | -0.38% | -0.45 | 0.33 |
| high | 62% | -0.32% | -0.42 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| NVAX@2004-01-02 | NVAX | -0.031% | 6.0% | 790 |
| IMMU@2004-01-02 | IMMU | -0.028% | 5.5% | 860 |
| SGMS@2004-01-02 | SGMS | 0.028% | -5.5% | 2517 |
| VNDA@2006-04-12 | VNDA | 0.026% | -5.1% | 2051 |
| ZGNX@2010-11-23 | ZGNX | -0.026% | 5.0% | 1532 |
| GTLS@2006-07-26 | GTLS | -0.024% | 4.6% | 2517 |
| STNG@2010-03-31 | STNG | 0.023% | -4.5% | 1427 |
| ITCI@2014-01-31 | ITCI | 0.023% | -4.5% | 1553 |
| CONN@2004-01-02 | CONN | 0.023% | -4.4% | 1898 |
| TLRY@2018-07-19 | TLRY | 0.022% | -4.3% | 502 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | -0.00124 | 172.2% | -0.2131% | 4.1% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00091 | 230.9% | 0.2093% | -4.0% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | 0.00082 | 193.5% | 0.1580% | -3.1% |  |
| 2019-02-25 | ONCE@2015-01-30 | ONCE | -0.00101 | 120.1% | -0.1210% | 2.3% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00070 | 171.6% | -0.1207% | 2.3% |  |
| 2020-04-06 | IMMU@2004-01-02 | IMMU | -0.00116 | 99.8% | -0.1157% | 2.2% |  |
| 2020-03-19 | GIII@2004-01-02 | GIII | 0.00161 | 69.1% | 0.1116% | -2.2% |  |
| 2021-01-27 | GME@2004-01-02 | GME | 0.00081 | 134.8% | 0.1096% | -2.1% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | -0.00083 | 130.4% | -0.1079% | 2.1% |  |
| 2017-03-20 | ESPR@2013-06-26 | ESPR | -0.00145 | 74.1% | -0.1074% | 2.1% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.16 | -0.13 | -0.29 |

## Trials

Trials in this window, every evaluation counted: **19,770**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
