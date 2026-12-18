# r2_al48_pat_grant_window_return__diff_quiet2_vol125

AL48: market verdict on grant days, r_g = 3-day industry-adjusted return from the grant Tuesday / (sqrt 3 * sigma63), clipped +-4, usable from g+3; E_pat (5+ patents in 3 years); names in E without a grant week score 0; quiet (at most 1.25 times the mean dollar volume) grant weeks against such non-grant Tuesdays over 26 weeks.

Family AL, catalogue idea AL48; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=10)** | **0.52** |
| Sharpe, gross, unsmoothed | 0.45 |
| Sharpe, gross, after momentum and reversal (h=10 / h0) | 0.53 / 0.45 |
| Sharpe, gross, returns clipped at ±30% (h=10 / h0) | 0.43 / 0.33 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 56% / 12% / 24% |
| rank IC (1 session ahead), mean | 0.0013 |
| IC information ratio, annualised | 0.56 |
| IC t-stat (Newey-West, 10 lags) | 1.76 |
| years with positive IC | 60% |
| share of names scored exactly 0 (sparse above 50%) | 20% |
| event IC (scored names only), mean / t-stat | 0.0011 / 1.43 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.49 |
| best-net smoothing half-life (sessions) | 40 |
| Sharpe, gross, best-net half-life | 0.51 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.15 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.10 |
| Sharpe, net, traded one session later | 0.14 |
| Sharpe, net of the cost model ($100M) | -0.19 |
| annual return, net of 5 bps | 0.25% |
| daily turnover | 2.7% |
| cost-model cost a year | 0.90% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 2.14% / -1.28% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 35% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.96.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.52 | 0.56 |
| best-gross half-life | 10 | 40 |
| Sharpe, gross, unsmoothed | 0.45 | 0.44 |
| residual Sharpe after momentum and reversal | 0.53 | 0.58 |
| Sharpe, gross, returns clipped at ±30% | 0.43 | 0.50 |
| rank IC x 100 | 0.13 | 0.15 |
| IC t-stat | 1.76 | 2.01 |
| P&L t-stat, gross, unsmoothed | 1.49 | 1.49 |
| Sharpe, gross, best-net half-life | 0.51 | 0.56 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.15 | 0.23 |
| best-net half-life | 40 | 40 |
| style R² | 0.02 | 0.04 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=10) | 0.52 | **0.53** | -0.01 | 0.00 | 0.00 |
| unsmoothed (h0) | 0.45 | 0.45 | -0.01 | 0.01 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.00 | 0.03 | -0.03 | 0.02 | -0.01 | 0.03 | -0.04 | 0.03 | -0.08 | 0.03 | 0.05 | 0.06 | 0.04 | 0.07 | -0.05 | 0.02 | 0.16 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.23 | 0.45 | -0.37% | 0.83% | 6.6% |
| 2 | -0.04 | 0.49 | -0.07% | 0.61% | 4.8% |
| 5 | 0.05 | 0.51 | 0.08% | 0.49% | 3.9% |
| 10 | 0.10 | 0.52 | 0.17% | 0.42% | 3.4% |
| 20 | 0.11 | 0.50 | 0.18% | 0.38% | 3.0% |
| 40 | 0.15 | 0.51 | 0.25% | 0.34% | 2.7% |
| 60 | 0.14 | 0.48 | 0.23% | 0.33% | 2.6% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.13 | 0.11 | 0.13 | 0.11 | 0.11 | 0.09 | 0.10 | 0.09 | 0.10 | 0.07 | 0.07 | 0.04 | 0.04 | 0.05 | 0.06 | 0.09 | 0.09 | 0.11 | 0.11 | 0.11 |

## By year

Sharpe gross / net at the best-gross half-life (h=10), unsmoothed (h0) and at the best-net half-life (h=40).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.07 | 0.55 | 0.14 | 0.36 | -0.33 | 0.21 | -0.14 |
| 2013 | 0.63 | 1.46 | 0.98 | 1.25 | 0.44 | 1.04 | 0.64 |
| 2014 | 0.11 | 0.33 | -0.17 | 0.75 | -0.04 | -0.16 | -0.57 |
| 2015 | 0.01 | 0.14 | -0.30 | 0.46 | -0.27 | -0.25 | -0.63 |
| 2016 | -0.02 | 0.67 | 0.25 | -0.15 | -0.82 | 1.35 | 0.98 |
| 2017 | 0.20 | -0.37 | -0.77 | 0.03 | -0.64 | -0.60 | -0.96 |
| 2018 | 0.41 | 0.26 | -0.12 | -0.40 | -1.02 | 1.10 | 0.77 |
| 2019 | 0.46 | 2.85 | 2.46 | 2.49 | 1.84 | 2.58 | 2.22 |
| 2020 | -0.38 | -0.42 | -0.83 | -0.01 | -0.61 | -0.25 | -0.59 |
| 2021 | -0.09 | -0.06 | -0.47 | 0.00 | -0.67 | 0.14 | -0.21 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=10), gross Sharpe 0.52

- Top 1% of name-days: 56% of the gross P&L (12% of the absolute contributions); top 10 names: 24%.
- Returns clipped at ±30%: gross Sharpe 0.43 (return a year 0.66% against 0.84%).
- Against the market: long side 2.06% a year (Sharpe 0.86), short side -1.21% (Sharpe -0.50; positive = its names lagged the market); long share 242%. Raw: long 9.91%, short -9.07%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 74% | 0.63% | 0.58 | 0.26 |
| mid | -5% | -0.04% | -0.04 | 0.32 |
| high | 31% | 0.26% | 0.27 | 0.42 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ENPH@2012-03-30 | ENPH | 0.085% | 10.1% | 989 |
| EXAS@2004-01-02 | EXAS | 0.083% | 9.9% | 2511 |
| ENDP@2004-01-02 | ENDP | 0.081% | 9.6% | 1948 |
| CPS@2013-10-17 | CPS | 0.072% | 8.5% | 1428 |
| IVC@2004-01-02 | IVC | 0.072% | 8.5% | 1761 |
| TEX@2004-01-02 | TEX | -0.069% | -8.2% | 2517 |
| QUAD@2010-07-06 | QUAD | 0.069% | 8.2% | 1684 |
| FTNT@2009-11-18 | FTNT | -0.065% | -7.8% | 2517 |
| HTI@2004-11-01 | HALO | -0.063% | -7.5% | 2517 |
| ARRY@2004-01-02 |  | -0.063% | -7.5% | 1023 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00241 | 199.7% | 0.4818% | 5.7% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.00330 | 130.4% | 0.4299% | 5.1% |  |
| 2019-02-25 | ONCE@2015-01-30 | ONCE | 0.00285 | 120.1% | 0.3422% | 4.1% |  |
| 2013-02-25 | AFFY@2006-12-15 | AFFY | -0.00326 | -85.4% | 0.2784% | 3.3% | yes |
| 2017-12-27 | WATT@2014-03-28 | WATT | -0.00164 | 168.1% | -0.2749% | -3.3% |  |
| 2018-02-14 | FOSL@2004-01-02 | FOSL | -0.00311 | 87.7% | -0.2733% | -3.2% |  |
| 2014-03-21 | ECYT@2011-02-04 | ECYT | 0.00293 | 92.4% | 0.2705% | 3.2% |  |
| 2015-12-10 | BLT@2004-01-02 | BLT | 0.00321 | 84.2% | 0.2704% | 3.2% |  |
| 2020-12-14 | ARVN@2018-09-27 | ARVN | -0.00273 | 95.1% | -0.2595% | -3.1% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | 0.00146 | 170.8% | 0.2490% | 3.0% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.45

- Top 1% of name-days: 40% of the gross P&L (11% of the absolute contributions); top 10 names: 63%.
- Returns clipped at ±30%: gross Sharpe 0.33 (return a year 0.49% against 0.71%).
- Against the market: long side 1.87% a year (Sharpe 0.79), short side -1.16% (Sharpe -0.48; positive = its names lagged the market); long share 262%. Raw: long 9.73%, short -9.02%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 90% | 0.64% | 0.60 | 0.26 |
| mid | -25% | -0.17% | -0.16 | 0.32 |
| high | 35% | 0.25% | 0.27 | 0.42 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ENDP@2004-01-02 | ENDP | 0.083% | 11.7% | 1948 |
| CPS@2013-10-17 | CPS | 0.079% | 11.0% | 1428 |
| AVII@2004-01-02 | SRPT | 0.077% | 10.8% | 2328 |
| EXAS@2004-01-02 | EXAS | 0.073% | 10.2% | 2511 |
| HZNP@2011-07-28 | HZNP | 0.069% | 9.6% | 1993 |
| ENPH@2012-03-30 | ENPH | 0.068% | 9.6% | 989 |
| MMSI@2004-01-02 | MMSI | 0.068% | 9.5% | 2517 |
| QUAD@2010-07-06 | QUAD | 0.068% | 9.5% | 1678 |
| SGMS@2004-01-02 | SGMS | -0.067% | -9.4% | 2517 |
| BRKS@2004-01-02 | AZTA | -0.066% | -9.2% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00220 | 199.7% | 0.4392% | 6.2% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00145 | 295.4% | 0.4280% | 6.0% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.00314 | 130.4% | 0.4089% | 5.7% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00171 | 230.9% | -0.3959% | -5.6% |  |
| 2019-02-25 | ONCE@2015-01-30 | ONCE | 0.00249 | 120.1% | 0.2987% | 4.2% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | 0.00240 | 119.6% | 0.2874% | 4.0% |  |
| 2015-12-10 | BLT@2004-01-02 | BLT | 0.00332 | 84.2% | 0.2793% | 3.9% |  |
| 2013-02-25 | AFFY@2006-12-15 | AFFY | -0.00312 | -85.4% | 0.2667% | 3.7% | yes |
| 2018-02-14 | FOSL@2004-01-02 | FOSL | -0.00301 | 87.7% | -0.2640% | -3.7% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | 0.00202 | 130.0% | 0.2630% | 3.7% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.24 | -0.07 | 0.21 |

## Trials

Trials in this window, every evaluation counted: **47,182**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
