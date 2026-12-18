# r2_ps62_weekly_lag_cont__nbr4_ctrl

Control: mean over m = 1..4 of the neighbours' mean z (lags 5m-2, 5m-1, 5m+1, 5m+2), the reversal part the net variant strips.

Family PS, catalogue idea PS62; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.02** |
| Sharpe, gross, unsmoothed | -0.87 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | -0.39 / -0.60 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.01 / -0.92 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -2737% / 14% / 396% |
| rank IC (1 session ahead), mean | -0.0010 |
| IC information ratio, annualised | -0.24 |
| IC t-stat (Newey-West, 10 lags) | -0.69 |
| years with positive IC | 20% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | -0.0010 / -0.69 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -2.64 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.02 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.19 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.19 |
| Sharpe, net, traded one session later | -0.17 |
| Sharpe, net of the cost model ($100M) | -0.42 |
| annual return, net of 5 bps | -0.83% |
| daily turnover | 5.4% |
| cost-model cost a year | 1.75% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.37% / -0.27% |
| beta to the equal-weighted market | -0.04 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.91.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.02 | -0.04 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | -0.87 | -0.59 |
| residual Sharpe after momentum and reversal | -0.39 | -0.02 |
| Sharpe, gross, returns clipped at ±30% | 0.01 | -0.03 |
| rank IC x 100 | -0.10 | -0.09 |
| IC t-stat | -0.69 | -0.51 |
| P&L t-stat, gross, unsmoothed | -2.64 | -2.01 |
| Sharpe, gross, best-net half-life | 0.02 | -0.04 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.19 | -0.19 |
| best-net half-life | 60 | 60 |
| style R² | 0.79 | 0.75 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.02 | **-0.39** | 0.86 | -0.19 | 0.78 |
| unsmoothed (h0) | -0.87 | -0.60 | 0.13 | -0.52 | 0.45 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.16 | -0.25 | 0.08 | 0.08 | -0.04 | -0.14 | 0.79 | 0.13 | 0.30 | 0.31 | -0.34 | -0.37 | -0.29 | -0.27 | 0.22 | 0.79 | -0.50 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -4.08 | -0.87 | -12.30% | 9.42% | 74.8% |
| 2 | -1.81 | -0.80 | -5.86% | 3.01% | 23.9% |
| 5 | -1.35 | -0.73 | -4.43% | 1.77% | 14.0% |
| 10 | -1.02 | -0.58 | -3.55% | 1.29% | 10.2% |
| 20 | -0.66 | -0.34 | -2.52% | 0.97% | 7.7% |
| 40 | -0.34 | -0.10 | -1.45% | 0.76% | 6.1% |
| 60 | -0.19 | 0.02 | -0.83% | 0.67% | 5.4% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.10 | -0.07 | 0.01 | -0.03 | 0.07 | 0.02 | -0.02 | -0.04 | -0.04 | 0.10 | 0.05 | 0.08 | 0.09 | 0.09 | 0.19 | 0.22 | 0.20 | 0.15 | 0.21 | 0.35 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.41 | -1.30 | -1.57 | -2.66 | -8.54 | -1.30 | -1.57 |
| 2013 | -0.02 | 0.85 | 0.54 | 0.04 | -6.85 | 0.85 | 0.54 |
| 2014 | -0.06 | 0.60 | 0.33 | 0.16 | -4.04 | 0.60 | 0.33 |
| 2015 | 0.48 | 1.21 | 1.03 | -0.03 | -3.77 | 1.21 | 1.03 |
| 2016 | -0.57 | -1.65 | -1.93 | -1.94 | -6.09 | -1.65 | -1.93 |
| 2017 | -0.10 | 0.27 | 0.01 | -0.90 | -6.51 | 0.27 | 0.01 |
| 2018 | 0.59 | 0.96 | 0.72 | 0.39 | -4.82 | 0.96 | 0.72 |
| 2019 | -0.65 | -0.92 | -1.16 | -1.92 | -5.93 | -0.92 | -1.16 |
| 2020 | -0.05 | -0.11 | -0.23 | -1.15 | -2.67 | -0.11 | -0.23 |
| 2021 | -0.18 | 0.21 | 0.01 | -1.34 | -4.14 | 0.21 | 0.01 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.02

- Top 1% of name-days: -2737% of the gross P&L (14% of the absolute contributions); top 10 names: 396%.
- Returns clipped at ±30%: gross Sharpe 0.01 (return a year 0.05% against 0.09%).
- Against the market: long side 0.37% a year (Sharpe 0.15), short side -0.27% (Sharpe -0.12; positive = its names lagged the market); long share 375%. Raw: long 8.22%, short -8.13%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -418% | -0.38% | -0.28 | 0.33 |
| mid | 514% | 0.47% | 0.26 | 0.34 |
| high | 5% | 0.00% | 0.00 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ICPT@2012-10-11 | ICPT | 0.086% | 94.1% | 2014 |
| GME@2004-01-02 | GME | 0.056% | 61.1% | 2285 |
| ALLK@2018-07-19 | ALLK | -0.054% | -58.3% | 610 |
| TNDM@2013-11-14 | TNDM | 0.043% | 47.3% | 903 |
| WTW@2004-01-02 | WW | 0.041% | 45.1% | 2411 |
| SDRL@2010-04-15 | SDRL | 0.040% | 43.6% | 1151 |
| MRTX@2013-07-15 | MRTX | 0.039% | 42.8% | 1112 |
| NVDA@2004-01-02 | NVDA | 0.039% | 42.4% | 2517 |
| SHOP@2015-05-21 | SHOP | 0.037% | 40.3% | 1407 |
| AEGR@2010-10-22 | AEGR | 0.035% | 38.0% | 817 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2012-10-11 | ICPT | 0.00248 | 281.1% | 0.6975% | 76.1% |  |
| 2019-08-05 | ALLK@2018-07-19 | ALLK | -0.00376 | 110.5% | -0.4152% | -45.3% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00108 | 295.4% | -0.3177% | -34.7% |  |
| 2021-07-26 | DNJR@2018-03-20 | BTBT | -0.00235 | 109.7% | -0.2582% | -28.2% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00114 | 199.7% | 0.2268% | 24.7% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00120 | 171.6% | -0.2059% | -22.5% |  |
| 2021-06-02 | KOSS@2004-01-02 | KOSS | 0.00283 | 68.6% | 0.1941% | 21.2% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | 0.00190 | 95.2% | 0.1807% | 19.7% |  |
| 2012-01-09 | INHX@2004-06-04 | INHX | -0.00128 | 140.1% | -0.1799% | -19.6% |  |
| 2021-01-27 | GME@2004-01-02 | GME | 0.00131 | 134.8% | 0.1763% | 19.2% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.87

- Top 1% of name-days: 65% of the gross P&L (12% of the absolute contributions); top 10 names: -0%.
- Returns clipped at ±30%: gross Sharpe -0.92 (return a year -2.72% against -2.63%).
- Against the market: long side -1.21% a year (Sharpe -0.81), short side -1.45% (Sharpe -0.89; positive = its names lagged the market); long share 45%. Raw: long 6.67%, short -9.31%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 23% | -0.62% | -0.58 | 0.34 |
| mid | 42% | -1.10% | -0.90 | 0.34 |
| high | 35% | -0.92% | -0.64 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| AMC@2013-12-18 | AMC | 0.038% | -1.4% | 1491 |
| INSM@2004-01-02 | INSM | -0.034% | 1.3% | 2055 |
| PTCT@2013-06-20 | PTCT | -0.025% | 0.9% | 1826 |
| AG@2010-12-15 | AG | 0.023% | -0.9% | 2245 |
| INCR@2014-11-07 | SYNH | -0.023% | 0.9% | 1552 |
| BOOT@2014-10-30 | BOOT | 0.023% | -0.9% | 1471 |
| GME@2004-01-02 | GME | 0.022% | -0.8% | 2285 |
| HIBB@2004-01-02 | HIBB | 0.022% | -0.8% | 2517 |
| SPN@2004-01-02 | SPN | -0.022% | 0.8% | 1761 |
| HRTX@2014-01-23 | HRTX | -0.022% | 0.8% | 1616 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-06-02 | AMC@2013-12-18 | AMC | 0.00209 | 95.2% | 0.1987% | -0.8% |  |
| 2014-01-09 | ICPT@2012-10-11 | ICPT | 0.00068 | 281.1% | 0.1921% | -0.7% |  |
| 2021-01-27 | GME@2004-01-02 | GME | 0.00121 | 134.8% | 0.1626% | -0.6% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | -0.00094 | 170.8% | -0.1605% | 0.6% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | 0.00082 | 193.5% | 0.1585% | -0.6% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00061 | 230.9% | 0.1398% | -0.5% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | -0.00102 | 130.4% | -0.1332% | 0.5% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00073 | 171.6% | -0.1259% | 0.5% |  |
| 2019-08-05 | ALLK@2018-07-19 | ALLK | -0.00108 | 110.5% | -0.1191% | 0.5% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | 0.00070 | 168.1% | 0.1179% | -0.4% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.01 | -0.13 | -0.10 |

## Trials

Trials in this window, every evaluation counted: **72,144**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
