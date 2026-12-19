# r2_sh76_constraint_x_disagreement__fails_n126

SH76: overpricing needs both a short-sale constraint and disagreement: DIS = xr(xz(ln M_63(V / sh)) + xz(sd of the abnormal short ratio a over 63 sessions)), FINRA files and bars through t-1; CI = SH77's constraint index known at t; raw = -max(xr(CI), 0) * max(DIS, 0); CI = the fails-only index with the day count over 126 dates (SH77's main index; catalogue variant: CI from fails only).

Family SH, catalogue idea SH76; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.18** |
| Sharpe, gross, unsmoothed | -0.05 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.31 / 0.02 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.20 / 0.01 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -208% / 13% / -43% |
| rank IC (1 session ahead), mean | -0.0003 |
| IC information ratio, annualised | -0.08 |
| IC t-stat (Newey-West, 10 lags) | -0.28 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 68% |
| event IC (scored names only), mean / t-stat | -0.0097 / -4.75 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.15 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.18 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.10 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.10 |
| Sharpe, net, traded one session later | -0.11 |
| Sharpe, net of the cost model ($100M) | -0.40 |
| annual return, net of 5 bps | -0.21% |
| daily turnover | 2.8% |
| cost-model cost a year | 1.01% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.53% / -0.18% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 93% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.66.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.18 | 0.05 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | -0.05 | -0.09 |
| residual Sharpe after momentum and reversal | 0.31 | 0.24 |
| Sharpe, gross, returns clipped at ±30% | 0.20 | 0.14 |
| rank IC x 100 | -0.03 | 0.30 |
| IC t-stat | -0.28 | 2.75 |
| P&L t-stat, gross, unsmoothed | -0.15 | -0.27 |
| Sharpe, gross, best-net half-life | 0.18 | 0.05 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.10 | -0.07 |
| best-net half-life | 60 | 60 |
| style R² | 0.66 | 0.84 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.18 | **0.31** | -0.06 | -0.06 | 0.03 |
| unsmoothed (h0) | -0.05 | 0.02 | -0.05 | -0.01 | 0.02 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.04 | -0.06 | -0.33 | -0.11 | 0.19 | -0.75 | -0.11 | 0.06 | -0.06 | 0.08 | 0.16 | 0.14 | 0.21 | 0.10 | -0.22 | 0.66 | 0.22 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.81 | -0.05 | -1.47% | 1.13% | 9.0% |
| 2 | -0.51 | 0.02 | -0.94% | 0.71% | 5.7% |
| 5 | -0.37 | 0.06 | -0.71% | 0.57% | 4.5% |
| 10 | -0.31 | 0.07 | -0.61% | 0.49% | 3.9% |
| 20 | -0.25 | 0.08 | -0.51% | 0.42% | 3.3% |
| 40 | -0.15 | 0.14 | -0.32% | 0.37% | 2.9% |
| 60 | -0.10 | 0.18 | -0.21% | 0.35% | 2.8% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.03 | -0.01 | -0.02 | -0.01 | 0.00 | 0.01 | 0.01 | 0.02 | 0.01 | 0.01 | 0.01 | 0.01 | -0.01 | 0.00 | 0.01 | 0.02 | -0.00 | 0.01 | 0.00 | -0.01 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.16 | 0.76 | 0.42 | 1.58 | 0.71 | 0.76 | 0.42 |
| 2013 | 0.13 | 0.06 | -0.27 | 0.24 | -0.67 | 0.06 | -0.27 |
| 2014 | -0.36 | 1.04 | 0.75 | 0.93 | 0.04 | 1.04 | 0.75 |
| 2015 | 0.01 | 2.22 | 1.88 | 0.94 | -0.01 | 2.22 | 1.88 |
| 2016 | 0.29 | 1.60 | 1.27 | 1.10 | 0.19 | 1.60 | 1.27 |
| 2017 | -0.06 | -0.10 | -0.42 | -0.21 | -1.02 | -0.10 | -0.42 |
| 2018 | -0.13 | -0.88 | -1.23 | -0.63 | -1.56 | -0.88 | -1.23 |
| 2019 | -0.04 | -0.02 | -0.37 | -0.65 | -1.64 | -0.02 | -0.37 |
| 2020 | -0.50 | -2.02 | -2.22 | -2.37 | -2.87 | -2.02 | -2.22 |
| 2021 | 0.25 | 1.13 | 0.90 | 0.37 | -0.22 | 1.13 | 0.90 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.18

- Top 1% of name-days: -208% of the gross P&L (13% of the absolute contributions); top 10 names: -43%.
- Returns clipped at ±30%: gross Sharpe 0.20 (return a year 0.43% against 0.39%).
- Against the market: long side 0.53% a year (Sharpe 0.45), short side -0.18% (Sharpe -0.10; positive = its names lagged the market); long share 150%. Raw: long 8.40%, short -8.02%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 787% | 3.06% | 0.85 | 0.35 |
| mid | -374% | -1.45% | -0.61 | 0.35 |
| high | -313% | -1.22% | -0.91 | 0.30 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ICPT@2012-10-11 | ICPT | 0.055% | 14.0% | 2014 |
| SEDG@2015-03-26 | SEDG | -0.049% | -12.5% | 1449 |
| SZI@2004-05-12 | XPO | -0.046% | -11.9% | 2370 |
| TTWO@2004-01-02 | TTWO | -0.045% | -11.5% | 2517 |
| EXAS@2004-01-02 | EXAS | -0.044% | -11.4% | 2501 |
| NFLX@2004-01-02 | NFLX | 0.043% | 11.0% | 2517 |
| PRTA@2012-12-21 | PRTA | 0.043% | 10.9% | 1911 |
| SYNA@2004-01-02 | SYNA | -0.042% | -10.7% | 2517 |
| ETSY@2015-04-16 | ETSY | -0.040% | -10.4% | 1449 |
| TSLA@2010-06-29 | TSLA | -0.040% | -10.4% | 2501 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2012-10-11 | ICPT | 0.00169 | 281.1% | 0.4759% | 12.3% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00163 | 171.6% | -0.2804% | -7.2% |  |
| 2019-02-25 | ONCE@2015-01-30 | ONCE | -0.00131 | 120.1% | -0.1575% | -4.1% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | -0.00119 | 130.0% | -0.1544% | -4.0% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | -0.00090 | 170.8% | -0.1540% | -4.0% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00049 | 295.4% | 0.1440% | 3.7% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | 0.00118 | 119.6% | 0.1411% | 3.6% |  |
| 2013-07-15 | LEAP@2005-06-29 | LEAP | -0.00125 | 112.4% | -0.1409% | -3.6% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.00108 | 130.4% | 0.1404% | 3.6% |  |
| 2015-09-16 | ITCI@2014-01-31 | ITCI | 0.00158 | 86.9% | 0.1372% | 3.5% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.05

- Top 1% of name-days: 988% of the gross P&L (12% of the absolute contributions); top 10 names: 151%.
- Returns clipped at ±30%: gross Sharpe 0.01 (return a year 0.02% against -0.09%).
- Against the market: long side 0.25% a year (Sharpe 0.22), short side -0.39% (Sharpe -0.24; positive = its names lagged the market); long share -172%. Raw: long 8.13%, short -8.21%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -2723% | 2.34% | 0.80 | 0.34 |
| mid | 1469% | -1.26% | -0.73 | 0.36 |
| high | 1354% | -1.16% | -0.96 | 0.31 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| MGNX@2013-10-10 | MGNX | 0.041% | -47.2% | 1742 |
| HA@2004-01-02 | HA | -0.039% | 45.3% | 2370 |
| ESPR@2013-06-26 | ESPR | 0.035% | -40.7% | 1762 |
| EXAS@2004-01-02 | EXAS | -0.034% | 40.0% | 2501 |
| PTCT@2013-06-20 | PTCT | -0.034% | 39.5% | 1826 |
| CDIS@2004-01-02 | HLX | -0.033% | 38.8% | 1968 |
| TTWO@2004-01-02 | TTWO | -0.033% | 38.6% | 2517 |
| TSLA@2010-06-29 | TSLA | -0.033% | 38.0% | 2501 |
| ICPT@2012-10-11 | ICPT | 0.032% | -37.5% | 2014 |
| SEDG@2015-03-26 | SEDG | -0.032% | 36.7% | 1449 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2012-10-11 | ICPT | 0.00111 | 281.1% | 0.3110% | -36.3% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00129 | 171.6% | -0.2213% | 25.8% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00079 | 230.9% | 0.1819% | -21.2% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | 0.00093 | 193.5% | 0.1800% | -21.0% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | 0.00110 | 146.0% | 0.1602% | -18.7% |  |
| 2019-02-25 | ONCE@2015-01-30 | ONCE | -0.00116 | 120.1% | -0.1387% | 16.2% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00045 | 295.4% | -0.1338% | 15.6% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | -0.00102 | 130.0% | -0.1330% | 15.5% |  |
| 2021-11-29 | KRYS@2017-09-20 | KRYS | 0.00101 | 121.7% | 0.1231% | -14.3% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.00091 | 130.4% | 0.1181% | -13.8% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.15 | 0.13 | -0.04 |

## Trials

Trials in this window, every evaluation counted: **78,927**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
