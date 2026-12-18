# r2_al48_pat_grant_window_return__diff_z

AL48: market verdict on grant days, r_g = 3-day industry-adjusted return from the grant Tuesday / (sqrt 3 * sigma63), clipped +-4, usable from g+3; E_pat (5+ patents in 3 years); names in E without a grant week score 0; grant weeks against non-grant Tuesdays over 26 weeks, z-scored (the statistic's size, not only its order).

Family AL, catalogue idea AL48; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.10** |
| Sharpe, gross, unsmoothed | 0.10 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.11 / 0.11 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.03 / 0.03 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -13% / 14% / 44% |
| rank IC (1 session ahead), mean | 0.0006 |
| IC information ratio, annualised | 0.27 |
| IC t-stat (Newey-West, 10 lags) | 0.86 |
| years with positive IC | 60% |
| share of names scored exactly 0 (sparse above 50%) | 17% |
| event IC (scored names only), mean / t-stat | 0.0005 / 0.68 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.32 |
| best-net smoothing half-life (sessions) | 2 |
| Sharpe, gross, best-net half-life | 0.07 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.41 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.52 |
| Sharpe, net, traded one session later | -0.42 |
| Sharpe, net of the cost model ($100M) | -0.93 |
| annual return, net of 5 bps | -0.76% |
| daily turnover | 5.0% |
| cost-model cost a year | 1.59% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.56% / -1.43% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 35% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.77.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.10 | 0.16 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.10 | 0.16 |
| residual Sharpe after momentum and reversal | 0.11 | 0.15 |
| Sharpe, gross, returns clipped at ±30% | 0.03 | 0.08 |
| rank IC x 100 | 0.06 | 0.09 |
| IC t-stat | 0.86 | 1.20 |
| P&L t-stat, gross, unsmoothed | 0.32 | 0.50 |
| Sharpe, gross, best-net half-life | 0.07 | -0.01 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.41 | -0.30 |
| best-net half-life | 2 | 40 |
| style R² | 0.01 | 0.06 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.10 | **0.11** | -0.03 | 0.01 | 0.01 |
| unsmoothed (h0) | 0.10 | 0.11 | -0.03 | 0.01 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.01 | -0.01 | -0.05 | -0.01 | 0.03 | -0.03 | -0.09 | -0.02 | -0.05 | 0.02 | 0.01 | 0.04 | 0.03 | 0.03 | -0.02 | 0.01 | -0.44 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.52 | 0.10 | -0.97% | 0.91% | 7.2% |
| 2 | -0.41 | 0.07 | -0.76% | 0.63% | 5.0% |
| 5 | -0.42 | -0.01 | -0.76% | 0.50% | 4.0% |
| 10 | -0.43 | -0.06 | -0.80% | 0.43% | 3.4% |
| 20 | -0.47 | -0.13 | -0.86% | 0.38% | 3.0% |
| 40 | -0.44 | -0.12 | -0.82% | 0.34% | 2.7% |
| 60 | -0.45 | -0.14 | -0.85% | 0.33% | 2.6% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.06 | 0.06 | 0.04 | 0.02 | 0.02 | 0.01 | 0.01 | -0.00 | -0.00 | -0.01 | -0.02 | -0.03 | -0.02 | -0.01 | -0.00 | 0.01 | 0.02 | 0.02 | 0.02 | 0.03 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=2).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.22 | 1.00 | 0.29 | 1.00 | 0.29 | 0.82 | 0.28 |
| 2013 | 0.58 | 1.53 | 0.79 | 1.53 | 0.79 | 1.60 | 1.05 |
| 2014 | 0.11 | 1.51 | 0.79 | 1.51 | 0.79 | 1.41 | 0.85 |
| 2015 | -0.21 | -0.23 | -0.89 | -0.23 | -0.89 | -0.45 | -0.96 |
| 2016 | 0.23 | 0.21 | -0.41 | 0.21 | -0.41 | 0.37 | -0.11 |
| 2017 | -0.03 | -1.66 | -2.29 | -1.66 | -2.29 | -1.73 | -2.21 |
| 2018 | 0.31 | 0.25 | -0.31 | 0.25 | -0.31 | 0.44 | 0.01 |
| 2019 | 0.20 | 0.30 | -0.30 | 0.30 | -0.30 | 0.15 | -0.30 |
| 2020 | -0.56 | -0.69 | -1.26 | -0.69 | -1.26 | -0.74 | -1.18 |
| 2021 | -0.22 | -0.54 | -1.10 | -0.54 | -1.10 | -0.56 | -0.99 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.10

- Top 1% of name-days: -13% of the gross P&L (14% of the absolute contributions); top 10 names: 44%.
- Returns clipped at ±30%: gross Sharpe 0.03 (return a year 0.05% against 0.19%).
- Against the market: long side 1.58% a year (Sharpe 0.65), short side -1.38% (Sharpe -0.54; positive = its names lagged the market); long share 816%. Raw: long 9.43%, short -9.24%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 56% | 0.11% | 0.09 | 0.26 |
| mid | -4% | -0.01% | -0.01 | 0.32 |
| high | 48% | 0.09% | 0.09 | 0.42 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| MNK@2013-07-01 | MNK | -0.175% | -92.5% | 1302 |
| CPS@2013-10-17 | CPS | 0.115% | 60.8% | 1428 |
| ARRY@2004-01-02 |  | -0.112% | -58.9% | 1023 |
| AVII@2004-01-02 | SRPT | 0.095% | 50.2% | 2328 |
| AAOI@2013-09-26 | AAOI | -0.093% | -49.2% | 1553 |
| SGMS@2004-01-02 | SGMS | -0.090% | -47.5% | 2517 |
| EXAS@2004-01-02 | EXAS | 0.090% | 47.4% | 2511 |
| ZONA@2004-01-02 | RPRX | 0.089% | 47.1% | 668 |
| AMRS@2010-09-28 | AMRS | 0.089% | 46.7% | 296 |
| PRTA@2012-12-21 | PRTA | 0.076% | 40.1% | 1330 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2015-12-10 | BLT@2004-01-02 | BLT | 0.00605 | 84.2% | 0.5095% | 26.9% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00183 | 230.9% | -0.4222% | -22.3% |  |
| 2016-07-21 | RLYP@2013-11-15 | RLYP | 0.00570 | 59.0% | 0.3363% | 17.7% |  |
| 2015-10-29 | ZONA@2004-01-02 | RPRX | -0.00592 | -55.6% | 0.3290% | 17.4% |  |
| 2019-08-01 | MYGN@2004-01-02 | MYGN | 0.00584 | 54.5% | 0.3183% | 16.8% |  |
| 2013-03-28 | ZONA@2004-01-02 | RPRX | 0.00414 | 76.3% | 0.3158% | 16.7% |  |
| 2017-12-22 | RXDX@2014-03-14 | RXDX | 0.00417 | 72.7% | 0.3030% | 16.0% |  |
| 2014-11-06 | SZYM@2011-05-27 | SZYM | -0.00517 | -58.1% | 0.3002% | 15.8% |  |
| 2016-01-15 | AVII@2004-01-02 | SRPT | -0.00520 | -54.9% | 0.2850% | 15.0% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.00218 | 130.4% | 0.2843% | 15.0% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.01 | -0.15 | 0.25 |

## Trials

Trials in this window, every evaluation counted: **44,074**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
