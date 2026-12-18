# r2_al62_tech_peer_momentum__xind_strong

AL62: technology peers (top 30 by cosine of patent-class vectors over 985 sessions, TECHSIM at least 0.15, rebuilt monthly, classes at issue) lead; x = TECHSIM-weighted mean of the peers' summed industry-adjusted returns over rows t-L .. t-1; E = E_pat with 5+ peers; L = 21, peers outside own 2-digit SIC with TECHSIM at least 0.4 only (at least 3).

Family AL, catalogue idea AL62; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.56** |
| Sharpe, gross, unsmoothed | 0.24 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.48 / 0.30 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.52 / 0.22 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 68% / 15% / 63% |
| rank IC (1 session ahead), mean | 0.0009 |
| IC information ratio, annualised | 0.26 |
| IC t-stat (Newey-West, 10 lags) | 0.87 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0009 / 0.87 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.78 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.56 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.26 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.26 |
| Sharpe, net, traded one session later | 0.23 |
| Sharpe, net of the cost model ($100M) | -0.17 |
| annual return, net of 5 bps | 0.72% |
| daily turnover | 4.9% |
| cost-model cost a year | 1.81% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 2.04% / -0.45% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 28% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.96.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.56 | 0.38 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | 0.24 | 0.13 |
| residual Sharpe after momentum and reversal | 0.48 | 0.35 |
| Sharpe, gross, returns clipped at ±30% | 0.52 | 0.34 |
| rank IC x 100 | 0.09 | 0.03 |
| IC t-stat | 0.87 | 0.23 |
| P&L t-stat, gross, unsmoothed | 0.78 | 0.44 |
| Sharpe, gross, best-net half-life | 0.56 | 0.38 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.26 | 0.11 |
| best-net half-life | 60 | 60 |
| style R² | 0.11 | 0.16 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.56 | **0.48** | 0.19 | -0.01 | 0.10 |
| unsmoothed (h0) | 0.24 | 0.30 | 0.03 | -0.07 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.02 | -0.01 | 0.11 | -0.02 | 0.00 | 0.03 | 0.31 | 0.02 | 0.11 | 0.08 | -0.12 | -0.11 | -0.13 | -0.12 | 0.08 | 0.11 | 0.20 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.51 | 0.24 | -3.62% | 3.94% | 31.3% |
| 2 | -0.69 | 0.16 | -1.71% | 1.84% | 14.6% |
| 5 | -0.37 | 0.27 | -0.91% | 1.33% | 10.5% |
| 10 | -0.14 | 0.38 | -0.34% | 1.06% | 8.4% |
| 20 | 0.07 | 0.49 | 0.18% | 0.84% | 6.7% |
| 40 | 0.21 | 0.55 | 0.57% | 0.68% | 5.4% |
| 60 | 0.26 | 0.56 | 0.72% | 0.61% | 4.9% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.09 | 0.02 | 0.01 | -0.00 | -0.04 | -0.03 | -0.00 | 0.03 | 0.07 | 0.04 | 0.06 | 0.12 | 0.20 | 0.26 | 0.19 | 0.13 | 0.18 | 0.22 | 0.30 | 0.28 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.10 | -0.56 | -0.96 | -0.84 | -2.88 | -0.56 | -0.96 |
| 2013 | 0.72 | 1.40 | 1.05 | 2.16 | -0.03 | 1.40 | 1.05 |
| 2014 | 0.20 | 0.25 | 0.02 | 0.47 | -1.16 | 0.25 | 0.02 |
| 2015 | -0.01 | 1.42 | 1.13 | -0.78 | -2.71 | 1.42 | 1.13 |
| 2016 | -0.41 | -0.05 | -0.37 | -1.04 | -2.67 | -0.05 | -0.37 |
| 2017 | 0.51 | 0.29 | -0.04 | 0.60 | -1.18 | 0.29 | -0.04 |
| 2018 | 0.30 | 1.00 | 0.69 | 0.17 | -1.69 | 1.00 | 0.69 |
| 2019 | 0.18 | 1.31 | 0.95 | 1.15 | -0.68 | 1.31 | 0.95 |
| 2020 | -0.09 | 0.46 | 0.19 | 1.23 | -0.17 | 0.46 | 0.19 |
| 2021 | -0.35 | 0.32 | 0.00 | -0.72 | -2.50 | 0.32 | 0.00 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.56

- Top 1% of name-days: 68% of the gross P&L (15% of the absolute contributions); top 10 names: 63%.
- Returns clipped at ±30%: gross Sharpe 0.52 (return a year 1.33% against 1.58%).
- Against the market: long side 2.04% a year (Sharpe 0.58), short side -0.45% (Sharpe -0.16; positive = its names lagged the market); long share 129%. Raw: long 9.90%, short -8.31%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 56% | 0.89% | 0.63 | 0.26 |
| mid | -15% | -0.24% | -0.14 | 0.29 |
| high | 59% | 0.93% | 0.65 | 0.45 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| PBYI@2012-10-19 | PBYI | 0.186% | 11.8% | 1911 |
| ENPH@2012-03-30 | ENPH | 0.141% | 8.9% | 883 |
| SSYS@2004-01-02 | SSYS | 0.136% | 8.6% | 2041 |
| AERI@2013-10-25 | AERI | 0.133% | 8.4% | 1723 |
| SABR@2014-04-17 | SABR | -0.115% | -7.2% | 1061 |
| GPRO@2014-06-26 | GPRO | 0.113% | 7.2% | 1244 |
| SPWRA@2008-09-30 | SPWR | 0.113% | 7.1% | 2122 |
| TSLA@2010-06-29 | TSLA | 0.112% | 7.1% | 1809 |
| ASTE@2004-01-02 | ASTE | 0.093% | 5.8% | 2517 |
| IPGP@2006-12-13 | IPGP | 0.090% | 5.7% | 2363 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00922 | 295.4% | 2.7248% | 17.2% |  |
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00430 | 281.1% | -1.2097% | -7.6% |  |
| 2012-11-01 | CMVT@2004-01-02 | CMVT | 0.01549 | -48.4% | -0.7502% | -4.7% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00264 | 230.9% | 0.6104% | 3.9% |  |
| 2015-09-16 | ITCI@2014-01-31 | ITCI | 0.00633 | 86.9% | 0.5496% | 3.5% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | -0.00410 | 130.4% | -0.5353% | -3.4% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | -0.00355 | 145.0% | -0.5149% | -3.3% |  |
| 2018-09-27 | GERN@2004-01-02 | GERN | 0.00770 | -62.9% | -0.4843% | -3.1% |  |
| 2017-03-20 | ESPR@2013-06-26 | ESPR | 0.00539 | 74.1% | 0.3998% | 2.5% |  |
| 2021-06-02 | KOSS@2004-01-02 | KOSS | 0.00578 | 68.6% | 0.3968% | 2.5% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.24

- Top 1% of name-days: 123% of the gross P&L (12% of the absolute contributions); top 10 names: 67%.
- Returns clipped at ±30%: gross Sharpe 0.22 (return a year 0.50% against 0.57%).
- Against the market: long side 1.74% a year (Sharpe 0.56), short side -1.13% (Sharpe -0.38; positive = its names lagged the market); long share 285%. Raw: long 9.59%, short -9.01%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 134% | 0.77% | 0.60 | 0.25 |
| mid | -2% | -0.01% | -0.01 | 0.29 |
| high | -32% | -0.18% | -0.14 | 0.47 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| PBYI@2012-10-19 | PBYI | 0.232% | 40.3% | 1911 |
| EDIT@2016-02-03 | EDIT | 0.114% | 19.9% | 652 |
| AVAV@2007-01-23 | AVAV | 0.114% | 19.8% | 2517 |
| WATT@2014-03-28 | WATT | 0.110% | 19.1% | 463 |
| SGMS@2004-01-02 | SGMS | -0.099% | -17.2% | 2226 |
| SABR@2014-04-17 | SABR | -0.093% | -16.2% | 821 |
| AERI@2013-10-25 | AERI | 0.090% | 15.7% | 1723 |
| ICPT@2012-10-11 | ICPT | -0.084% | -14.7% | 420 |
| GTI@2004-01-02 | GTI | 0.079% | 13.8% | 691 |
| DERM@2014-10-03 |  | -0.076% | -13.2% | 755 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00508 | 295.4% | 1.5003% | 26.1% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | 0.00465 | 168.1% | 0.7810% | 13.6% |  |
| 2016-06-27 | HTWR@2009-02-25 | HTWR | -0.00632 | 92.8% | -0.5860% | -10.2% |  |
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00179 | 281.1% | -0.5022% | -8.7% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00210 | 230.9% | 0.4859% | 8.5% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00244 | 171.6% | 0.4186% | 7.3% |  |
| 2018-11-02 | PBYI@2012-10-19 | PBYI | 0.00827 | -48.0% | -0.3969% | -6.9% |  |
| 2018-01-17 | JUNO@2014-12-19 | JUNO | -0.00761 | 51.9% | -0.3945% | -6.9% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | -0.00218 | 172.2% | -0.3758% | -6.5% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | -0.00286 | 130.4% | -0.3726% | -6.5% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.22 | 0.02 | 0.13 |

## Trials

Trials in this window, every evaluation counted: **58,522**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
