# r2_sh14_rally_shorted_divergence__s126

SH14: a month-long rise with shorting rising into it reverses, one with shorting falling stands; raw = -up * T, up = max(RR_s / (sigma_63 sqrt s), 0) with RR_s the industry-relative (leave-one-out SIC2) log return over s sessions, T = SH4's trend of the daily FINRA logit short ratio q* (mean over the s sessions against the mean of the l sessions before, in units of their sd / sqrt s, clipped to +-5); 0 where RR_s <= 0; (s, l) = (21, 126) unless stated; FINRA files and bars through t-1; (s, l) = (126, 252), return window 126 sessions (plateau beyond 63).

Family SH, catalogue idea SH14; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=5)** | **0.76** |
| Sharpe, gross, unsmoothed | 0.59 |
| Sharpe, gross, after momentum and reversal (h=5 / h0) | 0.60 / 0.42 |
| Sharpe, gross, returns clipped at ±30% (h=5 / h0) | 0.80 / 0.64 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 24% / 12% / 8% |
| rank IC (1 session ahead), mean | 0.0002 |
| IC information ratio, annualised | 0.15 |
| IC t-stat (Newey-West, 10 lags) | 0.44 |
| years with positive IC | 40% |
| share of names scored exactly 0 (sparse above 50%) | 47% |
| event IC (scored names only), mean / t-stat | 0.0006 / 0.90 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.84 |
| best-net smoothing half-life (sessions) | 20 |
| Sharpe, gross, best-net half-life | 0.70 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.11 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.01 |
| Sharpe, net, traded one session later | 0.13 |
| Sharpe, net of the cost model ($100M) | -0.29 |
| annual return, net of 5 bps | 0.12% |
| daily turnover | 3.2% |
| cost-model cost a year | 0.84% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.38% / 0.42% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 96% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.90.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.76 | 0.59 |
| best-gross half-life | 5 | 5 |
| Sharpe, gross, unsmoothed | 0.59 | 0.44 |
| residual Sharpe after momentum and reversal | 0.60 | 0.48 |
| Sharpe, gross, returns clipped at ±30% | 0.80 | 0.61 |
| rank IC x 100 | 0.02 | 0.05 |
| IC t-stat | 0.44 | 0.75 |
| P&L t-stat, gross, unsmoothed | 1.84 | 1.44 |
| Sharpe, gross, best-net half-life | 0.70 | 0.51 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.11 | 0.02 |
| best-net half-life | 20 | 20 |
| style R² | 0.12 | 0.15 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=5) | 0.76 | **0.60** | 0.03 | 0.05 | 0.04 |
| unsmoothed (h0) | 0.59 | 0.42 | 0.03 | 0.05 | 0.04 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.01 | 0.03 | 0.13 | -0.05 | -0.02 | 0.22 | 0.08 | -0.17 | -0.07 | 0.04 | -0.05 | 0.01 | -0.04 | 0.02 | 0.10 | 0.12 | -0.06 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.11 | 0.59 | -1.17% | 1.54% | 12.3% |
| 2 | -0.27 | 0.71 | -0.29% | 0.80% | 6.4% |
| 5 | -0.01 | 0.76 | -0.01% | 0.59% | 4.7% |
| 10 | 0.10 | 0.76 | 0.11% | 0.48% | 3.8% |
| 20 | 0.11 | 0.70 | 0.12% | 0.40% | 3.2% |
| 40 | 0.08 | 0.60 | 0.09% | 0.35% | 2.7% |
| 60 | 0.04 | 0.54 | 0.04% | 0.32% | 2.6% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.02 | 0.04 | 0.02 | 0.01 | 0.03 | 0.04 | 0.05 | 0.05 | 0.04 | 0.03 | 0.04 | 0.04 | 0.05 | 0.06 | 0.03 | 0.05 | 0.04 | 0.05 | 0.04 | 0.03 |

## By year

Sharpe gross / net at the best-gross half-life (h=5), unsmoothed (h0) and at the best-net half-life (h=20).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.02 | 0.83 | -0.13 | 0.94 | -1.28 | 0.48 | -0.20 |
| 2013 | -0.14 | -0.67 | -1.66 | -0.77 | -3.01 | -0.24 | -0.99 |
| 2014 | -0.02 | 0.23 | -0.83 | -0.01 | -2.35 | -0.03 | -0.78 |
| 2015 | -0.15 | -1.45 | -2.38 | -1.07 | -3.05 | -1.67 | -2.40 |
| 2016 | 0.03 | 1.95 | 0.99 | 1.62 | -0.45 | 2.37 | 1.63 |
| 2017 | 0.35 | 3.42 | 2.64 | 3.10 | 1.39 | 3.42 | 2.85 |
| 2018 | -0.02 | 1.46 | 0.63 | 0.93 | -0.82 | 1.00 | 0.39 |
| 2019 | -0.02 | 0.69 | -0.23 | 1.10 | -0.88 | 0.29 | -0.38 |
| 2020 | 0.12 | 0.35 | -0.12 | -0.26 | -1.27 | 0.49 | 0.11 |
| 2021 | 0.09 | 1.08 | 0.31 | 1.04 | -0.62 | 0.74 | 0.17 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=5), gross Sharpe 0.76

- Top 1% of name-days: 24% of the gross P&L (12% of the absolute contributions); top 10 names: 8%.
- Returns clipped at ±30%: gross Sharpe 0.80 (return a year 0.84% against 0.83%).
- Against the market: long side 0.36% a year (Sharpe 0.22), short side 0.50% (Sharpe 0.29; positive = its names lagged the market); long share 42%. Raw: long 8.20%, short -7.37%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -21% | -0.17% | -0.26 | 0.29 |
| mid | 73% | 0.61% | 0.81 | 0.34 |
| high | 48% | 0.39% | 0.58 | 0.37 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| CWEI@2004-01-02 |  | 0.041% | 4.9% | 1340 |
| IMMU@2004-01-02 |  | 0.035% | 4.2% | 842 |
| PENN@2004-01-02 | PENN | -0.034% | -4.1% | 2517 |
| NBIX@2004-01-02 | NBIX | -0.030% | -3.6% | 2370 |
| STRP@2013-08-01 |  | 0.029% | 3.5% | 481 |
| AAOI@2013-09-26 | AAOI | 0.028% | 3.4% | 1469 |
| PAAS@2004-01-02 | PAAS | 0.028% | 3.3% | 2517 |
| OMI@2004-01-02 | OMI | 0.028% | 3.3% | 2283 |
| NKTR@2004-01-02 | NKTR | -0.028% | -3.3% | 2517 |
| ABFS@2004-01-02 | ARCB | -0.027% | -3.2% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-09-14 | IMMU@2004-01-02 | IMMU | 0.00147 | 98.0% | 0.1442% | 1.7% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | 0.00087 | 151.2% | 0.1316% | 1.6% |  |
| 2015-05-06 | GEVA@2011-11-04 | GEVA | -0.00114 | 112.2% | -0.1282% | -1.6% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | -0.00073 | 172.2% | -0.1261% | -1.5% |  |
| 2019-10-10 | RARX@2016-10-26 | RARX | -0.00117 | 101.1% | -0.1185% | -1.4% |  |
| 2016-09-16 | NVAX@2004-01-02 | NVAX | -0.00123 | -84.5% | 0.1042% | 1.3% | yes |
| 2020-12-09 | ITEK@2015-02-18 | RCKT | 0.00124 | 83.4% | 0.1031% | 1.2% |  |
| 2013-09-25 | MAKO@2008-02-14 | MAKO | 0.00114 | 82.2% | 0.0933% | 1.1% |  |
| 2018-04-09 | AVXS@2016-02-11 | AVXS | 0.00112 | 81.6% | 0.0910% | 1.1% |  |
| 2012-02-23 | VVUS@2004-01-02 | VVUS | 0.00114 | 77.5% | 0.0886% | 1.1% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.59

- Top 1% of name-days: 33% of the gross P&L (12% of the absolute contributions); top 10 names: 9%.
- Returns clipped at ±30%: gross Sharpe 0.64 (return a year 0.65% against 0.62%).
- Against the market: long side 0.15% a year (Sharpe 0.09), short side 0.49% (Sharpe 0.27; positive = its names lagged the market); long share 23%. Raw: long 8.00%, short -7.37%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -47% | -0.29% | -0.44 | 0.29 |
| mid | 93% | 0.58% | 0.76 | 0.34 |
| high | 54% | 0.34% | 0.51 | 0.37 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| CWEI@2004-01-02 |  | 0.036% | 5.7% | 1340 |
| PENN@2004-01-02 | PENN | -0.033% | -5.3% | 2517 |
| IMMU@2004-01-02 |  | 0.031% | 5.0% | 842 |
| NBIX@2004-01-02 | NBIX | -0.028% | -4.6% | 2370 |
| CREE@2004-01-02 | WOLF | -0.028% | -4.6% | 2517 |
| X@2004-01-02 | X | 0.028% | 4.5% | 2517 |
| STRP@2013-08-01 |  | 0.026% | 4.2% | 481 |
| OMI@2004-01-02 | OMI | 0.026% | 4.2% | 2283 |
| AAOI@2013-09-26 | AAOI | 0.026% | 4.2% | 1469 |
| PRTA@2012-12-21 | PRTA | -0.025% | -4.1% | 1827 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-09-14 | IMMU@2004-01-02 | IMMU | 0.00137 | 98.0% | 0.1342% | 2.2% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | -0.00067 | 172.2% | -0.1149% | -1.8% |  |
| 2015-05-06 | GEVA@2011-11-04 | GEVA | -0.00100 | 112.2% | -0.1124% | -1.8% |  |
| 2019-10-10 | RARX@2016-10-26 | RARX | -0.00110 | 101.1% | -0.1112% | -1.8% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | 0.00071 | 151.2% | 0.1074% | 1.7% |  |
| 2016-09-16 | NVAX@2004-01-02 | NVAX | -0.00124 | -84.5% | 0.1047% | 1.7% | yes |
| 2020-12-09 | ITEK@2015-02-18 | RCKT | 0.00118 | 83.4% | 0.0985% | 1.6% |  |
| 2013-09-25 | MAKO@2008-02-14 | MAKO | 0.00113 | 82.2% | 0.0928% | 1.5% |  |
| 2019-12-09 | ARQL@2004-01-02 | ARQL | -0.00086 | 103.9% | -0.0897% | -1.4% |  |
| 2020-07-21 | OMI@2004-01-02 | OMI | 0.00108 | 81.4% | 0.0881% | 1.4% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.14 | 0.06 | 0.07 |

## Trials

Trials in this window, every evaluation counted: **53,608**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
