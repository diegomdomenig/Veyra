# r2_sh14_rally_shorted_divergence__s63

SH14: a month-long rise with shorting rising into it reverses, one with shorting falling stands; raw = -up * T, up = max(RR_s / (sigma_63 sqrt s), 0) with RR_s the industry-relative (leave-one-out SIC2) log return over s sessions, T = SH4's trend of the daily FINRA logit short ratio q* (mean over the s sessions against the mean of the l sessions before, in units of their sd / sqrt s, clipped to +-5); 0 where RR_s <= 0; (s, l) = (21, 126) unless stated; FINRA files and bars through t-1; (s, l) = (63, 252), return window 63 sessions (catalogue variant).

Family SH, catalogue idea SH14; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=5)** | **0.91** |
| Sharpe, gross, unsmoothed | 0.88 |
| Sharpe, gross, after momentum and reversal (h=5 / h0) | 0.81 / 0.75 |
| Sharpe, gross, returns clipped at ±30% (h=5 / h0) | 0.89 / 0.91 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 20% / 13% / -10% |
| rank IC (1 session ahead), mean | 0.0005 |
| IC information ratio, annualised | 0.33 |
| IC t-stat (Newey-West, 10 lags) | 1.10 |
| years with positive IC | 70% |
| share of names scored exactly 0 (sparse above 50%) | 48% |
| event IC (scored names only), mean / t-stat | 0.0006 / 0.83 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.93 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.81 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.26 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.03 |
| Sharpe, net, traded one session later | 0.24 |
| Sharpe, net of the cost model ($100M) | -0.16 |
| annual return, net of 5 bps | 0.30% |
| daily turnover | 3.0% |
| cost-model cost a year | 0.87% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.45% / 0.51% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 98% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.81.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.91 | 0.74 |
| best-gross half-life | 5 | 5 |
| Sharpe, gross, unsmoothed | 0.88 | 0.70 |
| residual Sharpe after momentum and reversal | 0.81 | 0.68 |
| Sharpe, gross, returns clipped at ±30% | 0.89 | 0.73 |
| rank IC x 100 | 0.05 | 0.06 |
| IC t-stat | 1.10 | 1.01 |
| P&L t-stat, gross, unsmoothed | 2.93 | 2.34 |
| Sharpe, gross, best-net half-life | 0.81 | 0.70 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.26 | 0.15 |
| best-net half-life | 60 | 20 |
| style R² | 0.10 | 0.18 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=5) | 0.91 | **0.81** | 0.03 | 0.02 | 0.02 |
| unsmoothed (h0) | 0.88 | 0.75 | 0.03 | 0.04 | 0.03 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.03 | 0.01 | 0.10 | -0.01 | -0.03 | 0.22 | 0.09 | -0.11 | -0.05 | 0.06 | -0.05 | 0.00 | -0.05 | 0.03 | 0.09 | 0.10 | 0.13 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.30 | 0.88 | -1.43% | 2.13% | 16.9% |
| 2 | -0.33 | 0.89 | -0.36% | 1.09% | 8.7% |
| 5 | -0.03 | 0.91 | -0.04% | 0.78% | 6.2% |
| 10 | 0.11 | 0.90 | 0.12% | 0.62% | 4.9% |
| 20 | 0.22 | 0.89 | 0.24% | 0.50% | 4.0% |
| 40 | 0.25 | 0.84 | 0.28% | 0.41% | 3.3% |
| 60 | 0.26 | 0.81 | 0.30% | 0.38% | 3.0% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.05 | 0.06 | 0.07 | 0.04 | 0.06 | 0.05 | 0.02 | 0.04 | 0.03 | 0.03 | 0.03 | 0.05 | 0.06 | 0.05 | 0.04 | 0.04 | 0.02 | 0.02 | 0.04 | 0.03 |

## By year

Sharpe gross / net at the best-gross half-life (h=5), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.05 | 1.13 | -0.06 | 1.06 | -1.77 | 1.00 | 0.34 |
| 2013 | -0.07 | -1.19 | -2.36 | -0.60 | -3.46 | -1.38 | -2.10 |
| 2014 | 0.08 | 0.89 | -0.34 | 0.95 | -1.82 | 0.92 | 0.25 |
| 2015 | -0.07 | -0.82 | -1.89 | 0.17 | -2.32 | -1.52 | -2.18 |
| 2016 | 0.08 | 2.06 | 1.01 | 2.13 | -0.27 | 2.29 | 1.64 |
| 2017 | 0.00 | 1.92 | 0.90 | 1.02 | -1.51 | 3.22 | 2.69 |
| 2018 | 0.26 | 2.70 | 1.69 | 2.91 | 0.60 | 1.32 | 0.76 |
| 2019 | -0.17 | 0.40 | -0.67 | -0.20 | -2.51 | 0.54 | -0.10 |
| 2020 | 0.21 | 0.31 | -0.29 | 0.28 | -1.07 | 0.14 | -0.22 |
| 2021 | 0.18 | 2.05 | 1.20 | 1.65 | -0.36 | 1.65 | 1.14 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=5), gross Sharpe 0.91

- Top 1% of name-days: 20% of the gross P&L (13% of the absolute contributions); top 10 names: -10%.
- Returns clipped at ±30%: gross Sharpe 0.89 (return a year 0.95% against 1.00%).
- Against the market: long side 0.31% a year (Sharpe 0.20), short side 0.71% (Sharpe 0.44; positive = its names lagged the market); long share 30%. Raw: long 8.16%, short -7.16%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -12% | -0.12% | -0.18 | 0.30 |
| mid | 78% | 0.78% | 1.09 | 0.34 |
| high | 34% | 0.34% | 0.53 | 0.36 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | 0.049% | 4.9% | 2201 |
| IMMU@2004-01-02 |  | 0.038% | 3.8% | 884 |
| CLR@2007-05-15 | CLR | -0.037% | -3.7% | 2517 |
| APA@2004-01-02 | APA | -0.032% | -3.2% | 2496 |
| ESPR@2013-06-26 | ESPR | -0.032% | -3.2% | 1720 |
| CCw@2015-06-19 | CC | 0.031% | 3.1% | 1343 |
| SQ@2015-11-19 | SQ | -0.028% | -2.8% | 1237 |
| MSTR@2004-01-02 | MSTR | -0.028% | -2.8% | 2517 |
| AVII@2004-01-02 | SRPT | -0.027% | -2.7% | 2286 |
| ENPH@2012-03-30 | ENPH | -0.027% | -2.7% | 863 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00107 | 193.5% | -0.2076% | -2.1% |  |
| 2020-09-14 | IMMU@2004-01-02 | IMMU | 0.00147 | 98.0% | 0.1440% | 1.4% |  |
| 2021-01-27 | GME@2004-01-02 | GME | 0.00098 | 134.8% | 0.1327% | 1.3% |  |
| 2019-02-25 | ONCE@2015-01-30 | ONCE | 0.00105 | 120.1% | 0.1256% | 1.3% |  |
| 2021-11-02 | CD@2004-01-02 | CAR | -0.00114 | 108.3% | -0.1235% | -1.2% |  |
| 2013-09-25 | MAKO@2008-02-14 | MAKO | 0.00145 | 82.2% | 0.1194% | 1.2% |  |
| 2021-10-08 | CCXI@2012-02-08 | CCXI | 0.00122 | 96.0% | 0.1173% | 1.2% |  |
| 2014-03-21 | ECYT@2011-02-04 | ECYT | -0.00120 | 92.4% | -0.1111% | -1.1% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | 0.00106 | 95.2% | 0.1012% | 1.0% |  |
| 2013-07-15 | LEAP@2005-06-29 | LEAP | -0.00089 | 112.4% | -0.1003% | -1.0% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.88

- Top 1% of name-days: 30% of the gross P&L (12% of the absolute contributions); top 10 names: -13%.
- Returns clipped at ±30%: gross Sharpe 0.91 (return a year 0.96% against 0.96%).
- Against the market: long side 0.14% a year (Sharpe 0.08), short side 0.84% (Sharpe 0.48; positive = its names lagged the market); long share 14%. Raw: long 7.99%, short -7.03%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -8% | -0.07% | -0.11 | 0.31 |
| mid | 67% | 0.65% | 0.93 | 0.34 |
| high | 40% | 0.39% | 0.61 | 0.36 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | 0.042% | 4.4% | 2201 |
| AVII@2004-01-02 | SRPT | -0.040% | -4.2% | 2286 |
| ESPR@2013-06-26 | ESPR | -0.038% | -4.0% | 1720 |
| IMMU@2004-01-02 |  | 0.033% | 3.4% | 884 |
| APA@2004-01-02 | APA | -0.031% | -3.3% | 2496 |
| CLR@2007-05-15 | CLR | -0.031% | -3.2% | 2517 |
| ENPH@2012-03-30 | ENPH | -0.028% | -3.0% | 863 |
| MSTR@2004-01-02 | MSTR | -0.028% | -2.9% | 2517 |
| LAD@2004-01-02 | LAD | -0.028% | -2.9% | 2517 |
| AMKR@2004-01-02 | AMKR | 0.027% | 2.8% | 1763 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00130 | 193.5% | -0.2523% | -2.6% |  |
| 2020-09-14 | IMMU@2004-01-02 | IMMU | 0.00136 | 98.0% | 0.1333% | 1.4% |  |
| 2021-01-27 | GME@2004-01-02 | GME | 0.00097 | 134.8% | 0.1307% | 1.4% |  |
| 2021-11-02 | CD@2004-01-02 | CAR | -0.00117 | 108.3% | -0.1264% | -1.3% |  |
| 2019-02-25 | ONCE@2015-01-30 | ONCE | 0.00097 | 120.1% | 0.1162% | 1.2% |  |
| 2013-07-15 | LEAP@2005-06-29 | LEAP | -0.00096 | 112.4% | -0.1077% | -1.1% |  |
| 2014-03-21 | ECYT@2011-02-04 | ECYT | -0.00116 | 92.4% | -0.1074% | -1.1% |  |
| 2018-02-14 | FOSL@2004-01-02 | FOSL | -0.00120 | 87.7% | -0.1050% | -1.1% |  |
| 2013-09-25 | MAKO@2008-02-14 | MAKO | 0.00127 | 82.2% | 0.1041% | 1.1% |  |
| 2021-10-08 | CCXI@2012-02-08 | CCXI | 0.00101 | 96.0% | 0.0973% | 1.0% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.03 | 0.04 | 0.11 |

## Trials

Trials in this window, every evaluation counted: **52,110**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
