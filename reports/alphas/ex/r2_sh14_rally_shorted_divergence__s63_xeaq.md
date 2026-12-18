# r2_sh14_rally_shorted_divergence__s63_xeaq

SH14: a month-long rise with shorting rising into it reverses, one with shorting falling stands; raw = -up * T, up = max(RR_s / (sigma_63 sqrt s), 0) with RR_s the industry-relative (leave-one-out SIC2) log return over s sessions, T = SH4's trend of the daily FINRA logit short ratio q* (mean over the s sessions against the mean of the l sessions before, in units of their sd / sqrt s, clipped to +-5); 0 where RR_s <= 0; (s, l) = (21, 126) unless stated; FINRA files and bars through t-1; (63, 252), T from q* without the earnings-reaction days (rows a .. a+4 of every release blanked; XS19).

Family SH, catalogue idea SH14; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.99** |
| Sharpe, gross, unsmoothed | 0.99 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.87 / 0.87 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 1.02 / 1.02 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 25% / 12% / -10% |
| rank IC (1 session ahead), mean | 0.0007 |
| IC information ratio, annualised | 0.44 |
| IC t-stat (Newey-West, 10 lags) | 1.45 |
| years with positive IC | 70% |
| share of names scored exactly 0 (sparse above 50%) | 48% |
| event IC (scored names only), mean / t-stat | 0.0008 / 1.15 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 3.30 |
| best-net smoothing half-life (sessions) | 40 |
| Sharpe, gross, best-net half-life | 0.81 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.22 |
| Sharpe, net of 5 bps/side, best-gross half-life | -1.22 |
| Sharpe, net, traded one session later | 0.20 |
| Sharpe, net of the cost model ($100M) | -0.23 |
| annual return, net of 5 bps | 0.25% |
| daily turnover | 3.3% |
| cost-model cost a year | 0.93% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.37% / 0.57% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 97% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.85.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.99 | 0.74 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.99 | 0.74 |
| residual Sharpe after momentum and reversal | 0.87 | 0.67 |
| Sharpe, gross, returns clipped at ±30% | 1.02 | 0.77 |
| rank IC x 100 | 0.07 | 0.07 |
| IC t-stat | 1.45 | 1.28 |
| P&L t-stat, gross, unsmoothed | 3.30 | 2.47 |
| Sharpe, gross, best-net half-life | 0.81 | 0.69 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.22 | 0.14 |
| best-net half-life | 40 | 20 |
| style R² | 0.10 | 0.17 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.99 | **0.87** | 0.02 | 0.03 | 0.02 |
| unsmoothed (h0) | 0.99 | 0.87 | 0.02 | 0.03 | 0.02 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.06 | -0.01 | 0.10 | -0.01 | -0.02 | 0.21 | 0.08 | -0.11 | -0.05 | 0.06 | -0.04 | 0.01 | -0.05 | 0.03 | 0.09 | 0.10 | 0.11 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.22 | 0.99 | -1.32% | 2.14% | 17.0% |
| 2 | -0.31 | 0.92 | -0.34% | 1.10% | 8.7% |
| 5 | -0.03 | 0.91 | -0.03% | 0.79% | 6.3% |
| 10 | 0.12 | 0.91 | 0.13% | 0.62% | 5.0% |
| 20 | 0.21 | 0.89 | 0.24% | 0.50% | 4.0% |
| 40 | 0.22 | 0.81 | 0.25% | 0.41% | 3.3% |
| 60 | 0.22 | 0.76 | 0.26% | 0.38% | 3.0% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.07 | 0.07 | 0.05 | 0.04 | 0.06 | 0.04 | 0.03 | 0.04 | 0.01 | 0.02 | 0.03 | 0.02 | 0.03 | 0.03 | 0.03 | 0.04 | 0.02 | 0.02 | 0.03 | 0.04 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=40).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.10 | 1.50 | -1.30 | 1.50 | -1.30 | 1.21 | 0.48 |
| 2013 | -0.09 | -0.60 | -3.49 | -0.60 | -3.49 | -1.71 | -2.44 |
| 2014 | 0.14 | 1.23 | -1.52 | 1.23 | -1.52 | 0.92 | 0.20 |
| 2015 | -0.03 | 0.19 | -2.28 | 0.19 | -2.28 | -1.51 | -2.21 |
| 2016 | 0.01 | 1.79 | -0.71 | 1.79 | -0.71 | 2.17 | 1.46 |
| 2017 | 0.04 | 1.21 | -1.30 | 1.21 | -1.30 | 3.24 | 2.64 |
| 2018 | 0.25 | 2.87 | 0.58 | 2.87 | 0.58 | 1.26 | 0.64 |
| 2019 | -0.12 | 0.19 | -2.15 | 0.19 | -2.15 | 0.91 | 0.21 |
| 2020 | 0.21 | 0.35 | -1.03 | 0.35 | -1.03 | 0.03 | -0.36 |
| 2021 | 0.20 | 1.82 | -0.24 | 1.82 | -0.24 | 2.01 | 1.46 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.99

- Top 1% of name-days: 25% of the gross P&L (12% of the absolute contributions); top 10 names: -10%.
- Returns clipped at ±30%: gross Sharpe 1.02 (return a year 1.07% against 1.07%).
- Against the market: long side 0.18% a year (Sharpe 0.11), short side 0.90% (Sharpe 0.52; positive = its names lagged the market); long share 17%. Raw: long 8.04%, short -6.97%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -2% | -0.02% | -0.03 | 0.31 |
| mid | 60% | 0.64% | 0.91 | 0.34 |
| high | 42% | 0.45% | 0.71 | 0.36 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | 0.043% | 4.0% | 2201 |
| ESPR@2013-06-26 | ESPR | -0.034% | -3.1% | 1720 |
| IMMU@2004-01-02 |  | 0.033% | 3.1% | 884 |
| AVII@2004-01-02 | SRPT | -0.033% | -3.1% | 2286 |
| CLR@2007-05-15 | CLR | -0.032% | -3.0% | 2517 |
| APA@2004-01-02 | APA | -0.031% | -2.9% | 2496 |
| AMKR@2004-01-02 | AMKR | 0.030% | 2.8% | 1763 |
| ENPH@2012-03-30 | ENPH | -0.029% | -2.7% | 863 |
| IRBT@2005-11-09 | IRBT | -0.028% | -2.6% | 2517 |
| MSTR@2004-01-02 | MSTR | -0.028% | -2.6% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00131 | 193.5% | -0.2538% | -2.4% |  |
| 2020-09-14 | IMMU@2004-01-02 | IMMU | 0.00135 | 98.0% | 0.1320% | 1.2% |  |
| 2021-01-27 | GME@2004-01-02 | GME | 0.00095 | 134.8% | 0.1286% | 1.2% |  |
| 2021-11-02 | CD@2004-01-02 | CAR | -0.00116 | 108.3% | -0.1261% | -1.2% |  |
| 2019-02-25 | ONCE@2015-01-30 | ONCE | 0.00101 | 120.1% | 0.1210% | 1.1% |  |
| 2013-07-15 | LEAP@2005-06-29 | LEAP | -0.00099 | 112.4% | -0.1107% | -1.0% |  |
| 2014-03-21 | ECYT@2011-02-04 | ECYT | -0.00117 | 92.4% | -0.1081% | -1.0% |  |
| 2018-02-14 | FOSL@2004-01-02 | FOSL | -0.00120 | 87.7% | -0.1052% | -1.0% |  |
| 2013-09-25 | MAKO@2008-02-14 | MAKO | 0.00128 | 82.2% | 0.1048% | 1.0% |  |
| 2021-10-08 | CCXI@2012-02-08 | CCXI | 0.00101 | 96.0% | 0.0970% | 0.9% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.03 | 0.06 | 0.13 |

## Trials

Trials in this window, every evaluation counted: **53,874**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
