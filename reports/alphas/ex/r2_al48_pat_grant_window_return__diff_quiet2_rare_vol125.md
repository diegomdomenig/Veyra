# r2_al48_pat_grant_window_return__diff_quiet2_rare_vol125

AL48: market verdict on grant days, r_g = 3-day industry-adjusted return from the grant Tuesday / (sqrt 3 * sigma63), clipped +-4, usable from g+3; E_pat (5+ patents in 3 years); names in E without a grant week score 0; quiet (at most 1.25 times the mean dollar volume) grant weeks against such non-grant Tuesdays over 26 weeks; E_pat names with at most 26 grant weeks in the trailing 252 sessions only.

Family AL, catalogue idea AL48; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.73** |
| Sharpe, gross, unsmoothed | 0.54 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.70 / 0.51 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.68 / 0.40 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 56% / 12% / -10% |
| rank IC (1 session ahead), mean | 0.0009 |
| IC information ratio, annualised | 0.34 |
| IC t-stat (Newey-West, 10 lags) | 1.12 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 14% |
| event IC (scored names only), mean / t-stat | 0.0010 / 1.10 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.80 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.73 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.44 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.44 |
| Sharpe, net, traded one session later | 0.41 |
| Sharpe, net of the cost model ($100M) | 0.06 |
| annual return, net of 5 bps | 0.90% |
| daily turnover | 2.8% |
| cost-model cost a year | 1.13% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 2.24% / -0.72% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 24% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.96.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.73 | 0.80 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | 0.54 | 0.57 |
| residual Sharpe after momentum and reversal | 0.70 | 0.80 |
| Sharpe, gross, returns clipped at ±30% | 0.68 | 0.76 |
| rank IC x 100 | 0.09 | 0.14 |
| IC t-stat | 1.12 | 1.70 |
| P&L t-stat, gross, unsmoothed | 1.80 | 1.91 |
| Sharpe, gross, best-net half-life | 0.73 | 0.80 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.44 | 0.53 |
| best-net half-life | 60 | 60 |
| style R² | 0.01 | 0.03 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.73 | **0.70** | 0.01 | 0.02 | 0.00 |
| unsmoothed (h0) | 0.54 | 0.51 | -0.00 | 0.02 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.00 | 0.02 | 0.00 | -0.01 | 0.01 | 0.03 | 0.02 | 0.00 | -0.04 | 0.03 | 0.00 | 0.04 | -0.00 | 0.04 | -0.02 | 0.01 | 0.43 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.04 | 0.54 | -0.08% | 0.94% | 7.5% |
| 2 | 0.15 | 0.58 | 0.30% | 0.66% | 5.2% |
| 5 | 0.21 | 0.59 | 0.43% | 0.53% | 4.2% |
| 10 | 0.29 | 0.63 | 0.59% | 0.46% | 3.6% |
| 20 | 0.30 | 0.62 | 0.61% | 0.40% | 3.2% |
| 40 | 0.40 | 0.70 | 0.81% | 0.37% | 2.9% |
| 60 | 0.44 | 0.73 | 0.90% | 0.35% | 2.8% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.09 | 0.09 | 0.09 | 0.08 | 0.09 | 0.08 | 0.10 | 0.10 | 0.11 | 0.10 | 0.09 | 0.06 | 0.04 | 0.05 | 0.06 | 0.10 | 0.11 | 0.11 | 0.13 | 0.12 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.01 | 0.47 | 0.18 | 0.90 | 0.27 | 0.47 | 0.18 |
| 2013 | 0.61 | 1.53 | 1.20 | 1.34 | 0.67 | 1.53 | 1.20 |
| 2014 | -0.20 | -0.58 | -0.90 | 0.03 | -0.62 | -0.58 | -0.90 |
| 2015 | 0.13 | 0.10 | -0.21 | 0.92 | 0.27 | 0.10 | -0.21 |
| 2016 | -0.05 | 1.78 | 1.47 | 0.19 | -0.39 | 1.78 | 1.47 |
| 2017 | 0.03 | -1.19 | -1.49 | -0.29 | -0.86 | -1.19 | -1.49 |
| 2018 | 0.24 | 0.73 | 0.45 | -0.89 | -1.41 | 0.73 | 0.45 |
| 2019 | 0.53 | 3.02 | 2.75 | 2.70 | 2.16 | 3.02 | 2.75 |
| 2020 | -0.17 | 0.85 | 0.57 | 0.90 | 0.38 | 0.85 | 0.57 |
| 2021 | -0.19 | 0.27 | -0.00 | -0.32 | -0.85 | 0.27 | -0.00 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.73

- Top 1% of name-days: 56% of the gross P&L (12% of the absolute contributions); top 10 names: -10%.
- Returns clipped at ±30%: gross Sharpe 0.68 (return a year 1.29% against 1.50%).
- Against the market: long side 2.24% a year (Sharpe 0.80), short side -0.72% (Sharpe -0.26; positive = its names lagged the market); long share 148%. Raw: long 10.09%, short -8.59%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 50% | 0.75% | 0.55 | 0.32 |
| mid | 9% | 0.13% | 0.10 | 0.34 |
| high | 41% | 0.62% | 0.57 | 0.34 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ENPH@2012-03-30 | ENPH | 0.132% | 8.8% | 989 |
| HUN@2005-02-11 | HUN | -0.120% | -8.0% | 2490 |
| MRNA@2018-12-07 | MRNA | 0.115% | 7.7% | 525 |
| TEX@2004-01-02 | TEX | -0.113% | -7.5% | 2517 |
| PCYC@2004-01-02 |  | -0.101% | -6.7% | 857 |
| GPAC@2015-10-29 | PRPL | 0.100% | 6.7% | 442 |
| IVC@2004-01-02 | IVC | 0.091% | 6.0% | 1761 |
| GEVA@2011-11-04 |  | -0.088% | -5.9% | 547 |
| PINS@2019-04-18 | PINS | -0.087% | -5.8% | 442 |
| HTI@2004-11-01 | HALO | -0.084% | -5.6% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00376 | 199.7% | 0.7516% | 5.0% |  |
| 2019-02-25 | ONCE@2015-01-30 | ONCE | 0.00540 | 120.1% | 0.6481% | 4.3% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | 0.00289 | 193.5% | 0.5586% | 3.7% |  |
| 2014-03-21 | ECYT@2011-02-04 | ECYT | 0.00500 | 92.4% | 0.4620% | 3.1% |  |
| 2020-12-14 | ARVN@2018-09-27 | ARVN | -0.00482 | 95.1% | -0.4585% | -3.1% |  |
| 2015-04-24 | AERI@2013-10-25 | AERI | 0.00612 | -63.6% | -0.3892% | -2.6% |  |
| 2021-06-02 | KOSS@2004-01-02 | KOSS | 0.00553 | 68.6% | 0.3794% | 2.5% |  |
| 2018-02-14 | FOSL@2004-01-02 | FOSL | -0.00415 | 87.7% | -0.3644% | -2.4% |  |
| 2021-11-18 | DRNA@2014-01-30 | DRNA | 0.00456 | 78.7% | 0.3588% | 2.4% |  |
| 2015-05-06 | GEVA@2011-11-04 | GEVA | -0.00311 | 112.2% | -0.3485% | -2.3% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.54

- Top 1% of name-days: 75% of the gross P&L (11% of the absolute contributions); top 10 names: 57%.
- Returns clipped at ±30%: gross Sharpe 0.40 (return a year 0.77% against 1.11%).
- Against the market: long side 1.93% a year (Sharpe 0.71), short side -0.82% (Sharpe -0.30; positive = its names lagged the market); long share 173%. Raw: long 9.80%, short -8.69%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 78% | 0.87% | 0.61 | 0.33 |
| mid | -8% | -0.09% | -0.06 | 0.35 |
| high | 30% | 0.33% | 0.31 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ENDP@2004-01-02 | ENDP | 0.115% | 10.3% | 1948 |
| AVII@2004-01-02 | SRPT | 0.114% | 10.3% | 2328 |
| MMSI@2004-01-02 | MMSI | 0.109% | 9.8% | 2495 |
| SGMS@2004-01-02 | SGMS | -0.102% | -9.2% | 2436 |
| CPS@2013-10-17 | CPS | 0.102% | 9.2% | 1428 |
| EXAS@2004-01-02 | EXAS | 0.102% | 9.1% | 2511 |
| HZNP@2011-07-28 | HZNP | 0.102% | 9.1% | 1993 |
| QUAD@2010-07-06 | QUAD | 0.098% | 8.8% | 1678 |
| SPR@2006-11-21 | SPR | -0.091% | -8.2% | 2517 |
| ENPH@2012-03-30 | ENPH | 0.091% | 8.1% | 989 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00318 | 199.7% | 0.6343% | 5.7% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00215 | 295.4% | 0.6340% | 5.7% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.00471 | 130.4% | 0.6148% | 5.5% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00262 | 230.9% | -0.6051% | -5.4% |  |
| 2019-02-25 | ONCE@2015-01-30 | ONCE | 0.00371 | 120.1% | 0.4456% | 4.0% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | 0.00367 | 119.6% | 0.4387% | 3.9% |  |
| 2015-12-10 | BLT@2004-01-02 | BLT | 0.00520 | 84.2% | 0.4380% | 3.9% |  |
| 2013-02-25 | AFFY@2006-12-15 | AFFY | -0.00472 | -85.4% | 0.4029% | 3.6% | yes |
| 2018-02-14 | FOSL@2004-01-02 | FOSL | -0.00413 | 87.7% | -0.3625% | -3.3% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | 0.00270 | 130.0% | 0.3511% | 3.2% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.18 | -0.08 | 0.22 |

## Trials

Trials in this window, every evaluation counted: **47,238**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
