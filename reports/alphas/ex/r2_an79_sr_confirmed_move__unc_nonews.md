# r2_an79_sr_confirmed_move__unc_nonews

Unconfirmed leg on shocks without any non-analyst article known in d-1 .. d (no news, no analyst: liquidity or sentiment).

Family AN, catalogue idea AN79; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=40)** | **0.49** |
| Sharpe, gross, unsmoothed | 0.04 |
| Sharpe, gross, after momentum and reversal (h=40 / h0) | 0.41 / -0.26 |
| Sharpe, gross, returns clipped at ±30% (h=40 / h0) | 0.60 / 0.17 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 2% / 19% / -45% |
| rank IC (1 session ahead), mean | 0.0015 |
| IC information ratio, annualised | 0.85 |
| IC t-stat (Newey-West, 10 lags) | 2.64 |
| years with positive IC | 80% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0043 / 2.49 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.12 |
| best-net smoothing half-life (sessions) | 40 |
| Sharpe, gross, best-net half-life | 0.49 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.10 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.10 |
| Sharpe, net, traded one session later | 0.09 |
| Sharpe, net of the cost model ($100M) | -0.18 |
| annual return, net of 5 bps | 0.21% |
| daily turnover | 4.2% |
| cost-model cost a year | 1.11% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.38% / 0.62% |
| beta to the equal-weighted market | 0.02 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.81.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.49 | 0.40 |
| best-gross half-life | 40 | 60 |
| Sharpe, gross, unsmoothed | 0.04 | 0.05 |
| residual Sharpe after momentum and reversal | 0.41 | 0.27 |
| Sharpe, gross, returns clipped at ±30% | 0.60 | 0.45 |
| rank IC x 100 | 0.15 | 0.16 |
| IC t-stat | 2.64 | 2.40 |
| P&L t-stat, gross, unsmoothed | 0.12 | 0.18 |
| Sharpe, gross, best-net half-life | 0.49 | 0.40 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.10 | 0.15 |
| best-net half-life | 40 | 60 |
| style R² | 0.14 | 0.31 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=40) | 0.49 | **0.41** | -0.08 | 0.11 | 0.07 |
| unsmoothed (h0) | 0.04 | -0.26 | 0.05 | 0.41 | 0.12 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.15 | 0.12 | -0.03 | -0.06 | 0.01 | 0.14 | -0.15 | -0.19 | 0.06 | -0.13 | 0.07 | 0.12 | 0.18 | 0.10 | 0.04 | 0.14 | -0.34 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.78 | 0.04 | -3.48% | 3.40% | 27.0% |
| 2 | -0.50 | 0.08 | -2.00% | 2.08% | 16.5% |
| 5 | -0.35 | 0.17 | -1.17% | 1.50% | 11.9% |
| 10 | -0.16 | 0.32 | -0.44% | 1.08% | 8.6% |
| 20 | 0.04 | 0.46 | 0.10% | 0.75% | 5.9% |
| 40 | 0.10 | 0.49 | 0.21% | 0.53% | 4.2% |
| 60 | 0.10 | 0.47 | 0.19% | 0.45% | 3.6% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.15 | 0.16 | 0.15 | 0.15 | 0.13 | 0.12 | 0.11 | 0.13 | 0.17 | 0.17 | 0.12 | 0.12 | 0.12 | 0.10 | 0.10 | 0.08 | 0.06 | 0.07 | 0.10 | 0.10 |

## By year

Sharpe gross / net at the best-gross half-life (h=40), unsmoothed (h0) and at the best-net half-life (h=40).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.27 | 0.19 | -0.27 | 0.59 | -0.58 | 0.19 | -0.27 |
| 2013 | 0.19 | 0.27 | -0.25 | 0.30 | -1.06 | 0.27 | -0.25 |
| 2014 | 0.11 | -0.15 | -0.52 | -0.56 | -1.59 | -0.15 | -0.52 |
| 2015 | -0.06 | 0.80 | 0.45 | 0.38 | -0.60 | 0.80 | 0.45 |
| 2016 | 0.23 | 0.70 | 0.36 | 0.78 | -0.02 | 0.70 | 0.36 |
| 2017 | 0.12 | 0.20 | -0.21 | -0.48 | -1.59 | 0.20 | -0.21 |
| 2018 | 0.34 | 1.12 | 0.69 | 0.59 | -0.57 | 1.12 | 0.69 |
| 2019 | 0.16 | -0.76 | -1.12 | 0.14 | -0.71 | -0.76 | -1.12 |
| 2020 | -0.18 | 0.78 | 0.47 | -1.21 | -1.65 | 0.78 | 0.47 |
| 2021 | 0.34 | 1.63 | 1.21 | 1.27 | 0.46 | 1.63 | 1.21 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=40), gross Sharpe 0.49

- Top 1% of name-days: 2% of the gross P&L (19% of the absolute contributions); top 10 names: -45%.
- Returns clipped at ±30%: gross Sharpe 0.60 (return a year 1.19% against 0.99%).
- Against the market: long side 0.38% a year (Sharpe 0.21), short side 0.62% (Sharpe 0.37; positive = its names lagged the market); long share 38%. Raw: long 8.24%, short -7.25%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 8% | 0.08% | 0.08 | 0.17 |
| mid | 6% | 0.06% | 0.04 | 0.36 |
| high | 86% | 0.86% | 0.75 | 0.47 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ESPR@2013-06-26 | ESPR | -0.063% | -6.3% | 1650 |
| SN@2011-12-14 | SN | -0.063% | -6.3% | 1077 |
| ATW@2004-01-02 |  | 0.060% | 6.0% | 1469 |
| CLB@2004-01-02 | CLB | -0.058% | -5.8% | 2149 |
| FOSL@2004-01-02 | FOSL | -0.056% | -5.7% | 2053 |
| EQT@2004-01-02 | EQT | -0.055% | -5.6% | 2421 |
| EDMC@2009-10-02 | EDMC | -0.055% | -5.5% | 147 |
| BE@2018-07-25 | BE | -0.054% | -5.4% | 448 |
| ALNY@2004-05-28 | ALNY | -0.053% | -5.4% | 2517 |
| CWEI@2004-01-02 |  | -0.053% | -5.3% | 963 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-12-03 | BOLD@2016-07-20 | BOLD | -0.00356 | 106.0% | -0.3774% | -3.8% |  |
| 2017-03-20 | ESPR@2013-06-26 | ESPR | -0.00490 | 74.1% | -0.3636% | -3.7% |  |
| 2019-02-25 | ONCE@2015-01-30 | ONCE | -0.00303 | 120.1% | -0.3634% | -3.7% |  |
| 2015-09-09 | TTPH@2013-03-20 | TTPH | -0.00384 | -78.8% | 0.3028% | 3.1% |  |
| 2013-01-23 | MAPP@2007-10-05 | MAPP | 0.00450 | 58.6% | 0.2634% | 2.7% |  |
| 2013-02-25 | AFFY@2006-12-15 | AFFY | 0.00299 | -85.4% | -0.2556% | -2.6% | yes |
| 2018-04-10 | PAY@2005-04-29 | PAY | -0.00475 | 51.9% | -0.2463% | -2.5% |  |
| 2018-02-14 | FOSL@2004-01-02 | FOSL | -0.00278 | 87.7% | -0.2441% | -2.5% |  |
| 2020-09-23 | WVE@2015-11-11 | WVE | -0.00630 | -36.7% | 0.2316% | 2.3% |  |
| 2017-05-10 | VSI@2009-10-28 | VSI | 0.00695 | -33.2% | -0.2305% | -2.3% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.04

- Top 1% of name-days: -1069% of the gross P&L (15% of the absolute contributions); top 10 names: -475%.
- Returns clipped at ±30%: gross Sharpe 0.17 (return a year 0.74% against 0.16%).
- Against the market: long side 0.71% a year (Sharpe 0.20), short side -0.52% (Sharpe -0.15; positive = its names lagged the market); long share 384%. Raw: long 8.55%, short -8.38%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 117% | 0.19% | 0.08 | 0.17 |
| mid | -144% | -0.24% | -0.09 | 0.37 |
| high | 127% | 0.21% | 0.09 | 0.46 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ALLO@2018-10-11 | ALLO | -0.235% | -142.8% | 113 |
| BE@2018-07-25 | BE | -0.214% | -130.0% | 59 |
| WLL@2004-01-02 | WLL | -0.155% | -94.0% | 350 |
| ARCT@2017-11-16 | ARCT | -0.152% | -92.4% | 63 |
| KOD@2018-10-04 | KOD | -0.136% | -82.6% | 103 |
| RKUS@2012-11-16 | RKUS | -0.131% | -79.9% | 111 |
| MGNX@2013-10-10 | MGNX | -0.127% | -77.4% | 238 |
| WPXw@2011-12-12 | WPX | 0.124% | 75.4% | 310 |
| CPA@2005-12-15 | CPA | 0.123% | 74.9% | 545 |
| CYBR@2014-09-24 | CYBR | 0.121% | 73.4% | 299 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00800 | 230.9% | -1.8484% | -112.4% |  |
| 2020-05-14 | ALLO@2018-10-11 | ALLO | -0.04186 | 36.0% | -1.5054% | -91.6% |  |
| 2020-06-30 | BE@2018-07-25 | BE | -0.03916 | 32.4% | -1.2672% | -77.1% |  |
| 2020-05-20 | ACMR@2017-11-03 | ACMR | -0.07652 | -16.2% | 1.2360% | 75.2% |  |
| 2019-08-01 | TCB@2004-01-02 | TCF | -0.01223 | 92.6% | -1.1326% | -68.9% |  |
| 2021-08-03 | ARCT@2017-11-16 | ARCT | -0.01518 | 68.1% | -1.0329% | -62.8% |  |
| 2016-04-27 | RHI@2004-01-02 | RHI | 0.08061 | -12.3% | -0.9887% | -60.1% |  |
| 2020-08-06 | DNLI@2017-12-08 | DNLI | 0.02720 | 36.2% | 0.9855% | 59.9% |  |
| 2016-04-04 | RKUS@2012-11-16 | RKUS | -0.02918 | 32.4% | -0.9454% | -57.5% |  |
| 2020-06-29 | NGM@2019-04-04 | NGM | -0.06640 | -12.5% | 0.8281% | 50.4% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.11 | 0.22 | 0.13 |

## Trials

Trials in this window, every evaluation counted: **94,509**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
