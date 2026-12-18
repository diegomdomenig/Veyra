# r2_ps42_extreme_day_info_split__1530_gap

__1530 with info = overnight share only.

Family PS, catalogue idea PS42; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.33** |
| Sharpe, gross, unsmoothed | -0.31 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | -0.05 / -0.64 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.40 / -0.18 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -80% / 15% / -11% |
| rank IC (1 session ahead), mean | 0.0011 |
| IC information ratio, annualised | 0.61 |
| IC t-stat (Newey-West, 10 lags) | 1.75 |
| years with positive IC | 70% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0020 / 0.94 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.99 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.33 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.07 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.07 |
| Sharpe, net, traded one session later | -0.10 |
| Sharpe, net of the cost model ($100M) | -0.62 |
| annual return, net of 5 bps | -0.14% |
| daily turnover | 4.5% |
| cost-model cost a year | 1.71% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.55% / 0.16% |
| beta to the equal-weighted market | 0.02 |
| universe coverage | 98% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.88.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.33 | 0.46 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | -0.31 | -0.32 |
| residual Sharpe after momentum and reversal | -0.05 | 0.23 |
| Sharpe, gross, returns clipped at ±30% | 0.40 | 0.54 |
| rank IC x 100 | 0.11 | 0.11 |
| IC t-stat | 1.75 | 1.56 |
| P&L t-stat, gross, unsmoothed | -0.99 | -1.00 |
| Sharpe, gross, best-net half-life | 0.33 | 0.46 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.07 | 0.22 |
| best-net half-life | 60 | 60 |
| style R² | 0.32 | 0.45 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.33 | **-0.05** | 0.01 | 0.26 | 0.22 |
| unsmoothed (h0) | -0.31 | -0.64 | 0.11 | 0.67 | 0.12 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.24 | 0.16 | -0.01 | -0.10 | 0.08 | 0.17 | 0.02 | -0.48 | 0.09 | -0.02 | 0.02 | 0.14 | 0.17 | 0.13 | 0.06 | 0.32 | -1.10 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.66 | -0.31 | -12.17% | 9.62% | 76.4% |
| 2 | -1.22 | -0.22 | -5.90% | 4.56% | 36.2% |
| 5 | -0.90 | -0.09 | -3.14% | 2.56% | 20.3% |
| 10 | -0.61 | 0.05 | -1.66% | 1.54% | 12.2% |
| 20 | -0.28 | 0.24 | -0.65% | 0.96% | 7.6% |
| 40 | -0.11 | 0.32 | -0.23% | 0.66% | 5.2% |
| 60 | -0.07 | 0.33 | -0.14% | 0.57% | 4.5% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.11 | 0.05 | 0.10 | 0.14 | 0.09 | 0.17 | 0.15 | 0.16 | 0.08 | 0.05 | 0.03 | 0.04 | -0.00 | 0.01 | 0.04 | 0.05 | 0.08 | 0.05 | 0.05 | 0.03 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.17 | 0.04 | -0.70 | 0.07 | -1.97 | 0.04 | -0.70 |
| 2013 | 0.12 | -0.91 | -1.65 | 1.04 | -1.36 | -0.91 | -1.65 |
| 2014 | 0.14 | -0.43 | -0.91 | -0.41 | -1.94 | -0.43 | -0.91 |
| 2015 | 0.07 | -0.48 | -1.05 | -1.10 | -2.92 | -0.48 | -1.05 |
| 2016 | -0.06 | 0.29 | -0.33 | -0.13 | -1.80 | 0.29 | -0.33 |
| 2017 | -0.06 | 1.44 | 0.88 | -0.61 | -2.35 | 1.44 | 0.88 |
| 2018 | 0.35 | 0.02 | -0.61 | 0.32 | -1.44 | 0.02 | -0.61 |
| 2019 | -0.06 | 0.04 | -0.54 | -1.25 | -2.75 | 0.04 | -0.54 |
| 2020 | 0.18 | 0.85 | 0.66 | 0.19 | -0.64 | 0.85 | 0.66 |
| 2021 | 0.22 | 1.23 | 0.82 | -0.82 | -1.62 | 1.23 | 0.82 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.33

- Top 1% of name-days: -80% of the gross P&L (15% of the absolute contributions); top 10 names: -11%.
- Returns clipped at ±30%: gross Sharpe 0.40 (return a year 0.78% against 0.68%).
- Against the market: long side 0.55% a year (Sharpe 0.40), short side 0.16% (Sharpe 0.13; positive = its names lagged the market); long share 78%. Raw: long 8.40%, short -7.72%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -23% | -0.16% | -0.15 | 0.34 |
| mid | 102% | 0.69% | 0.66 | 0.34 |
| high | 21% | 0.15% | 0.18 | 0.32 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| AVII@2004-01-02 | SRPT | -0.097% | -14.3% | 2326 |
| GME@2004-01-02 | GME | -0.075% | -11.0% | 2236 |
| CCw@2015-06-19 | CC | 0.050% | 7.4% | 1383 |
| GTIV@2004-01-02 |  | 0.050% | 7.4% | 584 |
| TERP@2014-07-18 |  | -0.048% | -7.0% | 1271 |
| GPRO@2014-06-26 | GPRO | 0.045% | 6.7% | 1216 |
| BCRX@2004-01-02 | BCRX | -0.044% | -6.4% | 907 |
| ALLK@2018-07-19 | ALLK | 0.038% | 5.7% | 608 |
| DVAX@2004-02-19 | DVAX | 0.038% | 5.5% | 957 |
| NTLA@2016-05-06 | NTLA | -0.037% | -5.4% | 1048 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-02-05 | GPRO@2014-06-26 | GPRO | -0.03098 | -19.1% | 0.5931% | 8.7% |  |
| 2021-01-27 | GME@2004-01-02 | GME | -0.00393 | 134.8% | -0.5301% | -7.8% |  |
| 2021-08-05 | ANVS@2020-01-29 | ANVS | -0.02319 | 15.9% | -0.3694% | -5.4% |  |
| 2021-06-08 | IPOC@2020-06-12 | CLOV | -0.00384 | 85.8% | -0.3292% | -4.9% |  |
| 2014-01-14 | ICPT@2012-10-11 | ICPT | 0.01084 | -30.0% | -0.3250% | -4.8% |  |
| 2017-11-02 | NTLA@2016-05-06 | NTLA | 0.01833 | -17.6% | -0.3217% | -4.7% |  |
| 2021-01-26 | GME@2004-01-02 | GME | -0.00333 | 92.7% | -0.3086% | -4.5% |  |
| 2021-02-02 | BCRX@2004-01-02 | BCRX | 0.02478 | -11.1% | -0.2760% | -4.1% |  |
| 2014-01-10 | ICPT@2012-10-11 | ICPT | 0.00444 | 61.6% | 0.2734% | 4.0% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00088 | 295.4% | 0.2602% | 3.8% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.31

- Top 1% of name-days: 180% of the gross P&L (17% of the absolute contributions); top 10 names: 151%.
- Returns clipped at ±30%: gross Sharpe -0.18 (return a year -1.17% against -2.30%).
- Against the market: long side -3.95% a year (Sharpe -0.80), short side 1.65% (Sharpe 0.28; positive = its names lagged the market); long share 172%. Raw: long 3.42%, short -5.72%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 32% | -0.73% | -0.17 | 0.34 |
| mid | 27% | -0.61% | -0.15 | 0.33 |
| high | 41% | -0.95% | -0.27 | 0.31 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | -0.965% | 42.0% | 148 |
| ESPR@2013-06-26 | ESPR | -0.319% | 13.9% | 177 |
| PRVB@2018-07-24 | PRVB | -0.319% | 13.9% | 38 |
| RETA@2016-05-26 | RETA | -0.311% | 13.5% | 59 |
| AVN@2004-01-02 | AVNR | -0.289% | 12.6% | 15 |
| SAGE@2014-07-18 | SAGE | -0.281% | 12.2% | 133 |
| BBIO@2019-06-27 | BBIO | -0.278% | 12.1% | 15 |
| PBYI@2012-10-19 | PBYI | -0.263% | 11.4% | 183 |
| THRX@2004-10-05 | INVA | -0.223% | 9.7% | 205 |
| CVM@2004-01-02 | CVM | -0.214% | 9.3% | 36 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-01-27 | GME@2004-01-02 | GME | -0.03323 | 134.8% | -4.4807% | 19.5% |  |
| 2021-05-28 | PRVB@2018-07-24 | PRVB | 0.09698 | -28.7% | -2.7876% | 12.1% |  |
| 2014-09-15 | AVN@2004-01-02 | AVNR | -0.03250 | 85.3% | -2.7730% | 12.1% |  |
| 2017-03-20 | ESPR@2013-06-26 | ESPR | -0.02812 | 74.1% | -2.0847% | 9.1% |  |
| 2019-10-15 | RETA@2016-05-26 | RETA | -0.03436 | 57.0% | -1.9580% | 8.5% |  |
| 2021-01-26 | GME@2004-01-02 | GME | -0.02097 | 92.7% | -1.9444% | 8.5% |  |
| 2020-05-19 | GOSS@2019-02-08 | GOSS | 0.11469 | -15.8% | -1.8173% | 7.9% |  |
| 2014-07-10 | LL@2007-11-09 | LL | 0.06932 | -21.5% | -1.4933% | 6.5% |  |
| 2021-01-27 | FIZ@2004-01-02 | FIZZ | -0.03552 | 40.2% | -1.4268% | 6.2% |  |
| 2021-06-30 | CVM@2004-01-02 | CVM | 0.04409 | -32.3% | -1.4261% | 6.2% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.03 | 0.12 | 0.20 |

## Trials

Trials in this window, every evaluation counted: **36,542**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
