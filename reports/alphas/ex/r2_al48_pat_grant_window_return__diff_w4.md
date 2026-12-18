# r2_al48_pat_grant_window_return__diff_w4

AL48: market verdict on grant days, r_g = 3-day industry-adjusted return from the grant Tuesday / (sqrt 3 * sigma63), clipped +-4, usable from g+3; E_pat (5+ patents in 3 years); names in E without a grant week score 0; grant weeks against the company's own non-grant Tuesdays over the latest 4 weeks, (mean_g - mean_p) / sqrt(1/n_g + 1/n_p).

Family AL, catalogue idea AL48; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.15** |
| Sharpe, gross, unsmoothed | 0.15 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.16 / 0.16 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | -0.02 / -0.02 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 1% / 14% / -51% |
| rank IC (1 session ahead), mean | -0.0000 |
| IC information ratio, annualised | -0.02 |
| IC t-stat (Newey-West, 10 lags) | -0.06 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 54% |
| event IC (scored names only), mean / t-stat | 0.0001 / 0.09 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.46 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.05 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.38 |
| Sharpe, net of 5 bps/side, best-gross half-life | -1.30 |
| Sharpe, net, traded one session later | -0.41 |
| Sharpe, net of the cost model ($100M) | -0.91 |
| annual return, net of 5 bps | -0.77% |
| daily turnover | 4.9% |
| cost-model cost a year | 1.69% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.71% / -1.62% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 35% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.96.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.15 | 0.22 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.15 | 0.22 |
| residual Sharpe after momentum and reversal | 0.16 | 0.21 |
| Sharpe, gross, returns clipped at ±30% | -0.02 | 0.06 |
| rank IC x 100 | -0.00 | 0.04 |
| IC t-stat | -0.06 | 0.49 |
| P&L t-stat, gross, unsmoothed | 0.46 | 0.69 |
| Sharpe, gross, best-net half-life | 0.05 | 0.09 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.38 | -0.31 |
| best-net half-life | 60 | 60 |
| style R² | 0.02 | 0.06 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.15 | **0.16** | -0.01 | -0.00 | 0.00 |
| unsmoothed (h0) | 0.15 | 0.16 | -0.01 | -0.00 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.01 | 0.02 | -0.07 | -0.01 | 0.04 | 0.03 | -0.12 | -0.03 | -0.06 | -0.04 | 0.04 | 0.05 | 0.03 | 0.06 | -0.04 | 0.02 | -0.42 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.30 | 0.15 | -2.46% | 2.49% | 19.7% |
| 2 | -1.12 | -0.01 | -2.14% | 1.86% | 14.8% |
| 5 | -0.98 | -0.10 | -1.87% | 1.43% | 11.4% |
| 10 | -0.84 | -0.11 | -1.59% | 1.14% | 9.0% |
| 20 | -0.71 | -0.10 | -1.33% | 0.88% | 7.0% |
| 40 | -0.46 | 0.03 | -0.89% | 0.69% | 5.5% |
| 60 | -0.38 | 0.05 | -0.77% | 0.62% | 4.9% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.00 | -0.06 | -0.08 | -0.17 | -0.15 | -0.15 | -0.14 | -0.14 | -0.08 | -0.02 | -0.03 | 0.05 | 0.06 | 0.05 | 0.02 | 0.08 | 0.06 | 0.07 | 0.10 | 0.09 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.26 | -0.89 | -2.41 | -0.89 | -2.41 | -0.38 | -0.89 |
| 2013 | 0.48 | 1.76 | -0.02 | 1.76 | -0.02 | 1.46 | 1.00 |
| 2014 | 0.27 | 1.04 | -0.61 | 1.04 | -0.61 | 0.72 | 0.28 |
| 2015 | -0.15 | 0.40 | -0.96 | 0.40 | -0.96 | -1.63 | -2.09 |
| 2016 | 0.01 | -0.39 | -1.87 | -0.39 | -1.87 | 0.75 | 0.27 |
| 2017 | -0.38 | 0.08 | -1.63 | 0.08 | -1.63 | -1.49 | -1.96 |
| 2018 | 0.05 | -0.92 | -2.37 | -0.92 | -2.37 | 0.75 | 0.33 |
| 2019 | 0.09 | -0.20 | -1.67 | -0.20 | -1.67 | 1.25 | 0.86 |
| 2020 | -0.14 | 0.11 | -0.99 | 0.11 | -0.99 | -0.86 | -1.21 |
| 2021 | -0.02 | 0.81 | -0.58 | 0.81 | -0.58 | -0.13 | -0.55 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.15

- Top 1% of name-days: 1% of the gross P&L (14% of the absolute contributions); top 10 names: -51%.
- Returns clipped at ±30%: gross Sharpe -0.02 (return a year -0.03% against 0.28%).
- Against the market: long side 1.70% a year (Sharpe 0.67), short side -1.41% (Sharpe -0.55; positive = its names lagged the market); long share 589%. Raw: long 9.56%, short -9.28%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -31% | -0.09% | -0.07 | 0.25 |
| mid | 33% | 0.09% | 0.07 | 0.33 |
| high | 98% | 0.27% | 0.25 | 0.42 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| TDSC@2004-01-02 | DDD | 0.106% | 38.0% | 2434 |
| AXSM@2015-11-19 | AXSM | -0.094% | -33.9% | 695 |
| SGMS@2004-01-02 | SGMS | -0.091% | -32.6% | 2517 |
| MGNX@2013-10-10 | MGNX | 0.090% | 32.4% | 1742 |
| AVII@2004-01-02 | SRPT | 0.085% | 30.6% | 2328 |
| ARM@2004-01-02 | MTOR | -0.082% | -29.4% | 2289 |
| AAOI@2013-09-26 | AAOI | -0.080% | -28.8% | 1553 |
| AQUA@2017-11-02 | AQUA | -0.079% | -28.3% | 796 |
| CPS@2013-10-17 | CPS | 0.077% | 27.7% | 1428 |
| FOLD@2007-05-31 | FOLD | -0.075% | -26.9% | 1783 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00274 | 295.4% | 0.8098% | 29.1% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00237 | 230.9% | 0.5464% | 19.6% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00273 | 145.0% | 0.3961% | 14.2% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | 0.00297 | 130.0% | 0.3868% | 13.9% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | 0.00311 | 119.6% | 0.3720% | 13.4% |  |
| 2015-12-10 | BLT@2004-01-02 | BLT | 0.00409 | 84.2% | 0.3443% | 12.4% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | 0.00195 | 170.8% | 0.3333% | 12.0% |  |
| 2020-09-14 | IMMU@2004-01-02 | IMMU | 0.00329 | 98.0% | 0.3220% | 11.6% |  |
| 2012-04-19 | HGSI@2004-01-02 | HGSI | 0.00305 | 97.6% | 0.2981% | 10.7% |  |
| 2015-08-18 | OMER@2009-10-08 | OMER | -0.00379 | 72.0% | -0.2728% | -9.8% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.15 | 0.04 | 0.07 |

## Trials

Trials in this window, every evaluation counted: **43,640**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
