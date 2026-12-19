# r2_pa57_ll_big_small_ind__plain

PA57 on bars to t-1: matched-lag gamma (slope on the lead two sessions back) x the leaders' residual of t-1 / sd.

Family PX-A, catalogue idea PA57; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.10** |
| Sharpe, gross, unsmoothed | 0.10 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.17 / 0.17 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.20 / 0.20 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 172% / 13% / 5% |
| rank IC (1 session ahead), mean | 0.0007 |
| IC information ratio, annualised | 0.35 |
| IC t-stat (Newey-West, 10 lags) | 1.15 |
| years with positive IC | 60% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0007 / 1.15 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.33 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | -0.27 |
| Sharpe, net of 5 bps/side, best-net half-life | -1.50 |
| Sharpe, net of 5 bps/side, best-gross half-life | -9.54 |
| Sharpe, net, traded one session later | -1.48 |
| Sharpe, net of the cost model ($100M) | -4.73 |
| annual return, net of 5 bps | -2.90% |
| daily turnover | 16.9% |
| cost-model cost a year | 8.60% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.41% / -0.92% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 57% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.96.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.10 | 0.15 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.10 | 0.15 |
| residual Sharpe after momentum and reversal | 0.17 | 0.21 |
| Sharpe, gross, returns clipped at ±30% | 0.20 | 0.25 |
| rank IC x 100 | 0.07 | 0.08 |
| IC t-stat | 1.15 | 1.21 |
| P&L t-stat, gross, unsmoothed | 0.33 | 0.51 |
| Sharpe, gross, best-net half-life | -0.27 | -0.16 |
| Sharpe, net of 5 bps/side, best-net half-life | -1.50 | -1.35 |
| best-net half-life | 60 | 60 |
| style R² | 0.02 | 0.01 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.10 | **0.17** | -0.00 | -0.04 | 0.01 |
| unsmoothed (h0) | 0.10 | 0.17 | -0.00 | -0.04 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.00 | -0.01 | 0.02 | 0.03 | -0.00 | 0.04 | 0.05 | 0.04 | 0.08 | -0.03 | -0.05 | -0.03 | -0.06 | 0.02 | 0.04 | 0.02 | -1.52 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -9.54 | 0.10 | -15.67% | 15.58% | 123.6% |
| 2 | -6.27 | -0.13 | -10.86% | 10.38% | 82.4% |
| 5 | -4.47 | -0.22 | -7.63% | 7.01% | 55.6% |
| 10 | -3.37 | -0.35 | -5.86% | 5.01% | 39.8% |
| 20 | -2.42 | -0.30 | -4.34% | 3.56% | 28.2% |
| 40 | -1.75 | -0.27 | -3.31% | 2.55% | 20.2% |
| 60 | -1.50 | -0.27 | -2.90% | 2.13% | 16.9% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.07 | -0.04 | -0.01 | 0.01 | -0.02 | -0.03 | 0.00 | -0.00 | -0.01 | -0.14 | 0.01 | -0.07 | 0.06 | -0.05 | 0.08 | -0.03 | 0.07 | 0.05 | -0.04 | -0.04 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.09 | -0.64 | -13.22 | -0.64 | -13.22 | 0.31 | -1.24 |
| 2013 | 0.08 | 0.06 | -14.06 | 0.06 | -14.06 | 0.30 | -1.44 |
| 2014 | -0.11 | 0.04 | -12.16 | 0.04 | -12.16 | -2.28 | -3.43 |
| 2015 | -0.05 | 0.98 | -10.29 | 0.98 | -10.29 | 1.47 | 0.05 |
| 2016 | -0.12 | -0.75 | -11.20 | -0.75 | -11.20 | -0.55 | -2.04 |
| 2017 | 0.03 | 0.02 | -11.27 | 0.02 | -11.27 | 0.62 | -0.65 |
| 2018 | 0.04 | -0.89 | -12.59 | -0.89 | -12.59 | -0.59 | -1.77 |
| 2019 | -0.09 | -1.37 | -11.03 | -1.37 | -11.03 | 0.24 | -0.87 |
| 2020 | 0.52 | 0.97 | -4.37 | 0.97 | -4.37 | -0.61 | -1.40 |
| 2021 | 0.33 | 1.56 | -7.89 | 1.56 | -7.89 | -0.92 | -2.20 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.10

- Top 1% of name-days: 172% of the gross P&L (13% of the absolute contributions); top 10 names: 5%.
- Returns clipped at ±30%: gross Sharpe 0.20 (return a year 0.30% against 0.16%).
- Against the market: long side 0.28% a year (Sharpe 0.18), short side -0.11% (Sharpe -0.07; positive = its names lagged the market); long share 170%. Raw: long 8.16%, short -8.00%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 328% | 0.53% | 0.44 | 0.48 |
| mid | -174% | -0.28% | -0.26 | 0.44 |
| high | -54% | -0.09% | -0.20 | 0.08 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| PBYI@2012-10-19 | PBYI | -0.057% | -35.7% | 1386 |
| ONCE@2015-01-30 | ONCE | 0.053% | 33.2% | 648 |
| CBT@2004-01-02 | CBT | 0.053% | 32.7% | 2517 |
| INFN@2007-06-07 | INFN | -0.048% | -29.7% | 1798 |
| OSUR@2004-01-02 | OSUR | 0.047% | 29.4% | 1107 |
| ASPS@2009-08-10 | ASPS | -0.043% | -27.0% | 2095 |
| BECN@2004-09-23 | BECN | 0.043% | 27.0% | 2298 |
| MTDR@2012-02-02 | MTDR | 0.041% | 25.5% | 1863 |
| AVAV@2007-01-23 | AVAV | -0.041% | -25.2% | 2517 |
| PTCT@2013-06-20 | PTCT | -0.040% | -24.9% | 1679 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-02-25 | ONCE@2015-01-30 | ONCE | 0.00239 | 120.1% | 0.2876% | 17.9% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | -0.00135 | 172.2% | -0.2322% | -14.4% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | 0.00108 | 193.5% | 0.2083% | 13.0% |  |
| 2019-11-12 | SLDB@2018-01-26 | SLDB | -0.00276 | -74.4% | 0.2054% | 12.8% |  |
| 2013-07-15 | LEAP@2005-06-29 | LEAP | 0.00180 | 112.4% | 0.2018% | 12.6% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00117 | 171.6% | 0.2011% | 12.5% |  |
| 2019-12-09 | ARQL@2004-01-02 | ARQL | -0.00189 | 103.9% | -0.1962% | -12.2% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | -0.00145 | 130.4% | -0.1886% | -11.7% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00062 | 295.4% | -0.1844% | -11.5% |  |
| 2015-08-18 | OMER@2009-10-08 | OMER | -0.00236 | 72.0% | -0.1702% | -10.6% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.21 | -0.04 | -0.18 |

## Trials

Trials in this window, every evaluation counted: **85,444**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
