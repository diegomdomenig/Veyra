# r2_al48_pat_grant_window_return__skip2

AL48: market verdict on grant days, r_g = 3-day industry-adjusted return from the grant Tuesday / (sqrt 3 * sigma63), clipped +-4, usable from g+3; E_pat (5+ patents in 3 years); names in E without a grant week score 0; G over 26 weeks without the latest 2 weeks (g+3 in rows t-125 .. t-10, variant d).

Family AL, catalogue idea AL48; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=40)** | **0.22** |
| Sharpe, gross, unsmoothed | 0.09 |
| Sharpe, gross, after momentum and reversal (h=40 / h0) | -0.03 / -0.11 |
| Sharpe, gross, returns clipped at ±30% (h=40 / h0) | 0.16 / 0.01 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -178% / 12% / 66% |
| rank IC (1 session ahead), mean | 0.0030 |
| IC information ratio, annualised | 0.82 |
| IC t-stat (Newey-West, 10 lags) | 2.75 |
| years with positive IC | 80% |
| share of names scored exactly 0 (sparse above 50%) | 8% |
| event IC (scored names only), mean / t-stat | 0.0032 / 2.73 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.30 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.21 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.02 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.02 |
| Sharpe, net, traded one session later | -0.01 |
| Sharpe, net of the cost model ($100M) | -0.23 |
| annual return, net of 5 bps | -0.05% |
| daily turnover | 2.6% |
| cost-model cost a year | 0.86% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 2.05% / -1.50% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 35% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.89.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.22 | 0.08 |
| best-gross half-life | 40 | 40 |
| Sharpe, gross, unsmoothed | 0.09 | -0.02 |
| residual Sharpe after momentum and reversal | -0.03 | -0.04 |
| Sharpe, gross, returns clipped at ±30% | 0.16 | 0.04 |
| rank IC x 100 | 0.30 | 0.33 |
| IC t-stat | 2.75 | 2.42 |
| P&L t-stat, gross, unsmoothed | 0.30 | -0.05 |
| Sharpe, gross, best-net half-life | 0.21 | 0.08 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.02 | -0.11 |
| best-net half-life | 60 | 40 |
| style R² | 0.45 | 0.50 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=40) | 0.22 | **-0.03** | 0.36 | -0.01 | 0.45 |
| unsmoothed (h0) | 0.09 | -0.11 | 0.30 | -0.03 | 0.35 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.03 | -0.10 | 0.11 | 0.07 | -0.05 | -0.02 | 0.63 | 0.02 | 0.25 | 0.15 | -0.29 | -0.21 | -0.25 | -0.17 | 0.20 | 0.45 | -0.23 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.39 | 0.09 | -0.89% | 0.84% | 6.7% |
| 2 | -0.26 | 0.11 | -0.61% | 0.61% | 4.8% |
| 5 | -0.18 | 0.14 | -0.41% | 0.49% | 3.9% |
| 10 | -0.11 | 0.18 | -0.26% | 0.42% | 3.4% |
| 20 | -0.07 | 0.20 | -0.16% | 0.38% | 3.0% |
| 40 | -0.02 | 0.22 | -0.05% | 0.34% | 2.7% |
| 60 | -0.02 | 0.21 | -0.05% | 0.33% | 2.6% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.30 | 0.31 | 0.31 | 0.31 | 0.30 | 0.30 | 0.32 | 0.32 | 0.33 | 0.31 | 0.31 | 0.31 | 0.32 | 0.34 | 0.35 | 0.36 | 0.37 | 0.37 | 0.38 | 0.39 |

## By year

Sharpe gross / net at the best-gross half-life (h=40), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.18 | 0.06 | -0.20 | -0.62 | -1.19 | 0.14 | -0.10 |
| 2013 | 0.57 | 1.44 | 1.09 | 1.82 | 1.15 | 1.20 | 0.87 |
| 2014 | 0.26 | 0.00 | -0.31 | 1.00 | 0.34 | -0.35 | -0.65 |
| 2015 | 0.35 | -0.30 | -0.58 | -0.11 | -0.65 | -0.30 | -0.56 |
| 2016 | 0.13 | 0.62 | 0.31 | -0.01 | -0.61 | 0.61 | 0.32 |
| 2017 | 0.33 | -0.32 | -0.57 | -1.02 | -1.52 | -0.21 | -0.45 |
| 2018 | 0.95 | 0.86 | 0.64 | 1.14 | 0.70 | 0.66 | 0.45 |
| 2019 | 0.37 | -0.32 | -0.53 | -0.59 | -1.03 | -0.41 | -0.60 |
| 2020 | 0.31 | 0.49 | 0.31 | 0.28 | -0.05 | 0.65 | 0.48 |
| 2021 | -0.04 | -0.09 | -0.35 | -0.48 | -0.92 | 0.15 | -0.10 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=40), gross Sharpe 0.22

- Top 1% of name-days: -178% of the gross P&L (12% of the absolute contributions); top 10 names: 66%.
- Returns clipped at ±30%: gross Sharpe 0.16 (return a year 0.38% against 0.54%).
- Against the market: long side 2.13% a year (Sharpe 0.72), short side -1.56% (Sharpe -0.72; positive = its names lagged the market); long share 379%. Raw: long 9.97%, short -9.43%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -5% | -0.03% | -0.03 | 0.24 |
| mid | 53% | 0.28% | 0.24 | 0.30 |
| high | 53% | 0.28% | 0.18 | 0.46 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| SQ@2015-11-19 | SQ | 0.121% | 22.5% | 1279 |
| ENPH@2012-03-30 | ENPH | 0.090% | 16.7% | 989 |
| MNK@2013-07-01 | MNK | -0.083% | -15.5% | 1302 |
| AVII@2004-01-02 | SRPT | 0.083% | 15.5% | 2328 |
| NVDA@2004-01-02 | NVDA | 0.081% | 15.2% | 2517 |
| TEX@2004-01-02 | TEX | -0.072% | -13.3% | 2517 |
| EXAS@2004-01-02 | EXAS | 0.071% | 13.3% | 2517 |
| SGMS@2004-01-02 | SGMS | -0.067% | -12.6% | 2517 |
| TSLA@2010-06-29 | TSLA | 0.067% | 12.4% | 2517 |
| AMRS@2010-09-28 | AMRS | 0.066% | 12.2% | 296 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00303 | 199.7% | 0.6052% | 11.3% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | -0.00311 | 119.6% | -0.3724% | -6.9% |  |
| 2020-12-14 | ARVN@2018-09-27 | ARVN | -0.00366 | 95.1% | -0.3481% | -6.5% |  |
| 2021-06-02 | KOSS@2004-01-02 | KOSS | 0.00496 | 68.6% | 0.3402% | 6.3% |  |
| 2014-01-09 | ICPT@2012-10-11 | ICPT | 0.00116 | 281.1% | 0.3267% | 6.1% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | -0.00184 | 168.1% | -0.3095% | -5.8% |  |
| 2012-01-09 | INHX@2004-06-04 | INHX | 0.00216 | 140.1% | 0.3026% | 5.6% |  |
| 2014-03-21 | ECYT@2011-02-04 | ECYT | 0.00298 | 92.4% | 0.2751% | 5.1% |  |
| 2020-12-09 | ITEK@2015-02-18 | RCKT | 0.00328 | 83.4% | 0.2736% | 5.1% |  |
| 2017-12-22 | RXDX@2014-03-14 | RXDX | 0.00369 | 72.7% | 0.2683% | 5.0% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.09

- Top 1% of name-days: -488% of the gross P&L (11% of the absolute contributions); top 10 names: 142%.
- Returns clipped at ±30%: gross Sharpe 0.01 (return a year 0.01% against 0.21%).
- Against the market: long side 1.92% a year (Sharpe 0.68), short side -1.71% (Sharpe -0.79; positive = its names lagged the market); long share 914%. Raw: long 9.79%, short -9.58%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -26% | -0.05% | -0.05 | 0.24 |
| mid | 69% | 0.14% | 0.13 | 0.30 |
| high | 57% | 0.12% | 0.08 | 0.47 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| MNK@2013-07-01 | MNK | -0.099% | -47.8% | 1302 |
| AVII@2004-01-02 | SRPT | 0.096% | 46.4% | 2328 |
| SQ@2015-11-19 | SQ | 0.087% | 41.9% | 1279 |
| MU@2004-01-02 | MU | 0.076% | 36.8% | 2517 |
| ENPH@2012-03-30 | ENPH | 0.074% | 35.8% | 989 |
| EXAS@2004-01-02 | EXAS | 0.072% | 34.5% | 2511 |
| ARRY@2004-01-02 |  | -0.071% | -34.3% | 1023 |
| SGMS@2004-01-02 | SGMS | -0.070% | -33.5% | 2517 |
| SEDG@2015-03-26 | SEDG | 0.066% | 32.0% | 1449 |
| AMRS@2010-09-28 | AMRS | 0.062% | 30.0% | 296 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00249 | 199.7% | 0.4977% | 24.0% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.00295 | 130.4% | 0.3854% | 18.6% |  |
| 2021-06-02 | KOSS@2004-01-02 | KOSS | 0.00473 | 68.6% | 0.3243% | 15.7% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | -0.00269 | 119.6% | -0.3221% | -15.6% |  |
| 2015-12-10 | BLT@2004-01-02 | BLT | 0.00371 | 84.2% | 0.3121% | 15.1% |  |
| 2020-12-14 | ARVN@2018-09-27 | ARVN | -0.00284 | 95.1% | -0.2704% | -13.1% |  |
| 2019-02-25 | ONCE@2015-01-30 | ONCE | 0.00224 | 120.1% | 0.2689% | 13.0% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | -0.00154 | 168.1% | -0.2585% | -12.5% |  |
| 2013-03-28 | ZONA@2004-01-02 | RPRX | 0.00326 | 76.3% | 0.2489% | 12.0% |  |
| 2013-02-25 | AFFY@2006-12-15 | AFFY | -0.00288 | -85.4% | 0.2455% | 11.9% | yes |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.00 | 0.09 | 0.69 |

## Trials

Trials in this window, every evaluation counted: **46,790**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
