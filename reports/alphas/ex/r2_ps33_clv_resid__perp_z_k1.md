# r2_ps33_clv_resid__perp_z_k1

CLV net of z alone, day t-1 only.

Family PS, catalogue idea PS33; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=2)** | **1.30** |
| Sharpe, gross, unsmoothed | 0.90 |
| Sharpe, gross, after momentum and reversal (h=2 / h0) | 1.31 / 0.84 |
| Sharpe, gross, returns clipped at ±30% (h=2 / h0) | 1.32 / 0.93 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 88% / 13% / -1% |
| rank IC (1 session ahead), mean | -0.0007 |
| IC information ratio, annualised | -0.28 |
| IC t-stat (Newey-West, 10 lags) | -0.89 |
| years with positive IC | 40% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | -0.0007 / -0.89 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.63 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.37 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.53 |
| Sharpe, net of 5 bps/side, best-gross half-life | -4.55 |
| Sharpe, net, traded one session later | -0.77 |
| Sharpe, net of the cost model ($100M) | -2.19 |
| annual return, net of 5 bps | -1.17% |
| daily turnover | 13.8% |
| cost-model cost a year | 5.40% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.63% / 0.21% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.81.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.30 | 0.68 |
| best-gross half-life | 2 | 2 |
| Sharpe, gross, unsmoothed | 0.90 | 0.64 |
| residual Sharpe after momentum and reversal | 1.31 | 0.81 |
| Sharpe, gross, returns clipped at ±30% | 1.32 | 0.66 |
| rank IC x 100 | -0.07 | -0.13 |
| IC t-stat | -0.89 | -1.23 |
| P&L t-stat, gross, unsmoothed | 2.63 | 1.97 |
| Sharpe, gross, best-net half-life | 0.37 | 0.19 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.53 | -0.45 |
| best-net half-life | 60 | 60 |
| style R² | 0.36 | 0.49 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=2) | 1.30 | **1.31** | -0.06 | 0.04 | 0.04 |
| unsmoothed (h0) | 0.90 | 0.84 | -0.01 | 0.04 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.01 | 0.07 | 0.01 | -0.08 | 0.00 | 0.21 | -0.45 | -0.06 | -0.35 | -0.11 | 0.25 | 0.24 | 0.16 | 0.20 | -0.21 | 0.36 | -0.53 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -9.93 | 0.90 | -15.64% | 16.80% | 133.3% |
| 2 | -4.55 | 1.30 | -7.37% | 9.22% | 73.2% |
| 5 | -2.66 | 1.20 | -4.29% | 5.98% | 47.5% |
| 10 | -1.68 | 0.97 | -2.81% | 4.19% | 33.3% |
| 20 | -1.09 | 0.66 | -1.98% | 2.93% | 23.3% |
| 40 | -0.66 | 0.48 | -1.36% | 2.08% | 16.5% |
| 60 | -0.53 | 0.37 | -1.17% | 1.74% | 13.8% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.07 | -0.02 | -0.04 | -0.19 | -0.15 | 0.05 | -0.03 | -0.06 | -0.18 | -0.11 | 0.07 | -0.05 | -0.13 | -0.01 | 0.11 | -0.02 | -0.08 | -0.05 | -0.12 | -0.12 |

## By year

Sharpe gross / net at the best-gross half-life (h=2), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.12 | 1.55 | -5.42 | 2.35 | -12.43 | 0.97 | 0.14 |
| 2013 | -0.16 | 2.93 | -6.49 | 1.77 | -16.48 | 2.02 | 0.66 |
| 2014 | 0.17 | 2.18 | -6.17 | 2.20 | -13.18 | 0.61 | -0.65 |
| 2015 | 0.31 | 2.64 | -3.50 | 1.59 | -10.75 | -0.65 | -1.58 |
| 2016 | -0.14 | 0.54 | -5.88 | 0.98 | -10.54 | 0.78 | -0.52 |
| 2017 | 0.29 | 0.47 | -6.93 | 1.77 | -13.07 | 0.61 | -0.51 |
| 2018 | -0.00 | -0.31 | -8.05 | 0.47 | -14.27 | -1.48 | -2.47 |
| 2019 | -0.55 | 0.78 | -6.10 | -1.53 | -12.91 | 0.36 | -0.50 |
| 2020 | -0.09 | 1.37 | -2.24 | 0.98 | -5.45 | -0.38 | -1.08 |
| 2021 | -0.63 | 1.64 | -2.52 | 0.39 | -7.23 | 1.46 | 0.81 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=2), gross Sharpe 1.30

- Top 1% of name-days: 88% of the gross P&L (13% of the absolute contributions); top 10 names: -1%.
- Returns clipped at ±30%: gross Sharpe 1.32 (return a year 2.08% against 2.10%).
- Against the market: long side 1.19% a year (Sharpe 1.32), short side 0.91% (Sharpe 0.98; positive = its names lagged the market); long share 57%. Raw: long 9.06%, short -6.96%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 25% | 0.52% | 0.54 | 0.34 |
| mid | 34% | 0.71% | 0.76 | 0.34 |
| high | 42% | 0.88% | 0.99 | 0.32 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| AVII@2004-01-02 | SRPT | -0.071% | -3.4% | 2328 |
| GME@2004-01-02 | GME | 0.058% | 2.8% | 2285 |
| CZR@2012-02-08 |  | -0.040% | -1.9% | 1823 |
| SPWRA@2008-09-30 | SPWR | 0.029% | 1.4% | 2331 |
| CLNE@2007-05-25 | CLNE | 0.027% | 1.3% | 1136 |
| CRUS@2004-01-02 | CRUS | -0.026% | -1.3% | 2517 |
| INSM@2004-01-02 | INSM | 0.026% | 1.2% | 2055 |
| CLVS@2011-11-16 | CLVS | -0.026% | -1.2% | 1913 |
| OMAM@2014-10-09 | BSIG | 0.026% | 1.2% | 1090 |
| ONCE@2015-01-30 |  | -0.025% | -1.2% | 982 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-10-03 | AVII@2004-01-02 | SRPT | -0.00196 | 199.7% | -0.3916% | -1.9% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00121 | 171.6% | 0.2078% | 1.0% |  |
| 2019-02-25 | ONCE@2015-01-30 | ONCE | -0.00157 | 120.1% | -0.1881% | -0.9% |  |
| 2021-01-29 | GME@2004-01-02 | GME | 0.00238 | 67.9% | 0.1618% | 0.8% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00052 | 295.4% | -0.1529% | -0.7% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | -0.00100 | 151.2% | -0.1517% | -0.7% |  |
| 2016-12-20 | FRED@2004-01-02 | FRED | -0.00160 | 81.1% | -0.1301% | -0.6% |  |
| 2021-01-26 | GME@2004-01-02 | GME | 0.00139 | 92.7% | 0.1291% | 0.6% |  |
| 2021-07-26 | DNJR@2018-03-20 | BTBT | 0.00116 | 109.7% | 0.1268% | 0.6% |  |
| 2021-09-22 | MRIN@2013-03-22 | MRIN | 0.00203 | 61.9% | 0.1254% | 0.6% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.90

- Top 1% of name-days: 91% of the gross P&L (12% of the absolute contributions); top 10 names: 0%.
- Returns clipped at ±30%: gross Sharpe 0.93 (return a year 1.43% against 1.41%).
- Against the market: long side 0.52% a year (Sharpe 0.58), short side 0.89% (Sharpe 0.98; positive = its names lagged the market); long share 37%. Raw: long 8.40%, short -6.99%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 6% | 0.09% | 0.10 | 0.34 |
| mid | 55% | 0.77% | 0.84 | 0.34 |
| high | 39% | 0.55% | 0.64 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| CREE@2004-01-02 | WOLF | -0.029% | -2.0% | 2517 |
| BLUE@2013-06-19 | BLUE | 0.028% | 2.0% | 1868 |
| CPS@2013-10-17 | CPS | 0.027% | 1.9% | 1428 |
| CVM@2004-01-02 | CVM | 0.027% | 1.9% | 588 |
| RAD@2004-01-02 | RAD | -0.026% | -1.9% | 1488 |
| CRBP@2015-04-16 | CRBP | 0.026% | 1.8% | 859 |
| INSM@2004-01-02 | INSM | 0.025% | 1.8% | 2054 |
| AVII@2004-01-02 | SRPT | -0.025% | -1.8% | 2327 |
| CRUS@2004-01-02 | CRUS | -0.025% | -1.8% | 2517 |
| EHTH@2006-10-13 | EHTH | -0.023% | -1.7% | 1824 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-02-25 | ONCE@2015-01-30 | ONCE | -0.00144 | 120.1% | -0.1726% | -1.2% |  |
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00058 | 281.1% | -0.1624% | -1.2% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00052 | 295.4% | -0.1527% | -1.1% |  |
| 2021-01-26 | GME@2004-01-02 | GME | 0.00160 | 92.7% | 0.1480% | 1.1% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00079 | 171.6% | 0.1360% | 1.0% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | -0.00064 | 199.7% | -0.1284% | -0.9% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | -0.00084 | 151.2% | -0.1274% | -0.9% |  |
| 2016-01-20 | ZFGN@2014-06-19 | ZFGN | 0.00142 | 78.6% | 0.1117% | 0.8% |  |
| 2012-12-05 | MMR@2004-01-02 | MMR | -0.00123 | 87.0% | -0.1070% | -0.8% |  |
| 2014-01-07 | NBIX@2004-01-02 | NBIX | 0.00117 | 89.7% | 0.1048% | 0.7% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.18 | -0.02 | -0.07 |

## Trials

Trials in this window, every evaluation counted: **80,320**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
