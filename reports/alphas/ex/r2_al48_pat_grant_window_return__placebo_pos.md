# r2_al48_pat_grant_window_return__placebo_pos

AL48: market verdict on grant days, r_g = 3-day industry-adjusted return from the grant Tuesday / (sqrt 3 * sigma63), clipped +-4, usable from g+3; E_pat (5+ patents in 3 years); names in E without a grant week score 0; positive parts only over 26 weeks; PLACEBO: the company's non-grant Tuesdays in place of its grant weeks.

Family AL, catalogue idea AL48; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **-0.16** |
| Sharpe, gross, unsmoothed | -0.36 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | -0.59 / -0.64 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | -0.15 / -0.30 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 517% / 12% / 27% |
| rank IC (1 session ahead), mean | 0.0035 |
| IC information ratio, annualised | 0.92 |
| IC t-stat (Newey-West, 10 lags) | 2.96 |
| years with positive IC | 70% |
| share of names scored exactly 0 (sparse above 50%) | 13% |
| event IC (scored names only), mean / t-stat | 0.0052 / 3.87 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -1.15 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | -0.16 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.37 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.37 |
| Sharpe, net, traded one session later | -0.37 |
| Sharpe, net of the cost model ($100M) | -0.54 |
| annual return, net of 5 bps | -0.95% |
| daily turnover | 2.3% |
| cost-model cost a year | 0.75% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.31% / -1.74% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 35% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.61.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | -0.16 | -0.12 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | -0.36 | -0.31 |
| residual Sharpe after momentum and reversal | -0.59 | -0.33 |
| Sharpe, gross, returns clipped at ±30% | -0.15 | -0.22 |
| rank IC x 100 | 0.35 | -0.12 |
| IC t-stat | 2.96 | -0.77 |
| P&L t-stat, gross, unsmoothed | -1.15 | -0.99 |
| Sharpe, gross, best-net half-life | -0.16 | -0.12 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.37 | -0.26 |
| best-net half-life | 60 | 60 |
| style R² | 0.54 | 0.72 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | -0.16 | **-0.59** | 0.40 | 0.00 | 0.48 |
| unsmoothed (h0) | -0.36 | -0.64 | 0.37 | -0.12 | 0.45 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.02 | -0.06 | 0.13 | 0.11 | -0.16 | 0.01 | 0.68 | -0.04 | 0.37 | 0.14 | -0.26 | -0.22 | -0.21 | -0.14 | 0.24 | 0.54 | -0.89 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.75 | -0.36 | -1.94% | 0.75% | 6.0% |
| 2 | -0.62 | -0.32 | -1.60% | 0.51% | 4.1% |
| 5 | -0.51 | -0.25 | -1.33% | 0.42% | 3.3% |
| 10 | -0.45 | -0.21 | -1.17% | 0.37% | 2.9% |
| 20 | -0.40 | -0.18 | -1.04% | 0.33% | 2.6% |
| 40 | -0.37 | -0.16 | -0.97% | 0.30% | 2.4% |
| 60 | -0.37 | -0.16 | -0.95% | 0.29% | 2.3% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.35 | 0.35 | 0.35 | 0.35 | 0.35 | 0.35 | 0.36 | 0.38 | 0.37 | 0.37 | 0.37 | 0.38 | 0.39 | 0.40 | 0.39 | 0.37 | 0.39 | 0.38 | 0.40 | 0.39 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.21 | 1.23 | 0.98 | 0.39 | -0.16 | 1.23 | 0.98 |
| 2013 | -0.08 | -0.19 | -0.49 | 0.24 | -0.36 | -0.19 | -0.49 |
| 2014 | -0.40 | -1.24 | -1.52 | -1.95 | -2.46 | -1.24 | -1.52 |
| 2015 | 1.04 | 0.48 | 0.25 | -0.15 | -0.58 | 0.48 | 0.25 |
| 2016 | -0.29 | -2.99 | -3.26 | -2.52 | -3.02 | -2.99 | -3.26 |
| 2017 | 0.23 | -0.53 | -0.78 | -0.40 | -0.86 | -0.53 | -0.78 |
| 2018 | 0.83 | 0.31 | 0.07 | 0.91 | 0.51 | 0.31 | 0.07 |
| 2019 | 0.43 | -0.39 | -0.56 | -0.41 | -0.72 | -0.39 | -0.56 |
| 2020 | 1.14 | 0.83 | 0.66 | 0.23 | -0.03 | 0.83 | 0.66 |
| 2021 | 0.36 | -0.23 | -0.39 | -0.75 | -1.06 | -0.23 | -0.39 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe -0.16

- Top 1% of name-days: 517% of the gross P&L (12% of the absolute contributions); top 10 names: 27%.
- Returns clipped at ±30%: gross Sharpe -0.15 (return a year -0.37% against -0.42%).
- Against the market: long side 1.31% a year (Sharpe 0.43), short side -1.74% (Sharpe -0.79; positive = its names lagged the market); long share -303%. Raw: long 9.18%, short -9.59%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 241% | -1.00% | -0.65 | 0.21 |
| mid | -271% | 1.13% | 0.71 | 0.28 |
| high | 130% | -0.54% | -0.34 | 0.50 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| PCYC@2004-01-02 |  | 0.116% | -27.9% | 857 |
| ENPH@2012-03-30 | ENPH | 0.111% | -26.6% | 989 |
| AMZN@2004-01-02 | AMZN | -0.093% | 22.3% | 2517 |
| ISIS@2004-01-02 | IONS | -0.088% | 21.2% | 2517 |
| MPWR@2004-11-19 | MPWR | 0.086% | -20.8% | 2517 |
| PTCT@2013-06-20 | PTCT | -0.083% | 19.9% | 1826 |
| MU@2004-01-02 | MU | -0.082% | 19.9% | 2517 |
| ESPR@2013-06-26 | ESPR | -0.080% | 19.3% | 1220 |
| ADBE@2004-01-02 | ADBE | -0.073% | 17.5% | 2517 |
| TEX@2004-01-02 | TEX | 0.073% | -17.5% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2012-10-11 | ICPT | 0.00149 | 281.1% | 0.4196% | -10.1% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00144 | 230.9% | -0.3332% | 8.0% |  |
| 2015-12-10 | BLT@2004-01-02 | BLT | -0.00339 | 84.2% | -0.2852% | 6.9% |  |
| 2019-11-12 | SLDB@2018-01-26 | SLDB | -0.00375 | -74.4% | 0.2791% | -6.7% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00134 | 199.7% | 0.2668% | -6.4% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | -0.00204 | 130.0% | -0.2649% | 6.4% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | 0.00149 | 168.1% | 0.2506% | -6.0% |  |
| 2016-11-11 | PTCT@2013-06-20 | PTCT | -0.00264 | 88.3% | -0.2328% | 5.6% |  |
| 2021-10-08 | CCXI@2012-02-08 | CCXI | -0.00240 | 96.0% | -0.2301% | 5.5% |  |
| 2017-03-20 | ESPR@2013-06-26 | ESPR | -0.00304 | 74.1% | -0.2256% | 5.4% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.36

- Top 1% of name-days: 239% of the gross P&L (12% of the absolute contributions); top 10 names: 20%.
- Returns clipped at ±30%: gross Sharpe -0.30 (return a year -0.75% against -0.94%).
- Against the market: long side 1.01% a year (Sharpe 0.33), short side -1.94% (Sharpe -0.86; positive = its names lagged the market); long share -108%. Raw: long 8.86%, short -9.80%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 105% | -0.99% | -0.69 | 0.23 |
| mid | -73% | 0.69% | 0.46 | 0.29 |
| high | 68% | -0.64% | -0.44 | 0.48 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| PTCT@2013-06-20 | PTCT | -0.131% | 13.9% | 1826 |
| PCYC@2004-01-02 |  | 0.090% | -9.6% | 857 |
| ENPH@2012-03-30 | ENPH | 0.084% | -9.0% | 989 |
| AMZN@2004-01-02 | AMZN | -0.080% | 8.5% | 2517 |
| ISIS@2004-01-02 | IONS | -0.074% | 7.8% | 2517 |
| PTLA@2013-05-22 |  | -0.070% | 7.4% | 1446 |
| ITCI@2014-01-31 | ITCI | -0.069% | 7.4% | 1595 |
| MU@2004-01-02 | MU | -0.069% | 7.3% | 2517 |
| AOS@2004-01-02 | AOS | 0.068% | -7.2% | 2517 |
| SEDG@2015-03-26 | SEDG | 0.065% | -6.9% | 1449 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-02-25 | ITMN@2004-01-02 | ITMN | -0.00273 | 170.8% | -0.4657% | 5.0% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00156 | 295.4% | -0.4605% | 4.9% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00246 | 171.6% | -0.4224% | 4.5% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | -0.00318 | 130.0% | -0.4136% | 4.4% |  |
| 2014-01-09 | ICPT@2012-10-11 | ICPT | 0.00136 | 281.1% | 0.3829% | -4.1% |  |
| 2016-11-11 | PTCT@2013-06-20 | PTCT | -0.00384 | 88.3% | -0.3394% | 3.6% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00167 | 193.5% | -0.3241% | 3.4% |  |
| 2015-12-10 | BLT@2004-01-02 | BLT | -0.00354 | 84.2% | -0.2981% | 3.2% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | 0.00167 | 168.1% | 0.2800% | -3.0% |  |
| 2019-11-12 | SLDB@2018-01-26 | SLDB | -0.00365 | -74.4% | 0.2711% | -2.9% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.52 | 0.65 | 0.08 |

## Trials

Trials in this window, every evaluation counted: **42,310**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
