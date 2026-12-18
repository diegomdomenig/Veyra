# r2_al48_pat_grant_window_return__placebo_posmean

AL48: market verdict on grant days, r_g = 3-day industry-adjusted return from the grant Tuesday / (sqrt 3 * sigma63), clipped +-4, usable from g+3; E_pat (5+ patents in 3 years); names in E without a grant week score 0; mean of max(r_g, 0) over 26 weeks; PLACEBO: the company's non-grant Tuesdays in place of its grant weeks.

Family AL, catalogue idea AL48; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.11** |
| Sharpe, gross, unsmoothed | -0.14 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | -0.24 / -0.34 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.13 / -0.08 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -485% / 12% / -115% |
| rank IC (1 session ahead), mean | 0.0037 |
| IC information ratio, annualised | 1.02 |
| IC t-stat (Newey-West, 10 lags) | 3.31 |
| years with positive IC | 70% |
| share of names scored exactly 0 (sparse above 50%) | 13% |
| event IC (scored names only), mean / t-stat | 0.0060 / 4.22 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.46 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.11 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.10 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.10 |
| Sharpe, net, traded one session later | -0.10 |
| Sharpe, net of the cost model ($100M) | -0.27 |
| annual return, net of 5 bps | -0.26% |
| daily turnover | 2.4% |
| cost-model cost a year | 0.74% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.61% / -1.34% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 35% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.76.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.11 | 0.01 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | -0.14 | -0.21 |
| residual Sharpe after momentum and reversal | -0.24 | -0.18 |
| Sharpe, gross, returns clipped at ±30% | 0.13 | -0.05 |
| rank IC x 100 | 0.37 | 0.09 |
| IC t-stat | 3.31 | 0.70 |
| P&L t-stat, gross, unsmoothed | -0.46 | -0.68 |
| Sharpe, gross, best-net half-life | 0.11 | 0.01 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.10 | -0.15 |
| best-net half-life | 60 | 60 |
| style R² | 0.58 | 0.67 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.11 | **-0.24** | 0.42 | 0.00 | 0.52 |
| unsmoothed (h0) | -0.14 | -0.34 | 0.35 | -0.11 | 0.46 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.02 | -0.07 | 0.14 | 0.13 | -0.18 | 0.04 | 0.71 | -0.04 | 0.36 | 0.16 | -0.28 | -0.24 | -0.21 | -0.16 | 0.25 | 0.58 | -0.53 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.56 | -0.14 | -1.36% | 0.76% | 6.0% |
| 2 | -0.41 | -0.09 | -1.00% | 0.53% | 4.2% |
| 5 | -0.29 | -0.01 | -0.71% | 0.43% | 3.4% |
| 10 | -0.21 | 0.04 | -0.52% | 0.38% | 3.0% |
| 20 | -0.16 | 0.08 | -0.39% | 0.34% | 2.7% |
| 40 | -0.13 | 0.09 | -0.33% | 0.31% | 2.5% |
| 60 | -0.10 | 0.11 | -0.26% | 0.30% | 2.4% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.37 | 0.39 | 0.39 | 0.39 | 0.39 | 0.39 | 0.40 | 0.42 | 0.42 | 0.42 | 0.41 | 0.43 | 0.44 | 0.45 | 0.45 | 0.43 | 0.45 | 0.44 | 0.46 | 0.45 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.39 | 1.82 | 1.54 | 0.88 | 0.25 | 1.82 | 1.54 |
| 2013 | -0.16 | 0.25 | -0.05 | 0.32 | -0.33 | 0.25 | -0.05 |
| 2014 | -0.33 | -1.04 | -1.33 | -1.87 | -2.42 | -1.04 | -1.33 |
| 2015 | 1.06 | 1.01 | 0.78 | 0.37 | -0.10 | 1.01 | 0.78 |
| 2016 | -0.40 | -3.37 | -3.64 | -2.68 | -3.20 | -3.37 | -3.64 |
| 2017 | 0.27 | -0.21 | -0.47 | -0.25 | -0.73 | -0.21 | -0.47 |
| 2018 | 0.78 | 0.53 | 0.29 | 1.00 | 0.57 | 0.53 | 0.29 |
| 2019 | 0.43 | -0.32 | -0.50 | -0.29 | -0.64 | -0.32 | -0.50 |
| 2020 | 1.24 | 1.28 | 1.12 | 0.66 | 0.38 | 1.28 | 1.12 |
| 2021 | 0.48 | 0.02 | -0.13 | -0.42 | -0.76 | 0.02 | -0.13 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.11

- Top 1% of name-days: -485% of the gross P&L (12% of the absolute contributions); top 10 names: -115%.
- Returns clipped at ±30%: gross Sharpe 0.13 (return a year 0.33% against 0.29%).
- Against the market: long side 1.61% a year (Sharpe 0.52), short side -1.34% (Sharpe -0.61; positive = its names lagged the market); long share 586%. Raw: long 9.48%, short -9.19%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -341% | -0.98% | -0.60 | 0.21 |
| mid | 442% | 1.27% | 0.80 | 0.26 |
| high | -1% | -0.00% | -0.00 | 0.53 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| PCYC@2004-01-02 |  | 0.117% | 40.7% | 857 |
| MU@2004-01-02 | MU | -0.111% | -38.6% | 2517 |
| ENPH@2012-03-30 | ENPH | 0.102% | 35.4% | 989 |
| AMZN@2004-01-02 | AMZN | -0.096% | -33.4% | 2517 |
| AMAT@2004-01-02 | AMAT | -0.090% | -31.4% | 2517 |
| ADBE@2004-01-02 | ADBE | -0.086% | -30.1% | 2517 |
| ESPR@2013-06-26 | ESPR | -0.081% | -28.1% | 1220 |
| STX@2004-01-02 | STX | -0.081% | -28.1% | 2517 |
| BSX@2004-01-02 | BSX | -0.079% | -27.7% | 2517 |
| FTNT@2009-11-18 | FTNT | 0.076% | 26.7% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00126 | 230.9% | -0.2918% | -10.2% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | -0.00214 | 130.0% | -0.2779% | -9.7% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00090 | 295.4% | -0.2655% | -9.3% |  |
| 2014-01-09 | ICPT@2012-10-11 | ICPT | 0.00092 | 281.1% | 0.2599% | 9.1% |  |
| 2015-12-10 | BLT@2004-01-02 | BLT | -0.00293 | 84.2% | -0.2469% | -8.6% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | 0.00141 | 168.1% | 0.2364% | 8.3% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00118 | 199.7% | 0.2356% | 8.2% |  |
| 2017-03-20 | ESPR@2013-06-26 | ESPR | -0.00295 | 74.1% | -0.2188% | -7.6% |  |
| 2019-11-12 | SLDB@2018-01-26 | SLDB | -0.00278 | -74.4% | 0.2064% | 7.2% |  |
| 2020-12-07 | KODK@2013-11-01 | KODK | -0.00317 | 59.9% | -0.1896% | -6.6% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.14

- Top 1% of name-days: 454% of the gross P&L (11% of the absolute contributions); top 10 names: 16%.
- Returns clipped at ±30%: gross Sharpe -0.08 (return a year -0.18% against -0.35%).
- Against the market: long side 1.36% a year (Sharpe 0.45), short side -1.70% (Sharpe -0.78; positive = its names lagged the market); long share -401%. Raw: long 9.22%, short -9.56%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 281% | -0.97% | -0.71 | 0.21 |
| mid | -217% | 0.75% | 0.55 | 0.27 |
| high | 36% | -0.13% | -0.09 | 0.51 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| PTCT@2013-06-20 | PTCT | -0.112% | 32.3% | 1826 |
| MU@2004-01-02 | MU | -0.086% | 24.8% | 2517 |
| PCYC@2004-01-02 |  | 0.083% | -24.0% | 857 |
| AMZN@2004-01-02 | AMZN | -0.076% | 21.9% | 2517 |
| ENPH@2012-03-30 | ENPH | 0.073% | -21.1% | 989 |
| AMAT@2004-01-02 | AMAT | -0.070% | 20.2% | 2517 |
| AVGO@2009-08-06 | AVGO | 0.068% | -19.7% | 2517 |
| SEDG@2015-03-26 | SEDG | 0.062% | -17.9% | 1449 |
| WATT@2014-03-28 | WATT | 0.061% | -17.5% | 669 |
| BSX@2004-01-02 | BSX | -0.061% | 17.5% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00176 | 295.4% | -0.5212% | 15.1% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | -0.00269 | 170.8% | -0.4597% | 13.3% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00214 | 171.6% | -0.3680% | 10.6% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | 0.00209 | 168.1% | 0.3508% | -10.1% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | -0.00269 | 130.0% | -0.3501% | 10.1% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00151 | 193.5% | -0.2918% | 8.4% |  |
| 2016-11-11 | PTCT@2013-06-20 | PTCT | -0.00316 | 88.3% | -0.2790% | 8.1% |  |
| 2015-12-10 | BLT@2004-01-02 | BLT | -0.00293 | 84.2% | -0.2464% | 7.1% |  |
| 2014-01-09 | ICPT@2012-10-11 | ICPT | 0.00079 | 281.1% | 0.2232% | -6.4% |  |
| 2017-01-09 | ARIA@2004-01-02 | ARIA | 0.00275 | 72.9% | 0.2004% | -5.8% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.46 | 0.60 | 0.19 |

## Trials

Trials in this window, every evaluation counted: **43,318**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
