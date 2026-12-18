# r2_lc11_passenger_rev__ownok

[D], passengers with their own single-ticker article kept.

Family LC, catalogue idea LC11; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=40)** | **0.04** |
| Sharpe, gross, unsmoothed | -0.04 |
| Sharpe, gross, after momentum and reversal (h=40 / h0) | -0.07 / -0.08 |
| Sharpe, gross, returns clipped at ±30% (h=40 / h0) | 0.10 / -0.04 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 407% / 24% / -658% |
| rank IC (1 session ahead), mean | -0.0049 |
| IC information ratio, annualised | -0.73 |
| IC t-stat (Newey-West, 10 lags) | -2.13 |
| years with positive IC | 30% |
| share of names scored exactly 0 (sparse above 50%) | 99% |
| event IC (scored names only), mean / t-stat | 0.0196 / 2.32 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.11 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.03 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.38 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.43 |
| Sharpe, net, traded one session later | -0.55 |
| Sharpe, net of the cost model ($100M) | -1.02 |
| annual return, net of 5 bps | -1.03% |
| daily turnover | 6.8% |
| cost-model cost a year | 2.60% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -0.26% / 0.34% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 99% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.92.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.04 | 0.11 |
| best-gross half-life | 40 | 40 |
| Sharpe, gross, unsmoothed | -0.04 | 0.08 |
| residual Sharpe after momentum and reversal | -0.07 | -0.01 |
| Sharpe, gross, returns clipped at ±30% | 0.10 | 0.16 |
| rank IC x 100 | -0.49 | -0.27 |
| IC t-stat | -2.13 | -1.47 |
| P&L t-stat, gross, unsmoothed | -0.11 | 0.24 |
| Sharpe, gross, best-net half-life | 0.03 | 0.11 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.38 | -0.21 |
| best-net half-life | 60 | 60 |
| style R² | 0.09 | 0.23 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=40) | 0.04 | **-0.07** | -0.07 | 0.14 | 0.05 |
| unsmoothed (h0) | -0.04 | -0.08 | 0.04 | 0.07 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.05 | 0.11 | -0.07 | 0.07 | -0.07 | -0.01 | -0.15 | -0.16 | 0.03 | -0.09 | 0.02 | 0.09 | 0.10 | 0.08 | 0.02 | 0.09 | -0.50 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -3.27 | -0.04 | -21.81% | 21.32% | 169.2% |
| 2 | -1.89 | -0.08 | -8.20% | 7.61% | 60.4% |
| 5 | -1.19 | -0.03 | -4.29% | 3.94% | 31.2% |
| 10 | -0.83 | 0.00 | -2.61% | 2.37% | 18.8% |
| 20 | -0.58 | 0.04 | -1.63% | 1.48% | 11.8% |
| 40 | -0.43 | 0.04 | -1.16% | 1.01% | 8.1% |
| 60 | -0.38 | 0.03 | -1.03% | 0.86% | 6.8% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.49 | -0.39 | 0.07 | 0.06 | 0.23 | 0.00 | 0.09 | 0.15 | 0.25 | 0.02 | -0.03 | -0.36 | -0.11 | 0.24 | 0.03 | 0.29 | 0.21 | 0.04 | -0.05 | -0.08 |

## By year

Sharpe gross / net at the best-gross half-life (h=40), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.72 | 3.08 | 2.29 | 0.53 | -2.86 | 2.97 | 2.29 |
| 2013 | -0.73 | -1.22 | -1.87 | -1.17 | -6.19 | -1.07 | -1.64 |
| 2014 | -1.42 | 0.02 | -0.70 | -0.42 | -5.00 | -0.07 | -0.68 |
| 2015 | -1.07 | -1.11 | -1.65 | -0.61 | -4.27 | -0.91 | -1.37 |
| 2016 | -0.03 | 0.85 | 0.23 | -0.35 | -4.61 | 0.75 | 0.22 |
| 2017 | 1.08 | 2.14 | 1.40 | 3.03 | -1.36 | 1.55 | 0.93 |
| 2018 | 0.66 | 1.30 | 0.55 | 0.52 | -3.01 | 1.47 | 0.81 |
| 2019 | -1.40 | 0.03 | -0.60 | -1.15 | -4.49 | 0.48 | -0.07 |
| 2020 | -1.26 | 0.54 | 0.12 | -1.50 | -4.09 | 0.49 | 0.10 |
| 2021 | -1.54 | -1.38 | -1.62 | 0.70 | -1.12 | -1.39 | -1.59 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=40), gross Sharpe 0.04

- Top 1% of name-days: 407% of the gross P&L (24% of the absolute contributions); top 10 names: -658%.
- Returns clipped at ±30%: gross Sharpe 0.10 (return a year 0.23% against 0.11%).
- Against the market: long side -0.18% a year (Sharpe -0.10), short side 0.29% (Sharpe 0.11; positive = its names lagged the market); long share -178%. Raw: long 7.68%, short -7.57%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -597% | -0.63% | -0.50 | 0.17 |
| mid | 426% | 0.45% | 0.41 | 0.26 |
| high | 271% | 0.29% | 0.11 | 0.57 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| APHA@2018-11-02 |  | -0.416% | -390.9% | 142 |
| AMC@2013-12-18 | AMC | 0.216% | 203.4% | 1491 |
| GME@2004-01-02 | GME | -0.182% | -171.4% | 2285 |
| MSFT@2004-01-02 | MSFT | -0.123% | -116.2% | 2517 |
| IPOC@2020-06-12 | CLOV | -0.119% | -112.3% | 128 |
| CGC@2018-05-24 | CGC | 0.106% | 100.1% | 652 |
| MGG@2004-01-02 | MGM | -0.098% | -92.5% | 2517 |
| NVDA@2004-01-02 | NVDA | -0.089% | -84.0% | 2517 |
| WFR@2004-01-02 | SUNE | 0.087% | 81.6% | 671 |
| NFLX@2004-01-02 | NFLX | -0.081% | -75.8% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-02-02 | AMC@2013-12-18 | AMC | -0.09201 | -41.2% | 3.7912% | 357.0% |  |
| 2021-01-06 | APHA@2018-11-02 | APHA | -0.12684 | 11.9% | -1.5052% | -141.7% |  |
| 2021-01-27 | GME@2004-01-02 | GME | -0.00893 | 134.8% | -1.2045% | -113.4% |  |
| 2021-01-14 | APHA@2018-11-02 | APHA | -0.04312 | 21.1% | -0.9099% | -85.7% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | -0.00834 | 95.2% | -0.7940% | -74.8% |  |
| 2021-06-02 | KOSS@2004-01-02 | KOSS | -0.01125 | 68.6% | -0.7719% | -72.7% |  |
| 2021-02-03 | AMC@2013-12-18 | AMC | -0.05166 | 14.7% | -0.7597% | -71.5% |  |
| 2015-09-02 | SCMP@2007-08-02 | SCMP | 0.09699 | 7.0% | 0.6788% | 63.9% |  |
| 2020-12-02 | VTIQ@2018-06-11 | NKLA | 0.11291 | 5.5% | 0.6175% | 58.2% |  |
| 2015-09-03 | SCMP@2007-08-02 | SCMP | 0.05462 | -11.3% | -0.6157% | -58.0% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.04

- Top 1% of name-days: 281% of the gross P&L (54% of the absolute contributions); top 10 names: 32%.
- Returns clipped at ±30%: gross Sharpe -0.04 (return a year -0.26% against -0.24%).
- Against the market: long side -1.81% a year (Sharpe -0.39), short side 1.64% (Sharpe 0.28; positive = its names lagged the market); long share 1043%. Raw: long 6.54%, short -6.78%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 543% | -1.30% | -0.50 | 0.22 |
| mid | -504% | 1.21% | 0.33 | 0.25 |
| high | 60% | -0.14% | -0.03 | 0.52 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | -0.519% | 216.3% | 2259 |
| AA@2016-11-01 | AA | 0.409% | -170.6% | 1020 |
| VVUS@2004-01-02 | VVUS | 0.370% | -154.1% | 623 |
| MGG@2004-01-02 | MGM | -0.357% | 148.8% | 2480 |
| FB@2012-05-18 | FB | 0.343% | -142.9% | 2127 |
| JCP@2004-01-02 | JCP | -0.335% | 139.6% | 1376 |
| URBN@2004-01-02 | URBN | 0.285% | -118.6% | 2480 |
| BBBY@2004-01-02 | BBBY | -0.272% | 113.3% | 2459 |
| MLNX@2007-02-08 |  | -0.252% | 105.1% | 2074 |
| CGC@2018-05-24 | CGC | 0.251% | -104.5% | 630 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-02-23 | VVUS@2004-01-02 | VVUS | 0.04320 | 77.5% | 3.3493% | -139.8% |  |
| 2021-02-11 | TLRY@2018-07-19 | TLRY | -0.04516 | -49.7% | 2.2437% | -93.6% |  |
| 2021-01-27 | GME@2004-01-02 | GME | -0.01663 | 134.8% | -2.2428% | 93.6% |  |
| 2019-08-23 | URBN@2004-01-02 | URBN | -0.42293 | -5.1% | 2.1421% | -89.4% |  |
| 2012-04-19 | MLNX@2007-02-08 | MLNX | -0.04071 | 52.1% | -2.1217% | 88.6% |  |
| 2015-02-27 | CAS@2004-01-02 | CAS | 0.05168 | -36.0% | -1.8597% | 77.6% |  |
| 2018-12-13 | DSW@2005-06-29 | DSW | -0.35016 | -5.0% | 1.7501% | -73.0% |  |
| 2021-02-02 | AMC@2013-12-18 | AMC | -0.04235 | -41.2% | 1.7450% | -72.8% |  |
| 2018-07-25 | HCA@2011-03-10 | HCA | -0.17486 | 9.2% | -1.6119% | 67.3% |  |
| 2021-02-11 | APHA@2018-11-02 | APHA | -0.04495 | -35.8% | 1.6099% | -67.2% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.26 | -0.40 | -0.59 |

## Trials

Trials in this window, every evaluation counted: **14,128**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
