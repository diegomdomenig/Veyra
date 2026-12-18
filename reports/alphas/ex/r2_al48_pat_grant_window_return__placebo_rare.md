# r2_al48_pat_grant_window_return__placebo_rare

AL48: market verdict on grant days, r_g = 3-day industry-adjusted return from the grant Tuesday / (sqrt 3 * sigma63), clipped +-4, usable from g+3; E_pat (5+ patents in 3 years); names in E without a grant week score 0; G over 26 weeks; E_pat names with at most 26 grant weeks in the trailing 252 sessions only; PLACEBO: the company's non-grant Tuesdays in place of its grant weeks.

Family AL, catalogue idea AL48; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.44** |
| Sharpe, gross, unsmoothed | 0.08 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.26 / -0.04 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.34 / 0.02 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -38% / 13% / 55% |
| rank IC (1 session ahead), mean | 0.0048 |
| IC information ratio, annualised | 0.94 |
| IC t-stat (Newey-West, 10 lags) | 3.06 |
| years with positive IC | 80% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0048 / 3.06 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.26 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.44 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.29 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.29 |
| Sharpe, net, traded one session later | 0.29 |
| Sharpe, net of the cost model ($100M) | 0.07 |
| annual return, net of 5 bps | 1.14% |
| daily turnover | 2.9% |
| cost-model cost a year | 1.23% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 2.14% / -0.37% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 24% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.91.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.44 | 0.25 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | 0.08 | -0.11 |
| residual Sharpe after momentum and reversal | 0.26 | 0.23 |
| Sharpe, gross, returns clipped at ±30% | 0.34 | 0.17 |
| rank IC x 100 | 0.48 | 0.49 |
| IC t-stat | 3.06 | 2.66 |
| P&L t-stat, gross, unsmoothed | 0.26 | -0.35 |
| Sharpe, gross, best-net half-life | 0.44 | 0.25 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.29 | 0.13 |
| best-net half-life | 60 | 60 |
| style R² | 0.65 | 0.69 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.44 | **0.26** | 0.71 | -0.02 | 0.67 |
| unsmoothed (h0) | 0.08 | -0.04 | 0.55 | -0.19 | 0.50 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.04 | -0.13 | 0.17 | 0.03 | -0.05 | 0.01 | 0.78 | -0.01 | 0.34 | 0.16 | -0.30 | -0.30 | -0.26 | -0.23 | 0.25 | 0.65 | 0.13 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.29 | 0.08 | -1.05% | 1.10% | 8.7% |
| 2 | -0.13 | 0.13 | -0.48% | 0.71% | 5.7% |
| 5 | 0.00 | 0.22 | 0.01% | 0.55% | 4.4% |
| 10 | 0.11 | 0.30 | 0.40% | 0.47% | 3.7% |
| 20 | 0.23 | 0.41 | 0.88% | 0.41% | 3.3% |
| 40 | 0.28 | 0.44 | 1.08% | 0.38% | 3.0% |
| 60 | 0.29 | 0.44 | 1.14% | 0.37% | 2.9% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.48 | 0.49 | 0.49 | 0.51 | 0.51 | 0.50 | 0.49 | 0.52 | 0.51 | 0.50 | 0.54 | 0.55 | 0.55 | 0.54 | 0.53 | 0.50 | 0.52 | 0.52 | 0.54 | 0.53 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.29 | 1.00 | 0.81 | -0.75 | -1.26 | 1.00 | 0.81 |
| 2013 | 0.49 | 1.73 | 1.48 | 1.73 | 1.15 | 1.73 | 1.48 |
| 2014 | 0.22 | 0.13 | -0.08 | -0.27 | -0.76 | 0.13 | -0.08 |
| 2015 | 1.01 | 1.32 | 1.17 | 0.81 | 0.42 | 1.32 | 1.17 |
| 2016 | -0.00 | -1.74 | -1.93 | -1.20 | -1.66 | -1.74 | -1.93 |
| 2017 | 0.13 | 0.65 | 0.48 | -0.08 | -0.49 | 0.65 | 0.48 |
| 2018 | 1.15 | 1.26 | 1.09 | 1.18 | 0.81 | 1.26 | 1.09 |
| 2019 | 0.22 | -0.42 | -0.56 | -0.33 | -0.66 | -0.42 | -0.56 |
| 2020 | 1.07 | 0.17 | 0.06 | -0.18 | -0.41 | 0.17 | 0.06 |
| 2021 | 0.80 | 0.97 | 0.83 | 0.28 | -0.08 | 0.97 | 0.83 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.44

- Top 1% of name-days: -38% of the gross P&L (13% of the absolute contributions); top 10 names: 55%.
- Returns clipped at ±30%: gross Sharpe 0.34 (return a year 1.30% against 1.76%).
- Against the market: long side 2.14% a year (Sharpe 0.56), short side -0.37% (Sharpe -0.15; positive = its names lagged the market); long share 121%. Raw: long 10.00%, short -8.24%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -23% | -0.40% | -0.23 | 0.33 |
| mid | 89% | 1.57% | 0.72 | 0.35 |
| high | 33% | 0.59% | 0.34 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| AVII@2004-01-02 | SRPT | 0.186% | 10.6% | 2328 |
| PCYC@2004-01-02 |  | 0.171% | 9.7% | 857 |
| ARIA@2004-01-02 |  | 0.134% | 7.6% | 1227 |
| ENPH@2012-03-30 | ENPH | 0.128% | 7.3% | 989 |
| MRNA@2018-12-07 | MRNA | -0.119% | -6.8% | 525 |
| TROX@2012-06-18 | TROX | 0.108% | 6.1% | 1348 |
| TNDM@2013-11-14 | TNDM | 0.099% | 5.6% | 903 |
| ARWR@2004-09-03 | ARWR | 0.091% | 5.2% | 1389 |
| HZNP@2011-07-28 | HZNP | 0.089% | 5.1% | 1993 |
| ICPT@2012-10-11 | ICPT | 0.086% | 4.9% | 2014 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00651 | 199.7% | 1.3000% | 7.4% |  |
| 2014-01-09 | ICPT@2012-10-11 | ICPT | 0.00328 | 281.1% | 0.9222% | 5.3% |  |
| 2012-01-09 | INHX@2004-06-04 | INHX | 0.00397 | 140.1% | 0.5565% | 3.2% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | -0.00401 | 130.0% | -0.5217% | -3.0% |  |
| 2021-06-02 | KOSS@2004-01-02 | KOSS | 0.00675 | 68.6% | 0.4631% | 2.6% |  |
| 2017-01-09 | ARIA@2004-01-02 | ARIA | 0.00617 | 72.9% | 0.4494% | 2.6% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | 0.00244 | 172.2% | 0.4196% | 2.4% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | 0.00231 | 168.1% | 0.3878% | 2.2% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00165 | 230.9% | -0.3821% | -2.2% |  |
| 2015-12-10 | BLT@2004-01-02 | BLT | -0.00451 | 84.2% | -0.3801% | -2.2% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.08

- Top 1% of name-days: -389% of the gross P&L (12% of the absolute contributions); top 10 names: 65%.
- Returns clipped at ±30%: gross Sharpe 0.02 (return a year 0.08% against 0.29%).
- Against the market: long side 1.24% a year (Sharpe 0.35), short side -0.92% (Sharpe -0.35; positive = its names lagged the market); long share 384%. Raw: long 9.09%, short -8.80%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -183% | -0.54% | -0.32 | 0.33 |
| mid | 335% | 0.98% | 0.51 | 0.35 |
| high | -52% | -0.15% | -0.09 | 0.32 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| PTCT@2013-06-20 | PTCT | -0.137% | -46.5% | 1826 |
| PCYC@2004-01-02 |  | 0.127% | 43.1% | 857 |
| ARIA@2004-01-02 |  | 0.121% | 41.2% | 1227 |
| MNK@2013-07-01 | MNK | 0.099% | 33.7% | 1146 |
| ALKS@2004-01-02 | ALKS | -0.097% | -33.0% | 2276 |
| MRNA@2018-12-07 | MRNA | -0.087% | -29.7% | 519 |
| FSLR@2006-11-17 | FSLR | 0.084% | 28.7% | 1835 |
| W@2014-10-02 | W | -0.084% | -28.6% | 473 |
| MGNX@2013-10-10 | MGNX | 0.083% | 28.2% | 1742 |
| FOSL@2004-01-02 | FOSL | 0.082% | 27.8% | 668 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00459 | 199.7% | 0.9168% | 31.2% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00346 | 230.9% | 0.7995% | 27.2% |  |
| 2014-01-09 | ICPT@2012-10-11 | ICPT | 0.00265 | 281.1% | 0.7445% | 25.4% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | -0.00347 | 170.8% | -0.5927% | -20.2% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | -0.00452 | 130.0% | -0.5878% | -20.0% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00308 | 171.6% | -0.5283% | -18.0% |  |
| 2021-06-02 | KOSS@2004-01-02 | KOSS | 0.00718 | 68.6% | 0.4929% | 16.8% |  |
| 2012-04-19 | HGSI@2004-01-02 | HGSI | -0.00407 | 97.6% | -0.3972% | -13.5% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00205 | 193.5% | -0.3960% | -13.5% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.00301 | 130.4% | 0.3926% | 13.4% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.18 | 0.71 | 0.63 |

## Trials

Trials in this window, every evaluation counted: **44,760**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
