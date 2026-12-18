# r2_fc1_growth_accel_sur__acc2_gp

Two-quarter gross-profit acceleration: g - g[2], g = SD4(gross profit) / assets[4]; held 60 sessions from the 10-Q.

Family FU-C, catalogue idea FC1; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=40)** | **0.43** |
| Sharpe, gross, unsmoothed | 0.35 |
| Sharpe, gross, after momentum and reversal (h=40 / h0) | 0.29 / 0.21 |
| Sharpe, gross, returns clipped at ±30% (h=40 / h0) | 0.48 / 0.46 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -77% / 13% / 2% |
| rank IC (1 session ahead), mean | 0.0046 |
| IC information ratio, annualised | 1.67 |
| IC t-stat (Newey-West, 10 lags) | 5.16 |
| years with positive IC | 100% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0046 / 5.16 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.16 |
| best-net smoothing half-life (sessions) | 40 |
| Sharpe, gross, best-net half-life | 0.43 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.12 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.12 |
| Sharpe, net, traded one session later | 0.12 |
| Sharpe, net of the cost model ($100M) | -0.24 |
| annual return, net of 5 bps | 0.25% |
| daily turnover | 3.0% |
| cost-model cost a year | 1.11% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.36% / -0.51% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 48% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.93.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.43 | 0.32 |
| best-gross half-life | 40 | 0 |
| Sharpe, gross, unsmoothed | 0.35 | 0.32 |
| residual Sharpe after momentum and reversal | 0.29 | 0.36 |
| Sharpe, gross, returns clipped at ±30% | 0.48 | 0.42 |
| rank IC x 100 | 0.46 | 0.52 |
| IC t-stat | 5.16 | 5.00 |
| P&L t-stat, gross, unsmoothed | 1.16 | 1.03 |
| Sharpe, gross, best-net half-life | 0.43 | 0.23 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.12 | -0.02 |
| best-net half-life | 40 | 40 |
| style R² | 0.40 | 0.44 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=40) | 0.43 | **0.29** | 0.26 | -0.02 | 0.35 |
| unsmoothed (h0) | 0.35 | 0.21 | 0.23 | -0.02 | 0.29 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.04 | -0.08 | -0.03 | 0.01 | -0.01 | -0.08 | 0.55 | 0.02 | 0.02 | 0.18 | -0.16 | -0.14 | -0.07 | 0.01 | 0.13 | 0.40 | -0.09 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.29 | 0.35 | -0.56% | 0.99% | 7.9% |
| 2 | -0.15 | 0.34 | -0.29% | 0.71% | 5.6% |
| 5 | -0.00 | 0.42 | -0.01% | 0.59% | 4.7% |
| 10 | 0.05 | 0.40 | 0.10% | 0.46% | 3.6% |
| 20 | 0.05 | 0.38 | 0.09% | 0.42% | 3.3% |
| 40 | 0.12 | 0.43 | 0.25% | 0.38% | 3.0% |
| 60 | 0.04 | 0.34 | 0.08% | 0.37% | 2.9% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.46 | 0.47 | 0.44 | 0.44 | 0.45 | 0.44 | 0.42 | 0.42 | 0.43 | 0.42 | 0.41 | 0.38 | 0.40 | 0.41 | 0.39 | 0.41 | 0.44 | 0.42 | 0.43 | 0.39 |

## By year

Sharpe gross / net at the best-gross half-life (h=40), unsmoothed (h0) and at the best-net half-life (h=40).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.82 | 2.20 | 1.83 | 2.38 | 1.66 | 2.20 | 1.83 |
| 2013 | 0.11 | -0.59 | -1.13 | -0.48 | -1.56 | -0.59 | -1.13 |
| 2014 | 0.47 | 1.44 | 1.03 | 0.95 | -0.01 | 1.44 | 1.03 |
| 2015 | 0.82 | 0.85 | 0.52 | 1.40 | 0.61 | 0.85 | 0.52 |
| 2016 | 0.29 | -0.40 | -0.75 | -0.66 | -1.43 | -0.40 | -0.75 |
| 2017 | 0.62 | 2.59 | 2.23 | 1.77 | 0.91 | 2.59 | 2.23 |
| 2018 | 0.40 | -0.57 | -0.94 | -0.23 | -1.01 | -0.57 | -0.94 |
| 2019 | 0.17 | -1.64 | -1.99 | -0.82 | -1.54 | -1.64 | -1.99 |
| 2020 | 0.19 | -0.86 | -1.06 | -0.69 | -1.06 | -0.86 | -1.06 |
| 2021 | 0.75 | 2.07 | 1.82 | 1.17 | 0.64 | 2.07 | 1.82 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=40), gross Sharpe 0.43

- Top 1% of name-days: -77% of the gross P&L (13% of the absolute contributions); top 10 names: 2%.
- Returns clipped at ±30%: gross Sharpe 0.48 (return a year 0.96% against 0.88%).
- Against the market: long side 1.36% a year (Sharpe 0.68), short side -0.51% (Sharpe -0.30; positive = its names lagged the market); long share 161%. Raw: long 9.24%, short -8.36%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -2% | -0.02% | -0.02 | 0.34 |
| mid | 48% | 0.43% | 0.38 | 0.33 |
| high | 54% | 0.48% | 0.48 | 0.32 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | -0.147% | -16.7% | 2285 |
| GKOS@2015-06-25 | GKOS | -0.068% | -7.7% | 1329 |
| MU@2004-01-02 | MU | 0.066% | 7.5% | 2449 |
| UNT@2004-01-02 | UNT | 0.058% | 6.6% | 1220 |
| ENDP@2004-01-02 | ENDP | -0.058% | -6.6% | 949 |
| LL@2007-11-09 | LL | 0.057% | 6.5% | 1930 |
| CCw@2015-06-19 | CC | 0.056% | 6.4% | 1358 |
| ZGNX@2010-11-23 | ZGNX | 0.054% | 6.1% | 280 |
| FIZ@2004-01-02 | FIZZ | 0.050% | 5.7% | 1471 |
| SFIX@2017-11-17 | SFIX | -0.050% | -5.7% | 708 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | 0.00238 | 172.2% | 0.4100% | 4.7% |  |
| 2021-01-27 | GME@2004-01-02 | GME | -0.00241 | 134.8% | -0.3244% | -3.7% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | -0.00197 | 146.0% | -0.2881% | -3.3% |  |
| 2021-02-24 | GME@2004-01-02 | GME | -0.00258 | 103.9% | -0.2680% | -3.0% |  |
| 2019-02-25 | ONCE@2015-01-30 | ONCE | -0.00197 | 120.1% | -0.2367% | -2.7% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | 0.00154 | 151.2% | 0.2335% | 2.7% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | 0.00133 | 170.8% | 0.2263% | 2.6% |  |
| 2021-01-26 | GME@2004-01-02 | GME | -0.00242 | 92.7% | -0.2244% | -2.6% |  |
| 2020-09-03 | AKBA@2014-03-20 | AKBA | -0.00274 | -73.5% | 0.2014% | 2.3% |  |
| 2020-03-19 | DSW@2005-06-29 | DBI | -0.00210 | 85.2% | -0.1786% | -2.0% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.35

- Top 1% of name-days: -143% of the gross P&L (12% of the absolute contributions); top 10 names: -9%.
- Returns clipped at ±30%: gross Sharpe 0.46 (return a year 0.88% against 0.69%).
- Against the market: long side 1.37% a year (Sharpe 0.70), short side -0.72% (Sharpe -0.44; positive = its names lagged the market); long share 210%. Raw: long 9.25%, short -8.56%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -14% | -0.09% | -0.09 | 0.34 |
| mid | 44% | 0.30% | 0.29 | 0.33 |
| high | 69% | 0.47% | 0.46 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | -0.117% | -17.1% | 2087 |
| MU@2004-01-02 | MU | 0.080% | 11.7% | 2215 |
| OMER@2009-10-08 | OMER | -0.076% | -11.1% | 1387 |
| FSLR@2006-11-17 | FSLR | 0.068% | 10.0% | 2270 |
| W@2014-10-02 | W | -0.066% | -9.6% | 1295 |
| TLRY@2018-07-19 | TLRY | -0.060% | -8.7% | 377 |
| TSLA@2010-06-29 | TSLA | 0.056% | 8.2% | 2121 |
| CODX@2017-07-12 | CODX | 0.051% | 7.5% | 397 |
| SFIX@2017-11-17 | SFIX | -0.049% | -7.2% | 645 |
| OSTK@2004-01-02 | OSTK | 0.049% | 7.2% | 1715 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-02-24 | GME@2004-01-02 | GME | -0.00364 | 103.9% | -0.3785% | -5.5% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | 0.00191 | 151.2% | 0.2893% | 4.2% |  |
| 2021-01-27 | GME@2004-01-02 | GME | -0.00198 | 134.8% | -0.2664% | -3.9% |  |
| 2018-10-30 | ESIO@2004-01-02 | ESIO | -0.00292 | 91.1% | -0.2662% | -3.9% |  |
| 2020-09-14 | IMMU@2004-01-02 | IMMU | 0.00259 | 98.0% | 0.2535% | 3.7% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | -0.00193 | 130.0% | -0.2507% | -3.7% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | -0.00164 | 146.0% | -0.2396% | -3.5% |  |
| 2018-02-13 | TACX@2004-01-27 | HMNY | 0.00614 | -32.0% | -0.1966% | -2.9% |  |
| 2021-01-26 | GME@2004-01-02 | GME | -0.00194 | 92.7% | -0.1797% | -2.6% |  |
| 2021-11-05 | DCPH@2017-09-28 | DCPH | -0.00235 | -75.5% | 0.1774% | 2.6% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.23 | 0.39 | 0.73 |

## Trials

Trials in this window, every evaluation counted: **55,974**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
