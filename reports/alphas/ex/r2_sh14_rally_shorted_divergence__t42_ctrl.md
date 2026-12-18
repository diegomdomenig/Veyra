# r2_sh14_rally_shorted_divergence__t42_ctrl

SH14: a month-long rise with shorting rising into it reverses, one with shorting falling stands; raw = -up * T, up = max(RR_s / (sigma_63 sqrt s), 0) with RR_s the industry-relative (leave-one-out SIC2) log return over s sessions, T = SH4's trend of the daily FINRA logit short ratio q* (mean over the s sessions against the mean of the l sessions before, in units of their sd / sqrt s, clipped to +-5); 0 where RR_s <= 0; (s, l) = (21, 126) unless stated; FINRA files and bars through t-1; Control: -T alone at (s, l) = (42, 168), no price condition.

Family SH, catalogue idea SH14; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.99** |
| Sharpe, gross, unsmoothed | 0.99 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.90 / 0.90 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 1.17 / 1.17 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -5% / 11% / -3% |
| rank IC (1 session ahead), mean | 0.0011 |
| IC information ratio, annualised | 0.65 |
| IC t-stat (Newey-West, 10 lags) | 2.00 |
| years with positive IC | 60% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0011 / 2.00 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 3.33 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.90 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.40 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.18 |
| Sharpe, net, traded one session later | 0.41 |
| Sharpe, net of the cost model ($100M) | -0.07 |
| annual return, net of 5 bps | 0.51% |
| daily turnover | 3.1% |
| cost-model cost a year | 0.99% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.49% / 0.69% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 99% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.87.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.99 | 0.80 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.99 | 0.80 |
| residual Sharpe after momentum and reversal | 0.90 | 0.74 |
| Sharpe, gross, returns clipped at ±30% | 1.17 | 0.95 |
| rank IC x 100 | 0.11 | 0.13 |
| IC t-stat | 2.00 | 1.81 |
| P&L t-stat, gross, unsmoothed | 3.33 | 2.60 |
| Sharpe, gross, best-net half-life | 0.90 | 0.67 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.40 | 0.27 |
| best-net half-life | 60 | 60 |
| style R² | 0.09 | 0.18 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.99 | **0.90** | 0.02 | 0.02 | 0.01 |
| unsmoothed (h0) | 0.99 | 0.90 | 0.02 | 0.02 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.12 | -0.11 | 0.04 | -0.02 | 0.02 | 0.09 | 0.08 | -0.13 | -0.07 | 0.12 | -0.07 | -0.01 | -0.06 | -0.00 | 0.06 | 0.09 | 0.31 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.18 | 0.99 | -0.21% | 1.11% | 8.8% |
| 2 | 0.06 | 0.90 | 0.07% | 0.72% | 5.7% |
| 5 | 0.10 | 0.84 | 0.11% | 0.60% | 4.7% |
| 10 | 0.11 | 0.79 | 0.13% | 0.52% | 4.2% |
| 20 | 0.20 | 0.80 | 0.23% | 0.46% | 3.6% |
| 40 | 0.33 | 0.87 | 0.41% | 0.41% | 3.2% |
| 60 | 0.40 | 0.90 | 0.51% | 0.39% | 3.1% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.11 | 0.11 | 0.11 | 0.11 | 0.12 | 0.12 | 0.12 | 0.12 | 0.12 | 0.12 | 0.11 | 0.10 | 0.10 | 0.10 | 0.10 | 0.09 | 0.09 | 0.09 | 0.08 | 0.08 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.01 | 1.06 | -0.55 | 1.06 | -0.55 | 1.67 | 1.07 |
| 2013 | 0.38 | 1.59 | -0.05 | 1.59 | -0.05 | -0.86 | -1.48 |
| 2014 | 0.57 | 2.47 | 0.96 | 2.47 | 0.96 | 0.95 | 0.33 |
| 2015 | -0.08 | -0.53 | -1.83 | -0.53 | -1.83 | -1.14 | -1.75 |
| 2016 | 0.12 | 1.51 | 0.34 | 1.51 | 0.34 | 2.03 | 1.53 |
| 2017 | -0.19 | 0.92 | -0.45 | 0.92 | -0.45 | 1.63 | 1.06 |
| 2018 | 0.17 | 1.22 | -0.03 | 1.22 | -0.03 | 1.12 | 0.54 |
| 2019 | -0.00 | -0.18 | -1.29 | -0.18 | -1.29 | 0.93 | 0.37 |
| 2020 | 0.04 | 0.57 | -0.14 | 0.57 | -0.14 | 0.42 | 0.07 |
| 2021 | 0.12 | 1.97 | 0.96 | 1.97 | 0.96 | 2.20 | 1.78 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.99

- Top 1% of name-days: -5% of the gross P&L (11% of the absolute contributions); top 10 names: -3%.
- Returns clipped at ±30%: gross Sharpe 1.17 (return a year 1.32% against 1.14%).
- Against the market: long side 0.66% a year (Sharpe 1.03), short side 0.48% (Sharpe 0.77; positive = its names lagged the market); long share 58%. Raw: long 8.53%, short -7.38%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -6% | -0.07% | -0.10 | 0.32 |
| mid | 55% | 0.63% | 0.85 | 0.34 |
| high | 51% | 0.59% | 0.93 | 0.34 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| CLR@2007-05-15 | CLR | -0.044% | -3.8% | 2517 |
| ZGNX@2010-11-23 | ZGNX | -0.035% | -3.1% | 1574 |
| X@2004-01-02 | X | 0.029% | 2.6% | 2517 |
| IRBT@2005-11-09 | IRBT | -0.028% | -2.5% | 2517 |
| AVII@2004-01-02 | SRPT | -0.025% | -2.2% | 2328 |
| CYH@2004-01-02 | CYH | 0.024% | 2.1% | 1699 |
| ESPR@2013-06-26 | ESPR | -0.024% | -2.1% | 1762 |
| CMTL@2004-01-02 | CMTL | 0.023% | 2.0% | 2517 |
| CCXI@2012-02-08 | CCXI | 0.022% | 1.9% | 483 |
| HEES@2006-01-31 | HEES | 0.021% | 1.9% | 2412 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00105 | 193.5% | -0.2025% | -1.8% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00093 | 171.6% | -0.1593% | -1.4% |  |
| 2021-11-29 | KRYS@2017-09-20 | KRYS | -0.00109 | 121.7% | -0.1332% | -1.2% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | -0.00075 | 172.2% | -0.1297% | -1.1% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | -0.00087 | 145.0% | -0.1262% | -1.1% |  |
| 2016-08-08 | MFRM@2011-11-18 | MFRM | 0.00101 | 114.4% | 0.1160% | 1.0% |  |
| 2019-02-25 | ONCE@2015-01-30 | ONCE | -0.00090 | 120.1% | -0.1082% | -0.9% |  |
| 2019-08-05 | ALLK@2018-07-19 | ALLK | -0.00098 | 110.5% | -0.1081% | -0.9% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | 0.00082 | 130.0% | 0.1069% | 0.9% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | -0.00073 | 130.4% | -0.0956% | -0.8% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.09 | 0.17 | 0.25 |

## Trials

Trials in this window, every evaluation counted: **54,602**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
