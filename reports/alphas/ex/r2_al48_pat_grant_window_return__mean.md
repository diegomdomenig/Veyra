# r2_al48_pat_grant_window_return__mean

AL48: market verdict on grant days, r_g = 3-day industry-adjusted return from the grant Tuesday / (sqrt 3 * sigma63), clipped +-4, usable from g+3; E_pat (5+ patents in 3 years); names in E without a grant week score 0; mean r_g over 26 weeks (not over sqrt(weeks): frequent patentees not favoured).

Family AL, catalogue idea AL48; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=40)** | **0.29** |
| Sharpe, gross, unsmoothed | 0.07 |
| Sharpe, gross, after momentum and reversal (h=40 / h0) | 0.10 / 0.01 |
| Sharpe, gross, returns clipped at ±30% (h=40 / h0) | 0.20 / -0.06 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -121% / 12% / 8% |
| rank IC (1 session ahead), mean | 0.0026 |
| IC information ratio, annualised | 0.75 |
| IC t-stat (Newey-West, 10 lags) | 2.49 |
| years with positive IC | 70% |
| share of names scored exactly 0 (sparse above 50%) | 7% |
| event IC (scored names only), mean / t-stat | 0.0027 / 2.43 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.24 |
| best-net smoothing half-life (sessions) | 40 |
| Sharpe, gross, best-net half-life | 0.29 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.04 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.04 |
| Sharpe, net, traded one session later | 0.06 |
| Sharpe, net of the cost model ($100M) | -0.21 |
| annual return, net of 5 bps | 0.10% |
| daily turnover | 2.7% |
| cost-model cost a year | 0.96% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 2.09% / -1.37% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 35% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.92.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.29 | 0.16 |
| best-gross half-life | 40 | 40 |
| Sharpe, gross, unsmoothed | 0.07 | -0.02 |
| residual Sharpe after momentum and reversal | 0.10 | 0.10 |
| Sharpe, gross, returns clipped at ±30% | 0.20 | 0.09 |
| rank IC x 100 | 0.26 | 0.29 |
| IC t-stat | 2.49 | 2.37 |
| P&L t-stat, gross, unsmoothed | 0.24 | -0.08 |
| Sharpe, gross, best-net half-life | 0.29 | 0.16 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.04 | -0.04 |
| best-net half-life | 40 | 40 |
| style R² | 0.38 | 0.45 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=40) | 0.29 | **0.10** | 0.33 | -0.02 | 0.39 |
| unsmoothed (h0) | 0.07 | 0.01 | 0.26 | -0.10 | 0.30 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.04 | -0.10 | 0.09 | 0.07 | -0.04 | -0.04 | 0.58 | 0.04 | 0.21 | 0.17 | -0.25 | -0.19 | -0.23 | -0.16 | 0.16 | 0.38 | -0.08 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.38 | 0.07 | -0.86% | 0.77% | 6.1% |
| 2 | -0.27 | 0.09 | -0.61% | 0.57% | 4.6% |
| 5 | -0.17 | 0.14 | -0.39% | 0.48% | 3.8% |
| 10 | -0.09 | 0.20 | -0.20% | 0.42% | 3.3% |
| 20 | -0.02 | 0.24 | -0.06% | 0.38% | 3.0% |
| 40 | 0.04 | 0.29 | 0.10% | 0.34% | 2.7% |
| 60 | 0.04 | 0.27 | 0.09% | 0.33% | 2.6% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.26 | 0.26 | 0.28 | 0.27 | 0.26 | 0.26 | 0.28 | 0.28 | 0.29 | 0.27 | 0.28 | 0.28 | 0.29 | 0.30 | 0.30 | 0.30 | 0.30 | 0.32 | 0.34 | 0.34 |

## By year

Sharpe gross / net at the best-gross half-life (h=40), unsmoothed (h0) and at the best-net half-life (h=40).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.10 | 0.35 | 0.10 | -0.38 | -0.89 | 0.35 | 0.10 |
| 2013 | 0.69 | 1.32 | 0.98 | 1.95 | 1.32 | 1.32 | 0.98 |
| 2014 | 0.28 | 0.47 | 0.16 | 1.48 | 0.88 | 0.47 | 0.16 |
| 2015 | 0.25 | -0.54 | -0.82 | -0.12 | -0.64 | -0.54 | -0.82 |
| 2016 | -0.03 | 0.79 | 0.46 | -0.24 | -0.77 | 0.79 | 0.46 |
| 2017 | 0.18 | -0.41 | -0.67 | -1.00 | -1.48 | -0.41 | -0.67 |
| 2018 | 0.85 | 0.99 | 0.76 | 0.97 | 0.55 | 0.99 | 0.76 |
| 2019 | 0.48 | 0.05 | -0.16 | -0.05 | -0.48 | 0.05 | -0.16 |
| 2020 | 0.16 | 0.30 | 0.11 | -0.14 | -0.44 | 0.30 | 0.11 |
| 2021 | -0.13 | -0.07 | -0.33 | -0.84 | -1.26 | -0.07 | -0.33 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=40), gross Sharpe 0.29

- Top 1% of name-days: -121% of the gross P&L (12% of the absolute contributions); top 10 names: 8%.
- Returns clipped at ±30%: gross Sharpe 0.20 (return a year 0.45% against 0.69%).
- Against the market: long side 2.09% a year (Sharpe 0.70), short side -1.37% (Sharpe -0.60; positive = its names lagged the market); long share 291%. Raw: long 9.93%, short -9.24%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 6% | 0.04% | 0.04 | 0.27 |
| mid | 57% | 0.40% | 0.32 | 0.31 |
| high | 36% | 0.25% | 0.18 | 0.42 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| AVII@2004-01-02 | SRPT | 0.107% | 15.5% | 2328 |
| SQ@2015-11-19 | SQ | 0.092% | 13.2% | 1279 |
| ENPH@2012-03-30 | ENPH | 0.091% | 13.1% | 989 |
| MNK@2013-07-01 | MNK | -0.084% | -12.1% | 1302 |
| TEX@2004-01-02 | TEX | -0.075% | -10.9% | 2517 |
| SGMS@2004-01-02 | SGMS | -0.074% | -10.7% | 2517 |
| HTI@2004-11-01 | HALO | -0.071% | -10.2% | 2517 |
| EXAS@2004-01-02 | EXAS | 0.070% | 10.2% | 2517 |
| GEVA@2011-11-04 |  | -0.070% | -10.1% | 547 |
| AMRS@2010-09-28 | AMRS | 0.067% | 9.6% | 296 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00396 | 199.7% | 0.7901% | 11.4% |  |
| 2014-01-09 | ICPT@2012-10-11 | ICPT | 0.00195 | 281.1% | 0.5469% | 7.9% |  |
| 2019-02-25 | ONCE@2015-01-30 | ONCE | 0.00371 | 120.1% | 0.4460% | 6.5% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | -0.00358 | 119.6% | -0.4288% | -6.2% |  |
| 2012-01-09 | INHX@2004-06-04 | INHX | 0.00268 | 140.1% | 0.3759% | 5.4% |  |
| 2013-03-28 | ZONA@2004-01-02 | RPRX | 0.00478 | 76.3% | 0.3652% | 5.3% |  |
| 2015-05-06 | GEVA@2011-11-04 | GEVA | -0.00320 | 112.2% | -0.3587% | -5.2% |  |
| 2021-06-02 | KOSS@2004-01-02 | KOSS | 0.00505 | 68.6% | 0.3468% | 5.0% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | -0.00205 | 168.1% | -0.3454% | -5.0% |  |
| 2020-12-14 | ARVN@2018-09-27 | ARVN | -0.00349 | 95.1% | -0.3316% | -4.8% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.07

- Top 1% of name-days: -277% of the gross P&L (12% of the absolute contributions); top 10 names: 102%.
- Returns clipped at ±30%: gross Sharpe -0.06 (return a year -0.13% against 0.17%).
- Against the market: long side 1.58% a year (Sharpe 0.55), short side -1.40% (Sharpe -0.62; positive = its names lagged the market); long share 869%. Raw: long 9.43%, short -9.27%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -37% | -0.06% | -0.05 | 0.27 |
| mid | 89% | 0.15% | 0.12 | 0.31 |
| high | 48% | 0.08% | 0.06 | 0.42 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| AVII@2004-01-02 | SRPT | 0.133% | 79.4% | 2328 |
| MNK@2013-07-01 | MNK | -0.094% | -56.1% | 1302 |
| HTI@2004-11-01 | HALO | -0.076% | -45.3% | 2517 |
| ICPT@2012-10-11 | ICPT | 0.073% | 43.3% | 2014 |
| EXAS@2004-01-02 | EXAS | 0.070% | 42.1% | 2511 |
| PRTA@2012-12-21 | PRTA | 0.070% | 41.6% | 1330 |
| SGMS@2004-01-02 | SGMS | -0.067% | -40.1% | 2517 |
| ARRY@2004-01-02 |  | -0.067% | -40.1% | 1023 |
| LPSN@2004-01-02 | LPSN | 0.066% | 39.4% | 1861 |
| SEDG@2015-03-26 | SEDG | 0.064% | 38.1% | 1449 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00323 | 199.7% | 0.6450% | 38.6% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.00314 | 130.4% | 0.4097% | 24.5% |  |
| 2014-01-09 | ICPT@2012-10-11 | ICPT | 0.00141 | 281.1% | 0.3975% | 23.8% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00170 | 230.9% | -0.3931% | -23.5% |  |
| 2015-12-10 | BLT@2004-01-02 | BLT | 0.00451 | 84.2% | 0.3796% | 22.7% |  |
| 2019-02-25 | ONCE@2015-01-30 | ONCE | 0.00301 | 120.1% | 0.3614% | 21.6% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00119 | 295.4% | 0.3525% | 21.1% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | -0.00279 | 119.6% | -0.3333% | -19.9% |  |
| 2015-05-06 | GEVA@2011-11-04 | GEVA | -0.00261 | 112.2% | -0.2924% | -17.5% |  |
| 2019-10-10 | RARX@2016-10-26 | RARX | 0.00285 | 101.1% | 0.2882% | 17.2% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.04 | 0.10 | 0.57 |

## Trials

Trials in this window, every evaluation counted: **42,464**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
