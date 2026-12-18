# r2_al48_pat_grant_window_return__rev_g

AL48: sum of industry-adjusted returns over the last 21 sessions inside the company's grant windows / (sigma63 * sqrt(days)), positive sign; 0 without one; on E_pat.

Family AL, catalogue idea AL48; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.18** |
| Sharpe, gross, unsmoothed | -0.34 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.01 / -0.02 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.18 / -0.37 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -167% / 14% / 85% |
| rank IC (1 session ahead), mean | -0.0000 |
| IC information ratio, annualised | -0.01 |
| IC t-stat (Newey-West, 10 lags) | -0.04 |
| years with positive IC | 40% |
| share of names scored exactly 0 (sparse above 50%) | 33% |
| event IC (scored names only), mean / t-stat | -0.0003 / -0.22 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -1.00 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.18 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.13 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.13 |
| Sharpe, net, traded one session later | -0.12 |
| Sharpe, net of the cost model ($100M) | -0.45 |
| annual return, net of 5 bps | -0.35% |
| daily turnover | 4.6% |
| cost-model cost a year | 1.44% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 2.16% / -1.67% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 35% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.90.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.18 | 0.02 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | -0.34 | -0.40 |
| residual Sharpe after momentum and reversal | 0.01 | -0.02 |
| Sharpe, gross, returns clipped at ±30% | 0.18 | 0.03 |
| rank IC x 100 | -0.00 | -0.07 |
| IC t-stat | -0.04 | -0.56 |
| P&L t-stat, gross, unsmoothed | -1.00 | -1.20 |
| Sharpe, gross, best-net half-life | 0.18 | 0.02 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.13 | -0.24 |
| best-net half-life | 60 | 60 |
| style R² | 0.40 | 0.44 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.18 | **0.01** | 0.36 | -0.05 | 0.39 |
| unsmoothed (h0) | -0.34 | -0.02 | 0.06 | -0.28 | 0.25 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.08 | -0.14 | 0.07 | 0.08 | -0.02 | -0.08 | 0.57 | 0.06 | 0.26 | 0.19 | -0.28 | -0.23 | -0.24 | -0.18 | 0.20 | 0.40 | -0.27 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.86 | -0.34 | -4.06% | 3.07% | 24.4% |
| 2 | -1.33 | -0.46 | -2.90% | 1.64% | 13.0% |
| 5 | -1.12 | -0.42 | -2.44% | 1.26% | 10.0% |
| 10 | -0.85 | -0.27 | -1.90% | 1.03% | 8.2% |
| 20 | -0.55 | -0.09 | -1.30% | 0.82% | 6.5% |
| 40 | -0.24 | 0.12 | -0.61% | 0.66% | 5.2% |
| 60 | -0.13 | 0.18 | -0.35% | 0.58% | 4.6% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.00 | -0.06 | -0.07 | -0.13 | -0.11 | -0.13 | -0.10 | -0.11 | -0.09 | -0.09 | -0.07 | 0.03 | 0.09 | 0.13 | 0.11 | 0.12 | 0.14 | 0.13 | 0.15 | 0.19 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.35 | -1.25 | -1.67 | -1.22 | -3.21 | -1.25 | -1.67 |
| 2013 | 0.32 | 2.31 | 1.90 | 0.62 | -1.48 | 2.31 | 1.90 |
| 2014 | -0.01 | 0.89 | 0.48 | 0.84 | -1.06 | 0.89 | 0.48 |
| 2015 | 0.25 | -0.40 | -0.77 | 0.97 | -0.75 | -0.40 | -0.77 |
| 2016 | -0.54 | -0.22 | -0.60 | -1.15 | -2.82 | -0.22 | -0.60 |
| 2017 | -0.18 | -1.06 | -1.42 | -0.74 | -2.67 | -1.06 | -1.42 |
| 2018 | 0.50 | 1.16 | 0.88 | -0.16 | -1.73 | 1.16 | 0.88 |
| 2019 | -0.07 | 0.06 | -0.22 | -0.53 | -2.38 | 0.06 | -0.22 |
| 2020 | -0.18 | 0.39 | 0.17 | -1.59 | -2.47 | 0.39 | 0.17 |
| 2021 | 0.22 | -0.12 | -0.41 | 0.52 | -0.80 | -0.12 | -0.41 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.18

- Top 1% of name-days: -167% of the gross P&L (14% of the absolute contributions); top 10 names: 85%.
- Returns clipped at ±30%: gross Sharpe 0.18 (return a year 0.46% against 0.49%).
- Against the market: long side 2.16% a year (Sharpe 0.70), short side -1.67% (Sharpe -0.72; positive = its names lagged the market); long share 445%. Raw: long 10.02%, short -9.54%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 33% | 0.16% | 0.14 | 0.23 |
| mid | 44% | 0.22% | 0.17 | 0.29 |
| high | 23% | 0.11% | 0.06 | 0.48 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| SQ@2015-11-19 | SQ | 0.124% | 25.4% | 1279 |
| MU@2004-01-02 | MU | 0.117% | 24.0% | 2517 |
| NVDA@2004-01-02 | NVDA | 0.103% | 21.2% | 2517 |
| TSLA@2010-06-29 | TSLA | 0.095% | 19.4% | 2517 |
| AAOI@2013-09-26 | AAOI | -0.093% | -19.0% | 1553 |
| ENPH@2012-03-30 | ENPH | 0.088% | 18.1% | 989 |
| TEX@2004-01-02 | TEX | -0.088% | -18.0% | 2517 |
| ARRY@2004-01-02 |  | -0.080% | -16.5% | 1023 |
| PYPL@2015-07-20 | PYPL | 0.075% | 15.4% | 1385 |
| RNG@2013-09-27 | RNG | 0.072% | 14.8% | 1616 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2013-03-28 | ZONA@2004-01-02 | RPRX | 0.00732 | 76.3% | 0.5589% | 11.5% |  |
| 2015-09-16 | ITCI@2014-01-31 | ITCI | -0.00589 | 86.9% | -0.5115% | -10.5% |  |
| 2019-02-25 | ONCE@2015-01-30 | ONCE | 0.00387 | 120.1% | 0.4648% | 9.5% |  |
| 2018-09-18 | VKTX@2015-04-29 | VKTX | -0.00496 | 87.3% | -0.4334% | -8.9% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | -0.00295 | 145.0% | -0.4270% | -8.8% |  |
| 2014-01-09 | ICPT@2012-10-11 | ICPT | 0.00133 | 281.1% | 0.3739% | 7.7% |  |
| 2020-12-14 | ARVN@2018-09-27 | ARVN | -0.00370 | 95.1% | -0.3521% | -7.2% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.00263 | 130.4% | 0.3431% | 7.0% |  |
| 2019-08-01 | MYGN@2004-01-02 | MYGN | 0.00577 | 54.5% | 0.3145% | 6.5% |  |
| 2015-12-10 | BLT@2004-01-02 | BLT | 0.00373 | 84.2% | 0.3142% | 6.4% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.34

- Top 1% of name-days: 107% of the gross P&L (12% of the absolute contributions); top 10 names: -1%.
- Returns clipped at ±30%: gross Sharpe -0.37 (return a year -0.80% against -0.74%).
- Against the market: long side 1.44% a year (Sharpe 0.55), short side -2.18% (Sharpe -0.92; positive = its names lagged the market); long share -194%. Raw: long 9.31%, short -10.04%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 30% | -0.22% | -0.23 | 0.20 |
| mid | 57% | -0.42% | -0.37 | 0.28 |
| high | 13% | -0.09% | -0.06 | 0.51 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| PBYI@2012-10-19 | PBYI | 0.077% | -10.4% | 1924 |
| GB@2004-01-02 | ITGR | -0.075% | 10.1% | 2517 |
| W@2014-10-02 | W | 0.073% | -9.9% | 473 |
| TEX@2004-01-02 | TEX | -0.062% | 8.5% | 2517 |
| PTCT@2013-06-20 | PTCT | -0.062% | 8.4% | 1826 |
| SGMS@2004-01-02 | SGMS | -0.062% | 8.4% | 2517 |
| STX@2004-01-02 | STX | 0.062% | -8.4% | 2517 |
| AVII@2004-01-02 | SRPT | 0.060% | -8.2% | 2328 |
| ADSK@2004-01-02 | ADSK | -0.058% | 7.8% | 2517 |
| TDSC@2004-01-02 | DDD | 0.055% | -7.5% | 2434 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00262 | 295.4% | 0.7735% | -10.5% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00232 | 230.9% | -0.5366% | 7.3% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | 0.00196 | 168.1% | 0.3288% | -4.5% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | 0.00252 | 130.0% | 0.3282% | -4.5% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | -0.00245 | 119.6% | -0.2934% | 4.0% |  |
| 2015-12-10 | BLT@2004-01-02 | BLT | 0.00301 | 84.2% | 0.2535% | -3.4% |  |
| 2014-11-06 | SZYM@2011-05-27 | SZYM | -0.00385 | -58.1% | 0.2236% | -3.0% |  |
| 2015-08-18 | OMER@2009-10-08 | OMER | -0.00284 | 72.0% | -0.2043% | 2.8% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | -0.00139 | 145.0% | -0.2008% | 2.7% |  |
| 2021-07-09 | STMP@2004-01-02 | STMP | 0.00311 | 64.0% | 0.1991% | -2.7% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.04 | 0.09 | 0.03 |

## Trials

Trials in this window, every evaluation counted: **43,780**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
