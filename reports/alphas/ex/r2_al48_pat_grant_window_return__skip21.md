# r2_al48_pat_grant_window_return__skip21

AL48: market verdict on grant days, r_g = 3-day industry-adjusted return from the grant Tuesday / (sqrt 3 * sigma63), clipped +-4, usable from g+3; E_pat (5+ patents in 3 years); names in E without a grant week score 0; G over 26 weeks without the latest month (g+3 in rows t-125 .. t-21, 12-1 style).

Family AL, catalogue idea AL48; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=40)** | **0.22** |
| Sharpe, gross, unsmoothed | 0.18 |
| Sharpe, gross, after momentum and reversal (h=40 / h0) | -0.02 / -0.03 |
| Sharpe, gross, returns clipped at ±30% (h=40 / h0) | 0.17 / 0.09 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -161% / 12% / 68% |
| rank IC (1 session ahead), mean | 0.0034 |
| IC information ratio, annualised | 0.94 |
| IC t-stat (Newey-West, 10 lags) | 3.21 |
| years with positive IC | 90% |
| share of names scored exactly 0 (sparse above 50%) | 9% |
| event IC (scored names only), mean / t-stat | 0.0035 / 3.12 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.60 |
| best-net smoothing half-life (sessions) | 40 |
| Sharpe, gross, best-net half-life | 0.22 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.02 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.02 |
| Sharpe, net, traded one session later | 0.00 |
| Sharpe, net of the cost model ($100M) | -0.25 |
| annual return, net of 5 bps | -0.06% |
| daily turnover | 2.8% |
| cost-model cost a year | 0.89% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 2.11% / -1.54% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 35% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.89.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.22 | 0.12 |
| best-gross half-life | 40 | 0 |
| Sharpe, gross, unsmoothed | 0.18 | 0.12 |
| residual Sharpe after momentum and reversal | -0.02 | 0.05 |
| Sharpe, gross, returns clipped at ±30% | 0.17 | 0.05 |
| rank IC x 100 | 0.34 | 0.40 |
| IC t-stat | 3.21 | 3.04 |
| P&L t-stat, gross, unsmoothed | 0.60 | 0.39 |
| Sharpe, gross, best-net half-life | 0.22 | 0.09 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.02 | -0.11 |
| best-net half-life | 40 | 40 |
| style R² | 0.43 | 0.48 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=40) | 0.22 | **-0.02** | 0.36 | -0.01 | 0.44 |
| unsmoothed (h0) | 0.18 | -0.03 | 0.29 | -0.02 | 0.35 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.03 | -0.09 | 0.10 | 0.06 | -0.05 | -0.03 | 0.62 | 0.02 | 0.23 | 0.16 | -0.27 | -0.20 | -0.24 | -0.16 | 0.18 | 0.43 | -0.21 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.32 | 0.18 | -0.72% | 0.88% | 6.9% |
| 2 | -0.20 | 0.20 | -0.44% | 0.63% | 5.0% |
| 5 | -0.13 | 0.20 | -0.30% | 0.51% | 4.1% |
| 10 | -0.09 | 0.21 | -0.21% | 0.44% | 3.5% |
| 20 | -0.06 | 0.21 | -0.13% | 0.39% | 3.1% |
| 40 | -0.02 | 0.22 | -0.06% | 0.35% | 2.8% |
| 60 | -0.02 | 0.21 | -0.06% | 0.33% | 2.6% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.34 | 0.35 | 0.34 | 0.34 | 0.34 | 0.36 | 0.36 | 0.36 | 0.36 | 0.34 | 0.33 | 0.29 | 0.26 | 0.29 | 0.29 | 0.27 | 0.27 | 0.29 | 0.31 | 0.33 |

## By year

Sharpe gross / net at the best-gross half-life (h=40), unsmoothed (h0) and at the best-net half-life (h=40).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.04 | 0.10 | -0.17 | -0.34 | -0.93 | 0.10 | -0.17 |
| 2013 | 0.50 | 1.25 | 0.89 | 1.42 | 0.70 | 1.25 | 0.89 |
| 2014 | 0.36 | -0.17 | -0.50 | 1.03 | 0.34 | -0.17 | -0.50 |
| 2015 | 0.28 | -0.20 | -0.48 | -0.25 | -0.83 | -0.20 | -0.48 |
| 2016 | 0.27 | 0.69 | 0.37 | 0.59 | -0.01 | 0.69 | 0.37 |
| 2017 | 0.40 | -0.19 | -0.45 | -0.85 | -1.37 | -0.19 | -0.45 |
| 2018 | 0.80 | 0.80 | 0.57 | 1.11 | 0.66 | 0.80 | 0.57 |
| 2019 | 0.49 | -0.31 | -0.52 | -0.18 | -0.64 | -0.31 | -0.52 |
| 2020 | 0.31 | 0.55 | 0.37 | 0.32 | -0.02 | 0.55 | 0.37 |
| 2021 | -0.06 | -0.11 | -0.38 | -0.62 | -1.11 | -0.11 | -0.38 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=40), gross Sharpe 0.22

- Top 1% of name-days: -161% of the gross P&L (12% of the absolute contributions); top 10 names: 68%.
- Returns clipped at ±30%: gross Sharpe 0.17 (return a year 0.40% against 0.54%).
- Against the market: long side 2.11% a year (Sharpe 0.72), short side -1.54% (Sharpe -0.71; positive = its names lagged the market); long share 368%. Raw: long 9.95%, short -9.40%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -6% | -0.03% | -0.03 | 0.24 |
| mid | 53% | 0.29% | 0.25 | 0.30 |
| high | 53% | 0.29% | 0.19 | 0.46 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| SQ@2015-11-19 | SQ | 0.124% | 22.7% | 1279 |
| AVII@2004-01-02 | SRPT | 0.090% | 16.5% | 2328 |
| ENPH@2012-03-30 | ENPH | 0.089% | 16.3% | 989 |
| NVDA@2004-01-02 | NVDA | 0.082% | 15.0% | 2517 |
| MNK@2013-07-01 | MNK | -0.075% | -13.7% | 1302 |
| TEX@2004-01-02 | TEX | -0.071% | -13.1% | 2517 |
| TSLA@2010-06-29 | TSLA | 0.067% | 12.2% | 2517 |
| EXAS@2004-01-02 | EXAS | 0.066% | 12.2% | 2517 |
| FOLD@2007-05-31 | FOLD | -0.066% | -12.1% | 1783 |
| RNG@2013-09-27 | RNG | 0.066% | 12.1% | 1616 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00328 | 199.7% | 0.6561% | 12.1% |  |
| 2020-12-14 | ARVN@2018-09-27 | ARVN | -0.00371 | 95.1% | -0.3522% | -6.5% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | -0.00276 | 119.6% | -0.3297% | -6.1% |  |
| 2021-06-02 | KOSS@2004-01-02 | KOSS | 0.00471 | 68.6% | 0.3235% | 5.9% |  |
| 2014-01-09 | ICPT@2012-10-11 | ICPT | 0.00106 | 281.1% | 0.2983% | 5.5% |  |
| 2014-03-21 | ECYT@2011-02-04 | ECYT | 0.00306 | 92.4% | 0.2824% | 5.2% |  |
| 2017-12-22 | RXDX@2014-03-14 | RXDX | 0.00377 | 72.7% | 0.2740% | 5.0% |  |
| 2020-12-09 | ITEK@2015-02-18 | RCKT | 0.00327 | 83.4% | 0.2725% | 5.0% |  |
| 2012-01-09 | INHX@2004-06-04 | INHX | 0.00192 | 140.1% | 0.2690% | 4.9% |  |
| 2016-01-20 | ZFGN@2014-06-19 | ZFGN | 0.00339 | 78.6% | 0.2665% | 4.9% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.18

- Top 1% of name-days: -247% of the gross P&L (11% of the absolute contributions); top 10 names: 77%.
- Returns clipped at ±30%: gross Sharpe 0.09 (return a year 0.19% against 0.41%).
- Against the market: long side 1.95% a year (Sharpe 0.69), short side -1.53% (Sharpe -0.71; positive = its names lagged the market); long share 470%. Raw: long 9.80%, short -9.40%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 16% | 0.07% | 0.06 | 0.24 |
| mid | 31% | 0.13% | 0.11 | 0.30 |
| high | 52% | 0.21% | 0.15 | 0.47 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| AVII@2004-01-02 | SRPT | 0.113% | 27.9% | 2328 |
| MNK@2013-07-01 | MNK | -0.092% | -22.7% | 1302 |
| SQ@2015-11-19 | SQ | 0.083% | 20.5% | 1279 |
| SEDG@2015-03-26 | SEDG | 0.074% | 18.3% | 1449 |
| MU@2004-01-02 | MU | 0.069% | 17.1% | 2517 |
| ARRY@2004-01-02 |  | -0.068% | -16.8% | 1023 |
| CPS@2013-10-17 | CPS | 0.068% | 16.8% | 1428 |
| EXAS@2004-01-02 | EXAS | 0.066% | 16.3% | 2511 |
| PBYI@2012-10-19 | PBYI | -0.062% | -15.3% | 1924 |
| ENPH@2012-03-30 | ENPH | 0.059% | 14.5% | 989 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00259 | 199.7% | 0.5173% | 12.8% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.00314 | 130.4% | 0.4090% | 10.1% |  |
| 2015-12-10 | BLT@2004-01-02 | BLT | 0.00354 | 84.2% | 0.2981% | 7.4% |  |
| 2021-06-02 | KOSS@2004-01-02 | KOSS | 0.00407 | 68.6% | 0.2790% | 6.9% |  |
| 2019-02-25 | ONCE@2015-01-30 | ONCE | 0.00220 | 120.1% | 0.2642% | 6.5% |  |
| 2020-12-14 | ARVN@2018-09-27 | ARVN | -0.00277 | 95.1% | -0.2634% | -6.5% |  |
| 2013-03-28 | ZONA@2004-01-02 | RPRX | 0.00324 | 76.3% | 0.2475% | 6.1% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | -0.00146 | 168.1% | -0.2453% | -6.1% |  |
| 2013-02-25 | AFFY@2006-12-15 | AFFY | -0.00284 | -85.4% | 0.2428% | 6.0% | yes |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00099 | 230.9% | -0.2276% | -5.6% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.09 | 0.10 | 0.69 |

## Trials

Trials in this window, every evaluation counted: **46,846**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
