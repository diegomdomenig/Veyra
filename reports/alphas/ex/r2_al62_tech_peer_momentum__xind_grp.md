# r2_al62_tech_peer_momentum__xind_grp

AL62: technology peers (top 30 by cosine of patent-class vectors over 985 sessions, TECHSIM at least 0.15, rebuilt monthly, classes at issue) lead; x = TECHSIM-weighted mean of the peers' summed industry-adjusted returns over rows t-L .. t-1; E = E_pat with 5+ peers; similarity on CPC groups, L = 21, peers outside the company's own 2-digit SIC only.

Family AL, catalogue idea AL62; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=40)** | **0.15** |
| Sharpe, gross, unsmoothed | -0.07 |
| Sharpe, gross, after momentum and reversal (h=40 / h0) | 0.13 / -0.02 |
| Sharpe, gross, returns clipped at ±30% (h=40 / h0) | 0.06 / -0.16 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -75% / 15% / 270% |
| rank IC (1 session ahead), mean | -0.0006 |
| IC information ratio, annualised | -0.12 |
| IC t-stat (Newey-West, 10 lags) | -0.38 |
| years with positive IC | 40% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | -0.0006 / -0.38 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.24 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.15 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.07 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.09 |
| Sharpe, net, traded one session later | -0.07 |
| Sharpe, net of the cost model ($100M) | -0.42 |
| annual return, net of 5 bps | -0.31% |
| daily turnover | 5.4% |
| cost-model cost a year | 2.11% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 2.51% / -1.92% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 9% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.92.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.15 | 0.00 |
| best-gross half-life | 40 | 20 |
| Sharpe, gross, unsmoothed | -0.07 | -0.08 |
| residual Sharpe after momentum and reversal | 0.13 | 0.00 |
| Sharpe, gross, returns clipped at ±30% | 0.06 | -0.08 |
| rank IC x 100 | -0.06 | -0.07 |
| IC t-stat | -0.38 | -0.41 |
| P&L t-stat, gross, unsmoothed | -0.24 | -0.27 |
| Sharpe, gross, best-net half-life | 0.15 | -0.01 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.07 | -0.23 |
| best-net half-life | 60 | 40 |
| style R² | 0.04 | 0.07 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=40) | 0.15 | **0.13** | 0.15 | -0.05 | 0.03 |
| unsmoothed (h0) | -0.07 | -0.02 | 0.04 | -0.09 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.01 | 0.01 | 0.07 | 0.00 | -0.00 | -0.01 | 0.17 | 0.02 | 0.10 | 0.04 | -0.09 | -0.07 | -0.12 | -0.08 | 0.09 | 0.04 | -0.08 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.31 | -0.07 | -4.61% | 4.10% | 32.6% |
| 2 | -0.61 | 0.01 | -2.12% | 1.90% | 15.1% |
| 5 | -0.44 | 0.02 | -1.55% | 1.38% | 11.0% |
| 10 | -0.32 | 0.06 | -1.15% | 1.11% | 8.8% |
| 20 | -0.18 | 0.12 | -0.69% | 0.90% | 7.1% |
| 40 | -0.09 | 0.15 | -0.38% | 0.75% | 5.9% |
| 60 | -0.07 | 0.15 | -0.31% | 0.68% | 5.4% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.06 | -0.05 | -0.05 | -0.14 | -0.16 | -0.19 | -0.13 | -0.17 | -0.04 | -0.07 | -0.10 | -0.07 | 0.02 | 0.04 | 0.10 | 0.04 | 0.01 | 0.00 | 0.12 | 0.19 |

## By year

Sharpe gross / net at the best-gross half-life (h=40), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.47 | -0.71 | -0.96 | 0.91 | -0.42 | -0.83 | -1.07 |
| 2013 | 0.27 | -0.00 | -0.27 | -0.23 | -1.56 | 0.10 | -0.14 |
| 2014 | -0.63 | 0.97 | 0.80 | -0.04 | -1.04 | 1.02 | 0.88 |
| 2015 | -0.05 | 0.46 | 0.18 | -0.19 | -1.75 | 0.15 | -0.09 |
| 2016 | -0.51 | -0.71 | -1.00 | -1.51 | -2.95 | -0.79 | -1.05 |
| 2017 | -0.33 | -0.63 | -0.93 | -0.25 | -1.77 | -0.63 | -0.90 |
| 2018 | 0.65 | 1.13 | 0.86 | 1.58 | 0.29 | 1.22 | 0.98 |
| 2019 | -0.35 | -0.31 | -0.59 | -0.74 | -1.92 | -0.10 | -0.36 |
| 2020 | 0.15 | 1.68 | 1.46 | 0.91 | -0.00 | 1.63 | 1.42 |
| 2021 | -0.27 | -1.36 | -1.63 | -1.75 | -3.07 | -1.31 | -1.54 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=40), gross Sharpe 0.15

- Top 1% of name-days: -75% of the gross P&L (15% of the absolute contributions); top 10 names: 270%.
- Returns clipped at ±30%: gross Sharpe 0.06 (return a year 0.21% against 0.62%).
- Against the market: long side 3.06% a year (Sharpe 0.66), short side -2.46% (Sharpe -0.63; positive = its names lagged the market); long share 511%. Raw: long 10.91%, short -10.29%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 111% | 0.69% | 0.32 | 0.18 |
| mid | 167% | 1.04% | 0.38 | 0.25 |
| high | -178% | -1.11% | -0.44 | 0.58 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ICPT@2012-10-11 | ICPT | 0.603% | 97.2% | 666 |
| OSTK@2004-01-02 | OSTK | 0.319% | 51.4% | 1884 |
| ASTE@2004-01-02 | ASTE | 0.264% | 42.5% | 2095 |
| SNDK@2004-01-02 | SNDK | 0.175% | 28.2% | 435 |
| XRX@2004-01-02 | XRX | -0.175% | -28.2% | 1698 |
| SONO@2018-08-02 | SONO | 0.168% | 27.1% | 588 |
| EXTR@2004-01-02 | EXTR | 0.167% | 27.0% | 878 |
| ADTN@2004-01-02 | ADTN | -0.166% | -26.7% | 816 |
| NTAP@2004-01-02 | NTAP | 0.162% | 26.1% | 2517 |
| TWTR@2013-11-07 | TWTR | 0.161% | 25.9% | 986 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2012-10-11 | ICPT | 0.01814 | 281.1% | 5.1001% | 82.3% |  |
| 2012-05-02 | SMSC@2004-01-02 | SMSC | -0.03236 | 38.8% | -1.2568% | -20.3% |  |
| 2014-01-10 | ICPT@2012-10-11 | ICPT | 0.01966 | 61.6% | 1.2115% | 19.5% |  |
| 2012-12-10 | UNA@2004-01-02 | IN | 0.03358 | 23.2% | 0.7786% | 12.6% |  |
| 2021-05-11 | TDSC@2004-01-02 | DDD | -0.02111 | 35.2% | -0.7437% | -12.0% |  |
| 2016-01-07 | DVAX@2004-02-19 | DVAX | -0.01738 | 40.2% | -0.6991% | -11.3% |  |
| 2019-05-09 | CTRL@2013-08-02 | CTRL | 0.01764 | 39.6% | 0.6985% | 11.3% |  |
| 2020-12-09 | ITEK@2015-02-18 | RCKT | 0.00803 | 83.4% | 0.6700% | 10.8% |  |
| 2019-08-01 | MYGN@2004-01-02 | MYGN | -0.01225 | 54.5% | -0.6674% | -10.8% |  |
| 2020-03-18 | DLPH@2011-11-17 | APTV | -0.02142 | -30.6% | 0.6545% | 10.6% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.07

- Top 1% of name-days: -222% of the gross P&L (13% of the absolute contributions); top 10 names: -251%.
- Returns clipped at ±30%: gross Sharpe -0.16 (return a year -0.54% against -0.26%).
- Against the market: long side 2.57% a year (Sharpe 0.61), short side -2.80% (Sharpe -0.70; positive = its names lagged the market); long share -1108%. Raw: long 10.41%, short -10.67%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -89% | 0.23% | 0.13 | 0.16 |
| mid | -305% | 0.79% | 0.36 | 0.24 |
| high | 494% | -1.29% | -0.50 | 0.60 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ICPT@2012-10-11 | ICPT | 0.323% | -123.9% | 586 |
| ARRY@2004-01-02 |  | 0.234% | -89.7% | 1023 |
| NTAP@2004-01-02 | NTAP | 0.221% | -84.8% | 2517 |
| MLNX@2007-02-08 |  | 0.220% | -84.5% | 1341 |
| SWIR@2004-01-02 | SWIR | -0.217% | 83.5% | 1051 |
| WDC@2004-01-02 | WDC | 0.191% | -73.3% | 819 |
| RNG@2013-09-27 | RNG | -0.160% | 61.5% | 1595 |
| ROKU@2017-09-28 | ROKU | -0.155% | 59.7% | 796 |
| PBI@2004-01-02 | PBI | -0.150% | 57.5% | 1150 |
| DBD@2004-01-02 | DBD | 0.150% | -57.4% | 1508 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2012-10-11 | ICPT | 0.01116 | 281.1% | 3.1360% | -120.6% |  |
| 2016-06-13 | LNKD@2011-05-19 | LNKD | -0.01940 | 46.6% | -0.9046% | 34.8% |  |
| 2014-01-10 | ICPT@2012-10-11 | ICPT | 0.01462 | 61.6% | 0.9008% | -34.6% |  |
| 2019-06-17 | ARRY@2004-01-02 | ARRY | 0.01259 | 56.9% | 0.7167% | -27.6% |  |
| 2016-04-04 | RKUS@2012-11-16 | RKUS | 0.02040 | 32.4% | 0.6608% | -25.4% |  |
| 2016-02-05 | LNKD@2011-05-19 | LNKD | 0.01407 | -43.6% | -0.6138% | 23.6% |  |
| 2014-04-25 | CVLT@2006-09-22 | CVLT | 0.01798 | -30.7% | -0.5512% | 21.2% |  |
| 2017-11-09 | OSTK@2004-01-02 | OSTK | -0.01753 | 30.7% | -0.5378% | 20.7% |  |
| 2020-04-22 | SNAP@2017-03-02 | SNAP | -0.01421 | 36.7% | -0.5219% | 20.1% |  |
| 2012-05-02 | SMSC@2004-01-02 | SMSC | -0.01260 | 38.8% | -0.4894% | 18.8% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| nan | 2.41 | -0.21 |

## Trials

Trials in this window, every evaluation counted: **58,410**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
