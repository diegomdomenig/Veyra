# r2_sh12_supplied_rally_reversal__rank

SH12: a rise that short sellers leaned against reverses; raw = -up * A, up = max(RR_w / (sigma_63 sqrt w), 0) with RR_w the industry-relative (leave-one-out SIC2) log return over w sessions, A = mean over the same w sessions of the abnormal FINRA short ratio a = Z_63(q*) (q* = logit SV/TV minus its daily median, against the stock's previous 63 sessions); 0 where RR_w <= 0; FINRA files and bars through t-1; w = 3, rank transform in place of z.

Family SH, catalogue idea SH12; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.99** |
| Sharpe, gross, unsmoothed | 0.99 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.89 / 0.89 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 1.06 / 1.06 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 29% / 13% / -0% |
| rank IC (1 session ahead), mean | 0.0010 |
| IC information ratio, annualised | 0.60 |
| IC t-stat (Newey-West, 10 lags) | 1.84 |
| years with positive IC | 70% |
| share of names scored exactly 0 (sparse above 50%) | 50% |
| event IC (scored names only), mean / t-stat | -0.0003 / -0.45 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 3.03 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.15 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.76 |
| Sharpe, net of 5 bps/side, best-gross half-life | -8.81 |
| Sharpe, net, traded one session later | -0.85 |
| Sharpe, net of the cost model ($100M) | -2.10 |
| annual return, net of 5 bps | -1.22% |
| daily turnover | 9.6% |
| cost-model cost a year | 3.39% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.18% / 0.07% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 99% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.89.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.99 | 0.86 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.99 | 0.86 |
| residual Sharpe after momentum and reversal | 0.89 | 0.77 |
| Sharpe, gross, returns clipped at ±30% | 1.06 | 0.90 |
| rank IC x 100 | 0.10 | 0.10 |
| IC t-stat | 1.84 | 1.77 |
| P&L t-stat, gross, unsmoothed | 3.03 | 2.67 |
| Sharpe, gross, best-net half-life | 0.15 | 0.10 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.76 | -0.66 |
| best-net half-life | 60 | 60 |
| style R² | 0.17 | 0.23 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.99 | **0.89** | -0.01 | 0.05 | 0.03 |
| unsmoothed (h0) | 0.99 | 0.89 | -0.01 | 0.05 | 0.03 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.17 | -0.13 | -0.02 | -0.01 | 0.02 | 0.09 | -0.22 | -0.09 | -0.28 | 0.10 | 0.10 | 0.10 | 0.06 | 0.10 | -0.05 | 0.17 | -0.76 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -8.81 | 0.99 | -9.75% | 10.59% | 84.0% |
| 2 | -4.56 | 0.54 | -5.10% | 5.46% | 43.3% |
| 5 | -2.78 | 0.39 | -3.20% | 3.40% | 27.0% |
| 10 | -1.82 | 0.37 | -2.19% | 2.38% | 18.9% |
| 20 | -1.26 | 0.28 | -1.63% | 1.74% | 13.8% |
| 40 | -0.91 | 0.19 | -1.34% | 1.37% | 10.8% |
| 60 | -0.76 | 0.15 | -1.22% | 1.22% | 9.6% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.10 | -0.04 | -0.05 | -0.01 | -0.04 | -0.03 | -0.06 | -0.04 | -0.06 | -0.05 | 0.07 | 0.08 | 0.10 | 0.11 | 0.08 | 0.08 | 0.13 | 0.17 | 0.04 | 0.00 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.07 | 0.55 | -11.18 | 0.55 | -11.18 | 1.50 | 0.30 |
| 2013 | 0.10 | 0.57 | -12.70 | 0.57 | -12.70 | 0.67 | -0.74 |
| 2014 | 0.07 | 1.59 | -9.44 | 1.59 | -9.44 | 0.03 | -0.60 |
| 2015 | 0.30 | 2.90 | -8.90 | 2.90 | -8.90 | -1.04 | -2.02 |
| 2016 | 0.24 | 1.22 | -8.61 | 1.22 | -8.61 | 0.83 | -0.33 |
| 2017 | 0.26 | 2.06 | -11.04 | 2.06 | -11.04 | -1.06 | -2.35 |
| 2018 | 0.14 | 1.10 | -8.93 | 1.10 | -8.93 | 0.96 | -0.09 |
| 2019 | -0.11 | -1.12 | -11.14 | -1.12 | -11.14 | -1.11 | -2.22 |
| 2020 | 0.13 | 0.86 | -5.60 | 0.86 | -5.60 | -0.29 | -1.01 |
| 2021 | -0.08 | 0.89 | -7.04 | 0.89 | -7.04 | 0.99 | 0.33 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.99

- Top 1% of name-days: 29% of the gross P&L (13% of the absolute contributions); top 10 names: -0%.
- Returns clipped at ±30%: gross Sharpe 1.06 (return a year 1.11% against 1.09%).
- Against the market: long side -0.48% a year (Sharpe -0.33), short side 1.57% (Sharpe 0.97; positive = its names lagged the market); long share -44%. Raw: long 7.40%, short -6.31%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -5% | -0.06% | -0.08 | 0.32 |
| mid | 71% | 0.77% | 1.06 | 0.34 |
| high | 35% | 0.38% | 0.60 | 0.34 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| MGNX@2013-10-10 | MGNX | -0.044% | -4.1% | 1739 |
| GME@2004-01-02 | GME | 0.039% | 3.5% | 2279 |
| SKX@2004-01-02 | SKX | 0.035% | 3.2% | 2517 |
| KPTI@2013-11-06 | KPTI | -0.033% | -3.0% | 1690 |
| YELL@2004-01-02 | YRCW | -0.030% | -2.8% | 1383 |
| NVAX@2004-01-02 | NVAX | 0.030% | 2.7% | 970 |
| ARNA@2004-01-02 | ARNA | 0.029% | 2.6% | 1605 |
| ATI@2004-01-02 | ATI | -0.027% | -2.5% | 2517 |
| CD@2004-01-02 | CAR | 0.027% | 2.5% | 2517 |
| FSLR@2006-11-17 | FSLR | -0.027% | -2.5% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00117 | 281.1% | -0.3285% | -3.0% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00094 | 230.9% | -0.2182% | -2.0% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | -0.00106 | 130.0% | -0.1378% | -1.3% |  |
| 2021-11-02 | CD@2004-01-02 | CAR | 0.00123 | 108.3% | 0.1328% | 1.2% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | -0.00119 | 95.2% | -0.1128% | -1.0% |  |
| 2013-07-15 | LEAP@2005-06-29 | LEAP | 0.00096 | 112.4% | 0.1084% | 1.0% |  |
| 2016-08-08 | MFRM@2011-11-18 | MFRM | 0.00094 | 114.4% | 0.1075% | 1.0% |  |
| 2014-09-15 | AVN@2004-01-02 | AVNR | 0.00124 | 85.3% | 0.1054% | 1.0% |  |
| 2014-03-21 | ECYT@2011-02-04 | ECYT | -0.00114 | 92.4% | -0.1051% | -1.0% |  |
| 2021-06-08 | IPOC@2020-06-12 | CLOV | -0.00122 | 85.8% | -0.1047% | -1.0% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.03 | 0.24 | 0.07 |

## Trials

Trials in this window, every evaluation counted: **33,588**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
