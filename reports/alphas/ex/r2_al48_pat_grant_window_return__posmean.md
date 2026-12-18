# r2_al48_pat_grant_window_return__posmean

AL48: market verdict on grant days, r_g = 3-day industry-adjusted return from the grant Tuesday / (sqrt 3 * sigma63), clipped +-4, usable from g+3; E_pat (5+ patents in 3 years); names in E without a grant week score 0; mean of max(r_g, 0) over the grant weeks of 26 weeks (the positive part without the count).

Family AL, catalogue idea AL48; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.40** |
| Sharpe, gross, unsmoothed | 0.14 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.29 / 0.12 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.40 / 0.10 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -8% / 13% / 33% |
| rank IC (1 session ahead), mean | 0.0021 |
| IC information ratio, annualised | 0.73 |
| IC t-stat (Newey-West, 10 lags) | 2.41 |
| years with positive IC | 70% |
| share of names scored exactly 0 (sparse above 50%) | 16% |
| event IC (scored names only), mean / t-stat | -0.0005 / -0.46 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.44 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.40 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.14 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.14 |
| Sharpe, net, traded one session later | 0.15 |
| Sharpe, net of the cost model ($100M) | -0.15 |
| annual return, net of 5 bps | 0.30% |
| daily turnover | 2.6% |
| cost-model cost a year | 0.96% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.62% / -0.71% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 35% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.83.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.40 | 0.26 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | 0.14 | 0.03 |
| residual Sharpe after momentum and reversal | 0.29 | 0.29 |
| Sharpe, gross, returns clipped at ±30% | 0.40 | 0.32 |
| rank IC x 100 | 0.21 | 0.38 |
| IC t-stat | 2.41 | 3.15 |
| P&L t-stat, gross, unsmoothed | 0.44 | 0.09 |
| Sharpe, gross, best-net half-life | 0.40 | 0.26 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.14 | 0.05 |
| best-net half-life | 60 | 60 |
| style R² | 0.21 | 0.43 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.40 | **0.29** | 0.21 | -0.02 | 0.20 |
| unsmoothed (h0) | 0.14 | 0.12 | 0.17 | -0.08 | 0.16 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.02 | -0.07 | 0.07 | 0.06 | -0.03 | -0.02 | 0.41 | 0.05 | 0.12 | 0.14 | -0.19 | -0.14 | -0.18 | -0.09 | 0.09 | 0.21 | 0.08 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.33 | 0.14 | -0.68% | 0.71% | 5.6% |
| 2 | -0.21 | 0.17 | -0.43% | 0.53% | 4.2% |
| 5 | -0.13 | 0.21 | -0.28% | 0.45% | 3.6% |
| 10 | -0.06 | 0.26 | -0.12% | 0.40% | 3.2% |
| 20 | 0.02 | 0.32 | 0.04% | 0.37% | 2.9% |
| 40 | 0.10 | 0.37 | 0.21% | 0.34% | 2.7% |
| 60 | 0.14 | 0.40 | 0.30% | 0.33% | 2.6% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.21 | 0.21 | 0.22 | 0.22 | 0.21 | 0.21 | 0.22 | 0.23 | 0.25 | 0.24 | 0.25 | 0.25 | 0.26 | 0.27 | 0.28 | 0.28 | 0.29 | 0.29 | 0.31 | 0.30 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.07 | 1.13 | 0.86 | 0.03 | -0.52 | 1.13 | 0.86 |
| 2013 | 0.51 | 0.90 | 0.58 | 1.36 | 0.76 | 0.90 | 0.58 |
| 2014 | 0.23 | -0.85 | -1.13 | 0.29 | -0.27 | -0.85 | -1.13 |
| 2015 | -0.11 | -0.66 | -0.95 | -0.54 | -1.06 | -0.66 | -0.95 |
| 2016 | -0.21 | 0.34 | 0.02 | -1.27 | -1.81 | 0.34 | 0.02 |
| 2017 | 0.23 | -0.64 | -0.91 | -0.66 | -1.14 | -0.64 | -0.91 |
| 2018 | 0.96 | 2.02 | 1.77 | 1.83 | 1.40 | 2.02 | 1.77 |
| 2019 | 0.52 | 0.62 | 0.40 | 0.58 | 0.15 | 0.62 | 0.40 |
| 2020 | 0.07 | 0.66 | 0.44 | 0.37 | 0.03 | 0.66 | 0.44 |
| 2021 | -0.12 | 0.13 | -0.16 | -0.80 | -1.27 | 0.13 | -0.16 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.40

- Top 1% of name-days: -8% of the gross P&L (13% of the absolute contributions); top 10 names: 33%.
- Returns clipped at ±30%: gross Sharpe 0.40 (return a year 0.81% against 0.87%).
- Against the market: long side 1.62% a year (Sharpe 0.57), short side -0.71% (Sharpe -0.31; positive = its names lagged the market); long share 179%. Raw: long 9.47%, short -8.59%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -9% | -0.08% | -0.07 | 0.28 |
| mid | 13% | 0.12% | 0.09 | 0.31 |
| high | 96% | 0.84% | 0.71 | 0.40 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| MNK@2013-07-01 | MNK | -0.098% | -11.2% | 1302 |
| ENPH@2012-03-30 | ENPH | 0.097% | 11.1% | 989 |
| ACAD@2004-05-27 | ACAD | -0.095% | -10.9% | 2245 |
| SQ@2015-11-19 | SQ | 0.089% | 10.2% | 1279 |
| HTI@2004-11-01 | HALO | -0.081% | -9.2% | 2517 |
| AVII@2004-01-02 | SRPT | 0.080% | 9.2% | 2328 |
| NVAX@2004-01-02 | NVAX | 0.079% | 9.0% | 924 |
| TDSC@2004-01-02 | DDD | 0.073% | 8.4% | 2434 |
| ZONA@2004-01-02 | RPRX | 0.073% | 8.3% | 674 |
| RNG@2013-09-27 | RNG | 0.068% | 7.8% | 1616 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00391 | 199.7% | 0.7802% | 8.9% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00242 | 295.4% | -0.7145% | -8.2% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | 0.00267 | 193.5% | 0.5176% | 5.9% |  |
| 2019-02-25 | ONCE@2015-01-30 | ONCE | 0.00414 | 120.1% | 0.4967% | 5.7% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | -0.00336 | 145.0% | -0.4869% | -5.6% |  |
| 2013-03-28 | ZONA@2004-01-02 | RPRX | 0.00595 | 76.3% | 0.4546% | 5.2% |  |
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00155 | 281.1% | -0.4347% | -5.0% |  |
| 2014-03-21 | ECYT@2011-02-04 | ECYT | 0.00430 | 92.4% | 0.3971% | 4.5% |  |
| 2015-05-06 | GEVA@2011-11-04 | GEVA | -0.00343 | 112.2% | -0.3843% | -4.4% |  |
| 2017-12-22 | RXDX@2014-03-14 | RXDX | 0.00516 | 72.7% | 0.3747% | 4.3% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.14

- Top 1% of name-days: 82% of the gross P&L (12% of the absolute contributions); top 10 names: 116%.
- Returns clipped at ±30%: gross Sharpe 0.10 (return a year 0.19% against 0.28%).
- Against the market: long side 1.38% a year (Sharpe 0.50), short side -1.08% (Sharpe -0.48; positive = its names lagged the market); long share 468%. Raw: long 9.24%, short -8.96%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -135% | -0.38% | -0.32 | 0.28 |
| mid | 55% | 0.15% | 0.13 | 0.31 |
| high | 180% | 0.50% | 0.46 | 0.41 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| AVII@2004-01-02 | SRPT | 0.112% | 40.1% | 2328 |
| MNK@2013-07-01 | MNK | -0.100% | -35.7% | 1302 |
| ENDP@2004-01-02 | ENDP | 0.086% | 30.6% | 1948 |
| ECYT@2011-02-04 |  | 0.078% | 28.0% | 985 |
| HTI@2004-11-01 | HALO | -0.077% | -27.5% | 2517 |
| ENPH@2012-03-30 | ENPH | 0.077% | 27.5% | 989 |
| PRTA@2012-12-21 | PRTA | 0.076% | 27.1% | 1330 |
| LPSN@2004-01-02 | LPSN | 0.069% | 24.5% | 1861 |
| QUAD@2010-07-06 | QUAD | 0.068% | 24.1% | 1678 |
| DERM@2014-10-03 |  | -0.063% | -22.4% | 755 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00307 | 199.7% | 0.6133% | 21.9% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.00358 | 130.4% | 0.4665% | 16.6% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | 0.00223 | 193.5% | 0.4322% | 15.4% |  |
| 2019-02-25 | ONCE@2015-01-30 | ONCE | 0.00338 | 120.1% | 0.4058% | 14.5% |  |
| 2015-12-10 | BLT@2004-01-02 | BLT | 0.00461 | 84.2% | 0.3881% | 13.8% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00127 | 295.4% | -0.3746% | -13.4% |  |
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00132 | 281.1% | -0.3710% | -13.2% |  |
| 2013-03-28 | ZONA@2004-01-02 | RPRX | 0.00432 | 76.3% | 0.3301% | 11.8% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | -0.00225 | 145.0% | -0.3257% | -11.6% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00182 | 171.6% | -0.3129% | -11.2% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.05 | 0.04 | 0.49 |

## Trials

Trials in this window, every evaluation counted: **43,276**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
