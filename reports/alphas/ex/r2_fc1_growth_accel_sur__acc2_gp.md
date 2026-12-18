# r2_fc1_growth_accel_sur__acc2_gp

Two-quarter gross-profit acceleration: g - g[2], g = SD4(gross profit) / assets[4]; held 60 sessions from the 10-Q.

Family FU-C, catalogue idea FC1; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=40)** | **0.44** |
| Sharpe, gross, unsmoothed | 0.38 |
| Sharpe, gross, after momentum and reversal (h=40 / h0) | 0.31 / 0.24 |
| Sharpe, gross, returns clipped at ±30% (h=40 / h0) | 0.49 / 0.49 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -71% / 13% / 2% |
| rank IC (1 session ahead), mean | 0.0045 |
| IC information ratio, annualised | 1.64 |
| IC t-stat (Newey-West, 10 lags) | 5.09 |
| years with positive IC | 100% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0045 / 5.08 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.25 |
| best-net smoothing half-life (sessions) | 40 |
| Sharpe, gross, best-net half-life | 0.44 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.13 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.13 |
| Sharpe, net, traded one session later | 0.14 |
| Sharpe, net of the cost model ($100M) | -0.23 |
| annual return, net of 5 bps | 0.27% |
| daily turnover | 3.0% |
| cost-model cost a year | 1.11% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.34% / -0.48% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 48% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.93.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.44 | 0.34 |
| best-gross half-life | 40 | 0 |
| Sharpe, gross, unsmoothed | 0.38 | 0.34 |
| residual Sharpe after momentum and reversal | 0.31 | 0.39 |
| Sharpe, gross, returns clipped at ±30% | 0.49 | 0.44 |
| rank IC x 100 | 0.45 | 0.51 |
| IC t-stat | 5.09 | 4.91 |
| P&L t-stat, gross, unsmoothed | 1.25 | 1.10 |
| Sharpe, gross, best-net half-life | 0.44 | 0.24 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.13 | -0.02 |
| best-net half-life | 40 | 40 |
| style R² | 0.40 | 0.44 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=40) | 0.44 | **0.31** | 0.26 | -0.02 | 0.34 |
| unsmoothed (h0) | 0.38 | 0.24 | 0.23 | -0.02 | 0.29 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.04 | -0.08 | -0.03 | 0.01 | -0.01 | -0.08 | 0.54 | 0.02 | 0.02 | 0.18 | -0.16 | -0.14 | -0.07 | 0.01 | 0.13 | 0.40 | -0.07 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.27 | 0.38 | -0.51% | 0.99% | 7.9% |
| 2 | -0.13 | 0.36 | -0.26% | 0.71% | 5.6% |
| 5 | 0.01 | 0.43 | 0.01% | 0.59% | 4.7% |
| 10 | 0.06 | 0.42 | 0.13% | 0.46% | 3.6% |
| 20 | 0.06 | 0.39 | 0.12% | 0.42% | 3.3% |
| 40 | 0.13 | 0.44 | 0.27% | 0.38% | 3.0% |
| 60 | 0.05 | 0.35 | 0.09% | 0.37% | 2.9% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.45 | 0.46 | 0.44 | 0.43 | 0.44 | 0.42 | 0.41 | 0.41 | 0.42 | 0.41 | 0.40 | 0.38 | 0.39 | 0.40 | 0.39 | 0.41 | 0.43 | 0.42 | 0.42 | 0.38 |

## By year

Sharpe gross / net at the best-gross half-life (h=40), unsmoothed (h0) and at the best-net half-life (h=40).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.83 | 2.22 | 1.85 | 2.47 | 1.75 | 2.22 | 1.85 |
| 2013 | 0.05 | -0.78 | -1.32 | -0.65 | -1.73 | -0.78 | -1.32 |
| 2014 | 0.47 | 1.44 | 1.03 | 0.95 | -0.01 | 1.44 | 1.03 |
| 2015 | 0.83 | 0.93 | 0.60 | 1.48 | 0.69 | 0.93 | 0.60 |
| 2016 | 0.27 | -0.38 | -0.74 | -0.71 | -1.49 | -0.38 | -0.74 |
| 2017 | 0.61 | 2.55 | 2.19 | 1.75 | 0.90 | 2.55 | 2.19 |
| 2018 | 0.39 | -0.59 | -0.96 | -0.27 | -1.04 | -0.59 | -0.96 |
| 2019 | 0.18 | -1.64 | -2.00 | -0.75 | -1.46 | -1.64 | -2.00 |
| 2020 | 0.18 | -0.77 | -0.98 | -0.63 | -1.00 | -0.77 | -0.98 |
| 2021 | 0.73 | 2.06 | 1.80 | 1.21 | 0.67 | 2.06 | 1.80 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=40), gross Sharpe 0.44

- Top 1% of name-days: -71% of the gross P&L (13% of the absolute contributions); top 10 names: 2%.
- Returns clipped at ±30%: gross Sharpe 0.49 (return a year 0.98% against 0.90%).
- Against the market: long side 1.34% a year (Sharpe 0.67), short side -0.48% (Sharpe -0.28; positive = its names lagged the market); long share 155%. Raw: long 9.22%, short -8.32%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -4% | -0.04% | -0.04 | 0.34 |
| mid | 48% | 0.43% | 0.38 | 0.33 |
| high | 57% | 0.51% | 0.52 | 0.32 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | -0.146% | -16.2% | 2285 |
| GKOS@2015-06-25 | GKOS | -0.068% | -7.6% | 1329 |
| MU@2004-01-02 | MU | 0.066% | 7.4% | 2449 |
| ENDP@2004-01-02 | ENDP | -0.058% | -6.5% | 949 |
| UNT@2004-01-02 | UNT | 0.058% | 6.5% | 1220 |
| LL@2007-11-09 | LL | 0.057% | 6.3% | 1930 |
| CCw@2015-06-19 | CC | 0.056% | 6.2% | 1358 |
| ZGNX@2010-11-23 | ZGNX | 0.053% | 5.9% | 280 |
| FIZ@2004-01-02 | FIZZ | 0.050% | 5.6% | 1471 |
| SFIX@2017-11-17 | SFIX | -0.050% | -5.5% | 708 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | 0.00236 | 172.2% | 0.4071% | 4.5% |  |
| 2021-01-27 | GME@2004-01-02 | GME | -0.00239 | 134.8% | -0.3227% | -3.6% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | -0.00197 | 146.0% | -0.2874% | -3.2% |  |
| 2021-02-24 | GME@2004-01-02 | GME | -0.00258 | 103.9% | -0.2679% | -3.0% |  |
| 2019-02-25 | ONCE@2015-01-30 | ONCE | -0.00198 | 120.1% | -0.2372% | -2.6% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | 0.00136 | 170.8% | 0.2315% | 2.6% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | 0.00152 | 151.2% | 0.2303% | 2.6% |  |
| 2021-01-26 | GME@2004-01-02 | GME | -0.00241 | 92.7% | -0.2231% | -2.5% |  |
| 2020-09-03 | AKBA@2014-03-20 | AKBA | -0.00272 | -73.5% | 0.2000% | 2.2% |  |
| 2020-03-19 | DSW@2005-06-29 | DBI | -0.00210 | 85.2% | -0.1789% | -2.0% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.38

- Top 1% of name-days: -123% of the gross P&L (12% of the absolute contributions); top 10 names: -8%.
- Returns clipped at ±30%: gross Sharpe 0.49 (return a year 0.92% against 0.73%).
- Against the market: long side 1.36% a year (Sharpe 0.70), short side -0.67% (Sharpe -0.41; positive = its names lagged the market); long share 196%. Raw: long 9.25%, short -8.52%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -14% | -0.10% | -0.10 | 0.34 |
| mid | 44% | 0.32% | 0.30 | 0.33 |
| high | 70% | 0.51% | 0.50 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | -0.117% | -16.0% | 2087 |
| MU@2004-01-02 | MU | 0.080% | 11.0% | 2215 |
| OMER@2009-10-08 | OMER | -0.076% | -10.5% | 1387 |
| FSLR@2006-11-17 | FSLR | 0.069% | 9.4% | 2270 |
| W@2014-10-02 | W | -0.066% | -9.0% | 1295 |
| TLRY@2018-07-19 | TLRY | -0.059% | -8.1% | 377 |
| TSLA@2010-06-29 | TSLA | 0.057% | 7.8% | 2121 |
| CODX@2017-07-12 | CODX | 0.051% | 7.0% | 397 |
| OSTK@2004-01-02 | OSTK | 0.050% | 6.8% | 1715 |
| SFIX@2017-11-17 | SFIX | -0.049% | -6.8% | 645 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-02-24 | GME@2004-01-02 | GME | -0.00372 | 103.9% | -0.3867% | -5.3% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | 0.00189 | 151.2% | 0.2862% | 3.9% |  |
| 2021-01-27 | GME@2004-01-02 | GME | -0.00198 | 134.8% | -0.2664% | -3.7% |  |
| 2018-10-30 | ESIO@2004-01-02 | ESIO | -0.00292 | 91.1% | -0.2657% | -3.6% |  |
| 2020-09-14 | IMMU@2004-01-02 | IMMU | 0.00257 | 98.0% | 0.2518% | 3.5% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | -0.00193 | 130.0% | -0.2507% | -3.4% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | -0.00164 | 146.0% | -0.2391% | -3.3% |  |
| 2018-02-13 | TACX@2004-01-27 | HMNY | 0.00603 | -32.0% | -0.1931% | -2.7% |  |
| 2021-01-26 | GME@2004-01-02 | GME | -0.00194 | 92.7% | -0.1797% | -2.5% |  |
| 2021-11-05 | DCPH@2017-09-28 | DCPH | -0.00238 | -75.5% | 0.1796% | 2.5% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.22 | 0.37 | 0.73 |

## Trials

Trials in this window, every evaluation counted: **12,854**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
