# r2_al48_pat_grant_window_return__diff_quiet2_rare

AL48: market verdict on grant days, r_g = 3-day industry-adjusted return from the grant Tuesday / (sqrt 3 * sigma63), clipped +-4, usable from g+3; E_pat (5+ patents in 3 years); names in E without a grant week score 0; quiet grant weeks against quiet non-grant Tuesdays over 26 weeks; E_pat names with at most 26 grant weeks in the trailing 252 sessions only.

Family AL, catalogue idea AL48; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.75** |
| Sharpe, gross, unsmoothed | 0.61 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.68 / 0.56 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.79 / 0.50 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 34% / 12% / 15% |
| rank IC (1 session ahead), mean | 0.0006 |
| IC information ratio, annualised | 0.22 |
| IC t-stat (Newey-West, 10 lags) | 0.71 |
| years with positive IC | 60% |
| share of names scored exactly 0 (sparse above 50%) | 19% |
| event IC (scored names only), mean / t-stat | 0.0004 / 0.38 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.89 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.75 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.46 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.46 |
| Sharpe, net, traded one session later | 0.45 |
| Sharpe, net of the cost model ($100M) | 0.09 |
| annual return, net of 5 bps | 0.97% |
| daily turnover | 2.8% |
| cost-model cost a year | 1.15% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 2.23% / -0.65% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 24% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.97.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.75 | 0.85 |
| best-gross half-life | 60 | 40 |
| Sharpe, gross, unsmoothed | 0.61 | 0.67 |
| residual Sharpe after momentum and reversal | 0.68 | 0.83 |
| Sharpe, gross, returns clipped at ±30% | 0.79 | 0.88 |
| rank IC x 100 | 0.06 | 0.11 |
| IC t-stat | 0.71 | 1.28 |
| P&L t-stat, gross, unsmoothed | 1.89 | 2.13 |
| Sharpe, gross, best-net half-life | 0.75 | 0.85 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.46 | 0.58 |
| best-net half-life | 60 | 60 |
| style R² | 0.01 | 0.02 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.75 | **0.68** | 0.02 | 0.04 | 0.01 |
| unsmoothed (h0) | 0.61 | 0.56 | 0.01 | 0.03 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.01 | 0.02 | 0.01 | -0.02 | -0.00 | 0.05 | 0.03 | -0.05 | 0.00 | 0.03 | -0.01 | 0.01 | -0.00 | 0.00 | 0.01 | 0.01 | 0.35 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.04 | 0.61 | 0.08% | 0.92% | 7.3% |
| 2 | 0.17 | 0.61 | 0.36% | 0.65% | 5.2% |
| 5 | 0.23 | 0.60 | 0.47% | 0.53% | 4.2% |
| 10 | 0.30 | 0.64 | 0.61% | 0.46% | 3.6% |
| 20 | 0.34 | 0.66 | 0.70% | 0.41% | 3.2% |
| 40 | 0.43 | 0.73 | 0.88% | 0.37% | 2.9% |
| 60 | 0.46 | 0.75 | 0.97% | 0.35% | 2.8% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.06 | 0.04 | 0.06 | 0.06 | 0.05 | 0.05 | 0.08 | 0.08 | 0.07 | 0.06 | 0.03 | 0.02 | 0.01 | 0.01 | 0.04 | 0.06 | 0.08 | 0.08 | 0.10 | 0.10 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.30 | 0.29 | -0.01 | 0.60 | -0.02 | 0.29 | -0.01 |
| 2013 | 0.64 | 1.46 | 1.12 | 0.94 | 0.26 | 1.46 | 1.12 |
| 2014 | -0.21 | 0.27 | -0.04 | 0.42 | -0.23 | 0.27 | -0.04 |
| 2015 | 0.25 | 0.89 | 0.58 | 1.78 | 1.15 | 0.89 | 0.58 |
| 2016 | -0.30 | 1.09 | 0.79 | 0.25 | -0.25 | 1.09 | 0.79 |
| 2017 | 0.06 | -0.80 | -1.09 | -0.11 | -0.71 | -0.80 | -1.09 |
| 2018 | 0.06 | 1.06 | 0.81 | -0.64 | -1.15 | 1.06 | 0.81 |
| 2019 | 0.39 | 2.16 | 1.88 | 2.10 | 1.56 | 2.16 | 1.88 |
| 2020 | -0.10 | 1.12 | 0.86 | 1.03 | 0.49 | 1.12 | 0.86 |
| 2021 | 0.11 | -0.13 | -0.40 | -0.09 | -0.61 | -0.13 | -0.40 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.75

- Top 1% of name-days: 34% of the gross P&L (12% of the absolute contributions); top 10 names: 15%.
- Returns clipped at ±30%: gross Sharpe 0.79 (return a year 1.55% against 1.58%).
- Against the market: long side 2.23% a year (Sharpe 0.79), short side -0.65% (Sharpe -0.23; positive = its names lagged the market); long share 141%. Raw: long 10.09%, short -8.51%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 42% | 0.67% | 0.49 | 0.32 |
| mid | 14% | 0.22% | 0.15 | 0.34 |
| high | 44% | 0.69% | 0.60 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ENPH@2012-03-30 | ENPH | 0.137% | 8.7% | 989 |
| HUN@2005-02-11 | HUN | -0.117% | -7.4% | 2490 |
| MRNA@2018-12-07 | MRNA | 0.114% | 7.2% | 525 |
| TEX@2004-01-02 | TEX | -0.110% | -7.0% | 2517 |
| MNTA@2004-06-22 |  | 0.108% | 6.9% | 2224 |
| PTCT@2013-06-20 | PTCT | 0.106% | 6.7% | 1826 |
| PCYC@2004-01-02 |  | -0.104% | -6.6% | 857 |
| SEDG@2015-03-26 | SEDG | 0.101% | 6.4% | 1449 |
| TDSC@2004-01-02 | DDD | 0.101% | 6.4% | 2434 |
| SGMS@2004-01-02 | SGMS | -0.099% | -6.3% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00364 | 199.7% | 0.7275% | 4.6% |  |
| 2019-02-25 | ONCE@2015-01-30 | ONCE | 0.00580 | 120.1% | 0.6971% | 4.4% |  |
| 2018-02-14 | FOSL@2004-01-02 | FOSL | -0.00589 | 87.7% | -0.5167% | -3.3% |  |
| 2015-04-24 | AERI@2013-10-25 | AERI | 0.00623 | -63.6% | -0.3963% | -2.5% |  |
| 2020-12-14 | ARVN@2018-09-27 | ARVN | -0.00401 | 95.1% | -0.3812% | -2.4% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00222 | 171.6% | -0.3805% | -2.4% |  |
| 2015-05-06 | GEVA@2011-11-04 | GEVA | -0.00329 | 112.2% | -0.3687% | -2.3% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | 0.00213 | 170.8% | 0.3633% | 2.3% |  |
| 2014-01-07 | NBIX@2004-01-02 | NBIX | -0.00395 | 89.7% | -0.3546% | -2.3% |  |
| 2020-04-06 | IMMU@2004-01-02 | IMMU | -0.00351 | 99.8% | -0.3507% | -2.2% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.61

- Top 1% of name-days: 57% of the gross P&L (11% of the absolute contributions); top 10 names: 33%.
- Returns clipped at ±30%: gross Sharpe 0.50 (return a year 0.95% against 1.25%).
- Against the market: long side 2.00% a year (Sharpe 0.73), short side -0.75% (Sharpe -0.27; positive = its names lagged the market); long share 160%. Raw: long 9.86%, short -8.61%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 68% | 0.85% | 0.60 | 0.33 |
| mid | -6% | -0.08% | -0.05 | 0.35 |
| high | 38% | 0.48% | 0.44 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| EXAS@2004-01-02 | EXAS | 0.119% | 9.5% | 2511 |
| CROX@2006-02-08 | CROX | 0.101% | 8.1% | 2517 |
| ENDP@2004-01-02 | ENDP | 0.100% | 8.0% | 1948 |
| HUN@2005-02-11 | HUN | -0.099% | -7.9% | 2358 |
| CPS@2013-10-17 | CPS | 0.098% | 7.8% | 1428 |
| ENPH@2012-03-30 | ENPH | 0.095% | 7.6% | 989 |
| SGMS@2004-01-02 | SGMS | -0.093% | -7.5% | 2436 |
| AVII@2004-01-02 | SRPT | 0.092% | 7.3% | 2328 |
| ARRY@2004-01-02 |  | -0.090% | -7.2% | 1023 |
| MNTA@2004-06-22 |  | 0.089% | 7.1% | 2224 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00252 | 295.4% | 0.7454% | 6.0% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00300 | 230.9% | -0.6927% | -5.5% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00291 | 199.7% | 0.5813% | 4.7% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | 0.00265 | 193.5% | 0.5120% | 4.1% |  |
| 2019-02-25 | ONCE@2015-01-30 | ONCE | 0.00403 | 120.1% | 0.4839% | 3.9% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.00369 | 130.4% | 0.4815% | 3.9% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | 0.00366 | 119.6% | 0.4377% | 3.5% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | 0.00328 | 130.0% | 0.4259% | 3.4% |  |
| 2018-02-14 | FOSL@2004-01-02 | FOSL | -0.00452 | 87.7% | -0.3969% | -3.2% |  |
| 2015-12-10 | BLT@2004-01-02 | BLT | 0.00452 | 84.2% | 0.3804% | 3.0% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.09 | -0.11 | 0.24 |

## Trials

Trials in this window, every evaluation counted: **45,922**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
