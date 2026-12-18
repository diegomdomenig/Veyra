# r2_al48_pat_grant_window_return__placebo_skip2

AL48: market verdict on grant days, r_g = 3-day industry-adjusted return from the grant Tuesday / (sqrt 3 * sigma63), clipped +-4, usable from g+3; E_pat (5+ patents in 3 years); names in E without a grant week score 0; G over 26 weeks without the latest 2 weeks; PLACEBO: the company's non-grant Tuesdays in place of its grant weeks.

Family AL, catalogue idea AL48; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.40** |
| Sharpe, gross, unsmoothed | 0.19 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.15 / -0.04 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.30 / 0.14 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -45% / 13% / 45% |
| rank IC (1 session ahead), mean | 0.0048 |
| IC information ratio, annualised | 1.09 |
| IC t-stat (Newey-West, 10 lags) | 3.57 |
| years with positive IC | 90% |
| share of names scored exactly 0 (sparse above 50%) | 11% |
| event IC (scored names only), mean / t-stat | 0.0050 / 3.49 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.61 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.40 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.23 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.23 |
| Sharpe, net, traded one session later | 0.22 |
| Sharpe, net of the cost model ($100M) | 0.04 |
| annual return, net of 5 bps | 0.77% |
| daily turnover | 2.7% |
| cost-model cost a year | 0.97% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 2.29% / -0.91% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 35% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.92.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.40 | 0.23 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | 0.19 | 0.04 |
| residual Sharpe after momentum and reversal | 0.15 | 0.18 |
| Sharpe, gross, returns clipped at ±30% | 0.30 | 0.15 |
| rank IC x 100 | 0.48 | 0.46 |
| IC t-stat | 3.57 | 2.93 |
| P&L t-stat, gross, unsmoothed | 0.61 | 0.14 |
| Sharpe, gross, best-net half-life | 0.40 | 0.23 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.23 | 0.10 |
| best-net half-life | 60 | 60 |
| style R² | 0.69 | 0.70 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.40 | **0.15** | 0.63 | -0.00 | 0.70 |
| unsmoothed (h0) | 0.19 | -0.04 | 0.47 | -0.06 | 0.54 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.03 | -0.10 | 0.19 | 0.03 | -0.07 | 0.04 | 0.80 | -0.03 | 0.36 | 0.14 | -0.31 | -0.31 | -0.28 | -0.25 | 0.26 | 0.69 | 0.01 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.22 | 0.19 | -0.65% | 0.95% | 7.6% |
| 2 | -0.10 | 0.21 | -0.28% | 0.66% | 5.2% |
| 5 | 0.01 | 0.27 | 0.04% | 0.52% | 4.1% |
| 10 | 0.10 | 0.32 | 0.29% | 0.44% | 3.5% |
| 20 | 0.16 | 0.37 | 0.52% | 0.39% | 3.1% |
| 40 | 0.20 | 0.38 | 0.65% | 0.36% | 2.8% |
| 60 | 0.23 | 0.40 | 0.77% | 0.34% | 2.7% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.48 | 0.48 | 0.46 | 0.47 | 0.46 | 0.46 | 0.47 | 0.48 | 0.49 | 0.49 | 0.49 | 0.50 | 0.49 | 0.50 | 0.49 | 0.48 | 0.48 | 0.47 | 0.49 | 0.50 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.33 | 0.84 | 0.61 | -1.18 | -1.78 | 0.84 | 0.61 |
| 2013 | 0.27 | 1.39 | 1.10 | 0.85 | 0.18 | 1.39 | 1.10 |
| 2014 | 0.20 | 0.25 | 0.01 | -0.18 | -0.74 | 0.25 | 0.01 |
| 2015 | 1.13 | 1.35 | 1.18 | 0.93 | 0.52 | 1.35 | 1.18 |
| 2016 | 0.15 | -2.11 | -2.34 | -0.89 | -1.40 | -2.11 | -2.34 |
| 2017 | 0.18 | 0.40 | 0.19 | -0.11 | -0.59 | 0.40 | 0.19 |
| 2018 | 1.10 | 1.15 | 0.97 | 1.47 | 1.06 | 1.15 | 0.97 |
| 2019 | 0.16 | -0.44 | -0.59 | -0.46 | -0.82 | -0.44 | -0.59 |
| 2020 | 1.34 | 0.58 | 0.46 | 0.70 | 0.43 | 0.58 | 0.46 |
| 2021 | 0.56 | 0.60 | 0.45 | 0.15 | -0.23 | 0.60 | 0.45 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.40

- Top 1% of name-days: -45% of the gross P&L (13% of the absolute contributions); top 10 names: 45%.
- Returns clipped at ±30%: gross Sharpe 0.30 (return a year 0.99% against 1.37%).
- Against the market: long side 2.29% a year (Sharpe 0.65), short side -0.91% (Sharpe -0.42; positive = its names lagged the market); long share 166%. Raw: long 10.14%, short -8.78%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -39% | -0.53% | -0.37 | 0.27 |
| mid | 102% | 1.40% | 0.76 | 0.32 |
| high | 37% | 0.50% | 0.32 | 0.41 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| AVII@2004-01-02 | SRPT | 0.145% | 10.7% | 2328 |
| PCYC@2004-01-02 |  | 0.134% | 9.8% | 857 |
| ENPH@2012-03-30 | ENPH | 0.102% | 7.4% | 989 |
| ARIA@2004-01-02 |  | 0.092% | 6.7% | 1227 |
| TSLA@2010-06-29 | TSLA | -0.085% | -6.3% | 2517 |
| TNDM@2013-11-14 | TNDM | 0.082% | 6.0% | 903 |
| TROX@2012-06-18 | TROX | 0.081% | 5.9% | 1348 |
| MRNA@2018-12-07 | MRNA | -0.078% | -5.7% | 525 |
| ARWR@2004-09-03 | ARWR | 0.076% | 5.5% | 1389 |
| TEAM@2015-12-10 | TEAM | 0.070% | 5.1% | 1074 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00536 | 199.7% | 1.0712% | 7.9% |  |
| 2014-01-09 | ICPT@2012-10-11 | ICPT | 0.00229 | 281.1% | 0.6425% | 4.7% |  |
| 2012-01-09 | INHX@2004-06-04 | INHX | 0.00365 | 140.1% | 0.5120% | 3.8% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | 0.00218 | 168.1% | 0.3657% | 2.7% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00251 | 145.0% | 0.3632% | 2.7% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | -0.00278 | 130.0% | -0.3612% | -2.6% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00146 | 230.9% | -0.3361% | -2.5% |  |
| 2021-06-02 | KOSS@2004-01-02 | KOSS | 0.00474 | 68.6% | 0.3253% | 2.4% |  |
| 2017-01-09 | ARIA@2004-01-02 | ARIA | 0.00428 | 72.9% | 0.3116% | 2.3% |  |
| 2015-12-10 | BLT@2004-01-02 | BLT | -0.00359 | 84.2% | -0.3021% | -2.2% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.19

- Top 1% of name-days: -174% of the gross P&L (12% of the absolute contributions); top 10 names: 54%.
- Returns clipped at ±30%: gross Sharpe 0.14 (return a year 0.39% against 0.56%).
- Against the market: long side 1.66% a year (Sharpe 0.53), short side -1.08% (Sharpe -0.50; positive = its names lagged the market); long share 284%. Raw: long 9.51%, short -8.95%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -64% | -0.36% | -0.27 | 0.27 |
| mid | 129% | 0.72% | 0.48 | 0.32 |
| high | 35% | 0.20% | 0.15 | 0.41 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| PTCT@2013-06-20 | PTCT | -0.097% | -17.5% | 1826 |
| PCYC@2004-01-02 |  | 0.096% | 17.2% | 857 |
| SEDG@2015-03-26 | SEDG | 0.081% | 14.5% | 1449 |
| MNK@2013-07-01 | MNK | 0.075% | 13.6% | 1302 |
| MGNX@2013-10-10 | MGNX | 0.071% | 12.8% | 1742 |
| ARIA@2004-01-02 |  | 0.069% | 12.4% | 1227 |
| ARRY@2004-01-02 |  | 0.063% | 11.4% | 1023 |
| MVSN@2004-01-02 |  | 0.062% | 11.1% | 1196 |
| PANL@2004-01-02 | OLED | -0.062% | -11.1% | 2517 |
| ALKS@2004-01-02 | ALKS | -0.060% | -10.8% | 2276 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00340 | 199.7% | 0.6800% | 12.2% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00213 | 230.9% | 0.4919% | 8.9% |  |
| 2014-01-09 | ICPT@2012-10-11 | ICPT | 0.00145 | 281.1% | 0.4074% | 7.3% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | -0.00306 | 130.0% | -0.3984% | -7.2% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | -0.00213 | 170.8% | -0.3634% | -6.5% |  |
| 2021-06-02 | KOSS@2004-01-02 | KOSS | 0.00518 | 68.6% | 0.3554% | 6.4% |  |
| 2012-01-09 | INHX@2004-06-04 | INHX | 0.00241 | 140.1% | 0.3376% | 6.1% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00195 | 171.6% | -0.3353% | -6.0% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00168 | 193.5% | -0.3250% | -5.8% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.00220 | 130.4% | 0.2874% | 5.2% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.34 | 0.63 | 0.46 |

## Trials

Trials in this window, every evaluation counted: **46,818**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
