# r2_ps62_weekly_lag_cont__pair4

Post-hoc (from the lag profile): mean z at lags 5m and 5m+1, m = 1..4 (bars t-4, t-5, t-9, t-10, ...).

Family PS, catalogue idea PS62; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.06** |
| Sharpe, gross, unsmoothed | -0.17 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | -0.33 / 0.23 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.05 / -0.20 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -1002% / 14% / 146% |
| rank IC (1 session ahead), mean | 0.0017 |
| IC information ratio, annualised | 0.46 |
| IC t-stat (Newey-West, 10 lags) | 1.32 |
| years with positive IC | 60% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0017 / 1.32 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.50 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.06 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.21 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.21 |
| Sharpe, net, traded one session later | -0.19 |
| Sharpe, net of the cost model ($100M) | -0.56 |
| annual return, net of 5 bps | -0.93% |
| daily turnover | 7.5% |
| cost-model cost a year | 2.55% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.40% / -0.13% |
| beta to the equal-weighted market | -0.03 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.91.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.06 | -0.02 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | -0.17 | -0.04 |
| residual Sharpe after momentum and reversal | -0.33 | 0.00 |
| Sharpe, gross, returns clipped at ±30% | 0.05 | -0.00 |
| rank IC x 100 | 0.17 | 0.22 |
| IC t-stat | 1.32 | 1.22 |
| P&L t-stat, gross, unsmoothed | -0.50 | -0.14 |
| Sharpe, gross, best-net half-life | 0.06 | -0.02 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.21 | -0.22 |
| best-net half-life | 60 | 60 |
| style R² | 0.79 | 0.75 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.06 | **-0.33** | 0.87 | -0.18 | 0.78 |
| unsmoothed (h0) | -0.17 | 0.23 | 0.11 | -0.37 | 0.34 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.15 | -0.25 | 0.09 | 0.07 | -0.04 | -0.13 | 0.80 | 0.12 | 0.31 | 0.31 | -0.34 | -0.37 | -0.30 | -0.28 | 0.22 | 0.79 | -0.57 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -4.96 | -0.17 | -12.53% | 11.85% | 94.0% |
| 2 | -2.49 | -0.52 | -7.60% | 5.75% | 45.6% |
| 5 | -1.63 | -0.59 | -5.29% | 3.14% | 24.9% |
| 10 | -1.15 | -0.47 | -3.99% | 2.09% | 16.6% |
| 20 | -0.71 | -0.27 | -2.75% | 1.47% | 11.7% |
| 40 | -0.37 | -0.06 | -1.59% | 1.09% | 8.7% |
| 60 | -0.21 | 0.06 | -0.93% | 0.95% | 7.5% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.17 | 0.06 | 0.00 | -0.13 | -0.10 | 0.09 | 0.14 | 0.09 | -0.15 | -0.15 | 0.06 | 0.22 | 0.27 | 0.08 | -0.07 | 0.01 | 0.21 | 0.35 | 0.23 | 0.09 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.47 | -1.15 | -1.51 | -0.02 | -8.23 | -1.15 | -1.51 |
| 2013 | 0.20 | 0.77 | 0.36 | 0.54 | -8.60 | 0.77 | 0.36 |
| 2014 | -0.11 | 0.61 | 0.26 | 0.08 | -6.37 | 0.61 | 0.26 |
| 2015 | 0.78 | 1.30 | 1.07 | 1.11 | -3.95 | 1.30 | 1.07 |
| 2016 | -0.38 | -1.60 | -1.95 | -1.03 | -7.04 | -1.60 | -1.95 |
| 2017 | -0.26 | 0.24 | -0.10 | -0.92 | -7.92 | 0.24 | -0.10 |
| 2018 | 0.41 | 1.00 | 0.69 | 0.36 | -6.36 | 1.00 | 0.69 |
| 2019 | -0.43 | -0.95 | -1.25 | -1.09 | -7.37 | -0.95 | -1.25 |
| 2020 | 0.78 | 0.02 | -0.13 | 0.11 | -2.27 | 0.02 | -0.13 |
| 2021 | 0.22 | 0.11 | -0.14 | -1.02 | -4.90 | 0.11 | -0.14 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.06

- Top 1% of name-days: -1002% of the gross P&L (14% of the absolute contributions); top 10 names: 146%.
- Returns clipped at ±30%: gross Sharpe 0.05 (return a year 0.23% against 0.26%).
- Against the market: long side 0.40% a year (Sharpe 0.16), short side -0.13% (Sharpe -0.06; positive = its names lagged the market); long share 150%. Raw: long 8.25%, short -7.99%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -161% | -0.42% | -0.30 | 0.33 |
| mid | 232% | 0.61% | 0.33 | 0.34 |
| high | 28% | 0.07% | 0.04 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ICPT@2012-10-11 | ICPT | 0.083% | 31.4% | 2014 |
| GME@2004-01-02 | GME | 0.053% | 20.0% | 2285 |
| TNDM@2013-11-14 | TNDM | 0.051% | 19.6% | 903 |
| ALLK@2018-07-19 | ALLK | -0.044% | -16.8% | 610 |
| SDRL@2010-04-15 | SDRL | 0.044% | 16.8% | 1151 |
| NVDA@2004-01-02 | NVDA | 0.041% | 15.6% | 2517 |
| WTW@2004-01-02 | WW | 0.040% | 15.1% | 2411 |
| ENPH@2012-03-30 | ENPH | 0.039% | 14.9% | 989 |
| AXSM@2015-11-19 | AXSM | 0.038% | 14.6% | 695 |
| SHOP@2015-05-21 | SHOP | 0.038% | 14.4% | 1407 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2012-10-11 | ICPT | 0.00244 | 281.1% | 0.6847% | 26.1% |  |
| 2019-08-05 | ALLK@2018-07-19 | ALLK | -0.00291 | 110.5% | -0.3213% | -12.3% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00094 | 295.4% | -0.2789% | -10.6% |  |
| 2021-07-26 | DNJR@2018-03-20 | BTBT | -0.00254 | 109.7% | -0.2788% | -10.6% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00129 | 171.6% | -0.2209% | -8.4% |  |
| 2018-09-27 | GERN@2004-01-02 | GERN | 0.00311 | -62.9% | -0.1957% | -7.5% |  |
| 2021-02-24 | GME@2004-01-02 | GME | 0.00188 | 103.9% | 0.1950% | 7.4% |  |
| 2021-06-02 | KOSS@2004-01-02 | KOSS | 0.00272 | 68.6% | 0.1868% | 7.1% |  |
| 2021-02-02 | AMC@2013-12-18 | AMC | 0.00403 | -41.2% | -0.1661% | -6.3% |  |
| 2017-11-09 | OSTK@2004-01-02 | OSTK | 0.00529 | 30.7% | 0.1621% | 6.2% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.17

- Top 1% of name-days: 231% of the gross P&L (12% of the absolute contributions); top 10 names: 24%.
- Returns clipped at ±30%: gross Sharpe -0.20 (return a year -0.50% against -0.43%).
- Against the market: long side -0.21% a year (Sharpe -0.16), short side -0.23% (Sharpe -0.17; positive = its names lagged the market); long share 47%. Raw: long 7.67%, short -8.10%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -19% | 0.08% | 0.08 | 0.34 |
| mid | -6% | 0.03% | 0.02 | 0.34 |
| high | 125% | -0.54% | -0.45 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| OMER@2009-10-08 | OMER | -0.035% | 8.1% | 1742 |
| ITCI@2014-01-31 | ITCI | 0.032% | -7.5% | 1595 |
| PBYI@2012-10-19 | PBYI | 0.032% | -7.5% | 1951 |
| MGNX@2013-10-10 | MGNX | -0.030% | 7.1% | 1742 |
| PRTA@2012-12-21 | PRTA | 0.030% | -6.9% | 1911 |
| TGI@2004-01-02 | TGI | -0.028% | 6.5% | 2517 |
| SIG@2004-11-16 | SIG | -0.026% | 6.1% | 2517 |
| GLNG@2004-01-02 | GLNG | -0.026% | 6.0% | 2517 |
| GBX@2004-01-02 | GBX | -0.025% | 5.8% | 2517 |
| MUR@2004-01-02 | MUR | -0.025% | 5.8% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00127 | 295.4% | 0.3767% | -8.8% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00111 | 230.9% | -0.2559% | 6.0% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | 0.00123 | 193.5% | 0.2384% | -5.6% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00097 | 171.6% | -0.1666% | 3.9% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | 0.00165 | 95.2% | 0.1569% | -3.7% |  |
| 2020-03-19 | DSW@2005-06-29 | DBI | 0.00150 | 85.2% | 0.1279% | -3.0% |  |
| 2021-03-25 | GME@2004-01-02 | GME | 0.00215 | 52.7% | 0.1131% | -2.6% |  |
| 2013-07-15 | LEAP@2005-06-29 | LEAP | 0.00095 | 112.4% | 0.1063% | -2.5% |  |
| 2020-12-14 | ARVN@2018-09-27 | ARVN | 0.00105 | 95.1% | 0.0999% | -2.3% |  |
| 2019-08-01 | TCB@2004-01-02 | TCF | 0.00103 | 92.6% | 0.0953% | -2.2% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.23 | 0.19 | 0.09 |

## Trials

Trials in this window, every evaluation counted: **72,760**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
