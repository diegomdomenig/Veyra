# r2_sh14_rally_shorted_divergence__s42_xeaq

SH14: a month-long rise with shorting rising into it reverses, one with shorting falling stands; raw = -up * T, up = max(RR_s / (sigma_63 sqrt s), 0) with RR_s the industry-relative (leave-one-out SIC2) log return over s sessions, T = SH4's trend of the daily FINRA logit short ratio q* (mean over the s sessions against the mean of the l sessions before, in units of their sd / sqrt s, clipped to +-5); 0 where RR_s <= 0; (s, l) = (21, 126) unless stated; FINRA files and bars through t-1; (42, 168), T from q* without the earnings-reaction days (rows a .. a+4 of every release blanked).

Family SH, catalogue idea SH14; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=5)** | **1.09** |
| Sharpe, gross, unsmoothed | 1.03 |
| Sharpe, gross, after momentum and reversal (h=5 / h0) | 1.05 / 0.96 |
| Sharpe, gross, returns clipped at ±30% (h=5 / h0) | 1.19 / 1.11 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 29% / 13% / -6% |
| rank IC (1 session ahead), mean | 0.0008 |
| IC information ratio, annualised | 0.48 |
| IC t-stat (Newey-West, 10 lags) | 1.57 |
| years with positive IC | 70% |
| share of names scored exactly 0 (sparse above 50%) | 48% |
| event IC (scored names only), mean / t-stat | 0.0009 / 1.28 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 3.42 |
| best-net smoothing half-life (sessions) | 40 |
| Sharpe, gross, best-net half-life | 1.01 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.35 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.07 |
| Sharpe, net, traded one session later | 0.34 |
| Sharpe, net of the cost model ($100M) | -0.21 |
| annual return, net of 5 bps | 0.39% |
| daily turnover | 3.9% |
| cost-model cost a year | 1.11% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.49% / 0.66% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 98% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.88.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.09 | 0.89 |
| best-gross half-life | 5 | 2 |
| Sharpe, gross, unsmoothed | 1.03 | 0.89 |
| residual Sharpe after momentum and reversal | 1.05 | 0.83 |
| Sharpe, gross, returns clipped at ±30% | 1.19 | 0.96 |
| rank IC x 100 | 0.08 | 0.07 |
| IC t-stat | 1.57 | 1.40 |
| P&L t-stat, gross, unsmoothed | 3.42 | 2.93 |
| Sharpe, gross, best-net half-life | 1.01 | 0.77 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.35 | 0.24 |
| best-net half-life | 40 | 40 |
| style R² | 0.08 | 0.18 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=5) | 1.09 | **1.05** | 0.02 | 0.00 | 0.01 |
| unsmoothed (h0) | 1.03 | 0.96 | 0.02 | 0.02 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.14 | -0.11 | 0.08 | 0.01 | -0.05 | 0.11 | 0.10 | -0.06 | -0.03 | 0.09 | -0.06 | -0.01 | -0.07 | 0.00 | 0.07 | 0.08 | 0.37 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.70 | 1.03 | -1.84% | 2.71% | 21.5% |
| 2 | -0.43 | 1.08 | -0.47% | 1.39% | 11.0% |
| 5 | -0.07 | 1.09 | -0.07% | 0.99% | 7.8% |
| 10 | 0.11 | 1.07 | 0.12% | 0.77% | 6.1% |
| 20 | 0.26 | 1.05 | 0.27% | 0.61% | 4.8% |
| 40 | 0.35 | 1.01 | 0.39% | 0.49% | 3.9% |
| 60 | 0.35 | 0.95 | 0.40% | 0.44% | 3.5% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.08 | 0.09 | 0.11 | 0.13 | 0.14 | 0.16 | 0.17 | 0.16 | 0.16 | 0.16 | 0.17 | 0.14 | 0.14 | 0.13 | 0.12 | 0.11 | 0.10 | 0.10 | 0.11 | 0.06 |

## By year

Sharpe gross / net at the best-gross half-life (h=5), unsmoothed (h0) and at the best-net half-life (h=40).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.01 | 1.09 | -0.36 | 1.17 | -2.40 | 1.82 | 0.98 |
| 2013 | 0.22 | 1.60 | 0.26 | 1.48 | -1.87 | -0.06 | -0.87 |
| 2014 | 0.18 | 1.37 | -0.10 | 1.53 | -2.05 | 1.02 | 0.20 |
| 2015 | -0.06 | 0.09 | -1.19 | 1.01 | -1.81 | -0.65 | -1.38 |
| 2016 | -0.10 | 0.97 | -0.22 | 0.24 | -2.50 | 1.95 | 1.23 |
| 2017 | -0.12 | 0.03 | -1.19 | 0.02 | -2.85 | 1.87 | 1.17 |
| 2018 | 0.30 | 3.22 | 1.94 | 3.56 | 0.63 | 2.45 | 1.73 |
| 2019 | 0.05 | 0.14 | -0.97 | 0.05 | -2.58 | 0.51 | -0.25 |
| 2020 | 0.08 | 1.15 | 0.33 | 0.54 | -1.39 | 0.30 | -0.16 |
| 2021 | 0.23 | 1.53 | 0.51 | 1.51 | -0.96 | 1.53 | 0.98 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=5), gross Sharpe 1.09

- Top 1% of name-days: 29% of the gross P&L (13% of the absolute contributions); top 10 names: -6%.
- Returns clipped at ±30%: gross Sharpe 1.19 (return a year 1.24% against 1.17%).
- Against the market: long side 0.36% a year (Sharpe 0.23), short side 0.82% (Sharpe 0.55; positive = its names lagged the market); long share 30%. Raw: long 8.22%, short -7.05%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 9% | 0.10% | 0.15 | 0.31 |
| mid | 48% | 0.56% | 0.80 | 0.34 |
| high | 43% | 0.50% | 0.79 | 0.35 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| CLR@2007-05-15 | CLR | -0.035% | -3.0% | 2517 |
| NVAX@2004-01-02 | NVAX | 0.034% | 2.9% | 873 |
| LAD@2004-01-02 | LAD | -0.032% | -2.8% | 2517 |
| ZGNX@2010-11-23 | ZGNX | -0.032% | -2.8% | 1546 |
| PRTA@2012-12-21 | PRTA | -0.032% | -2.8% | 1883 |
| X@2004-01-02 | X | 0.031% | 2.7% | 2517 |
| IMMU@2004-01-02 |  | 0.030% | 2.6% | 898 |
| TWST@2018-10-31 | TWST | 0.029% | 2.5% | 436 |
| ESPR@2013-06-26 | ESPR | -0.029% | -2.5% | 1734 |
| AVII@2004-01-02 | SRPT | -0.027% | -2.4% | 2300 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00133 | 193.5% | -0.2579% | -2.2% |  |
| 2021-11-02 | CD@2004-01-02 | CAR | -0.00120 | 108.3% | -0.1297% | -1.1% |  |
| 2019-02-25 | ONCE@2015-01-30 | ONCE | -0.00105 | 120.1% | -0.1258% | -1.1% |  |
| 2021-10-08 | CCXI@2012-02-08 | CCXI | 0.00126 | 96.0% | 0.1212% | 1.0% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | -0.00069 | 172.2% | -0.1194% | -1.0% |  |
| 2013-09-25 | MAKO@2008-02-14 | MAKO | 0.00144 | 82.2% | 0.1187% | 1.0% |  |
| 2020-09-14 | IMMU@2004-01-02 | IMMU | 0.00120 | 98.0% | 0.1181% | 1.0% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | -0.00072 | 145.0% | -0.1046% | -0.9% |  |
| 2014-03-21 | ECYT@2011-02-04 | ECYT | -0.00113 | 92.4% | -0.1041% | -0.9% |  |
| 2021-02-24 | GME@2004-01-02 | GME | -0.00091 | 103.9% | -0.0943% | -0.8% |  |

### Book at the unsmoothed (h=0), gross Sharpe 1.03

- Top 1% of name-days: 37% of the gross P&L (13% of the absolute contributions); top 10 names: -7%.
- Returns clipped at ±30%: gross Sharpe 1.11 (return a year 1.16% against 1.12%).
- Against the market: long side 0.09% a year (Sharpe 0.06), short side 1.03% (Sharpe 0.62; positive = its names lagged the market); long share 8%. Raw: long 7.96%, short -6.84%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 10% | 0.11% | 0.16 | 0.31 |
| mid | 56% | 0.63% | 0.90 | 0.34 |
| high | 33% | 0.37% | 0.60 | 0.35 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| PRTA@2012-12-21 | PRTA | -0.039% | -3.5% | 1883 |
| ZGNX@2010-11-23 | ZGNX | -0.038% | -3.4% | 1546 |
| NVAX@2004-01-02 | NVAX | 0.037% | 3.3% | 873 |
| CLR@2007-05-15 | CLR | -0.035% | -3.1% | 2517 |
| LAD@2004-01-02 | LAD | -0.032% | -2.9% | 2517 |
| X@2004-01-02 | X | 0.032% | 2.8% | 2517 |
| HP@2004-01-02 | HP | 0.030% | 2.7% | 2517 |
| AMD@2004-01-02 | AMD | -0.030% | -2.7% | 1504 |
| CRAY@2004-01-02 |  | -0.029% | -2.6% | 1630 |
| DWRE@2012-03-15 |  | 0.025% | 2.3% | 833 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00137 | 193.5% | -0.2650% | -2.4% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | -0.00096 | 172.2% | -0.1659% | -1.5% |  |
| 2019-02-25 | ONCE@2015-01-30 | ONCE | -0.00114 | 120.1% | -0.1369% | -1.2% |  |
| 2021-01-27 | GME@2004-01-02 | GME | 0.00095 | 134.8% | 0.1287% | 1.2% |  |
| 2021-02-24 | GME@2004-01-02 | GME | -0.00117 | 103.9% | -0.1215% | -1.1% |  |
| 2021-11-02 | CD@2004-01-02 | CAR | -0.00109 | 108.3% | -0.1177% | -1.1% |  |
| 2013-07-15 | LEAP@2005-06-29 | LEAP | 0.00098 | 112.4% | 0.1102% | 1.0% |  |
| 2021-10-08 | CCXI@2012-02-08 | CCXI | 0.00111 | 96.0% | 0.1068% | 1.0% |  |
| 2021-01-26 | VIR@2019-10-11 | VIR | -0.00136 | 74.3% | -0.1010% | -0.9% |  |
| 2013-09-25 | MAKO@2008-02-14 | MAKO | 0.00122 | 82.2% | 0.1005% | 0.9% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.04 | 0.05 | 0.14 |

## Trials

Trials in this window, every evaluation counted: **55,484**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
