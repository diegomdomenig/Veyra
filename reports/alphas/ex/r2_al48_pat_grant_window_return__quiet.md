# r2_al48_pat_grant_window_return__quiet

AL48: market verdict on grant days, r_g = 3-day industry-adjusted return from the grant Tuesday / (sqrt 3 * sigma63), clipped +-4, usable from g+3; E_pat (5+ patents in 3 years); names in E without a grant week score 0; G over 26 weeks, quiet grant windows only (mean dollar volume of g .. g+2 at or below the 63-session mean).

Family AL, catalogue idea AL48; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=40)** | **0.58** |
| Sharpe, gross, unsmoothed | 0.23 |
| Sharpe, gross, after momentum and reversal (h=40 / h0) | 0.42 / 0.10 |
| Sharpe, gross, returns clipped at ±30% (h=40 / h0) | 0.54 / 0.11 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -50% / 12% / 39% |
| rank IC (1 session ahead), mean | 0.0036 |
| IC information ratio, annualised | 1.18 |
| IC t-stat (Newey-West, 10 lags) | 3.90 |
| years with positive IC | 90% |
| share of names scored exactly 0 (sparse above 50%) | 13% |
| event IC (scored names only), mean / t-stat | 0.0039 / 3.86 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.72 |
| best-net smoothing half-life (sessions) | 40 |
| Sharpe, gross, best-net half-life | 0.58 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.32 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.32 |
| Sharpe, net, traded one session later | 0.33 |
| Sharpe, net of the cost model ($100M) | 0.09 |
| annual return, net of 5 bps | 0.69% |
| daily turnover | 2.6% |
| cost-model cost a year | 0.82% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 2.34% / -1.08% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 35% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.89.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.58 | 0.45 |
| best-gross half-life | 40 | 40 |
| Sharpe, gross, unsmoothed | 0.23 | 0.14 |
| residual Sharpe after momentum and reversal | 0.42 | 0.49 |
| Sharpe, gross, returns clipped at ±30% | 0.54 | 0.42 |
| rank IC x 100 | 0.36 | 0.41 |
| IC t-stat | 3.90 | 3.62 |
| P&L t-stat, gross, unsmoothed | 0.72 | 0.47 |
| Sharpe, gross, best-net half-life | 0.58 | 0.45 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.32 | 0.24 |
| best-net half-life | 40 | 40 |
| style R² | 0.32 | 0.37 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=40) | 0.58 | **0.42** | 0.27 | 0.02 | 0.32 |
| unsmoothed (h0) | 0.23 | 0.10 | 0.22 | -0.03 | 0.25 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.02 | -0.05 | 0.09 | 0.06 | -0.06 | 0.00 | 0.53 | -0.02 | 0.28 | 0.11 | -0.26 | -0.20 | -0.20 | -0.15 | 0.18 | 0.32 | 0.10 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.28 | 0.23 | -0.56% | 0.76% | 6.1% |
| 2 | -0.09 | 0.31 | -0.19% | 0.56% | 4.5% |
| 5 | 0.07 | 0.43 | 0.15% | 0.46% | 3.7% |
| 10 | 0.18 | 0.49 | 0.36% | 0.40% | 3.2% |
| 20 | 0.25 | 0.54 | 0.53% | 0.36% | 2.8% |
| 40 | 0.32 | 0.58 | 0.69% | 0.33% | 2.6% |
| 60 | 0.30 | 0.55 | 0.68% | 0.31% | 2.5% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.36 | 0.36 | 0.38 | 0.38 | 0.38 | 0.38 | 0.40 | 0.41 | 0.42 | 0.41 | 0.41 | 0.41 | 0.40 | 0.43 | 0.43 | 0.43 | 0.44 | 0.44 | 0.45 | 0.46 |

## By year

Sharpe gross / net at the best-gross half-life (h=40), unsmoothed (h0) and at the best-net half-life (h=40).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.24 | -0.03 | -0.33 | -1.00 | -1.64 | -0.03 | -0.33 |
| 2013 | 0.83 | 1.25 | 0.89 | 1.32 | 0.64 | 1.25 | 0.89 |
| 2014 | 0.09 | -0.12 | -0.48 | 0.47 | -0.18 | -0.12 | -0.48 |
| 2015 | 0.82 | 1.42 | 1.12 | 1.98 | 1.40 | 1.42 | 1.12 |
| 2016 | 0.04 | 1.08 | 0.77 | 0.30 | -0.24 | 1.08 | 0.77 |
| 2017 | 0.38 | -0.26 | -0.53 | -0.15 | -0.65 | -0.26 | -0.53 |
| 2018 | 0.81 | 1.32 | 1.10 | 0.07 | -0.37 | 1.32 | 1.10 |
| 2019 | 0.27 | 0.89 | 0.65 | 0.54 | 0.02 | 0.89 | 0.65 |
| 2020 | 0.43 | 0.80 | 0.59 | 0.24 | -0.13 | 0.80 | 0.59 |
| 2021 | 0.20 | -0.55 | -0.79 | -1.01 | -1.50 | -0.55 | -0.79 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=40), gross Sharpe 0.58

- Top 1% of name-days: -50% of the gross P&L (12% of the absolute contributions); top 10 names: 39%.
- Returns clipped at ±30%: gross Sharpe 0.54 (return a year 1.14% against 1.26%).
- Against the market: long side 2.34% a year (Sharpe 0.85), short side -1.08% (Sharpe -0.50; positive = its names lagged the market); long share 186%. Raw: long 10.20%, short -8.94%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 22% | 0.28% | 0.28 | 0.24 |
| mid | 38% | 0.48% | 0.43 | 0.29 |
| high | 39% | 0.50% | 0.36 | 0.47 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ENPH@2012-03-30 | ENPH | 0.103% | 8.2% | 989 |
| PTCT@2013-06-20 | PTCT | 0.094% | 7.4% | 1826 |
| TDSC@2004-01-02 | DDD | 0.090% | 7.1% | 2434 |
| TEX@2004-01-02 | TEX | -0.080% | -6.3% | 2517 |
| SGMS@2004-01-02 | SGMS | -0.079% | -6.2% | 2517 |
| AVII@2004-01-02 | SRPT | 0.078% | 6.2% | 2328 |
| SEDG@2015-03-26 | SEDG | 0.074% | 5.9% | 1449 |
| UBNT@2011-10-14 | UI | 0.072% | 5.7% | 2195 |
| MRNA@2018-12-07 | MRNA | 0.070% | 5.5% | 525 |
| ABMD@2004-01-02 | ABMD | 0.069% | 5.5% | 2132 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00391 | 199.7% | 0.7808% | 6.2% |  |
| 2019-02-25 | ONCE@2015-01-30 | ONCE | 0.00331 | 120.1% | 0.3981% | 3.2% |  |
| 2013-09-25 | MAKO@2008-02-14 | MAKO | -0.00357 | 82.2% | -0.2931% | -2.3% |  |
| 2016-01-20 | ZFGN@2014-06-19 | ZFGN | 0.00363 | 78.6% | 0.2858% | 2.3% |  |
| 2020-12-14 | ARVN@2018-09-27 | ARVN | -0.00292 | 95.1% | -0.2771% | -2.2% |  |
| 2015-04-24 | AERI@2013-10-25 | AERI | 0.00420 | -63.6% | -0.2675% | -2.1% |  |
| 2018-02-14 | FOSL@2004-01-02 | FOSL | -0.00300 | 87.7% | -0.2631% | -2.1% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | 0.00150 | 172.2% | 0.2586% | 2.0% |  |
| 2014-01-07 | NBIX@2004-01-02 | NBIX | -0.00278 | 89.7% | -0.2491% | -2.0% |  |
| 2020-04-06 | IMMU@2004-01-02 | IMMU | -0.00233 | 99.8% | -0.2330% | -1.8% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.23

- Top 1% of name-days: -130% of the gross P&L (11% of the absolute contributions); top 10 names: 68%.
- Returns clipped at ±30%: gross Sharpe 0.11 (return a year 0.21% against 0.45%).
- Against the market: long side 1.88% a year (Sharpe 0.71), short side -1.43% (Sharpe -0.67; positive = its names lagged the market); long share 419%. Raw: long 9.75%, short -9.30%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 46% | 0.21% | 0.20 | 0.23 |
| mid | -4% | -0.02% | -0.02 | 0.29 |
| high | 58% | 0.26% | 0.21 | 0.47 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| AVII@2004-01-02 | SRPT | 0.104% | 22.8% | 2328 |
| PTCT@2013-06-20 | PTCT | 0.075% | 16.5% | 1826 |
| ENPH@2012-03-30 | ENPH | 0.074% | 16.4% | 989 |
| INFN@2007-06-07 | INFN | -0.069% | -15.1% | 1909 |
| SGEN@2004-01-02 | SGEN | -0.068% | -14.9% | 2517 |
| MNTA@2004-06-22 |  | 0.066% | 14.7% | 2224 |
| ARWR@2004-09-03 | ARWR | 0.065% | 14.3% | 1338 |
| EXAS@2004-01-02 | EXAS | 0.062% | 13.6% | 2511 |
| ABMD@2004-01-02 | ABMD | 0.061% | 13.4% | 2132 |
| UTHR@2004-01-02 | UTHR | -0.060% | -13.2% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00311 | 199.7% | 0.6221% | 13.7% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00172 | 295.4% | 0.5080% | 11.2% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.00330 | 130.4% | 0.4308% | 9.5% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | 0.00212 | 193.5% | 0.4104% | 9.1% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | 0.00286 | 119.6% | 0.3417% | 7.5% |  |
| 2019-02-25 | ONCE@2015-01-30 | ONCE | 0.00250 | 120.1% | 0.3006% | 6.6% |  |
| 2018-02-14 | FOSL@2004-01-02 | FOSL | -0.00312 | 87.7% | -0.2738% | -6.0% |  |
| 2013-09-25 | MAKO@2008-02-14 | MAKO | -0.00328 | 82.2% | -0.2698% | -6.0% |  |
| 2015-12-10 | BLT@2004-01-02 | BLT | 0.00312 | 84.2% | 0.2626% | 5.8% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | 0.00142 | 172.2% | 0.2439% | 5.4% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.18 | 0.28 | 0.60 |

## Trials

Trials in this window, every evaluation counted: **44,326**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
