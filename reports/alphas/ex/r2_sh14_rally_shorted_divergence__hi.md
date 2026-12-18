# r2_sh14_rally_shorted_divergence__hi

SH14: a month-long rise with shorting rising into it reverses, one with shorting falling stands; raw = -up * T, up = max(RR_s / (sigma_63 sqrt s), 0) with RR_s the industry-relative (leave-one-out SIC2) log return over s sessions, T = SH4's trend of the daily FINRA logit short ratio q* (mean over the s sessions against the mean of the l sessions before, in units of their sd / sqrt s, clipped to +-5); 0 where RR_s <= 0; (s, l) = (21, 126) unless stated; FINRA files and bars through t-1; (21, 126), only names within 10% of their 126-session high (total-return index); 0 for the other names (catalogue variant).

Family SH, catalogue idea SH14; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=20)** | **0.71** |
| Sharpe, gross, unsmoothed | 0.13 |
| Sharpe, gross, after momentum and reversal (h=20 / h0) | 0.68 / 0.18 |
| Sharpe, gross, returns clipped at ±30% (h=20 / h0) | 0.75 / 0.19 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 30% / 14% / 17% |
| rank IC (1 session ahead), mean | 0.0019 |
| IC information ratio, annualised | 0.77 |
| IC t-stat (Newey-West, 10 lags) | 2.46 |
| years with positive IC | 80% |
| share of names scored exactly 0 (sparse above 50%) | 65% |
| event IC (scored names only), mean / t-stat | -0.0003 / -0.30 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.40 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.58 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.13 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.29 |
| Sharpe, net, traded one session later | -0.11 |
| Sharpe, net of the cost model ($100M) | -0.69 |
| annual return, net of 5 bps | -0.14% |
| daily turnover | 4.4% |
| cost-model cost a year | 1.20% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.56% / 0.13% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 99% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.84.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.71 | 0.54 |
| best-gross half-life | 20 | 20 |
| Sharpe, gross, unsmoothed | 0.13 | 0.14 |
| residual Sharpe after momentum and reversal | 0.68 | 0.47 |
| Sharpe, gross, returns clipped at ±30% | 0.75 | 0.55 |
| rank IC x 100 | 0.19 | 0.10 |
| IC t-stat | 2.46 | 1.55 |
| P&L t-stat, gross, unsmoothed | 0.40 | 0.45 |
| Sharpe, gross, best-net half-life | 0.58 | 0.39 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.13 | -0.19 |
| best-net half-life | 60 | 60 |
| style R² | 0.11 | 0.26 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=20) | 0.71 | **0.68** | 0.03 | -0.00 | 0.01 |
| unsmoothed (h0) | 0.13 | 0.18 | 0.02 | -0.03 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.19 | -0.16 | 0.08 | 0.07 | -0.08 | 0.10 | 0.09 | -0.08 | -0.03 | 0.11 | -0.08 | -0.02 | -0.07 | -0.01 | 0.12 | 0.11 | -0.10 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -3.30 | 0.13 | -4.49% | 4.43% | 35.1% |
| 2 | -1.74 | 0.24 | -2.13% | 2.18% | 17.3% |
| 5 | -1.03 | 0.50 | -1.17% | 1.49% | 11.8% |
| 10 | -0.61 | 0.64 | -0.66% | 1.11% | 8.8% |
| 20 | -0.29 | 0.71 | -0.31% | 0.82% | 6.5% |
| 40 | -0.15 | 0.66 | -0.16% | 0.63% | 5.0% |
| 60 | -0.13 | 0.58 | -0.14% | 0.55% | 4.4% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.19 | 0.17 | 0.16 | 0.23 | 0.23 | 0.25 | 0.27 | 0.30 | 0.26 | 0.30 | 0.32 | 0.28 | 0.27 | 0.23 | 0.25 | 0.23 | 0.25 | 0.21 | 0.26 | 0.23 |

## By year

Sharpe gross / net at the best-gross half-life (h=20), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.12 | 0.47 | -0.68 | 0.39 | -4.48 | 0.43 | -0.42 |
| 2013 | 0.18 | 0.78 | -0.51 | 1.23 | -4.17 | -0.14 | -1.00 |
| 2014 | 0.38 | 1.31 | -0.03 | 0.33 | -5.41 | 0.81 | -0.07 |
| 2015 | 0.29 | -0.03 | -1.08 | 0.77 | -4.09 | -0.35 | -1.08 |
| 2016 | 0.04 | 0.17 | -0.84 | -0.93 | -5.00 | 0.84 | 0.08 |
| 2017 | -0.13 | 0.69 | -0.42 | 1.02 | -3.96 | 1.54 | 0.77 |
| 2018 | -0.05 | 3.51 | 2.45 | 2.38 | -2.14 | 2.77 | 2.01 |
| 2019 | 0.36 | 0.33 | -0.86 | 0.15 | -4.38 | 0.02 | -0.87 |
| 2020 | 0.11 | -0.22 | -0.87 | -1.17 | -3.02 | -0.43 | -0.90 |
| 2021 | 0.58 | 1.27 | 0.33 | 0.68 | -3.27 | 1.27 | 0.64 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=20), gross Sharpe 0.71

- Top 1% of name-days: 30% of the gross P&L (14% of the absolute contributions); top 10 names: 17%.
- Returns clipped at ±30%: gross Sharpe 0.75 (return a year 0.78% against 0.76%).
- Against the market: long side 0.40% a year (Sharpe 0.17), short side 0.39% (Sharpe 0.18; positive = its names lagged the market); long share 51%. Raw: long 8.23%, short -7.48%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 9% | 0.07% | 0.10 | 0.29 |
| mid | 50% | 0.38% | 0.55 | 0.34 |
| high | 40% | 0.31% | 0.48 | 0.37 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| NVAX@2004-01-02 | NVAX | 0.043% | 5.7% | 943 |
| SEDG@2015-03-26 | SEDG | 0.031% | 4.1% | 1435 |
| ANGI@2011-11-17 | ANGI | 0.029% | 3.9% | 2006 |
| ESPR@2013-06-26 | ESPR | -0.029% | -3.8% | 1748 |
| TWST@2018-10-31 | TWST | 0.029% | 3.8% | 450 |
| VRX@2004-01-02 | BHC | 0.028% | 3.7% | 2517 |
| MRNA@2018-12-07 | MRNA | -0.027% | -3.6% | 511 |
| TRGP@2010-12-07 | TRGP | -0.026% | -3.4% | 2517 |
| SA@2004-04-20 | SA | 0.026% | 3.4% | 2378 |
| TDOC@2015-07-01 | TDOC | 0.026% | 3.4% | 1328 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-05-12 | NVAX@2004-01-02 | NVAX | 0.00201 | 62.5% | 0.1256% | 1.7% |  |
| 2013-09-25 | MAKO@2008-02-14 | MAKO | 0.00153 | 82.2% | 0.1255% | 1.7% |  |
| 2013-06-04 | ET@2012-03-22 | ET | -0.00238 | 52.4% | -0.1246% | -1.6% |  |
| 2012-11-01 | CMVT@2004-01-02 | CMVT | -0.00256 | -48.4% | 0.1240% | 1.6% |  |
| 2020-06-08 | BYND@2019-05-02 | BYND | 0.00515 | 21.7% | 0.1115% | 1.5% |  |
| 2020-05-14 | CGEN@2004-01-02 | CGEN | 0.00629 | -17.0% | -0.1069% | -1.4% |  |
| 2019-06-17 | ARRY@2004-01-02 | ARRY | 0.00184 | 56.9% | 0.1049% | 1.4% |  |
| 2013-04-11 | ACAD@2004-05-27 | ACAD | -0.00161 | 64.4% | -0.1035% | -1.4% |  |
| 2020-05-11 | QDEL@2004-01-02 | QDEL | 0.00317 | 31.7% | 0.1007% | 1.3% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | -0.00057 | 170.8% | -0.0978% | -1.3% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.13

- Top 1% of name-days: -133% of the gross P&L (17% of the absolute contributions); top 10 names: 8%.
- Returns clipped at ±30%: gross Sharpe 0.19 (return a year 0.24% against 0.18%).
- Against the market: long side -0.54% a year (Sharpe -0.14), short side 0.73% (Sharpe 0.21; positive = its names lagged the market); long share -287%. Raw: long 7.33%, short -7.15%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -36% | -0.06% | -0.07 | 0.30 |
| mid | 179% | 0.32% | 0.42 | 0.33 |
| high | -43% | -0.08% | -0.10 | 0.37 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ANK@2004-01-02 | ATNI | -0.058% | -31.9% | 1868 |
| AVA@2004-01-02 | AVA | 0.046% | 25.5% | 2517 |
| QDEL@2004-01-02 | QDEL | 0.045% | 24.9% | 2517 |
| HE@2004-01-02 | HE | 0.043% | 23.9% | 2517 |
| SCL@2004-01-02 | SCL | 0.038% | 21.0% | 2278 |
| OSUR@2004-01-02 | OSUR | -0.037% | -20.3% | 1335 |
| CVNA@2017-04-28 | CVNA | 0.034% | 18.8% | 889 |
| VIVO@2004-01-02 | VIVO | -0.033% | -18.1% | 2517 |
| UNFI@2004-01-02 | UNFI | -0.033% | -18.0% | 2517 |
| SPTN@2004-01-02 | SPTN | -0.032% | -17.9% | 2509 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-03-19 | ANK@2004-01-02 | ATNI | -0.01016 | 62.9% | -0.6394% | -35.4% |  |
| 2020-03-24 | SPTN@2004-01-02 | SPTN | 0.01506 | -24.4% | -0.3671% | -20.3% |  |
| 2020-03-16 | TECD@2004-01-02 | TECD | 0.01954 | -18.6% | -0.3635% | -20.1% |  |
| 2020-03-23 | TDOC@2015-07-01 | TDOC | 0.01429 | 18.1% | 0.2591% | 14.3% |  |
| 2020-03-20 | SCL@2004-01-02 | SCL | -0.01053 | -23.7% | 0.2494% | 13.8% |  |
| 2020-03-20 | AVA@2004-01-02 | AVA | -0.01101 | -22.3% | 0.2451% | 13.6% |  |
| 2020-03-18 | RARX@2016-10-26 | RARX | 0.02520 | -9.5% | -0.2388% | -13.2% |  |
| 2020-03-16 | LOGM@2009-07-01 | LOGM | 0.01994 | -12.0% | -0.2383% | -13.2% |  |
| 2020-03-16 | GCI@2004-01-02 | TGNA | 0.01995 | -11.9% | -0.2369% | -13.1% |  |
| 2020-03-25 | TDOC@2015-07-01 | TDOC | 0.01815 | -12.3% | -0.2230% | -12.3% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.24 | 0.14 | 0.18 |

## Trials

Trials in this window, every evaluation counted: **52,222**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
