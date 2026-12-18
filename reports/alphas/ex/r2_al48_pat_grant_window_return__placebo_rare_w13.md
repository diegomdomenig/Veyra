# r2_al48_pat_grant_window_return__placebo_rare_w13

AL48: market verdict on grant days, r_g = 3-day industry-adjusted return from the grant Tuesday / (sqrt 3 * sigma63), clipped +-4, usable from g+3; E_pat (5+ patents in 3 years); names in E without a grant week score 0; G over 13 weeks; E_pat names with at most 26 grant weeks in the trailing 252 sessions only; PLACEBO: the company's non-grant Tuesdays in place of its grant weeks.

Family AL, catalogue idea AL48; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.42** |
| Sharpe, gross, unsmoothed | -0.44 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.25 / -0.48 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.35 / -0.46 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -47% / 13% / 62% |
| rank IC (1 session ahead), mean | 0.0014 |
| IC information ratio, annualised | 0.31 |
| IC t-stat (Newey-West, 10 lags) | 0.97 |
| years with positive IC | 40% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0014 / 0.98 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -1.40 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.42 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.24 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.24 |
| Sharpe, net, traded one session later | 0.26 |
| Sharpe, net of the cost model ($100M) | -0.02 |
| annual return, net of 5 bps | 0.95% |
| daily turnover | 3.4% |
| cost-model cost a year | 1.45% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 2.06% / -0.40% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 24% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.92.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.42 | 0.22 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | -0.44 | -0.58 |
| residual Sharpe after momentum and reversal | 0.25 | 0.18 |
| Sharpe, gross, returns clipped at ±30% | 0.35 | 0.17 |
| rank IC x 100 | 0.14 | 0.10 |
| IC t-stat | 0.97 | 0.60 |
| P&L t-stat, gross, unsmoothed | -1.40 | -1.89 |
| Sharpe, gross, best-net half-life | 0.42 | 0.22 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.24 | 0.08 |
| best-net half-life | 60 | 60 |
| style R² | 0.61 | 0.66 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.42 | **0.25** | 0.68 | -0.05 | 0.62 |
| unsmoothed (h0) | -0.44 | -0.48 | 0.35 | -0.25 | 0.31 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.06 | -0.14 | 0.14 | 0.04 | -0.05 | -0.01 | 0.74 | 0.02 | 0.32 | 0.21 | -0.29 | -0.29 | -0.26 | -0.22 | 0.23 | 0.61 | 0.06 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.93 | -0.44 | -3.08% | 1.37% | 10.9% |
| 2 | -0.69 | -0.33 | -2.27% | 0.93% | 7.4% |
| 5 | -0.42 | -0.13 | -1.39% | 0.71% | 5.6% |
| 10 | -0.19 | 0.06 | -0.65% | 0.59% | 4.7% |
| 20 | 0.05 | 0.26 | 0.18% | 0.51% | 4.1% |
| 40 | 0.19 | 0.38 | 0.71% | 0.45% | 3.6% |
| 60 | 0.24 | 0.42 | 0.95% | 0.43% | 3.4% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.14 | 0.16 | 0.20 | 0.26 | 0.26 | 0.24 | 0.25 | 0.32 | 0.38 | 0.39 | 0.43 | 0.44 | 0.47 | 0.45 | 0.44 | 0.40 | 0.42 | 0.46 | 0.49 | 0.52 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.76 | 0.38 | 0.18 | -1.92 | -2.52 | 0.38 | 0.18 |
| 2013 | -0.23 | 0.98 | 0.72 | -0.30 | -0.99 | 0.98 | 0.72 |
| 2014 | -0.05 | -0.19 | -0.44 | -0.17 | -0.86 | -0.19 | -0.44 |
| 2015 | 0.74 | 1.39 | 1.22 | 0.13 | -0.40 | 1.39 | 1.22 |
| 2016 | -0.15 | -1.08 | -1.29 | -1.28 | -1.82 | -1.08 | -1.29 |
| 2017 | -0.20 | 0.63 | 0.44 | -0.70 | -1.24 | 0.63 | 0.44 |
| 2018 | 0.65 | 1.05 | 0.87 | 0.01 | -0.46 | 1.05 | 0.87 |
| 2019 | -0.09 | -0.21 | -0.37 | -0.15 | -0.65 | -0.21 | -0.37 |
| 2020 | 0.59 | 0.20 | 0.08 | -0.60 | -0.91 | 0.20 | 0.08 |
| 2021 | 0.90 | 1.06 | 0.90 | 0.25 | -0.23 | 1.06 | 0.90 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.42

- Top 1% of name-days: -47% of the gross P&L (13% of the absolute contributions); top 10 names: 62%.
- Returns clipped at ±30%: gross Sharpe 0.35 (return a year 1.34% against 1.63%).
- Against the market: long side 2.06% a year (Sharpe 0.53), short side -0.40% (Sharpe -0.15; positive = its names lagged the market); long share 124%. Raw: long 9.91%, short -8.28%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -1% | -0.01% | -0.01 | 0.33 |
| mid | 79% | 1.29% | 0.61 | 0.35 |
| high | 22% | 0.35% | 0.20 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| AVII@2004-01-02 | SRPT | 0.182% | 11.2% | 2328 |
| PCYC@2004-01-02 |  | 0.153% | 9.4% | 857 |
| ARIA@2004-01-02 |  | 0.141% | 8.7% | 1227 |
| SEDG@2015-03-26 | SEDG | 0.114% | 7.0% | 1449 |
| ARRY@2004-01-02 |  | 0.110% | 6.8% | 1023 |
| TNDM@2013-11-14 | TNDM | 0.105% | 6.4% | 903 |
| MNK@2013-07-01 | MNK | 0.104% | 6.4% | 1302 |
| TROX@2012-06-18 | TROX | 0.104% | 6.4% | 1348 |
| TEX@2004-01-02 | TEX | 0.097% | 6.0% | 2517 |
| MRNA@2018-12-07 | MRNA | -0.094% | -5.8% | 525 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00901 | 199.7% | 1.7996% | 11.1% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | -0.00441 | 130.0% | -0.5735% | -3.5% |  |
| 2012-01-09 | INHX@2004-06-04 | INHX | 0.00393 | 140.1% | 0.5506% | 3.4% |  |
| 2015-12-10 | BLT@2004-01-02 | BLT | -0.00578 | 84.2% | -0.4870% | -3.0% |  |
| 2017-01-09 | ARIA@2004-01-02 | ARIA | 0.00651 | 72.9% | 0.4741% | 2.9% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | 0.00260 | 168.1% | 0.4367% | 2.7% |  |
| 2019-02-25 | ONCE@2015-01-30 | ONCE | 0.00359 | 120.1% | 0.4310% | 2.6% |  |
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00148 | 281.1% | -0.4166% | -2.6% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | -0.00283 | 145.0% | -0.4099% | -2.5% |  |
| 2020-12-14 | ARVN@2018-09-27 | ARVN | -0.00429 | 95.1% | -0.4074% | -2.5% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.44

- Top 1% of name-days: 109% of the gross P&L (12% of the absolute contributions); top 10 names: 16%.
- Returns clipped at ±30%: gross Sharpe -0.46 (return a year -1.47% against -1.46%).
- Against the market: long side 0.23% a year (Sharpe 0.07), short side -1.68% (Sharpe -0.61; positive = its names lagged the market); long share -16%. Raw: long 8.09%, short -9.55%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 62% | -0.91% | -0.55 | 0.33 |
| mid | -10% | 0.15% | 0.08 | 0.35 |
| high | 48% | -0.71% | -0.46 | 0.31 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| VRX@2004-01-02 | BHC | -0.125% | 8.6% | 2318 |
| ZGNX@2010-11-23 | ZGNX | -0.113% | 7.7% | 1342 |
| MNK@2013-07-01 | MNK | 0.109% | -7.5% | 1146 |
| INSM@2004-01-02 | INSM | -0.102% | 7.0% | 1963 |
| NLNK@2011-11-11 | NLNK | -0.090% | 6.1% | 695 |
| PCYC@2004-01-02 |  | 0.090% | -6.1% | 857 |
| DERM@2014-10-03 |  | -0.088% | 6.0% | 755 |
| AFFY@2006-12-15 | AFFY | 0.087% | -5.9% | 290 |
| W@2014-10-02 | W | -0.086% | 5.9% | 473 |
| FSLR@2006-11-17 | FSLR | 0.084% | -5.8% | 1835 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00476 | 199.7% | 0.9499% | -6.5% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | 0.00389 | 193.5% | 0.7529% | -5.1% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00251 | 230.9% | 0.5789% | -4.0% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00319 | 171.6% | -0.5472% | 3.7% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | -0.00343 | 145.0% | -0.4975% | 3.4% |  |
| 2019-12-16 | AXSM@2015-11-19 | AXSM | 0.00647 | 70.5% | 0.4562% | -3.1% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | -0.00376 | 119.6% | -0.4496% | 3.1% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | -0.00342 | 130.0% | -0.4441% | 3.0% |  |
| 2013-02-25 | AFFY@2006-12-15 | AFFY | -0.00515 | -85.4% | 0.4395% | -3.0% | yes |
| 2019-02-25 | ONCE@2015-01-30 | ONCE | 0.00359 | 120.1% | 0.4306% | -2.9% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.08 | 0.27 | 0.33 |

## Trials

Trials in this window, every evaluation counted: **46,370**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
