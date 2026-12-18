# r2_fl78_lockup_predrift__fo90_post21

FL78 follow-on lock-up, after the date (adapted to members; post hoc): -1 on X' and the 20 sessions after it, X' = the offering's known date + 90 calendar days, for equity offerings (424B7 resale, 424B4, 424B5; a 424B5 only with dollar volume on its known session or the next >= 2 x its median of the 58 sessions ending 6 before), first per security in 5 sessions; others 0, sessions with no live name NaN.

Family FL, catalogue idea FL78; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.23** |
| Sharpe, gross, unsmoothed | 0.23 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.45 / 0.45 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.21 / 0.21 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -285% / 49% / -14% |
| rank IC (1 session ahead), mean | -0.0049 |
| IC information ratio, annualised | -0.75 |
| IC t-stat (Newey-West, 10 lags) | -2.56 |
| years with positive IC | 30% |
| share of names scored exactly 0 (sparse above 50%) | 99% |
| event IC (scored names only), mean / t-stat | -0.0078 / -1.54 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.76 |
| best-net smoothing half-life (sessions) | 0 |
| Sharpe, gross, best-net half-life | 0.23 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.24 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.24 |
| Sharpe, net, traded one session later | -0.47 |
| Sharpe, net of the cost model ($100M) | -2.11 |
| annual return, net of 5 bps | -1.15% |
| daily turnover | 16.0% |
| cost-model cost a year | 11.04% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -0.40% / 1.48% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.94.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.23 | 0.30 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.23 | 0.30 |
| residual Sharpe after momentum and reversal | 0.45 | 0.51 |
| Sharpe, gross, returns clipped at ±30% | 0.21 | 0.30 |
| rank IC x 100 | -0.49 | -0.17 |
| IC t-stat | -2.56 | -1.05 |
| P&L t-stat, gross, unsmoothed | 0.76 | 0.95 |
| Sharpe, gross, best-net half-life | 0.23 | 0.30 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.24 | -0.06 |
| best-net half-life | 0 | 0 |
| style R² | 0.17 | 0.30 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.23 | **0.45** | -0.36 | -0.11 | 0.12 |
| unsmoothed (h0) | 0.23 | 0.45 | -0.36 | -0.11 | 0.12 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.02 | -0.01 | -0.19 | 0.06 | -0.04 | -0.14 | -0.32 | 0.10 | -0.13 | -0.03 | 0.13 | 0.19 | 0.22 | 0.17 | -0.12 | 0.17 | -0.11 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.24 | 0.23 | -1.15% | 2.02% | 16.0% |
| 2 | -0.47 | -0.13 | -2.16% | 1.32% | 10.5% |
| 5 | -0.63 | -0.32 | -2.68% | 1.04% | 8.3% |
| 10 | -0.68 | -0.40 | -2.66% | 0.82% | 6.5% |
| 20 | -0.58 | -0.33 | -2.08% | 0.63% | 5.0% |
| 40 | -0.42 | -0.20 | -1.43% | 0.50% | 4.0% |
| 60 | -0.34 | -0.13 | -1.15% | 0.46% | 3.6% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.49 | -0.49 | -0.52 | -0.45 | -0.43 | -0.46 | -0.45 | -0.46 | -0.49 | -0.47 | -0.51 | -0.48 | -0.53 | -0.57 | -0.53 | -0.63 | -0.60 | -0.60 | -0.57 | -0.55 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=0).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.81 | 0.59 | -0.01 | 0.59 | -0.01 | 0.59 | -0.01 |
| 2013 | -0.87 | -0.34 | -0.90 | -0.34 | -0.90 | -0.34 | -0.90 |
| 2014 | -1.27 | 0.13 | -0.37 | 0.13 | -0.37 | 0.13 | -0.37 |
| 2015 | -0.42 | -0.07 | -0.58 | -0.07 | -0.58 | -0.07 | -0.58 |
| 2016 | -0.43 | 1.69 | 1.15 | 1.69 | 1.15 | 1.69 | 1.15 |
| 2017 | -0.92 | -0.96 | -1.50 | -0.96 | -1.50 | -0.96 | -1.50 |
| 2018 | 0.31 | 0.01 | -0.51 | 0.01 | -0.51 | 0.01 | -0.51 |
| 2019 | 0.60 | -0.95 | -1.44 | -0.95 | -1.44 | -0.95 | -1.44 |
| 2020 | 0.36 | 0.78 | 0.49 | 0.78 | 0.49 | 0.78 | 0.49 |
| 2021 | -1.43 | 1.07 | 0.61 | 1.07 | 0.61 | 1.07 | 0.61 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.23

- Top 1% of name-days: -285% of the gross P&L (49% of the absolute contributions); top 10 names: -14%.
- Returns clipped at ±30%: gross Sharpe 0.21 (return a year 0.95% against 1.12%).
- Against the market: long side -0.40% a year (Sharpe -0.15), short side 1.48% (Sharpe 0.25; positive = its names lagged the market); long share -37%. Raw: long 7.46%, short -6.35%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 130% | 1.45% | 0.52 | 0.29 |
| mid | 53% | 0.59% | 0.18 | 0.37 |
| high | -83% | -0.93% | -0.37 | 0.34 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ITMN@2004-01-02 |  | -0.335% | -30.0% | 691 |
| NVAX@2004-01-02 | NVAX | -0.217% | -19.4% | 985 |
| STNG@2010-03-31 | STNG | 0.212% | 18.9% | 1512 |
| XON@2013-08-08 |  | 0.192% | 17.2% | 1343 |
| MCP@2010-07-29 | MCP | -0.188% | -16.9% | 524 |
| AVII@2004-01-02 | SRPT | 0.179% | 16.0% | 2328 |
| ADXS@2013-10-17 | ADXS | -0.173% | -15.5% | 653 |
| FOLD@2007-05-31 | FOLD | 0.172% | 15.4% | 1783 |
| AER@2006-11-21 | AER | 0.170% | 15.2% | 2517 |
| BHVN@2017-05-04 | BHVN | -0.167% | -14.9% | 925 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-02-25 | ITMN@2004-01-02 | ITMN | -0.01277 | 170.8% | -2.1808% | -19.5% |  |
| 2016-01-15 | AVII@2004-01-02 | SRPT | -0.02708 | -54.9% | 1.4855% | 13.3% |  |
| 2016-11-04 | MDCA@2004-01-02 | MDCA | -0.02462 | -59.5% | 1.4654% | 13.1% |  |
| 2013-11-12 | VNDA@2006-04-12 | VNDA | -0.01508 | 95.9% | -1.4471% | -13.0% |  |
| 2019-04-12 | BHVN@2017-05-04 | BHVN | -0.06824 | 20.0% | -1.3621% | -12.2% |  |
| 2016-07-29 | MDCA@2004-01-02 | MDCA | -0.03889 | -29.9% | 1.1608% | 10.4% |  |
| 2013-05-02 | AVEO@2010-03-12 | AVEO | -0.02218 | -49.6% | 1.1006% | 9.9% |  |
| 2018-01-17 | JUNO@2014-12-19 | JUNO | -0.02078 | 51.9% | -1.0779% | -9.7% |  |
| 2018-09-18 | VKTX@2015-04-29 | VKTX | -0.01173 | 87.3% | -1.0242% | -9.2% |  |
| 2012-10-26 | IMGN@2004-01-02 | IMGN | -0.05517 | -16.8% | 0.9249% | 8.3% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.34 | -0.43 | -0.56 |

## Trials

Trials in this window, every evaluation counted: **69,624**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
