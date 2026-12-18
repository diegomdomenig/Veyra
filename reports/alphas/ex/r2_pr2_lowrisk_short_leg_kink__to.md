# r2_pr2_lowrisk_short_leg_kink__to

Only the turnover hinge (kink at 0.8).

Family PX-R, catalogue idea PR2; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **-0.10** |
| Sharpe, gross, unsmoothed | -0.22 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.01 / -0.16 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | -0.07 / -0.16 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 926% / 15% / 297% |
| rank IC (1 session ahead), mean | 0.0002 |
| IC information ratio, annualised | 0.06 |
| IC t-stat (Newey-West, 10 lags) | 0.22 |
| years with positive IC | 60% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0002 / 0.22 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.70 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | -0.10 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.33 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.33 |
| Sharpe, net, traded one session later | -0.34 |
| Sharpe, net of the cost model ($100M) | -0.59 |
| annual return, net of 5 bps | -0.82% |
| daily turnover | 2.6% |
| cost-model cost a year | 0.98% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.05% / -0.34% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 90% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.69.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | -0.10 | -0.12 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | -0.22 | -0.18 |
| residual Sharpe after momentum and reversal | 0.01 | 0.07 |
| Sharpe, gross, returns clipped at ±30% | -0.07 | -0.04 |
| rank IC x 100 | 0.02 | 0.31 |
| IC t-stat | 0.22 | 2.70 |
| P&L t-stat, gross, unsmoothed | -0.70 | -0.55 |
| Sharpe, gross, best-net half-life | -0.10 | -0.12 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.33 | -0.22 |
| best-net half-life | 60 | 60 |
| style R² | 0.67 | 0.85 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | -0.10 | **0.01** | -0.08 | -0.04 | 0.03 |
| unsmoothed (h0) | -0.22 | -0.16 | -0.07 | -0.01 | 0.02 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.04 | -0.04 | -0.32 | -0.08 | 0.16 | -0.77 | -0.15 | 0.03 | -0.01 | 0.09 | 0.12 | 0.08 | 0.15 | 0.06 | -0.18 | 0.67 | -0.11 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.62 | -0.22 | -1.52% | 0.74% | 5.8% |
| 2 | -0.53 | -0.22 | -1.31% | 0.51% | 4.1% |
| 5 | -0.50 | -0.22 | -1.22% | 0.44% | 3.5% |
| 10 | -0.46 | -0.20 | -1.14% | 0.40% | 3.2% |
| 20 | -0.43 | -0.18 | -1.06% | 0.37% | 2.9% |
| 40 | -0.38 | -0.14 | -0.94% | 0.34% | 2.7% |
| 60 | -0.33 | -0.10 | -0.82% | 0.33% | 2.6% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.02 | 0.02 | 0.02 | 0.01 | 0.02 | 0.03 | 0.02 | 0.02 | 0.03 | 0.03 | 0.03 | 0.03 | 0.02 | 0.02 | 0.01 | 0.01 | 0.00 | -0.01 | -0.02 | -0.01 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.22 | 0.40 | 0.16 | 0.44 | -0.02 | 0.40 | 0.16 |
| 2013 | 0.09 | -0.42 | -0.71 | -0.42 | -0.94 | -0.42 | -0.71 |
| 2014 | -0.28 | 0.75 | 0.50 | 0.86 | 0.36 | 0.75 | 0.50 |
| 2015 | -0.44 | 0.52 | 0.25 | 0.36 | -0.13 | 0.52 | 0.25 |
| 2016 | 0.15 | -0.09 | -0.36 | 0.04 | -0.45 | -0.09 | -0.36 |
| 2017 | 0.09 | 0.79 | 0.50 | 0.14 | -0.34 | 0.79 | 0.50 |
| 2018 | -0.35 | -0.08 | -0.38 | -0.88 | -1.39 | -0.08 | -0.38 |
| 2019 | 0.40 | 0.85 | 0.54 | 0.83 | 0.28 | 0.85 | 0.54 |
| 2020 | -0.23 | -2.35 | -2.53 | -2.04 | -2.31 | -2.35 | -2.53 |
| 2021 | 0.57 | 0.52 | 0.34 | 0.17 | -0.12 | 0.52 | 0.34 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe -0.10

- Top 1% of name-days: 926% of the gross P&L (15% of the absolute contributions); top 10 names: 297%.
- Returns clipped at ±30%: gross Sharpe -0.07 (return a year -0.18% against -0.24%).
- Against the market: long side 0.05% a year (Sharpe 0.03), short side -0.34% (Sharpe -0.12; positive = its names lagged the market); long share -17%. Raw: long 7.93%, short -8.17%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -1156% | 2.76% | 0.73 | 0.30 |
| mid | 448% | -1.07% | -0.57 | 0.34 |
| high | 808% | -1.93% | -0.77 | 0.36 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| TSLA@2010-06-29 | TSLA | -0.084% | 35.3% | 2517 |
| AVII@2004-01-02 | SRPT | -0.075% | 31.5% | 2282 |
| AMD@2004-01-02 | AMD | -0.075% | 31.3% | 1532 |
| NFLX@2004-01-02 | NFLX | -0.072% | 30.2% | 2517 |
| NVDA@2004-01-02 | NVDA | -0.071% | 29.7% | 2517 |
| MU@2004-01-02 | MU | -0.070% | 29.3% | 2517 |
| TTD@2016-09-21 | TTD | -0.069% | 28.9% | 1024 |
| CD@2004-01-02 | CAR | -0.066% | 27.5% | 1059 |
| TTWO@2004-01-02 | TTWO | -0.065% | 27.2% | 2517 |
| TWLO@2016-06-23 | TWLO | -0.062% | 25.9% | 1087 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00232 | 295.4% | 0.6856% | -28.7% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00197 | 171.6% | -0.3375% | 14.1% |  |
| 2016-08-08 | MFRM@2011-11-18 | MFRM | 0.00179 | 114.4% | 0.2043% | -8.6% |  |
| 2020-03-19 | GES@2004-01-02 | GES | -0.00145 | 124.5% | -0.1803% | 7.6% |  |
| 2013-07-15 | LEAP@2005-06-29 | LEAP | -0.00160 | 112.4% | -0.1802% | 7.5% |  |
| 2014-03-21 | ECYT@2011-02-04 | ECYT | 0.00189 | 92.4% | 0.1748% | -7.3% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00074 | 230.9% | 0.1718% | -7.2% |  |
| 2015-05-06 | GEVA@2011-11-04 | GEVA | 0.00146 | 112.2% | 0.1635% | -6.8% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | -0.00097 | 168.1% | -0.1623% | 6.8% |  |
| 2021-11-02 | CD@2004-01-02 | CAR | -0.00145 | 108.3% | -0.1568% | 6.6% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.22

- Top 1% of name-days: 433% of the gross P&L (14% of the absolute contributions); top 10 names: 114%.
- Returns clipped at ±30%: gross Sharpe -0.16 (return a year -0.38% against -0.53%).
- Against the market: long side -0.23% a year (Sharpe -0.13), short side -0.38% (Sharpe -0.14; positive = its names lagged the market); long share 37%. Raw: long 7.65%, short -8.18%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -460% | 2.44% | 0.66 | 0.29 |
| mid | 179% | -0.95% | -0.60 | 0.35 |
| high | 381% | -2.02% | -0.79 | 0.36 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| TSLA@2010-06-29 | TSLA | -0.092% | 17.4% | 2517 |
| AMD@2004-01-02 | AMD | -0.066% | 12.5% | 1532 |
| NFLX@2004-01-02 | NFLX | -0.061% | 11.5% | 2517 |
| MU@2004-01-02 | MU | -0.059% | 11.1% | 2517 |
| ETSY@2015-04-16 | ETSY | -0.057% | 10.7% | 1403 |
| NVDA@2004-01-02 | NVDA | -0.056% | 10.6% | 2517 |
| AVII@2004-01-02 | SRPT | -0.055% | 10.3% | 2282 |
| TTWO@2004-01-02 | TTWO | -0.054% | 10.2% | 2517 |
| TTD@2016-09-21 | TTD | -0.052% | 9.9% | 1024 |
| CROX@2006-02-08 | CROX | -0.052% | 9.9% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00185 | 295.4% | 0.5466% | -10.3% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00170 | 171.6% | -0.2916% | 5.5% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00143 | 193.5% | -0.2765% | 5.2% |  |
| 2016-08-08 | MFRM@2011-11-18 | MFRM | 0.00176 | 114.4% | 0.2014% | -3.8% |  |
| 2020-03-19 | GES@2004-01-02 | GES | -0.00150 | 124.5% | -0.1869% | 3.5% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | -0.00143 | 130.0% | -0.1861% | 3.5% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | -0.00099 | 172.2% | -0.1711% | 3.2% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | -0.00096 | 168.1% | -0.1621% | 3.1% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00068 | 230.9% | 0.1570% | -3.0% |  |
| 2013-07-15 | LEAP@2005-06-29 | LEAP | -0.00137 | 112.4% | -0.1540% | 2.9% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.23 | 0.37 | 0.19 |

## Trials

Trials in this window, every evaluation counted: **9,270**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
