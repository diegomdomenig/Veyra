# r2_al48_pat_grant_window_return__diff_loud2

AL48: market verdict on grant days, r_g = 3-day industry-adjusted return from the grant Tuesday / (sqrt 3 * sigma63), clipped +-4, usable from g+3; E_pat (5+ patents in 3 years); names in E without a grant week score 0; complement: loud grant weeks (mean dollar volume above the 63-session mean) against loud non-grant Tuesdays over 26 weeks.

Family AL, catalogue idea AL48; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=2)** | **0.07** |
| Sharpe, gross, unsmoothed | 0.06 |
| Sharpe, gross, after momentum and reversal (h=2 / h0) | 0.11 / 0.09 |
| Sharpe, gross, returns clipped at ±30% (h=2 / h0) | 0.04 / 0.03 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -251% / 12% / -40% |
| rank IC (1 session ahead), mean | 0.0005 |
| IC information ratio, annualised | 0.20 |
| IC t-stat (Newey-West, 10 lags) | 0.65 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 35% |
| event IC (scored names only), mean / t-stat | 0.0003 / 0.37 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.17 |
| best-net smoothing half-life (sessions) | 5 |
| Sharpe, gross, best-net half-life | 0.02 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.42 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.43 |
| Sharpe, net, traded one session later | -0.41 |
| Sharpe, net of the cost model ($100M) | -0.85 |
| annual return, net of 5 bps | -0.72% |
| daily turnover | 3.9% |
| cost-model cost a year | 1.22% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.63% / -1.60% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 35% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.73.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.07 | 0.05 |
| best-gross half-life | 2 | 2 |
| Sharpe, gross, unsmoothed | 0.06 | 0.04 |
| residual Sharpe after momentum and reversal | 0.11 | 0.05 |
| Sharpe, gross, returns clipped at ±30% | 0.04 | 0.01 |
| rank IC x 100 | 0.05 | 0.06 |
| IC t-stat | 0.65 | 0.78 |
| P&L t-stat, gross, unsmoothed | 0.17 | 0.11 |
| Sharpe, gross, best-net half-life | 0.02 | -0.08 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.42 | -0.38 |
| best-net half-life | 5 | 60 |
| style R² | 0.02 | 0.06 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=2) | 0.07 | **0.11** | -0.03 | -0.01 | 0.01 |
| unsmoothed (h0) | 0.06 | 0.09 | -0.03 | -0.00 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.03 | -0.03 | -0.02 | -0.00 | 0.01 | -0.05 | -0.10 | 0.03 | -0.04 | 0.02 | 0.01 | 0.05 | 0.05 | 0.04 | -0.02 | 0.02 | -0.37 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.54 | 0.06 | -0.90% | 0.75% | 5.9% |
| 2 | -0.43 | 0.07 | -0.73% | 0.59% | 4.7% |
| 5 | -0.42 | 0.02 | -0.72% | 0.49% | 3.9% |
| 10 | -0.44 | -0.04 | -0.76% | 0.43% | 3.4% |
| 20 | -0.50 | -0.13 | -0.87% | 0.39% | 3.1% |
| 40 | -0.49 | -0.15 | -0.87% | 0.35% | 2.8% |
| 60 | -0.47 | -0.14 | -0.84% | 0.33% | 2.6% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.05 | 0.06 | 0.07 | 0.05 | 0.04 | 0.06 | 0.07 | 0.05 | 0.04 | 0.02 | 0.01 | -0.00 | 0.01 | 0.01 | 0.02 | 0.04 | 0.06 | 0.08 | 0.07 | 0.06 |

## By year

Sharpe gross / net at the best-gross half-life (h=2), unsmoothed (h0) and at the best-net half-life (h=5).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.21 | 0.08 | -0.48 | 0.10 | -0.57 | 0.18 | -0.30 |
| 2013 | 0.16 | 0.23 | -0.32 | 0.37 | -0.30 | 0.06 | -0.42 |
| 2014 | 0.02 | 0.83 | 0.32 | 0.90 | 0.30 | 0.63 | 0.18 |
| 2015 | -0.18 | -0.73 | -1.26 | -0.74 | -1.37 | -1.04 | -1.51 |
| 2016 | 0.29 | 1.12 | 0.59 | 0.69 | 0.05 | 1.09 | 0.62 |
| 2017 | -0.15 | -1.01 | -1.50 | -0.90 | -1.49 | -0.77 | -1.20 |
| 2018 | 0.34 | 0.97 | 0.49 | 0.91 | 0.35 | 0.90 | 0.49 |
| 2019 | -0.09 | -1.00 | -1.46 | -1.01 | -1.57 | -0.97 | -1.38 |
| 2020 | -0.03 | 0.09 | -0.38 | 0.06 | -0.51 | -0.03 | -0.44 |
| 2021 | -0.10 | 0.11 | -0.34 | 0.20 | -0.32 | 0.12 | -0.29 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=2), gross Sharpe 0.07

- Top 1% of name-days: -251% of the gross P&L (12% of the absolute contributions); top 10 names: -40%.
- Returns clipped at ±30%: gross Sharpe 0.04 (return a year 0.07% against 0.11%).
- Against the market: long side 1.66% a year (Sharpe 0.67), short side -1.54% (Sharpe -0.60; positive = its names lagged the market); long share 1423%. Raw: long 9.51%, short -9.40%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -326% | -0.37% | -0.33 | 0.25 |
| mid | 119% | 0.13% | 0.12 | 0.33 |
| high | 307% | 0.35% | 0.34 | 0.43 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| MNK@2013-07-01 | MNK | -0.108% | -95.5% | 1302 |
| TSLA@2010-06-29 | TSLA | 0.103% | 91.8% | 2517 |
| AAOI@2013-09-26 | AAOI | -0.084% | -74.9% | 1553 |
| ARRY@2004-01-02 |  | -0.083% | -73.3% | 1023 |
| ITCI@2014-01-31 | ITCI | -0.082% | -72.5% | 1595 |
| PTLA@2013-05-22 |  | 0.081% | 71.5% | 1446 |
| AXSM@2015-11-19 | AXSM | -0.069% | -61.2% | 695 |
| AVII@2004-01-02 | SRPT | 0.067% | 59.2% | 2328 |
| PANL@2004-01-02 | OLED | 0.065% | 57.5% | 2517 |
| NKTR@2004-01-02 | NKTR | 0.064% | 57.1% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00210 | 230.9% | -0.4857% | -43.2% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | -0.00340 | 119.6% | -0.4072% | -36.2% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00133 | 295.4% | 0.3923% | 34.9% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00202 | 193.5% | -0.3918% | -34.8% |  |
| 2015-12-10 | BLT@2004-01-02 | BLT | 0.00412 | 84.2% | 0.3469% | 30.8% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | 0.00157 | 172.2% | 0.2702% | 24.0% |  |
| 2016-06-27 | HTWR@2009-02-25 | HTWR | 0.00283 | 92.8% | 0.2629% | 23.4% |  |
| 2013-09-25 | MAKO@2008-02-14 | MAKO | 0.00320 | 82.2% | 0.2628% | 23.4% |  |
| 2016-11-11 | PTCT@2013-06-20 | PTCT | -0.00290 | 88.3% | -0.2560% | -22.8% |  |
| 2012-04-19 | HGSI@2004-01-02 | HGSI | 0.00258 | 97.6% | 0.2520% | 22.4% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.06

- Top 1% of name-days: -313% of the gross P&L (12% of the absolute contributions); top 10 names: -176%.
- Returns clipped at ±30%: gross Sharpe 0.03 (return a year 0.05% against 0.09%).
- Against the market: long side 1.60% a year (Sharpe 0.65), short side -1.51% (Sharpe -0.59; positive = its names lagged the market); long share 1716%. Raw: long 9.46%, short -9.37%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -311% | -0.29% | -0.26 | 0.25 |
| mid | 78% | 0.07% | 0.06 | 0.33 |
| high | 333% | 0.31% | 0.30 | 0.43 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| MNK@2013-07-01 | MNK | -0.107% | -114.6% | 1302 |
| TSLA@2010-06-29 | TSLA | 0.092% | 98.8% | 2517 |
| ARRY@2004-01-02 |  | -0.086% | -92.5% | 1023 |
| AAOI@2013-09-26 | AAOI | -0.083% | -89.3% | 1553 |
| PTLA@2013-05-22 |  | 0.079% | 85.4% | 1446 |
| NKTR@2004-01-02 | NKTR | 0.074% | 79.6% | 2517 |
| ITCI@2014-01-31 | ITCI | -0.072% | -77.3% | 1595 |
| AXSM@2015-11-19 | AXSM | -0.064% | -68.3% | 695 |
| AVII@2004-01-02 | SRPT | 0.063% | 67.8% | 2328 |
| FGEN@2014-11-14 | FGEN | -0.061% | -65.6% | 1552 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00213 | 230.9% | -0.4916% | -52.9% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | -0.00328 | 119.6% | -0.3925% | -42.2% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00130 | 295.4% | 0.3845% | 41.4% |  |
| 2015-12-10 | BLT@2004-01-02 | BLT | 0.00407 | 84.2% | 0.3425% | 36.9% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | 0.00161 | 172.2% | 0.2773% | 29.8% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00143 | 193.5% | -0.2766% | -29.8% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | 0.00162 | 170.8% | 0.2762% | 29.7% |  |
| 2016-06-27 | HTWR@2009-02-25 | HTWR | 0.00278 | 92.8% | 0.2580% | 27.8% |  |
| 2013-09-25 | MAKO@2008-02-14 | MAKO | 0.00308 | 82.2% | 0.2528% | 27.2% |  |
| 2016-11-11 | PTCT@2013-06-20 | PTCT | -0.00284 | 88.3% | -0.2512% | -27.0% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.13 | -0.07 | 0.23 |

## Trials

Trials in this window, every evaluation counted: **45,880**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
