# r2_al48_pat_grant_window_return__big

AL48: market verdict on grant days, r_g = 3-day industry-adjusted return from the grant Tuesday / (sqrt 3 * sigma63), clipped +-4, usable from g+3; E_pat (5+ patents in 3 years); names in E without a grant week score 0; G over 26 weeks, weeks with at least the company's median batch of the previous 756 sessions only (variant c).

Family AL, catalogue idea AL48; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=40)** | **0.24** |
| Sharpe, gross, unsmoothed | 0.05 |
| Sharpe, gross, after momentum and reversal (h=40 / h0) | 0.03 / -0.02 |
| Sharpe, gross, returns clipped at ±30% (h=40 / h0) | 0.18 / -0.05 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -163% / 12% / 53% |
| rank IC (1 session ahead), mean | 0.0027 |
| IC information ratio, annualised | 0.79 |
| IC t-stat (Newey-West, 10 lags) | 2.63 |
| years with positive IC | 80% |
| share of names scored exactly 0 (sparse above 50%) | 7% |
| event IC (scored names only), mean / t-stat | 0.0028 / 2.54 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.15 |
| best-net smoothing half-life (sessions) | 40 |
| Sharpe, gross, best-net half-life | 0.24 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.01 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.01 |
| Sharpe, net, traded one session later | 0.00 |
| Sharpe, net of the cost model ($100M) | -0.24 |
| annual return, net of 5 bps | -0.03% |
| daily turnover | 2.6% |
| cost-model cost a year | 0.85% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 2.09% / -1.51% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 35% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.92.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.24 | 0.10 |
| best-gross half-life | 40 | 40 |
| Sharpe, gross, unsmoothed | 0.05 | -0.05 |
| residual Sharpe after momentum and reversal | 0.03 | 0.01 |
| Sharpe, gross, returns clipped at ±30% | 0.18 | 0.06 |
| rank IC x 100 | 0.27 | 0.31 |
| IC t-stat | 2.63 | 2.54 |
| P&L t-stat, gross, unsmoothed | 0.15 | -0.15 |
| Sharpe, gross, best-net half-life | 0.24 | 0.10 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.01 | -0.10 |
| best-net half-life | 40 | 40 |
| style R² | 0.40 | 0.48 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=40) | 0.24 | **0.03** | 0.33 | -0.02 | 0.42 |
| unsmoothed (h0) | 0.05 | -0.02 | 0.26 | -0.11 | 0.32 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.05 | -0.11 | 0.08 | 0.06 | -0.03 | -0.05 | 0.59 | 0.04 | 0.21 | 0.18 | -0.26 | -0.20 | -0.24 | -0.17 | 0.17 | 0.40 | -0.17 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.42 | 0.05 | -0.93% | 0.78% | 6.2% |
| 2 | -0.30 | 0.07 | -0.67% | 0.57% | 4.6% |
| 5 | -0.21 | 0.11 | -0.47% | 0.47% | 3.7% |
| 10 | -0.13 | 0.17 | -0.29% | 0.41% | 3.3% |
| 20 | -0.07 | 0.20 | -0.16% | 0.37% | 2.9% |
| 40 | -0.01 | 0.24 | -0.03% | 0.33% | 2.6% |
| 60 | -0.02 | 0.22 | -0.04% | 0.32% | 2.5% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.27 | 0.27 | 0.28 | 0.26 | 0.26 | 0.27 | 0.28 | 0.28 | 0.29 | 0.28 | 0.28 | 0.28 | 0.29 | 0.31 | 0.31 | 0.31 | 0.33 | 0.34 | 0.34 | 0.36 |

## By year

Sharpe gross / net at the best-gross half-life (h=40), unsmoothed (h0) and at the best-net half-life (h=40).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.04 | 0.21 | -0.05 | -0.29 | -0.84 | 0.21 | -0.05 |
| 2013 | 0.59 | 1.26 | 0.91 | 1.52 | 0.84 | 1.26 | 0.91 |
| 2014 | 0.31 | 0.12 | -0.20 | 1.07 | 0.44 | 0.12 | -0.20 |
| 2015 | 0.42 | -0.36 | -0.65 | 0.25 | -0.30 | -0.36 | -0.65 |
| 2016 | 0.03 | 0.84 | 0.52 | -0.01 | -0.54 | 0.84 | 0.52 |
| 2017 | 0.01 | -0.66 | -0.93 | -1.34 | -1.84 | -0.66 | -0.93 |
| 2018 | 0.74 | 0.92 | 0.68 | 0.98 | 0.53 | 0.92 | 0.68 |
| 2019 | 0.47 | -0.19 | -0.40 | -0.24 | -0.69 | -0.19 | -0.40 |
| 2020 | 0.21 | 0.43 | 0.25 | -0.14 | -0.45 | 0.43 | 0.25 |
| 2021 | -0.01 | 0.04 | -0.23 | -0.61 | -1.05 | 0.04 | -0.23 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=40), gross Sharpe 0.24

- Top 1% of name-days: -163% of the gross P&L (12% of the absolute contributions); top 10 names: 53%.
- Returns clipped at ±30%: gross Sharpe 0.18 (return a year 0.40% against 0.55%).
- Against the market: long side 2.09% a year (Sharpe 0.73), short side -1.51% (Sharpe -0.69; positive = its names lagged the market); long share 362%. Raw: long 9.93%, short -9.38%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -4% | -0.02% | -0.02 | 0.24 |
| mid | 53% | 0.29% | 0.25 | 0.29 |
| high | 51% | 0.28% | 0.20 | 0.46 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| SQ@2015-11-19 | SQ | 0.094% | 17.1% | 1279 |
| MNK@2013-07-01 | MNK | -0.092% | -16.7% | 1302 |
| ENPH@2012-03-30 | ENPH | 0.089% | 16.1% | 989 |
| AVII@2004-01-02 | SRPT | 0.074% | 13.4% | 2328 |
| TEX@2004-01-02 | TEX | -0.072% | -13.1% | 2517 |
| EXAS@2004-01-02 | EXAS | 0.071% | 12.9% | 2517 |
| SGMS@2004-01-02 | SGMS | -0.069% | -12.6% | 2517 |
| TSLA@2010-06-29 | TSLA | 0.069% | 12.6% | 2517 |
| RNG@2013-09-27 | RNG | 0.066% | 12.0% | 1616 |
| AMRS@2010-09-28 | AMRS | 0.065% | 11.8% | 296 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00264 | 199.7% | 0.5272% | 9.6% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | -0.00337 | 119.6% | -0.4029% | -7.3% |  |
| 2013-03-28 | ZONA@2004-01-02 | RPRX | 0.00446 | 76.3% | 0.3407% | 6.2% |  |
| 2021-06-02 | KOSS@2004-01-02 | KOSS | 0.00489 | 68.6% | 0.3354% | 6.1% |  |
| 2020-12-14 | ARVN@2018-09-27 | ARVN | -0.00352 | 95.1% | -0.3342% | -6.1% |  |
| 2019-02-25 | ONCE@2015-01-30 | ONCE | 0.00270 | 120.1% | 0.3248% | 5.9% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | -0.00190 | 168.1% | -0.3201% | -5.8% |  |
| 2012-01-09 | INHX@2004-06-04 | INHX | 0.00218 | 140.1% | 0.3060% | 5.6% |  |
| 2017-12-22 | RXDX@2014-03-14 | RXDX | 0.00383 | 72.7% | 0.2780% | 5.1% |  |
| 2014-03-21 | ECYT@2011-02-04 | ECYT | 0.00300 | 92.4% | 0.2768% | 5.0% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.05

- Top 1% of name-days: -847% of the gross P&L (11% of the absolute contributions); top 10 names: 250%.
- Returns clipped at ±30%: gross Sharpe -0.05 (return a year -0.11% against 0.10%).
- Against the market: long side 1.66% a year (Sharpe 0.60), short side -1.54% (Sharpe -0.71; positive = its names lagged the market); long share 1364%. Raw: long 9.51%, short -9.41%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -109% | -0.11% | -0.11 | 0.24 |
| mid | -22% | -0.02% | -0.02 | 0.29 |
| high | 231% | 0.24% | 0.17 | 0.47 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| AVII@2004-01-02 | SRPT | 0.106% | 103.4% | 2328 |
| MNK@2013-07-01 | MNK | -0.103% | -100.9% | 1302 |
| EXAS@2004-01-02 | EXAS | 0.074% | 72.3% | 2511 |
| ARRY@2004-01-02 |  | -0.073% | -71.9% | 1023 |
| SEDG@2015-03-26 | SEDG | 0.068% | 66.9% | 1449 |
| SGMS@2004-01-02 | SGMS | -0.066% | -64.4% | 2517 |
| ENPH@2012-03-30 | ENPH | 0.065% | 63.6% | 989 |
| PRTA@2012-12-21 | PRTA | 0.063% | 61.5% | 1330 |
| CPS@2013-10-17 | CPS | 0.062% | 60.8% | 1428 |
| LPSN@2004-01-02 | LPSN | 0.060% | 58.6% | 1861 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00226 | 199.7% | 0.4506% | 44.2% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.00307 | 130.4% | 0.4000% | 39.2% |  |
| 2015-12-10 | BLT@2004-01-02 | BLT | 0.00397 | 84.2% | 0.3346% | 32.8% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00136 | 230.9% | -0.3147% | -30.9% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | -0.00236 | 119.6% | -0.2823% | -27.7% |  |
| 2021-06-02 | KOSS@2004-01-02 | KOSS | 0.00397 | 68.6% | 0.2727% | 26.8% |  |
| 2019-02-25 | ONCE@2015-01-30 | ONCE | 0.00221 | 120.1% | 0.2657% | 26.1% |  |
| 2013-03-28 | ZONA@2004-01-02 | RPRX | 0.00339 | 76.3% | 0.2591% | 25.4% |  |
| 2020-12-14 | ARVN@2018-09-27 | ARVN | -0.00271 | 95.1% | -0.2573% | -25.2% |  |
| 2021-07-20 | ARDX@2014-06-19 | ARDX | 0.00314 | -73.9% | -0.2318% | -22.7% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.00 | 0.09 | 0.60 |

## Trials

Trials in this window, every evaluation counted: **42,366**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
