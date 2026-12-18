# r2_sh14_rally_shorted_divergence__t_ctrl

SH14: a month-long rise with shorting rising into it reverses, one with shorting falling stands; raw = -up * T, up = max(RR_s / (sigma_63 sqrt s), 0) with RR_s the industry-relative (leave-one-out SIC2) log return over s sessions, T = SH4's trend of the daily FINRA logit short ratio q* (mean over the s sessions against the mean of the l sessions before, in units of their sd / sqrt s, clipped to +-5); 0 where RR_s <= 0; (s, l) = (21, 126) unless stated; FINRA files and bars through t-1; Control: -T alone ((21, 126), SH4's form: rising shorting with no price condition).

Family SH, catalogue idea SH14; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.90** |
| Sharpe, gross, unsmoothed | 0.58 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.81 / 0.46 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 1.05 / 0.80 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 14% / 14% / -8% |
| rank IC (1 session ahead), mean | 0.0002 |
| IC information ratio, annualised | 0.10 |
| IC t-stat (Newey-West, 10 lags) | 0.32 |
| years with positive IC | 20% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0002 / 0.32 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.82 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.90 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.35 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.35 |
| Sharpe, net, traded one session later | 0.36 |
| Sharpe, net of the cost model ($100M) | -0.21 |
| annual return, net of 5 bps | 0.48% |
| daily turnover | 3.9% |
| cost-model cost a year | 1.26% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.68% / 0.56% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 99% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.90.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.90 | 0.68 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | 0.58 | 0.45 |
| residual Sharpe after momentum and reversal | 0.81 | 0.62 |
| Sharpe, gross, returns clipped at ±30% | 1.05 | 0.79 |
| rank IC x 100 | 0.02 | 0.02 |
| IC t-stat | 0.32 | 0.27 |
| P&L t-stat, gross, unsmoothed | 1.82 | 1.41 |
| Sharpe, gross, best-net half-life | 0.90 | 0.68 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.35 | 0.22 |
| best-net half-life | 60 | 60 |
| style R² | 0.11 | 0.19 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.90 | **0.81** | 0.03 | 0.03 | 0.02 |
| unsmoothed (h0) | 0.58 | 0.46 | 0.02 | 0.04 | 0.02 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.17 | -0.18 | -0.00 | -0.01 | 0.02 | 0.06 | 0.06 | -0.12 | -0.07 | 0.15 | -0.05 | -0.02 | -0.04 | -0.02 | 0.04 | 0.11 | 0.27 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.20 | 0.58 | -1.34% | 1.75% | 13.9% |
| 2 | -0.67 | 0.53 | -0.75% | 1.10% | 8.7% |
| 5 | -0.38 | 0.61 | -0.44% | 0.89% | 7.1% |
| 10 | -0.18 | 0.67 | -0.21% | 0.74% | 5.9% |
| 20 | 0.02 | 0.74 | 0.03% | 0.61% | 4.9% |
| 40 | 0.23 | 0.83 | 0.29% | 0.53% | 4.2% |
| 60 | 0.35 | 0.90 | 0.48% | 0.49% | 3.9% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.02 | 0.01 | 0.01 | 0.01 | 0.04 | 0.06 | 0.07 | 0.07 | 0.08 | 0.09 | 0.10 | 0.11 | 0.12 | 0.12 | 0.13 | 0.13 | 0.14 | 0.14 | 0.15 | 0.14 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.04 | 2.12 | 1.46 | 1.76 | -0.41 | 2.12 | 1.46 |
| 2013 | 0.41 | -0.26 | -0.98 | 1.59 | -0.91 | -0.26 | -0.98 |
| 2014 | 0.73 | 1.08 | 0.51 | 3.53 | 1.51 | 1.08 | 0.51 |
| 2015 | -0.03 | -0.99 | -1.61 | -0.14 | -2.11 | -0.99 | -1.61 |
| 2016 | -0.22 | 1.88 | 1.30 | -0.31 | -2.12 | 1.88 | 1.30 |
| 2017 | -0.14 | 1.29 | 0.65 | 1.07 | -1.01 | 1.29 | 0.65 |
| 2018 | -0.18 | 1.09 | 0.45 | -0.32 | -2.14 | 1.09 | 0.45 |
| 2019 | -0.10 | 0.85 | 0.25 | -0.81 | -2.52 | 0.85 | 0.25 |
| 2020 | -0.15 | 0.15 | -0.23 | 0.26 | -0.92 | 0.15 | -0.23 |
| 2021 | -0.10 | 2.14 | 1.68 | 0.01 | -1.46 | 2.14 | 1.68 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.90

- Top 1% of name-days: 14% of the gross P&L (14% of the absolute contributions); top 10 names: -8%.
- Returns clipped at ±30%: gross Sharpe 1.05 (return a year 1.35% against 1.22%).
- Against the market: long side 0.68% a year (Sharpe 0.76), short side 0.56% (Sharpe 0.67; positive = its names lagged the market); long share 55%. Raw: long 8.53%, short -7.31%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -2% | -0.03% | -0.03 | 0.33 |
| mid | 61% | 0.75% | 0.84 | 0.34 |
| high | 41% | 0.50% | 0.71 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ICPT@2012-10-11 | ICPT | -0.061% | -5.0% | 2014 |
| CLR@2007-05-15 | CLR | -0.039% | -3.2% | 2517 |
| YELL@2004-01-02 | YRCW | 0.039% | 3.2% | 1386 |
| X@2004-01-02 | X | 0.037% | 3.0% | 2517 |
| SGRY@2015-10-01 | SGRY | -0.037% | -3.0% | 464 |
| IMMU@2004-01-02 |  | 0.035% | 2.9% | 926 |
| ALLK@2018-07-19 | ALLK | -0.034% | -2.8% | 610 |
| ESPR@2013-06-26 | ESPR | -0.033% | -2.7% | 1762 |
| CCXI@2012-02-08 | CCXI | 0.031% | 2.6% | 483 |
| IPOA@2017-09-29 | SPCE | -0.030% | -2.4% | 545 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00219 | 281.1% | -0.6148% | -5.0% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00188 | 199.7% | 0.3763% | 3.1% |  |
| 2012-01-09 | INHX@2004-06-04 | INHX | -0.00206 | 140.1% | -0.2884% | -2.4% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | -0.00193 | 145.0% | -0.2803% | -2.3% |  |
| 2015-09-16 | ITCI@2014-01-31 | ITCI | 0.00305 | 86.9% | 0.2646% | 2.2% |  |
| 2019-08-05 | ALLK@2018-07-19 | ALLK | -0.00217 | 110.5% | -0.2397% | -2.0% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00091 | 230.9% | 0.2098% | 1.7% |  |
| 2021-09-22 | MRIN@2013-03-22 | MRIN | -0.00319 | 61.9% | -0.1975% | -1.6% |  |
| 2021-01-26 | VIR@2019-10-11 | VIR | -0.00240 | 74.3% | -0.1783% | -1.5% |  |
| 2019-06-05 | IFRX@2017-11-08 | IFRX | -0.00186 | -91.8% | 0.1708% | 1.4% | yes |

### Book at the unsmoothed (h=0), gross Sharpe 0.58

- Top 1% of name-days: 27% of the gross P&L (11% of the absolute contributions); top 10 names: 7%.
- Returns clipped at ±30%: gross Sharpe 0.80 (return a year 0.87% against 0.65%).
- Against the market: long side 0.60% a year (Sharpe 0.99), short side 0.06% (Sharpe 0.09; positive = its names lagged the market); long share 91%. Raw: long 8.47%, short -7.82%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -35% | -0.23% | -0.31 | 0.33 |
| mid | 79% | 0.52% | 0.73 | 0.34 |
| high | 56% | 0.36% | 0.59 | 0.34 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| CLR@2007-05-15 | CLR | -0.034% | -5.3% | 2517 |
| AGIO@2013-07-24 | AGIO | 0.029% | 4.4% | 1868 |
| OSTK@2004-01-02 | OSTK | 0.025% | 3.9% | 2181 |
| APYw@2018-04-27 |  | 0.025% | 3.8% | 284 |
| HEES@2006-01-31 | HEES | 0.025% | 3.8% | 2412 |
| PII@2004-01-02 | PII | 0.023% | 3.5% | 2517 |
| TCBI@2004-01-02 | TCBI | -0.023% | -3.5% | 2517 |
| INSM@2004-01-02 | INSM | -0.023% | -3.5% | 2055 |
| APA@2004-01-02 | APA | -0.022% | -3.4% | 2496 |
| RRGB@2004-01-02 | RRGB | 0.022% | 3.4% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00081 | 281.1% | -0.2279% | -3.5% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00114 | 193.5% | -0.2205% | -3.4% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00058 | 295.4% | -0.1713% | -2.6% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | -0.00109 | 146.0% | -0.1597% | -2.5% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00089 | 171.6% | -0.1523% | -2.3% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | 0.00086 | 170.8% | 0.1463% | 2.2% |  |
| 2016-08-08 | MFRM@2011-11-18 | MFRM | 0.00106 | 114.4% | 0.1208% | 1.9% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00060 | 199.7% | 0.1201% | 1.8% |  |
| 2019-02-25 | ONCE@2015-01-30 | ONCE | -0.00100 | 120.1% | -0.1199% | -1.8% |  |
| 2021-11-29 | KRYS@2017-09-20 | KRYS | -0.00089 | 121.7% | -0.1084% | -1.7% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.21 | 0.11 | 0.16 |

## Trials

Trials in this window, every evaluation counted: **52,348**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
