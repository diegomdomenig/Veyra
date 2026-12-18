# r2_ow23_forced_vs_chosen_selling__mf_h21_dlate

13F implied flows of active filers (10-500 positions): forced sellers (outflow <= -15%, cut >= 60% of positions) vs chosen sales (flow >= -5%, cut <= 40%); mutual-fund advisers, live 21 sessions, reports known after 35 days.

Family OW, catalogue idea OW23; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.32** |
| Sharpe, gross, unsmoothed | 0.24 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.38 / 0.26 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.34 / 0.25 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 2% / 18% / -48% |
| rank IC (1 session ahead), mean | 0.0009 |
| IC information ratio, annualised | 0.23 |
| IC t-stat (Newey-West, 10 lags) | 0.54 |
| years with positive IC | 60% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0009 / 0.53 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.77 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.32 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.08 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.08 |
| Sharpe, net, traded one session later | -0.09 |
| Sharpe, net of the cost model ($100M) | -0.48 |
| annual return, net of 5 bps | -0.11% |
| daily turnover | 2.8% |
| cost-model cost a year | 0.96% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.15% / 0.34% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 51% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.93.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.32 | 0.39 |
| best-gross half-life | 60 | 0 |
| Sharpe, gross, unsmoothed | 0.24 | 0.39 |
| residual Sharpe after momentum and reversal | 0.38 | 0.46 |
| Sharpe, gross, returns clipped at ±30% | 0.34 | 0.39 |
| rank IC x 100 | 0.09 | -0.05 |
| IC t-stat | 0.54 | -0.36 |
| P&L t-stat, gross, unsmoothed | 0.77 | 1.26 |
| Sharpe, gross, best-net half-life | 0.32 | 0.32 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.08 | -0.03 |
| best-net half-life | 60 | 60 |
| style R² | 0.04 | 0.08 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.32 | **0.38** | -0.02 | -0.02 | 0.00 |
| unsmoothed (h0) | 0.24 | 0.26 | -0.01 | -0.01 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.00 | 0.02 | -0.09 | -0.05 | 0.06 | 0.01 | -0.05 | 0.06 | -0.09 | 0.03 | 0.10 | 0.03 | 0.09 | 0.02 | -0.09 | 0.04 | -0.08 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.12 | 0.24 | -1.69% | 1.92% | 15.3% |
| 2 | -0.80 | 0.14 | -1.23% | 1.30% | 10.3% |
| 5 | -0.66 | 0.18 | -1.03% | 1.14% | 9.0% |
| 10 | -0.76 | 0.03 | -1.22% | 1.07% | 8.5% |
| 20 | -0.13 | 0.32 | -0.20% | 0.46% | 3.6% |
| 40 | -0.12 | 0.30 | -0.18% | 0.38% | 3.0% |
| 60 | -0.08 | 0.32 | -0.11% | 0.35% | 2.8% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.09 | 0.20 | 0.12 | 0.07 | 0.07 | 0.05 | 0.05 | -0.00 | -0.02 | -0.04 | 0.06 | 0.10 | -0.00 | -0.15 | -0.11 | 0.11 | 0.17 | 0.09 | 0.25 | 0.43 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.26 | -0.40 | -0.91 | 0.48 | -1.30 | -0.40 | -0.91 |
| 2013 | -0.12 | -0.20 | -0.64 | -0.44 | -2.40 | -0.20 | -0.64 |
| 2014 | -0.64 | -0.18 | -0.66 | 1.07 | -0.81 | -0.18 | -0.66 |
| 2015 | 0.15 | 1.00 | 0.52 | -0.03 | -1.59 | 1.00 | 0.52 |
| 2016 | 0.33 | -0.04 | -0.49 | 1.04 | -0.28 | -0.04 | -0.49 |
| 2017 | 0.99 | 1.84 | 1.37 | 0.91 | -0.67 | 1.84 | 1.37 |
| 2018 | -0.14 | 0.72 | 0.30 | 1.56 | 0.06 | 0.72 | 0.30 |
| 2019 | 0.03 | 0.18 | -0.23 | -0.87 | -2.20 | 0.18 | -0.23 |
| 2020 | 0.34 | -0.89 | -1.25 | -1.75 | -2.57 | -0.89 | -1.25 |
| 2021 | -0.25 | 1.23 | 0.96 | 1.09 | -0.03 | 1.23 | 0.96 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.32

- Top 1% of name-days: 2% of the gross P&L (18% of the absolute contributions); top 10 names: -48%.
- Returns clipped at ±30%: gross Sharpe 0.34 (return a year 0.50% against 0.49%).
- Against the market: long side 0.15% a year (Sharpe 0.14), short side 0.34% (Sharpe 0.27; positive = its names lagged the market); long share 31%. Raw: long 8.01%, short -7.53%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 60% | 0.29% | 0.29 | 0.32 |
| mid | 38% | 0.19% | 0.15 | 0.36 |
| high | 1% | 0.01% | 0.01 | 0.31 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| TTD@2016-09-21 | TTD | -0.064% | -13.2% | 1045 |
| BOOT@2014-10-30 | BOOT | -0.063% | -12.9% | 1471 |
| CTB@2004-01-02 |  | 0.055% | 11.3% | 2390 |
| BE@2018-07-25 | BE | -0.054% | -11.2% | 545 |
| CVETV@2019-02-05 | CVET | -0.054% | -11.1% | 481 |
| CONN@2004-01-02 | CONN | -0.053% | -10.9% | 1970 |
| PACB@2010-10-27 | PACB | -0.045% | -9.3% | 878 |
| GPAC@2015-10-29 | PRPL | 0.045% | 9.2% | 418 |
| TWLO@2016-06-23 | TWLO | -0.043% | -8.8% | 1109 |
| WAL@2005-06-30 | WAL | 0.041% | 8.5% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00229 | 145.0% | 0.3317% | 6.8% |  |
| 2013-11-12 | VNDA@2006-04-12 | VNDA | -0.00314 | 95.9% | -0.3010% | -6.2% |  |
| 2020-12-07 | KODK@2013-11-01 | KODK | 0.00472 | 59.9% | 0.2825% | 5.8% |  |
| 2019-12-09 | ARQL@2004-01-02 | ARQL | -0.00212 | 103.9% | -0.2199% | -4.5% |  |
| 2019-09-12 | AAVL@2014-07-31 | ADVM | -0.00423 | -50.3% | 0.2129% | 4.4% |  |
| 2013-12-05 | METH@2004-01-09 | MEI | -0.00493 | 43.1% | -0.2123% | -4.4% |  |
| 2018-04-23 | PRTA@2012-12-21 | PRTA | 0.00305 | -68.8% | -0.2097% | -4.3% |  |
| 2020-09-16 | GEB@2004-01-02 | INO | -0.00545 | 35.9% | -0.1956% | -4.0% |  |
| 2020-04-27 | CVETV@2019-02-05 | CVET | -0.00596 | 32.5% | -0.1937% | -4.0% |  |
| 2020-05-05 | AAVL@2014-07-31 | ADVM | -0.00502 | 38.3% | -0.1923% | -4.0% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.24

- Top 1% of name-days: 220% of the gross P&L (26% of the absolute contributions); top 10 names: -11%.
- Returns clipped at ±30%: gross Sharpe 0.25 (return a year 0.36% against 0.36%).
- Against the market: long side -0.31% a year (Sharpe -0.27), short side 0.66% (Sharpe 0.51; positive = its names lagged the market); long share -88%. Raw: long 2.37%, short -2.01%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -94% | -0.34% | -0.34 | 0.15 |
| mid | 342% | 1.23% | 0.97 | 0.17 |
| high | -147% | -0.53% | -0.60 | 0.19 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| AIMT@2015-08-06 | AIMT | -0.075% | -20.8% | 475 |
| NCLH@2013-01-18 | NCLH | -0.059% | -16.4% | 1057 |
| APOL@2004-01-02 |  | 0.058% | 16.1% | 657 |
| CLVS@2011-11-16 | CLVS | -0.055% | -15.1% | 987 |
| HOME@2016-08-04 | HOME | -0.046% | -12.7% | 330 |
| BOOT@2014-10-30 | BOOT | 0.045% | 12.6% | 744 |
| PRAA@2004-01-02 | PRAA | 0.045% | 12.4% | 1284 |
| PCR@2004-01-02 | TPC | 0.044% | 12.1% | 1284 |
| WTW@2004-01-02 | WW | 0.043% | 12.0% | 1216 |
| DECK@2004-01-02 | DECK | -0.042% | -11.7% | 1284 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00462 | 171.6% | -0.7935% | -22.1% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00362 | 145.0% | 0.5241% | 14.6% |  |
| 2015-11-06 | CAND@2004-01-02 | ICON | -0.00725 | -57.2% | 0.4152% | 11.5% |  |
| 2019-05-09 | STMP@2004-01-02 | STMP | -0.00701 | -55.8% | 0.3910% | 10.9% |  |
| 2020-12-09 | ITEK@2015-02-18 | RCKT | -0.00397 | 83.4% | -0.3308% | -9.2% |  |
| 2016-02-08 | APOL@2004-01-02 | APOL | 0.01309 | 24.0% | 0.3144% | 8.7% |  |
| 2019-06-06 | LJPC@2004-01-02 | LJPC | 0.00326 | 92.5% | 0.3013% | 8.4% |  |
| 2021-12-17 | NVTA@2015-02-12 | NVTA | -0.01526 | 18.5% | -0.2823% | -7.8% |  |
| 2012-11-12 | TIE@2004-01-02 | TIE | 0.00649 | 42.6% | 0.2767% | 7.7% |  |
| 2021-06-21 | RAVN@2004-01-02 | RAVN | -0.00561 | 49.3% | -0.2766% | -7.7% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.15 | 0.13 | -0.17 |

## Trials

Trials in this window, every evaluation counted: **28,520**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
