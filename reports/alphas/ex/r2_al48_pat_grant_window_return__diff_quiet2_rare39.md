# r2_al48_pat_grant_window_return__diff_quiet2_rare39

AL48: market verdict on grant days, r_g = 3-day industry-adjusted return from the grant Tuesday / (sqrt 3 * sigma63), clipped +-4, usable from g+3; E_pat (5+ patents in 3 years); names in E without a grant week score 0; quiet grant weeks against quiet non-grant Tuesdays over 26 weeks; E_pat names with at most 39 grant weeks in the trailing 252 sessions only.

Family AL, catalogue idea AL48; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=40)** | **0.52** |
| Sharpe, gross, unsmoothed | 0.51 |
| Sharpe, gross, after momentum and reversal (h=40 / h0) | 0.47 / 0.49 |
| Sharpe, gross, returns clipped at ±30% (h=40 / h0) | 0.54 / 0.41 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 35% / 12% / 38% |
| rank IC (1 session ahead), mean | 0.0005 |
| IC information ratio, annualised | 0.19 |
| IC t-stat (Newey-West, 10 lags) | 0.59 |
| years with positive IC | 60% |
| share of names scored exactly 0 (sparse above 50%) | 16% |
| event IC (scored names only), mean / t-stat | 0.0003 / 0.37 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.61 |
| best-net smoothing half-life (sessions) | 40 |
| Sharpe, gross, best-net half-life | 0.52 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.19 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.19 |
| Sharpe, net, traded one session later | 0.20 |
| Sharpe, net of the cost model ($100M) | -0.17 |
| annual return, net of 5 bps | 0.36% |
| daily turnover | 2.8% |
| cost-model cost a year | 1.03% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 2.14% / -1.17% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 28% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.97.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.52 | 0.62 |
| best-gross half-life | 40 | 40 |
| Sharpe, gross, unsmoothed | 0.51 | 0.54 |
| residual Sharpe after momentum and reversal | 0.47 | 0.61 |
| Sharpe, gross, returns clipped at ±30% | 0.54 | 0.64 |
| rank IC x 100 | 0.05 | 0.08 |
| IC t-stat | 0.59 | 0.97 |
| P&L t-stat, gross, unsmoothed | 1.61 | 1.74 |
| Sharpe, gross, best-net half-life | 0.52 | 0.62 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.19 | 0.32 |
| best-net half-life | 40 | 40 |
| style R² | 0.01 | 0.03 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=40) | 0.52 | **0.47** | 0.00 | 0.03 | 0.00 |
| unsmoothed (h0) | 0.51 | 0.49 | -0.00 | 0.02 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.02 | 0.03 | -0.02 | -0.01 | -0.01 | 0.06 | -0.00 | -0.02 | -0.03 | 0.04 | 0.02 | 0.02 | 0.01 | 0.04 | -0.03 | 0.01 | 0.10 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.13 | 0.51 | -0.23% | 0.91% | 7.2% |
| 2 | 0.03 | 0.51 | 0.06% | 0.63% | 5.0% |
| 5 | 0.09 | 0.51 | 0.16% | 0.51% | 4.0% |
| 10 | 0.10 | 0.48 | 0.19% | 0.44% | 3.5% |
| 20 | 0.15 | 0.50 | 0.28% | 0.39% | 3.1% |
| 40 | 0.19 | 0.52 | 0.36% | 0.35% | 2.8% |
| 60 | 0.19 | 0.50 | 0.37% | 0.34% | 2.7% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.05 | 0.03 | 0.04 | 0.04 | 0.04 | 0.03 | 0.05 | 0.04 | 0.03 | 0.02 | 0.01 | -0.00 | 0.01 | 0.01 | 0.02 | 0.04 | 0.05 | 0.07 | 0.07 | 0.08 |

## By year

Sharpe gross / net at the best-gross half-life (h=40), unsmoothed (h0) and at the best-net half-life (h=40).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.31 | 0.17 | -0.17 | 0.53 | -0.14 | 0.17 | -0.17 |
| 2013 | 0.61 | 1.30 | 0.92 | 0.89 | 0.07 | 1.30 | 0.92 |
| 2014 | -0.04 | 0.19 | -0.17 | 0.82 | 0.07 | 0.19 | -0.17 |
| 2015 | 0.13 | 0.80 | 0.44 | 1.68 | 1.00 | 0.80 | 0.44 |
| 2016 | -0.29 | 0.66 | 0.33 | -0.26 | -0.85 | 0.66 | 0.33 |
| 2017 | 0.26 | -0.15 | -0.48 | 0.50 | -0.18 | -0.15 | -0.48 |
| 2018 | 0.18 | 1.38 | 1.10 | -0.37 | -0.92 | 1.38 | 1.10 |
| 2019 | 0.19 | 1.52 | 1.18 | 1.52 | 0.90 | 1.52 | 1.18 |
| 2020 | -0.34 | 0.10 | -0.18 | 0.49 | -0.07 | 0.10 | -0.18 |
| 2021 | 0.06 | -0.54 | -0.86 | -0.22 | -0.85 | -0.54 | -0.86 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=40), gross Sharpe 0.52

- Top 1% of name-days: 35% of the gross P&L (12% of the absolute contributions); top 10 names: 38%.
- Returns clipped at ±30%: gross Sharpe 0.54 (return a year 0.95% against 0.97%).
- Against the market: long side 2.14% a year (Sharpe 0.84), short side -1.17% (Sharpe -0.44; positive = its names lagged the market); long share 221%. Raw: long 10.00%, short -9.04%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 35% | 0.34% | 0.28 | 0.29 |
| mid | 1% | 0.01% | 0.01 | 0.34 |
| high | 64% | 0.62% | 0.57 | 0.37 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ENPH@2012-03-30 | ENPH | 0.114% | 11.8% | 989 |
| TEX@2004-01-02 | TEX | -0.100% | -10.3% | 2517 |
| MNTA@2004-06-22 |  | 0.096% | 9.9% | 2224 |
| HUN@2005-02-11 | HUN | -0.092% | -9.5% | 2517 |
| PTCT@2013-06-20 | PTCT | 0.091% | 9.4% | 1826 |
| SEDG@2015-03-26 | SEDG | 0.085% | 8.8% | 1449 |
| IVC@2004-01-02 | IVC | 0.084% | 8.7% | 1761 |
| MRNA@2018-12-07 | MRNA | 0.084% | 8.7% | 525 |
| EXAS@2004-01-02 | EXAS | 0.082% | 8.5% | 2517 |
| PCYC@2004-01-02 |  | -0.082% | -8.5% | 857 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00292 | 199.7% | 0.5834% | 6.0% |  |
| 2019-02-25 | ONCE@2015-01-30 | ONCE | 0.00442 | 120.1% | 0.5307% | 5.5% |  |
| 2018-02-14 | FOSL@2004-01-02 | FOSL | -0.00433 | 87.7% | -0.3800% | -3.9% |  |
| 2020-04-06 | IMMU@2004-01-02 | IMMU | -0.00340 | 99.8% | -0.3389% | -3.5% |  |
| 2015-04-24 | AERI@2013-10-25 | AERI | 0.00499 | -63.6% | -0.3174% | -3.3% |  |
| 2020-12-14 | ARVN@2018-09-27 | ARVN | -0.00329 | 95.1% | -0.3126% | -3.2% |  |
| 2014-01-07 | NBIX@2004-01-02 | NBIX | -0.00348 | 89.7% | -0.3119% | -3.2% |  |
| 2015-05-06 | GEVA@2011-11-04 | GEVA | -0.00252 | 112.2% | -0.2824% | -2.9% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | 0.00161 | 170.8% | 0.2748% | 2.8% |  |
| 2015-06-16 | AERI@2013-10-25 | AERI | 0.00530 | 50.0% | 0.2653% | 2.7% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.51

- Top 1% of name-days: 62% of the gross P&L (11% of the absolute contributions); top 10 names: 40%.
- Returns clipped at ±30%: gross Sharpe 0.41 (return a year 0.69% against 0.93%).
- Against the market: long side 1.95% a year (Sharpe 0.77), short side -1.02% (Sharpe -0.40; positive = its names lagged the market); long share 210%. Raw: long 9.82%, short -8.88%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 56% | 0.52% | 0.44 | 0.29 |
| mid | -27% | -0.25% | -0.20 | 0.34 |
| high | 71% | 0.66% | 0.65 | 0.36 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| EXAS@2004-01-02 | EXAS | 0.103% | 11.0% | 2511 |
| CPS@2013-10-17 | CPS | 0.089% | 9.5% | 1428 |
| CROX@2006-02-08 | CROX | 0.087% | 9.4% | 2517 |
| ENDP@2004-01-02 | ENDP | 0.087% | 9.3% | 1948 |
| ENPH@2012-03-30 | ENPH | 0.080% | 8.6% | 989 |
| AVII@2004-01-02 | SRPT | 0.076% | 8.1% | 2328 |
| PI@2016-07-21 | PI | -0.075% | -8.0% | 1113 |
| ARRY@2004-01-02 |  | -0.075% | -8.0% | 1023 |
| SGMS@2004-01-02 | SGMS | -0.074% | -8.0% | 2517 |
| MNTA@2004-06-22 |  | 0.073% | 7.9% | 2224 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00189 | 295.4% | 0.5572% | 6.0% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00236 | 230.9% | -0.5444% | -5.9% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00248 | 199.7% | 0.4953% | 5.3% |  |
| 2019-02-25 | ONCE@2015-01-30 | ONCE | 0.00342 | 120.1% | 0.4113% | 4.4% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.00313 | 130.4% | 0.4087% | 4.4% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | 0.00209 | 193.5% | 0.4047% | 4.3% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | 0.00307 | 119.6% | 0.3670% | 3.9% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | 0.00277 | 130.0% | 0.3608% | 3.9% |  |
| 2018-02-14 | FOSL@2004-01-02 | FOSL | -0.00375 | 87.7% | -0.3292% | -3.5% |  |
| 2015-12-10 | BLT@2004-01-02 | BLT | 0.00372 | 84.2% | 0.3129% | 3.4% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.07 | -0.16 | 0.29 |

## Trials

Trials in this window, every evaluation counted: **46,538**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
