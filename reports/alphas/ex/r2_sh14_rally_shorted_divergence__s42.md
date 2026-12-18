# r2_sh14_rally_shorted_divergence__s42

SH14: a month-long rise with shorting rising into it reverses, one with shorting falling stands; raw = -up * T, up = max(RR_s / (sigma_63 sqrt s), 0) with RR_s the industry-relative (leave-one-out SIC2) log return over s sessions, T = SH4's trend of the daily FINRA logit short ratio q* (mean over the s sessions against the mean of the l sessions before, in units of their sd / sqrt s, clipped to +-5); 0 where RR_s <= 0; (s, l) = (21, 126) unless stated; FINRA files and bars through t-1; (s, l) = (42, 168), return window 42 sessions (plateau between 21 and 63).

Family SH, catalogue idea SH14; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=2)** | **1.10** |
| Sharpe, gross, unsmoothed | 1.07 |
| Sharpe, gross, after momentum and reversal (h=2 / h0) | 1.03 / 0.98 |
| Sharpe, gross, returns clipped at ±30% (h=2 / h0) | 1.20 / 1.16 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 26% / 13% / -11% |
| rank IC (1 session ahead), mean | 0.0007 |
| IC information ratio, annualised | 0.43 |
| IC t-stat (Newey-West, 10 lags) | 1.37 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 48% |
| event IC (scored names only), mean / t-stat | 0.0008 / 1.12 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 3.52 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.96 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.36 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.38 |
| Sharpe, net, traded one session later | 0.36 |
| Sharpe, net of the cost model ($100M) | -0.15 |
| annual return, net of 5 bps | 0.42% |
| daily turnover | 3.5% |
| cost-model cost a year | 1.04% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.56% / 0.58% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 98% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.88.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.10 | 0.91 |
| best-gross half-life | 2 | 2 |
| Sharpe, gross, unsmoothed | 1.07 | 0.91 |
| residual Sharpe after momentum and reversal | 1.03 | 0.84 |
| Sharpe, gross, returns clipped at ±30% | 1.20 | 0.99 |
| rank IC x 100 | 0.07 | 0.07 |
| IC t-stat | 1.37 | 1.17 |
| P&L t-stat, gross, unsmoothed | 3.52 | 2.98 |
| Sharpe, gross, best-net half-life | 0.96 | 0.71 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.36 | 0.24 |
| best-net half-life | 60 | 60 |
| style R² | 0.09 | 0.20 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=2) | 1.10 | **1.03** | 0.02 | 0.01 | 0.01 |
| unsmoothed (h0) | 1.07 | 0.98 | 0.02 | 0.02 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.12 | -0.09 | 0.09 | 0.01 | -0.05 | 0.14 | 0.12 | -0.07 | -0.04 | 0.09 | -0.05 | -0.01 | -0.07 | 0.01 | 0.08 | 0.09 | 0.34 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.61 | 1.07 | -1.76% | 2.69% | 21.3% |
| 2 | -0.38 | 1.10 | -0.42% | 1.38% | 10.9% |
| 5 | -0.06 | 1.07 | -0.06% | 0.98% | 7.8% |
| 10 | 0.09 | 1.04 | 0.10% | 0.77% | 6.1% |
| 20 | 0.22 | 1.01 | 0.24% | 0.60% | 4.8% |
| 40 | 0.33 | 0.99 | 0.36% | 0.49% | 3.9% |
| 60 | 0.36 | 0.96 | 0.42% | 0.44% | 3.5% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.07 | 0.08 | 0.10 | 0.10 | 0.13 | 0.13 | 0.16 | 0.13 | 0.15 | 0.18 | 0.15 | 0.12 | 0.13 | 0.13 | 0.11 | 0.10 | 0.09 | 0.08 | 0.09 | 0.06 |

## By year

Sharpe gross / net at the best-gross half-life (h=2), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.03 | 0.78 | -1.09 | 0.80 | -2.75 | 1.72 | 0.94 |
| 2013 | 0.27 | 1.86 | 0.10 | 1.71 | -1.61 | -0.17 | -0.94 |
| 2014 | 0.21 | 1.59 | -0.35 | 1.63 | -1.82 | 0.94 | 0.20 |
| 2015 | -0.11 | 0.06 | -1.59 | 0.52 | -2.30 | -0.85 | -1.53 |
| 2016 | -0.15 | 0.46 | -1.07 | 0.21 | -2.58 | 1.79 | 1.14 |
| 2017 | -0.13 | 0.03 | -1.51 | 0.05 | -2.72 | 1.95 | 1.34 |
| 2018 | 0.36 | 3.44 | 1.82 | 3.94 | 1.06 | 2.42 | 1.77 |
| 2019 | -0.01 | 0.00 | -1.45 | -0.12 | -2.72 | 0.32 | -0.40 |
| 2020 | 0.08 | 1.19 | 0.19 | 0.79 | -1.03 | 0.32 | -0.10 |
| 2021 | 0.23 | 1.90 | 0.54 | 1.84 | -0.65 | 1.65 | 1.14 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=2), gross Sharpe 1.10

- Top 1% of name-days: 26% of the gross P&L (13% of the absolute contributions); top 10 names: -11%.
- Returns clipped at ±30%: gross Sharpe 1.20 (return a year 1.28% against 1.21%).
- Against the market: long side 0.25% a year (Sharpe 0.15), short side 0.96% (Sharpe 0.61; positive = its names lagged the market); long share 20%. Raw: long 8.11%, short -6.90%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 14% | 0.17% | 0.24 | 0.31 |
| mid | 49% | 0.59% | 0.85 | 0.34 |
| high | 37% | 0.44% | 0.71 | 0.35 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ZGNX@2010-11-23 | ZGNX | -0.040% | -3.3% | 1546 |
| CLR@2007-05-15 | CLR | -0.038% | -3.1% | 2517 |
| PRTA@2012-12-21 | PRTA | -0.036% | -3.0% | 1883 |
| NVAX@2004-01-02 | NVAX | 0.034% | 2.8% | 873 |
| X@2004-01-02 | X | 0.033% | 2.8% | 2517 |
| AMD@2004-01-02 | AMD | -0.032% | -2.6% | 1504 |
| LAD@2004-01-02 | LAD | -0.030% | -2.5% | 2517 |
| AVII@2004-01-02 | SRPT | -0.028% | -2.3% | 2300 |
| ITCI@2014-01-31 | ITCI | -0.028% | -2.3% | 1567 |
| FLGT@2016-09-29 | FLGT | 0.026% | 2.2% | 414 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00141 | 193.5% | -0.2732% | -2.3% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | -0.00087 | 172.2% | -0.1500% | -1.2% |  |
| 2019-02-25 | ONCE@2015-01-30 | ONCE | -0.00123 | 120.1% | -0.1481% | -1.2% |  |
| 2021-02-24 | GME@2004-01-02 | GME | -0.00122 | 103.9% | -0.1272% | -1.1% |  |
| 2021-01-27 | GME@2004-01-02 | GME | 0.00092 | 134.8% | 0.1243% | 1.0% |  |
| 2021-11-02 | CD@2004-01-02 | CAR | -0.00114 | 108.3% | -0.1234% | -1.0% |  |
| 2021-10-08 | CCXI@2012-02-08 | CCXI | 0.00122 | 96.0% | 0.1171% | 1.0% |  |
| 2013-07-15 | LEAP@2005-06-29 | LEAP | 0.00102 | 112.4% | 0.1149% | 1.0% |  |
| 2013-09-25 | MAKO@2008-02-14 | MAKO | 0.00128 | 82.2% | 0.1052% | 0.9% |  |
| 2021-01-26 | VIR@2019-10-11 | VIR | -0.00136 | 74.3% | -0.1008% | -0.8% |  |

### Book at the unsmoothed (h=0), gross Sharpe 1.07

- Top 1% of name-days: 41% of the gross P&L (13% of the absolute contributions); top 10 names: -8%.
- Returns clipped at ±30%: gross Sharpe 1.16 (return a year 1.23% against 1.17%).
- Against the market: long side 0.10% a year (Sharpe 0.06), short side 1.07% (Sharpe 0.64; positive = its names lagged the market); long share 8%. Raw: long 7.97%, short -6.79%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 14% | 0.16% | 0.23 | 0.31 |
| mid | 49% | 0.57% | 0.83 | 0.34 |
| high | 37% | 0.44% | 0.71 | 0.35 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ZGNX@2010-11-23 | ZGNX | -0.039% | -3.3% | 1546 |
| PRTA@2012-12-21 | PRTA | -0.037% | -3.1% | 1883 |
| CLR@2007-05-15 | CLR | -0.037% | -3.1% | 2517 |
| LAD@2004-01-02 | LAD | -0.032% | -2.7% | 2517 |
| AMD@2004-01-02 | AMD | -0.032% | -2.7% | 1504 |
| X@2004-01-02 | X | 0.031% | 2.6% | 2517 |
| HP@2004-01-02 | HP | 0.029% | 2.4% | 2517 |
| FLGT@2016-09-29 | FLGT | 0.028% | 2.4% | 414 |
| CRAY@2004-01-02 |  | -0.028% | -2.4% | 1630 |
| Z@2011-07-20 | Z | 0.027% | 2.3% | 2363 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00135 | 193.5% | -0.2611% | -2.2% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | -0.00101 | 172.2% | -0.1741% | -1.5% |  |
| 2019-02-25 | ONCE@2015-01-30 | ONCE | -0.00115 | 120.1% | -0.1385% | -1.2% |  |
| 2021-01-27 | GME@2004-01-02 | GME | 0.00099 | 134.8% | 0.1335% | 1.1% |  |
| 2021-02-24 | GME@2004-01-02 | GME | -0.00122 | 103.9% | -0.1266% | -1.1% |  |
| 2021-11-02 | CD@2004-01-02 | CAR | -0.00110 | 108.3% | -0.1193% | -1.0% |  |
| 2013-07-15 | LEAP@2005-06-29 | LEAP | 0.00104 | 112.4% | 0.1174% | 1.0% |  |
| 2021-10-08 | CCXI@2012-02-08 | CCXI | 0.00114 | 96.0% | 0.1097% | 0.9% |  |
| 2021-01-26 | VIR@2019-10-11 | VIR | -0.00133 | 74.3% | -0.0986% | -0.8% |  |
| 2013-09-25 | MAKO@2008-02-14 | MAKO | 0.00119 | 82.2% | 0.0978% | 0.8% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.04 | 0.04 | 0.13 |

## Trials

Trials in this window, every evaluation counted: **53,538**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
