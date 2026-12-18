# r2_al48_pat_grant_window_return__diff_quiet2_strict

AL48: market verdict on grant days, r_g = 3-day industry-adjusted return from the grant Tuesday / (sqrt 3 * sigma63), clipped +-4, usable from g+3; E_pat (5+ patents in 3 years); names in E without a grant week score 0; quiet grant weeks against quiet non-grant Tuesdays over 26 weeks; grants matched by exact name only (catalogue D7).

Family AL, catalogue idea AL48; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.48** |
| Sharpe, gross, unsmoothed | 0.48 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.43 / 0.43 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.42 / 0.42 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 33% / 11% / 59% |
| rank IC (1 session ahead), mean | 0.0009 |
| IC information ratio, annualised | 0.35 |
| IC t-stat (Newey-West, 10 lags) | 1.09 |
| years with positive IC | 60% |
| share of names scored exactly 0 (sparse above 50%) | 20% |
| event IC (scored names only), mean / t-stat | 0.0008 / 0.83 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.52 |
| best-net smoothing half-life (sessions) | 20 |
| Sharpe, gross, best-net half-life | 0.41 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.11 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.05 |
| Sharpe, net, traded one session later | 0.12 |
| Sharpe, net of the cost model ($100M) | -0.27 |
| annual return, net of 5 bps | 0.24% |
| daily turnover | 3.1% |
| cost-model cost a year | 1.20% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.70% / -0.82% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 23% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.97.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.48 | 0.59 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.48 | 0.59 |
| residual Sharpe after momentum and reversal | 0.43 | 0.57 |
| Sharpe, gross, returns clipped at ±30% | 0.42 | 0.53 |
| rank IC x 100 | 0.09 | 0.13 |
| IC t-stat | 1.09 | 1.46 |
| P&L t-stat, gross, unsmoothed | 1.52 | 1.92 |
| Sharpe, gross, best-net half-life | 0.41 | 0.55 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.11 | 0.27 |
| best-net half-life | 20 | 20 |
| style R² | 0.02 | 0.04 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.48 | **0.43** | 0.00 | 0.03 | 0.00 |
| unsmoothed (h0) | 0.48 | 0.43 | 0.00 | 0.03 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.04 | 0.03 | -0.06 | -0.03 | 0.01 | 0.05 | -0.01 | -0.06 | -0.04 | 0.05 | 0.02 | 0.04 | 0.06 | 0.07 | -0.02 | 0.02 | -0.08 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.05 | 0.48 | -0.10% | 0.83% | 6.6% |
| 2 | 0.03 | 0.45 | 0.07% | 0.61% | 4.9% |
| 5 | 0.09 | 0.45 | 0.20% | 0.50% | 4.0% |
| 10 | 0.11 | 0.43 | 0.23% | 0.44% | 3.5% |
| 20 | 0.11 | 0.41 | 0.24% | 0.39% | 3.1% |
| 40 | 0.08 | 0.36 | 0.18% | 0.36% | 2.8% |
| 60 | 0.07 | 0.33 | 0.15% | 0.34% | 2.7% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.09 | 0.08 | 0.08 | 0.09 | 0.07 | 0.08 | 0.11 | 0.09 | 0.08 | 0.07 | 0.05 | 0.04 | 0.05 | 0.04 | 0.05 | 0.05 | 0.07 | 0.09 | 0.10 | 0.10 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=20).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.12 | 0.30 | -0.26 | 0.30 | -0.26 | 0.05 | -0.27 |
| 2013 | 0.38 | -0.19 | -0.79 | -0.19 | -0.79 | 0.16 | -0.17 |
| 2014 | 0.09 | 1.71 | 1.08 | 1.71 | 1.08 | 1.17 | 0.83 |
| 2015 | 0.22 | 1.40 | 0.84 | 1.40 | 0.84 | 0.74 | 0.42 |
| 2016 | -0.12 | 0.09 | -0.42 | 0.09 | -0.42 | 1.18 | 0.89 |
| 2017 | 0.04 | -0.68 | -1.22 | -0.68 | -1.22 | -1.54 | -1.83 |
| 2018 | -0.01 | -0.69 | -1.16 | -0.69 | -1.16 | 0.71 | 0.45 |
| 2019 | 0.45 | 1.70 | 1.19 | 1.70 | 1.19 | 1.75 | 1.45 |
| 2020 | -0.28 | 0.94 | 0.50 | 0.94 | 0.50 | 0.08 | -0.18 |
| 2021 | 0.29 | 0.35 | -0.17 | 0.35 | -0.17 | -0.10 | -0.41 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.48

- Top 1% of name-days: 33% of the gross P&L (11% of the absolute contributions); top 10 names: 59%.
- Returns clipped at ±30%: gross Sharpe 0.42 (return a year 0.81% against 0.99%).
- Against the market: long side 1.68% a year (Sharpe 0.59), short side -0.71% (Sharpe -0.24; positive = its names lagged the market); long share 173%. Raw: long 9.55%, short -8.57%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 85% | 0.84% | 0.61 | 0.32 |
| mid | 13% | 0.13% | 0.09 | 0.34 |
| high | 2% | 0.02% | 0.02 | 0.35 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ENPH@2012-03-30 | ENPH | 0.113% | 11.5% | 989 |
| CROX@2006-02-08 | CROX | 0.107% | 10.9% | 2517 |
| FARO@2004-01-02 | FARO | 0.101% | 10.3% | 2517 |
| CPS@2013-10-17 | CPS | 0.092% | 9.3% | 1428 |
| PI@2016-07-21 | PI | -0.091% | -9.3% | 1113 |
| EXAS@2004-01-02 | EXAS | 0.088% | 9.0% | 1727 |
| PTCT@2013-06-20 | PTCT | 0.086% | 8.8% | 1826 |
| CCXI@2012-02-08 | CCXI | -0.086% | -8.7% | 483 |
| MNTA@2004-06-22 |  | 0.085% | 8.6% | 2224 |
| IVC@2004-01-02 | IVC | 0.084% | 8.5% | 1761 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00292 | 230.9% | -0.6734% | -6.8% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00312 | 199.7% | 0.6242% | 6.3% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.00414 | 130.4% | 0.5396% | 5.5% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | 0.00397 | 119.6% | 0.4751% | 4.8% |  |
| 2013-02-25 | AFFY@2006-12-15 | AFFY | -0.00548 | -85.4% | 0.4680% | 4.8% | yes |
| 2018-02-14 | FOSL@2004-01-02 | FOSL | -0.00502 | 87.7% | -0.4406% | -4.5% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | 0.00333 | 130.0% | 0.4333% | 4.4% |  |
| 2016-11-11 | PTCT@2013-06-20 | PTCT | 0.00431 | 88.3% | 0.3804% | 3.9% |  |
| 2021-10-08 | CCXI@2012-02-08 | CCXI | -0.00383 | 96.0% | -0.3680% | -3.7% |  |
| 2017-08-30 | OTIC@2014-08-13 | OTIC | -0.00439 | -82.8% | 0.3634% | 3.7% | yes |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.16 | 0.03 | 0.12 |

## Trials

Trials in this window, every evaluation counted: **45,950**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
