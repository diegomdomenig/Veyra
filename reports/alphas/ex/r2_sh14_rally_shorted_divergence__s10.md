# r2_sh14_rally_shorted_divergence__s10

SH14: a month-long rise with shorting rising into it reverses, one with shorting falling stands; raw = -up * T, up = max(RR_s / (sigma_63 sqrt s), 0) with RR_s the industry-relative (leave-one-out SIC2) log return over s sessions, T = SH4's trend of the daily FINRA logit short ratio q* (mean over the s sessions against the mean of the l sessions before, in units of their sd / sqrt s, clipped to +-5); 0 where RR_s <= 0; (s, l) = (21, 126) unless stated; FINRA files and bars through t-1; (s, l) = (10, 63), return window 10 sessions (catalogue variant).

Family SH, catalogue idea SH14; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.77** |
| Sharpe, gross, unsmoothed | 0.77 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.63 / 0.63 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.81 / 0.81 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 41% / 13% / 15% |
| rank IC (1 session ahead), mean | 0.0003 |
| IC information ratio, annualised | 0.19 |
| IC t-stat (Newey-West, 10 lags) | 0.59 |
| years with positive IC | 30% |
| share of names scored exactly 0 (sparse above 50%) | 49% |
| event IC (scored names only), mean / t-stat | -0.0008 / -1.21 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.34 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.37 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.47 |
| Sharpe, net of 5 bps/side, best-gross half-life | -4.77 |
| Sharpe, net, traded one session later | -0.57 |
| Sharpe, net of the cost model ($100M) | -1.48 |
| annual return, net of 5 bps | -0.60% |
| daily turnover | 6.6% |
| cost-model cost a year | 2.12% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.23% / 0.27% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 99% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.87.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.77 | 0.67 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.77 | 0.67 |
| residual Sharpe after momentum and reversal | 0.63 | 0.53 |
| Sharpe, gross, returns clipped at ±30% | 0.81 | 0.69 |
| rank IC x 100 | 0.03 | 0.03 |
| IC t-stat | 0.59 | 0.58 |
| P&L t-stat, gross, unsmoothed | 2.34 | 2.05 |
| Sharpe, gross, best-net half-life | 0.37 | 0.28 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.47 | -0.40 |
| best-net half-life | 60 | 60 |
| style R² | 0.12 | 0.21 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.77 | **0.63** | 0.01 | 0.05 | 0.03 |
| unsmoothed (h0) | 0.77 | 0.63 | 0.01 | 0.05 | 0.03 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.18 | -0.16 | 0.00 | 0.00 | 0.00 | 0.08 | -0.08 | -0.10 | -0.18 | 0.13 | 0.05 | 0.04 | -0.00 | 0.03 | -0.02 | 0.12 | -0.48 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -4.77 | 0.77 | -5.25% | 5.84% | 46.3% |
| 2 | -2.36 | 0.62 | -2.65% | 3.09% | 24.5% |
| 5 | -1.65 | 0.49 | -1.83% | 2.13% | 16.9% |
| 10 | -1.17 | 0.47 | -1.30% | 1.57% | 12.4% |
| 20 | -0.87 | 0.39 | -0.99% | 1.18% | 9.3% |
| 40 | -0.60 | 0.38 | -0.72% | 0.93% | 7.4% |
| 60 | -0.47 | 0.37 | -0.60% | 0.83% | 6.6% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.03 | 0.01 | -0.01 | -0.07 | -0.05 | -0.01 | 0.03 | 0.03 | 0.02 | 0.07 | 0.07 | 0.04 | 0.09 | 0.14 | 0.11 | 0.13 | 0.11 | 0.10 | 0.12 | 0.10 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.09 | 0.35 | -6.30 | 0.35 | -6.30 | 0.64 | -0.35 |
| 2013 | 0.05 | 0.11 | -7.48 | 0.11 | -7.48 | 0.15 | -0.87 |
| 2014 | 0.56 | 3.14 | -3.43 | 3.14 | -3.43 | 1.26 | 0.27 |
| 2015 | 0.25 | 1.96 | -3.93 | 1.96 | -3.93 | -0.28 | -1.13 |
| 2016 | -0.13 | 0.07 | -5.27 | 0.07 | -5.27 | 1.00 | 0.12 |
| 2017 | -0.11 | 1.33 | -5.15 | 1.33 | -5.15 | 0.51 | -0.45 |
| 2018 | -0.02 | 0.23 | -5.60 | 0.23 | -5.60 | 0.79 | -0.14 |
| 2019 | -0.08 | -1.16 | -6.93 | -1.16 | -6.93 | -0.46 | -1.40 |
| 2020 | -0.04 | 1.30 | -2.59 | 1.30 | -2.59 | -0.33 | -0.95 |
| 2021 | -0.09 | 0.47 | -4.11 | 0.47 | -4.11 | 0.82 | 0.16 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.77

- Top 1% of name-days: 41% of the gross P&L (13% of the absolute contributions); top 10 names: 15%.
- Returns clipped at ±30%: gross Sharpe 0.81 (return a year 0.86% against 0.84%).
- Against the market: long side -0.13% a year (Sharpe -0.08), short side 0.98% (Sharpe 0.58; positive = its names lagged the market); long share -16%. Raw: long 7.74%, short -6.90%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 19% | 0.16% | 0.22 | 0.32 |
| mid | 49% | 0.42% | 0.60 | 0.34 |
| high | 32% | 0.27% | 0.45 | 0.34 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| NVAX@2004-01-02 | NVAX | 0.038% | 4.5% | 957 |
| SEAS@2013-04-19 | SEAS | 0.030% | 3.5% | 1925 |
| STRP@2013-08-01 |  | 0.029% | 3.5% | 558 |
| YELL@2004-01-02 | YRCW | -0.026% | -3.1% | 1379 |
| MED@2004-01-02 | MED | 0.026% | 3.1% | 2517 |
| WLK@2004-08-11 | WLK | 0.026% | 3.1% | 2517 |
| SFIX@2017-11-17 | SFIX | -0.024% | -2.9% | 789 |
| PZZA@2004-01-02 | PZZA | -0.024% | -2.9% | 2517 |
| SA@2004-04-20 | SA | 0.024% | 2.9% | 2385 |
| WATT@2014-03-28 | WATT | 0.024% | 2.9% | 662 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00142 | 193.5% | -0.2742% | -3.3% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00082 | 230.9% | -0.1897% | -2.3% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | 0.00090 | 170.8% | 0.1543% | 1.8% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | 0.00091 | 168.1% | 0.1537% | 1.8% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | -0.00117 | 130.0% | -0.1516% | -1.8% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | -0.00135 | 95.2% | -0.1290% | -1.5% |  |
| 2013-07-15 | LEAP@2005-06-29 | LEAP | 0.00111 | 112.4% | 0.1246% | 1.5% |  |
| 2020-12-14 | ARVN@2018-09-27 | ARVN | 0.00119 | 95.1% | 0.1131% | 1.3% |  |
| 2021-10-08 | CCXI@2012-02-08 | CCXI | -0.00116 | 96.0% | -0.1116% | -1.3% |  |
| 2021-12-22 | ALLK@2018-07-19 | ALLK | 0.00124 | -89.9% | -0.1112% | -1.3% | yes |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.01 | -0.00 | 0.07 |

## Trials

Trials in this window, every evaluation counted: **52,040**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
