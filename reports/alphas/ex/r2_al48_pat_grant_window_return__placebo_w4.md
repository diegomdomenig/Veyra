# r2_al48_pat_grant_window_return__placebo_w4

AL48: market verdict on grant days, r_g = 3-day industry-adjusted return from the grant Tuesday / (sqrt 3 * sigma63), clipped +-4, usable from g+3; E_pat (5+ patents in 3 years); names in E without a grant week score 0; G over the latest 4 weeks; PLACEBO: the company's non-grant Tuesdays in place of its grant weeks.

Family AL, catalogue idea AL48; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.09** |
| Sharpe, gross, unsmoothed | -0.97 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | -0.14 / -0.81 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.06 / -0.97 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -379% / 14% / 123% |
| rank IC (1 session ahead), mean | -0.0014 |
| IC information ratio, annualised | -0.36 |
| IC t-stat (Newey-West, 10 lags) | -1.11 |
| years with positive IC | 40% |
| share of names scored exactly 0 (sparse above 50%) | 19% |
| event IC (scored names only), mean / t-stat | -0.0015 / -1.10 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -2.93 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.09 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.15 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.15 |
| Sharpe, net, traded one session later | -0.09 |
| Sharpe, net of the cost model ($100M) | -0.48 |
| annual return, net of 5 bps | -0.52% |
| daily turnover | 4.8% |
| cost-model cost a year | 1.75% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.42% / -1.06% |
| beta to the equal-weighted market | -0.02 |
| universe coverage | 35% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.94.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.09 | -0.04 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | -0.97 | -0.90 |
| residual Sharpe after momentum and reversal | -0.14 | -0.12 |
| Sharpe, gross, returns clipped at ±30% | 0.06 | -0.07 |
| rank IC x 100 | -0.14 | -0.23 |
| IC t-stat | -1.11 | -1.56 |
| P&L t-stat, gross, unsmoothed | -2.93 | -2.91 |
| Sharpe, gross, best-net half-life | 0.09 | -0.04 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.15 | -0.24 |
| best-net half-life | 60 | 60 |
| style R² | 0.56 | 0.58 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.09 | **-0.14** | 0.57 | -0.11 | 0.55 |
| unsmoothed (h0) | -0.97 | -0.81 | 0.12 | -0.29 | 0.21 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.09 | -0.16 | 0.12 | 0.06 | -0.07 | -0.07 | 0.69 | 0.07 | 0.30 | 0.24 | -0.30 | -0.28 | -0.25 | -0.21 | 0.22 | 0.56 | -0.38 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.86 | -0.97 | -4.89% | 2.11% | 16.7% |
| 2 | -1.60 | -0.91 | -4.23% | 1.57% | 12.4% |
| 5 | -1.34 | -0.78 | -3.59% | 1.24% | 9.8% |
| 10 | -1.03 | -0.57 | -2.85% | 1.02% | 8.1% |
| 20 | -0.63 | -0.27 | -1.89% | 0.83% | 6.5% |
| 40 | -0.31 | -0.03 | -1.03% | 0.67% | 5.3% |
| 60 | -0.15 | 0.09 | -0.52% | 0.60% | 4.8% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.14 | -0.12 | -0.11 | -0.08 | -0.04 | -0.02 | 0.02 | 0.06 | 0.04 | 0.03 | 0.09 | 0.14 | 0.17 | 0.18 | 0.21 | 0.20 | 0.21 | 0.21 | 0.23 | 0.26 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.11 | -1.06 | -1.42 | -1.17 | -2.41 | -1.06 | -1.42 |
| 2013 | -0.30 | -0.22 | -0.61 | 0.08 | -1.30 | -0.22 | -0.61 |
| 2014 | -0.40 | 0.49 | 0.22 | -1.31 | -2.55 | 0.49 | 0.22 |
| 2015 | -0.01 | 0.60 | 0.37 | -1.11 | -2.16 | 0.60 | 0.37 |
| 2016 | -0.62 | -0.69 | -0.99 | -1.63 | -2.68 | -0.69 | -0.99 |
| 2017 | -0.45 | -0.25 | -0.54 | -1.41 | -2.40 | -0.25 | -0.54 |
| 2018 | 0.48 | 0.90 | 0.67 | 0.42 | -0.61 | 0.90 | 0.67 |
| 2019 | -0.36 | -0.35 | -0.58 | -0.89 | -1.86 | -0.35 | -0.58 |
| 2020 | 0.01 | 0.29 | 0.13 | -1.69 | -2.21 | 0.29 | 0.13 |
| 2021 | 0.19 | 0.44 | 0.22 | -0.65 | -1.43 | 0.44 | 0.22 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.09

- Top 1% of name-days: -379% of the gross P&L (14% of the absolute contributions); top 10 names: 123%.
- Returns clipped at ±30%: gross Sharpe 0.06 (return a year 0.19% against 0.33%).
- Against the market: long side 1.42% a year (Sharpe 0.40), short side -1.06% (Sharpe -0.45; positive = its names lagged the market); long share 398%. Raw: long 9.26%, short -8.93%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -169% | -0.56% | -0.36 | 0.28 |
| mid | 261% | 0.86% | 0.47 | 0.33 |
| high | 8% | 0.03% | 0.02 | 0.39 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ICPT@2012-10-11 | ICPT | 0.196% | 59.5% | 2014 |
| PCYC@2004-01-02 |  | 0.123% | 37.5% | 857 |
| TROX@2012-06-18 | TROX | 0.117% | 35.4% | 1348 |
| MNK@2013-07-01 | MNK | 0.099% | 29.9% | 1302 |
| ARRY@2004-01-02 |  | 0.095% | 28.7% | 1023 |
| TNDM@2013-11-14 | TNDM | 0.090% | 27.3% | 903 |
| TSLA@2010-06-29 | TSLA | -0.090% | -27.2% | 2517 |
| VRX@2004-01-02 | BHC | -0.078% | -23.5% | 2458 |
| ZONA@2004-01-02 | RPRX | -0.074% | -22.4% | 674 |
| INSM@2004-01-02 | INSM | -0.073% | -22.2% | 1963 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2012-10-11 | ICPT | 0.00668 | 281.1% | 1.8776% | 57.0% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | -0.00362 | 130.0% | -0.4711% | -14.3% |  |
| 2013-03-28 | ZONA@2004-01-02 | RPRX | -0.00601 | 76.3% | -0.4588% | -13.9% |  |
| 2019-02-25 | ONCE@2015-01-30 | ONCE | 0.00382 | 120.1% | 0.4585% | 13.9% |  |
| 2020-11-06 | VTUS@2010-12-17 | ASMB | -0.00631 | -69.4% | 0.4376% | 13.3% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | 0.00252 | 168.1% | 0.4230% | 12.8% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | 0.00211 | 193.5% | 0.4083% | 12.4% |  |
| 2014-01-10 | ICPT@2012-10-11 | ICPT | 0.00656 | 61.6% | 0.4040% | 12.3% |  |
| 2015-12-10 | BLT@2004-01-02 | BLT | -0.00475 | 84.2% | -0.3999% | -12.1% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00221 | 171.6% | -0.3797% | -11.5% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.97

- Top 1% of name-days: 59% of the gross P&L (12% of the absolute contributions); top 10 names: 11%.
- Returns clipped at ±30%: gross Sharpe -0.97 (return a year -2.43% against -2.53%).
- Against the market: long side -0.26% a year (Sharpe -0.09), short side -2.27% (Sharpe -0.91; positive = its names lagged the market); long share 10%. Raw: long 7.61%, short -10.14%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 41% | -1.05% | -0.78 | 0.29 |
| mid | 19% | -0.48% | -0.34 | 0.33 |
| high | 39% | -1.00% | -0.82 | 0.38 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| MGNX@2013-10-10 | MGNX | -0.108% | 4.3% | 1742 |
| ITCI@2014-01-31 | ITCI | 0.102% | -4.0% | 1595 |
| INSM@2004-01-02 | INSM | -0.095% | 3.8% | 1963 |
| AXSM@2015-11-19 | AXSM | 0.081% | -3.2% | 695 |
| SCH@2004-01-02 | SCHW | -0.069% | 2.7% | 2517 |
| PTLA@2013-05-22 |  | -0.068% | 2.7% | 1446 |
| ICPT@2012-10-11 | ICPT | 0.064% | -2.5% | 2014 |
| FEYE@2013-09-20 | MNDT | -0.062% | 2.5% | 1826 |
| AVII@2004-01-02 | SRPT | -0.061% | 2.4% | 2328 |
| SGMO@2004-01-02 | SGMO | -0.060% | 2.4% | 1890 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00241 | 230.9% | -0.5565% | 2.2% |  |
| 2014-01-09 | ICPT@2012-10-11 | ICPT | 0.00196 | 281.1% | 0.5510% | -2.2% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | 0.00270 | 193.5% | 0.5225% | -2.1% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | -0.00281 | 170.8% | -0.4807% | 1.9% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | -0.00332 | 130.4% | -0.4325% | 1.7% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | -0.00302 | 130.0% | -0.3933% | 1.6% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | -0.00279 | 119.6% | -0.3339% | 1.3% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00180 | 171.6% | -0.3096% | 1.2% |  |
| 2019-02-25 | ONCE@2015-01-30 | ONCE | 0.00221 | 120.1% | 0.2659% | -1.1% |  |
| 2013-02-25 | AFFY@2006-12-15 | AFFY | -0.00296 | -85.4% | 0.2522% | -1.0% | yes |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.16 | -0.14 | -0.02 |

## Trials

Trials in this window, every evaluation counted: **42,674**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
