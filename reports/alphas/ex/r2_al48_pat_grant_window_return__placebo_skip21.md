# r2_al48_pat_grant_window_return__placebo_skip21

AL48: market verdict on grant days, r_g = 3-day industry-adjusted return from the grant Tuesday / (sqrt 3 * sigma63), clipped +-4, usable from g+3; E_pat (5+ patents in 3 years); names in E without a grant week score 0; G over 26 weeks without the latest month; PLACEBO: the company's non-grant Tuesdays in place of its grant weeks.

Family AL, catalogue idea AL48; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.42** |
| Sharpe, gross, unsmoothed | 0.30 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.18 / 0.08 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.31 / 0.25 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -40% / 13% / 44% |
| rank IC (1 session ahead), mean | 0.0047 |
| IC information ratio, annualised | 1.11 |
| IC t-stat (Newey-West, 10 lags) | 3.76 |
| years with positive IC | 90% |
| share of names scored exactly 0 (sparse above 50%) | 11% |
| event IC (scored names only), mean / t-stat | 0.0051 / 3.80 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.98 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.42 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.24 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.24 |
| Sharpe, net, traded one session later | 0.23 |
| Sharpe, net of the cost model ($100M) | 0.05 |
| annual return, net of 5 bps | 0.82% |
| daily turnover | 2.8% |
| cost-model cost a year | 1.00% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 2.34% / -0.91% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 35% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.92.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.42 | 0.26 |
| best-gross half-life | 60 | 20 |
| Sharpe, gross, unsmoothed | 0.30 | 0.20 |
| residual Sharpe after momentum and reversal | 0.18 | 0.24 |
| Sharpe, gross, returns clipped at ±30% | 0.31 | 0.20 |
| rank IC x 100 | 0.47 | 0.50 |
| IC t-stat | 3.76 | 3.31 |
| P&L t-stat, gross, unsmoothed | 0.98 | 0.67 |
| Sharpe, gross, best-net half-life | 0.42 | 0.26 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.24 | 0.12 |
| best-net half-life | 60 | 60 |
| style R² | 0.68 | 0.69 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.42 | **0.18** | 0.62 | 0.01 | 0.68 |
| unsmoothed (h0) | 0.30 | 0.08 | 0.47 | -0.03 | 0.55 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.03 | -0.09 | 0.19 | 0.03 | -0.07 | 0.05 | 0.80 | -0.03 | 0.36 | 0.12 | -0.31 | -0.30 | -0.28 | -0.25 | 0.27 | 0.68 | 0.03 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.13 | 0.30 | -0.39% | 0.99% | 7.8% |
| 2 | -0.03 | 0.30 | -0.08% | 0.69% | 5.5% |
| 5 | 0.07 | 0.34 | 0.21% | 0.54% | 4.3% |
| 10 | 0.14 | 0.38 | 0.41% | 0.46% | 3.6% |
| 20 | 0.19 | 0.40 | 0.59% | 0.40% | 3.2% |
| 40 | 0.22 | 0.41 | 0.71% | 0.37% | 2.9% |
| 60 | 0.24 | 0.42 | 0.82% | 0.35% | 2.8% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.47 | 0.47 | 0.47 | 0.45 | 0.44 | 0.45 | 0.47 | 0.47 | 0.48 | 0.46 | 0.47 | 0.46 | 0.45 | 0.46 | 0.44 | 0.42 | 0.44 | 0.43 | 0.45 | 0.45 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.18 | 1.05 | 0.82 | -0.49 | -1.09 | 1.05 | 0.82 |
| 2013 | 0.20 | 1.54 | 1.24 | 0.72 | 0.01 | 1.54 | 1.24 |
| 2014 | 0.21 | 0.16 | -0.10 | -0.23 | -0.81 | 0.16 | -0.10 |
| 2015 | 1.13 | 1.38 | 1.20 | 1.02 | 0.59 | 1.38 | 1.20 |
| 2016 | 0.20 | -2.14 | -2.36 | -0.63 | -1.17 | -2.14 | -2.36 |
| 2017 | 0.21 | 0.48 | 0.28 | 0.01 | -0.48 | 0.48 | 0.28 |
| 2018 | 0.93 | 1.10 | 0.92 | 1.31 | 0.88 | 1.10 | 0.92 |
| 2019 | 0.21 | -0.45 | -0.60 | -0.35 | -0.74 | -0.45 | -0.60 |
| 2020 | 1.27 | 0.60 | 0.48 | 0.86 | 0.58 | 0.60 | 0.48 |
| 2021 | 0.51 | 0.59 | 0.43 | 0.18 | -0.20 | 0.59 | 0.43 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.42

- Top 1% of name-days: -40% of the gross P&L (13% of the absolute contributions); top 10 names: 44%.
- Returns clipped at ±30%: gross Sharpe 0.31 (return a year 1.03% against 1.42%).
- Against the market: long side 2.34% a year (Sharpe 0.67), short side -0.91% (Sharpe -0.42; positive = its names lagged the market); long share 163%. Raw: long 10.20%, short -8.78%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -36% | -0.51% | -0.35 | 0.27 |
| mid | 100% | 1.43% | 0.78 | 0.32 |
| high | 35% | 0.50% | 0.32 | 0.41 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| AVII@2004-01-02 | SRPT | 0.156% | 11.0% | 2328 |
| PCYC@2004-01-02 |  | 0.133% | 9.4% | 857 |
| ENPH@2012-03-30 | ENPH | 0.102% | 7.2% | 989 |
| ARIA@2004-01-02 |  | 0.091% | 6.4% | 1227 |
| TSLA@2010-06-29 | TSLA | -0.086% | -6.1% | 2517 |
| TNDM@2013-11-14 | TNDM | 0.083% | 5.8% | 903 |
| ARWR@2004-09-03 | ARWR | 0.080% | 5.7% | 1389 |
| TROX@2012-06-18 | TROX | 0.079% | 5.6% | 1348 |
| MRNA@2018-12-07 | MRNA | -0.077% | -5.4% | 525 |
| TEAM@2015-12-10 | TEAM | 0.070% | 4.9% | 1074 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00580 | 199.7% | 1.1586% | 8.2% |  |
| 2014-01-09 | ICPT@2012-10-11 | ICPT | 0.00190 | 281.1% | 0.5345% | 3.8% |  |
| 2012-01-09 | INHX@2004-06-04 | INHX | 0.00373 | 140.1% | 0.5225% | 3.7% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00290 | 145.0% | 0.4208% | 3.0% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00177 | 230.9% | -0.4081% | -2.9% |  |
| 2021-06-02 | KOSS@2004-01-02 | KOSS | 0.00502 | 68.6% | 0.3446% | 2.4% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | 0.00204 | 168.1% | 0.3436% | 2.4% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | -0.00260 | 130.0% | -0.3382% | -2.4% |  |
| 2017-01-09 | ARIA@2004-01-02 | ARIA | 0.00422 | 72.9% | 0.3073% | 2.2% |  |
| 2015-12-10 | BLT@2004-01-02 | BLT | -0.00359 | 84.2% | -0.3024% | -2.1% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.30

- Top 1% of name-days: -104% of the gross P&L (12% of the absolute contributions); top 10 names: 24%.
- Returns clipped at ±30%: gross Sharpe 0.25 (return a year 0.68% against 0.85%).
- Against the market: long side 1.95% a year (Sharpe 0.62), short side -1.07% (Sharpe -0.49; positive = its names lagged the market); long share 222%. Raw: long 9.79%, short -8.94%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -30% | -0.26% | -0.20 | 0.27 |
| mid | 99% | 0.84% | 0.57 | 0.32 |
| high | 32% | 0.27% | 0.20 | 0.41 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| MGNX@2013-10-10 | MGNX | 0.095% | 11.1% | 1742 |
| PCYC@2004-01-02 |  | 0.093% | 10.9% | 857 |
| PTCT@2013-06-20 | PTCT | -0.088% | -10.4% | 1826 |
| SEDG@2015-03-26 | SEDG | 0.087% | 10.2% | 1449 |
| ARIA@2004-01-02 |  | 0.075% | 8.8% | 1227 |
| MNK@2013-07-01 | MNK | 0.068% | 8.0% | 1302 |
| ENPH@2012-03-30 | ENPH | 0.062% | 7.2% | 989 |
| PANL@2004-01-02 | OLED | -0.061% | -7.2% | 2517 |
| ITCI@2014-01-31 | ITCI | -0.061% | -7.2% | 1595 |
| COUP@2014-03-07 | QUOT | -0.061% | -7.1% | 1698 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00370 | 199.7% | 0.7387% | 8.7% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00262 | 230.9% | 0.6053% | 7.1% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00245 | 193.5% | -0.4735% | -5.6% |  |
| 2014-01-09 | ICPT@2012-10-11 | ICPT | 0.00139 | 281.1% | 0.3904% | 4.6% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | -0.00297 | 130.0% | -0.3860% | -4.5% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.00290 | 130.4% | 0.3780% | 4.5% |  |
| 2012-01-09 | INHX@2004-06-04 | INHX | 0.00269 | 140.1% | 0.3775% | 4.4% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00214 | 171.6% | -0.3680% | -4.3% |  |
| 2021-06-02 | KOSS@2004-01-02 | KOSS | 0.00520 | 68.6% | 0.3567% | 4.2% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00113 | 295.4% | -0.3351% | -3.9% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.37 | 0.64 | 0.41 |

## Trials

Trials in this window, every evaluation counted: **46,874**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
