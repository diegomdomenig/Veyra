# r2_al48_pat_grant_window_return__diff_rare

AL48: market verdict on grant days, r_g = 3-day industry-adjusted return from the grant Tuesday / (sqrt 3 * sigma63), clipped +-4, usable from g+3; E_pat (5+ patents in 3 years); names in E without a grant week score 0; grant weeks against non-grant Tuesdays over 26 weeks; E_pat names with at most 26 grant weeks in the trailing 252 sessions only.

Family AL, catalogue idea AL48; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.27** |
| Sharpe, gross, unsmoothed | 0.27 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.30 / 0.30 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.18 / 0.18 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 40% / 11% / 60% |
| rank IC (1 session ahead), mean | 0.0003 |
| IC information ratio, annualised | 0.11 |
| IC t-stat (Newey-West, 10 lags) | 0.36 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 10% |
| event IC (scored names only), mean / t-stat | 0.0004 / 0.49 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.90 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.13 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.15 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.30 |
| Sharpe, net, traded one session later | -0.15 |
| Sharpe, net of the cost model ($100M) | -0.52 |
| annual return, net of 5 bps | -0.33% |
| daily turnover | 2.8% |
| cost-model cost a year | 1.16% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.36% / -1.06% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 24% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.96.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.27 | 0.30 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.27 | 0.30 |
| residual Sharpe after momentum and reversal | 0.30 | 0.31 |
| Sharpe, gross, returns clipped at ±30% | 0.18 | 0.21 |
| rank IC x 100 | 0.03 | 0.08 |
| IC t-stat | 0.36 | 0.91 |
| P&L t-stat, gross, unsmoothed | 0.90 | 1.00 |
| Sharpe, gross, best-net half-life | 0.13 | 0.18 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.15 | -0.08 |
| best-net half-life | 60 | 60 |
| style R² | 0.02 | 0.06 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.27 | **0.30** | -0.04 | -0.00 | 0.01 |
| unsmoothed (h0) | 0.27 | 0.30 | -0.04 | -0.00 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.01 | 0.01 | -0.02 | -0.01 | 0.02 | -0.03 | -0.11 | 0.04 | -0.10 | 0.01 | 0.04 | 0.06 | 0.01 | 0.02 | -0.06 | 0.02 | -0.04 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.30 | 0.27 | -0.63% | 0.95% | 7.5% |
| 2 | -0.21 | 0.22 | -0.43% | 0.65% | 5.2% |
| 5 | -0.21 | 0.16 | -0.45% | 0.53% | 4.2% |
| 10 | -0.19 | 0.14 | -0.40% | 0.45% | 3.6% |
| 20 | -0.24 | 0.07 | -0.51% | 0.40% | 3.2% |
| 40 | -0.22 | 0.07 | -0.47% | 0.37% | 2.9% |
| 60 | -0.15 | 0.13 | -0.33% | 0.35% | 2.8% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.03 | 0.04 | 0.02 | -0.00 | -0.00 | -0.01 | 0.01 | 0.00 | 0.01 | -0.00 | -0.03 | -0.04 | -0.05 | -0.03 | -0.02 | 0.01 | 0.02 | 0.01 | 0.02 | 0.03 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.17 | 0.63 | -0.01 | 0.63 | -0.01 | 0.20 | -0.11 |
| 2013 | 0.53 | 1.36 | 0.68 | 1.36 | 0.68 | 0.53 | 0.21 |
| 2014 | -0.08 | 1.05 | 0.38 | 1.05 | 0.38 | -0.43 | -0.74 |
| 2015 | -0.06 | -0.24 | -0.87 | -0.24 | -0.87 | -1.01 | -1.32 |
| 2016 | 0.14 | 0.85 | 0.23 | 0.85 | 0.23 | 1.93 | 1.60 |
| 2017 | -0.17 | -1.55 | -2.10 | -1.55 | -2.10 | -1.00 | -1.26 |
| 2018 | 0.33 | 0.72 | 0.22 | 0.72 | 0.22 | 0.26 | -0.01 |
| 2019 | 0.27 | 0.64 | 0.10 | 0.64 | 0.10 | 0.70 | 0.45 |
| 2020 | -0.39 | 0.11 | -0.39 | 0.11 | -0.39 | 0.44 | 0.19 |
| 2021 | -0.45 | -0.53 | -1.02 | -0.53 | -1.02 | -0.28 | -0.53 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.27

- Top 1% of name-days: 40% of the gross P&L (11% of the absolute contributions); top 10 names: 60%.
- Returns clipped at ±30%: gross Sharpe 0.18 (return a year 0.34% against 0.56%).
- Against the market: long side 1.63% a year (Sharpe 0.59), short side -1.05% (Sharpe -0.37; positive = its names lagged the market); long share 283%. Raw: long 9.49%, short -8.92%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 48% | 0.27% | 0.19 | 0.33 |
| mid | 8% | 0.05% | 0.03 | 0.35 |
| high | 44% | 0.25% | 0.22 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| MNK@2013-07-01 | MNK | -0.143% | -25.4% | 1146 |
| AVII@2004-01-02 | SRPT | 0.137% | 24.4% | 2328 |
| ARRY@2004-01-02 |  | -0.127% | -22.5% | 1023 |
| EXAS@2004-01-02 | EXAS | 0.113% | 20.1% | 2511 |
| SGMS@2004-01-02 | SGMS | -0.110% | -19.6% | 2436 |
| MMSI@2004-01-02 | MMSI | 0.099% | 17.6% | 2495 |
| CPS@2013-10-17 | CPS | 0.098% | 17.4% | 1428 |
| LPSN@2004-01-02 | LPSN | 0.095% | 16.9% | 1861 |
| MRNA@2018-12-07 | MRNA | 0.089% | 15.9% | 519 |
| PRTA@2012-12-21 | PRTA | 0.089% | 15.8% | 1330 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00322 | 230.9% | -0.7437% | -13.3% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00166 | 295.4% | 0.4892% | 8.7% |  |
| 2015-12-10 | BLT@2004-01-02 | BLT | 0.00576 | 84.2% | 0.4850% | 8.6% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | -0.00279 | 168.1% | -0.4689% | -8.4% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.00349 | 130.4% | 0.4551% | 8.1% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | 0.00305 | 130.0% | 0.3965% | 7.1% |  |
| 2019-02-25 | ONCE@2015-01-30 | ONCE | 0.00326 | 120.1% | 0.3916% | 7.0% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | -0.00317 | 119.6% | -0.3797% | -6.8% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00174 | 199.7% | 0.3468% | 6.2% |  |
| 2018-02-14 | FOSL@2004-01-02 | FOSL | -0.00392 | 87.7% | -0.3437% | -6.1% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.04 | -0.18 | 0.22 |

## Trials

Trials in this window, every evaluation counted: **44,816**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
