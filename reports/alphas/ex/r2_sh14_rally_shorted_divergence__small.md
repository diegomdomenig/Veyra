# r2_sh14_rally_shorted_divergence__small

SH14: a month-long rise with shorting rising into it reverses, one with shorting falling stands; raw = -up * T, up = max(RR_s / (sigma_63 sqrt s), 0) with RR_s the industry-relative (leave-one-out SIC2) log return over s sessions, T = SH4's trend of the daily FINRA logit short ratio q* (mean over the s sessions against the mean of the l sessions before, in units of their sd / sqrt s, clipped to +-5); 0 where RR_s <= 0; (s, l) = (21, 126) unless stated; FINRA files and bars through t-1; (21, 126), traded in the less liquid half only (63-session dollar volume through t-1; the catalogue's half S squeeze doubt).

Family SH, catalogue idea SH14; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=10)** | **0.50** |
| Sharpe, gross, unsmoothed | 0.13 |
| Sharpe, gross, after momentum and reversal (h=10 / h0) | 0.49 / 0.06 |
| Sharpe, gross, returns clipped at ±30% (h=10 / h0) | 0.63 / 0.17 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 61% / 15% / 17% |
| rank IC (1 session ahead), mean | -0.0003 |
| IC information ratio, annualised | -0.14 |
| IC t-stat (Newey-West, 10 lags) | -0.48 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 50% |
| event IC (scored names only), mean / t-stat | -0.0009 / -1.00 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.41 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.44 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.10 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.42 |
| Sharpe, net, traded one session later | -0.09 |
| Sharpe, net of the cost model ($100M) | -0.99 |
| annual return, net of 5 bps | -0.15% |
| daily turnover | 4.5% |
| cost-model cost a year | 1.93% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.24% / 0.44% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.95.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.50 | 0.50 |
| best-gross half-life | 10 | 10 |
| Sharpe, gross, unsmoothed | 0.13 | 0.15 |
| residual Sharpe after momentum and reversal | 0.49 | 0.46 |
| Sharpe, gross, returns clipped at ±30% | 0.63 | 0.61 |
| rank IC x 100 | -0.03 | -0.06 |
| IC t-stat | -0.48 | -0.93 |
| P&L t-stat, gross, unsmoothed | 0.41 | 0.45 |
| Sharpe, gross, best-net half-life | 0.44 | 0.37 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.10 | -0.14 |
| best-net half-life | 60 | 60 |
| style R² | 0.04 | 0.07 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=10) | 0.50 | **0.49** | -0.01 | 0.01 | 0.00 |
| unsmoothed (h0) | 0.13 | 0.06 | -0.00 | 0.04 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.11 | -0.09 | 0.02 | 0.07 | -0.03 | 0.06 | -0.05 | -0.06 | -0.06 | 0.07 | -0.00 | -0.01 | -0.04 | 0.00 | 0.02 | 0.04 | -0.07 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -2.73 | 0.13 | -4.21% | 4.16% | 33.0% |
| 2 | -1.24 | 0.31 | -1.89% | 2.11% | 16.8% |
| 5 | -0.68 | 0.47 | -1.02% | 1.48% | 11.7% |
| 10 | -0.42 | 0.50 | -0.62% | 1.11% | 8.8% |
| 20 | -0.27 | 0.46 | -0.40% | 0.83% | 6.6% |
| 40 | -0.15 | 0.45 | -0.23% | 0.64% | 5.1% |
| 60 | -0.10 | 0.44 | -0.15% | 0.57% | 4.5% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.03 | -0.01 | -0.04 | 0.04 | 0.02 | 0.01 | 0.02 | 0.01 | 0.06 | 0.05 | 0.05 | -0.03 | 0.04 | 0.04 | 0.05 | -0.02 | -0.05 | -0.03 | -0.04 | -0.01 |

## By year

Sharpe gross / net at the best-gross half-life (h=10), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.09 | -0.22 | -1.22 | -0.41 | -3.72 | 0.74 | 0.13 |
| 2013 | 0.10 | 1.16 | 0.07 | 0.53 | -3.07 | -0.27 | -0.94 |
| 2014 | 0.07 | 2.24 | 1.18 | 1.52 | -1.75 | 1.34 | 0.71 |
| 2015 | -0.05 | 0.01 | -0.92 | 0.17 | -3.05 | -0.58 | -1.07 |
| 2016 | -0.02 | -0.00 | -0.94 | -0.61 | -3.69 | 0.58 | 0.05 |
| 2017 | 0.13 | -0.95 | -1.93 | 0.91 | -2.10 | -0.55 | -1.11 |
| 2018 | -0.20 | 1.78 | 0.86 | 0.87 | -1.92 | 1.66 | 1.09 |
| 2019 | 0.12 | 0.38 | -0.47 | 0.11 | -2.45 | 0.32 | -0.26 |
| 2020 | -0.37 | 0.49 | -0.25 | -0.94 | -3.10 | 0.69 | 0.28 |
| 2021 | 0.04 | 0.33 | -0.53 | -0.20 | -2.83 | 0.58 | 0.04 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=10), gross Sharpe 0.50

- Top 1% of name-days: 61% of the gross P&L (15% of the absolute contributions); top 10 names: 17%.
- Returns clipped at ±30%: gross Sharpe 0.63 (return a year 0.88% against 0.74%).
- Against the market: long side -0.06% a year (Sharpe -0.03), short side 0.81% (Sharpe 0.43; positive = its names lagged the market); long share -8%. Raw: long 7.81%, short -7.06%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -17% | -0.12% | -0.09 | 0.63 |
| mid | 114% | 0.85% | 0.87 | 0.36 |
| high | 2% | 0.02% | 0.37 | 0.00 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| PLT@2004-01-02 | POLY | 0.073% | 9.9% | 2517 |
| OSTK@2004-01-02 | OSTK | 0.063% | 8.5% | 1506 |
| ESPR@2013-06-26 | ESPR | -0.052% | -7.0% | 1748 |
| PRTA@2012-12-21 | PRTA | -0.052% | -7.0% | 1897 |
| PTCT@2013-06-20 | PTCT | 0.051% | 6.9% | 1812 |
| CMTL@2004-01-02 | CMTL | 0.048% | 6.4% | 2517 |
| VIVO@2004-01-02 | VIVO | -0.047% | -6.3% | 2517 |
| DERM@2014-10-03 |  | 0.045% | 6.1% | 741 |
| LAD@2004-01-02 | LAD | -0.045% | -6.0% | 2517 |
| AXSM@2015-11-19 | AXSM | 0.044% | 6.0% | 681 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00211 | 193.5% | -0.4073% | -5.5% |  |
| 2019-02-25 | ONCE@2015-01-30 | ONCE | -0.00280 | 120.1% | -0.3359% | -4.5% |  |
| 2013-07-15 | LEAP@2005-06-29 | LEAP | 0.00260 | 112.4% | 0.2922% | 3.9% |  |
| 2013-09-25 | MAKO@2008-02-14 | MAKO | 0.00339 | 82.2% | 0.2786% | 3.8% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | -0.00159 | 145.0% | -0.2303% | -3.1% |  |
| 2017-03-20 | ESPR@2013-06-26 | ESPR | -0.00309 | 74.1% | -0.2292% | -3.1% |  |
| 2021-07-20 | ARDX@2014-06-19 | ARDX | 0.00294 | -73.9% | -0.2172% | -2.9% |  |
| 2019-12-16 | AXSM@2015-11-19 | AXSM | 0.00304 | 70.5% | 0.2147% | 2.9% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | -0.00125 | 168.1% | -0.2104% | -2.8% |  |
| 2014-03-21 | ECYT@2011-02-04 | ECYT | -0.00220 | 92.4% | -0.2032% | -2.7% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.13

- Top 1% of name-days: -61% of the gross P&L (13% of the absolute contributions); top 10 names: 22%.
- Returns clipped at ±30%: gross Sharpe 0.17 (return a year 0.25% against 0.20%).
- Against the market: long side -0.48% a year (Sharpe -0.23), short side 0.69% (Sharpe 0.31; positive = its names lagged the market); long share -234%. Raw: long 7.40%, short -7.20%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -211% | -0.42% | -0.31 | 0.65 |
| mid | 307% | 0.61% | 0.61 | 0.35 |
| high | 4% | 0.01% | 0.34 | 0.00 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| PLT@2004-01-02 | POLY | 0.063% | 31.3% | 2470 |
| DERM@2014-10-03 | DERM | 0.056% | 27.8% | 717 |
| GBX@2004-01-02 | GBX | 0.055% | 27.7% | 2181 |
| OMER@2009-10-08 | OMER | -0.053% | -26.4% | 1728 |
| AERI@2013-10-25 | AERI | 0.050% | 24.9% | 1555 |
| DVAX@2004-02-19 | DVAX | 0.045% | 22.6% | 743 |
| MGNX@2013-10-10 | MGNX | -0.045% | -22.3% | 1645 |
| ESPR@2013-06-26 | ESPR | -0.043% | -21.3% | 1191 |
| QURE@2014-02-05 | QURE | -0.042% | -21.2% | 1122 |
| ANAB@2017-01-26 | ANAB | -0.041% | -20.7% | 854 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00278 | 193.5% | -0.5375% | -26.9% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00182 | 230.9% | -0.4214% | -21.1% |  |
| 2019-02-25 | ONCE@2015-01-30 | ONCE | -0.00241 | 120.1% | -0.2895% | -14.5% |  |
| 2013-07-15 | LEAP@2005-06-29 | LEAP | 0.00239 | 112.4% | 0.2683% | 13.4% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | -0.00140 | 168.1% | -0.2358% | -11.8% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | 0.00132 | 172.2% | 0.2275% | 11.4% |  |
| 2013-09-25 | MAKO@2008-02-14 | MAKO | 0.00248 | 82.2% | 0.2038% | 10.2% |  |
| 2014-09-15 | AVN@2004-01-02 | AVNR | 0.00238 | 85.3% | 0.2034% | 10.2% |  |
| 2021-12-22 | ALLK@2018-07-19 | ALLK | 0.00224 | -89.9% | -0.2014% | -10.1% | yes |
| 2020-09-08 | CRBP@2015-04-16 | CRBP | -0.00261 | -75.9% | 0.1981% | 9.9% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.08 | 0.06 | 0.02 |

## Trials

Trials in this window, every evaluation counted: **52,768**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
