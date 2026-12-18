# r2_fl78_lockup_predrift__fo90_post5

FL78 follow-on lock-up, after the date (adapted to members; post hoc): -1 on X' and the 4 sessions after it, X' = the offering's known date + 90 calendar days, for equity offerings (424B7 resale, 424B4, 424B5; a 424B5 only with dollar volume on its known session or the next >= 2 x its median of the 58 sessions ending 6 before), first per security in 5 sessions; others 0, sessions with no live name NaN.

Family FL, catalogue idea FL78; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.57** |
| Sharpe, gross, unsmoothed | 0.57 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.65 / 0.65 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.61 / 0.61 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 43% / 55% / 5% |
| rank IC (1 session ahead), mean | -0.0045 |
| IC information ratio, annualised | -0.61 |
| IC t-stat (Newey-West, 10 lags) | -2.09 |
| years with positive IC | 10% |
| share of names scored exactly 0 (sparse above 50%) | 100% |
| event IC (scored names only), mean / t-stat | -0.0293 / -1.58 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.89 |
| best-net smoothing half-life (sessions) | 2 |
| Sharpe, gross, best-net half-life | 0.51 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.07 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.21 |
| Sharpe, net, traded one session later | -0.14 |
| Sharpe, net of the cost model ($100M) | -2.72 |
| annual return, net of 5 bps | -0.45% |
| daily turnover | 26.7% |
| cost-model cost a year | 20.36% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -0.88% / 4.05% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 95% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.96.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.57 | 0.61 |
| best-gross half-life | 0 | 2 |
| Sharpe, gross, unsmoothed | 0.57 | 0.55 |
| residual Sharpe after momentum and reversal | 0.65 | 0.76 |
| Sharpe, gross, returns clipped at ±30% | 0.61 | 0.60 |
| rank IC x 100 | -0.45 | -0.30 |
| IC t-stat | -2.09 | -1.53 |
| P&L t-stat, gross, unsmoothed | 1.89 | 1.88 |
| Sharpe, gross, best-net half-life | 0.51 | 0.61 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.07 | 0.16 |
| best-net half-life | 2 | 2 |
| style R² | 0.08 | 0.16 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.57 | **0.65** | -0.27 | -0.04 | 0.02 |
| unsmoothed (h0) | 0.57 | 0.65 | -0.27 | -0.04 | 0.02 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.02 | -0.01 | -0.14 | 0.04 | -0.04 | -0.10 | -0.23 | 0.06 | -0.08 | -0.01 | 0.09 | 0.11 | 0.14 | 0.10 | -0.08 | 0.08 | 0.02 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.21 | 0.57 | -1.67% | 6.01% | 47.7% |
| 2 | -0.07 | 0.51 | -0.45% | 3.37% | 26.7% |
| 5 | -0.22 | 0.23 | -1.11% | 2.04% | 16.2% |
| 10 | -0.34 | 0.02 | -1.48% | 1.31% | 10.4% |
| 20 | -0.34 | -0.05 | -1.32% | 0.88% | 6.9% |
| 40 | -0.27 | -0.02 | -0.97% | 0.65% | 5.2% |
| 60 | -0.22 | 0.02 | -0.78% | 0.59% | 4.7% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.45 | -0.49 | -0.76 | -0.60 | -0.54 | -0.57 | -0.71 | -0.45 | -0.44 | -0.20 | -0.19 | -0.20 | -0.20 | -0.17 | -0.38 | -0.54 | -0.28 | -0.26 | -0.45 | -0.32 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=2).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.62 | 0.76 | -0.09 | 0.76 | -0.09 | 0.17 | -0.44 |
| 2013 | -0.56 | 0.03 | -0.71 | 0.03 | -0.71 | -0.64 | -1.20 |
| 2014 | -0.22 | 1.31 | 0.36 | 1.31 | 0.36 | 0.81 | 0.10 |
| 2015 | -0.93 | 0.03 | -0.81 | 0.03 | -0.81 | -0.71 | -1.30 |
| 2016 | -0.43 | 0.22 | -0.60 | 0.22 | -0.60 | 1.36 | 0.79 |
| 2017 | -0.60 | 0.80 | -0.09 | 0.80 | -0.09 | -0.13 | -0.80 |
| 2018 | 0.61 | 1.76 | 0.84 | 1.76 | 0.84 | 1.51 | 0.86 |
| 2019 | -0.02 | 0.56 | -0.20 | 0.56 | -0.20 | 0.07 | -0.52 |
| 2020 | -0.12 | 0.05 | -0.61 | 0.05 | -0.61 | 0.79 | 0.35 |
| 2021 | -1.56 | 0.64 | 0.06 | 0.64 | 0.06 | 1.83 | 1.31 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.57

- Top 1% of name-days: 43% of the gross P&L (55% of the absolute contributions); top 10 names: 5%.
- Returns clipped at ±30%: gross Sharpe 0.61 (return a year 4.64% against 4.59%).
- Against the market: long side -0.96% a year (Sharpe -0.28), short side 5.55% (Sharpe 0.62; positive = its names lagged the market); long share -21%. Raw: long 6.57%, short -1.99%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 52% | 2.40% | 0.51 | 0.27 |
| mid | 55% | 2.52% | 0.49 | 0.35 |
| high | -7% | -0.34% | -0.07 | 0.34 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| BLUE@2013-06-19 | BLUE | 0.676% | 14.8% | 1778 |
| AVII@2004-01-02 | SRPT | 0.554% | 12.1% | 2220 |
| AXSM@2015-11-19 | AXSM | -0.522% | -11.4% | 669 |
| MVIS@2004-01-02 | MVIS | -0.436% | -9.5% | 225 |
| DISCA@2005-07-21 | DISCA | 0.425% | 9.3% | 2391 |
| VNDA@2006-04-12 | VNDA | -0.419% | -9.1% | 2002 |
| EPZM@2013-05-31 | EPZM | -0.409% | -8.9% | 1694 |
| CLNE@2007-05-25 | CLNE | 0.353% | 7.7% | 1084 |
| CARA@2014-01-31 | CARA | 0.351% | 7.7% | 1326 |
| D@2004-01-02 | D | -0.329% | -7.2% | 2391 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-03-31 | MVIS@2004-01-02 | MVIS | -0.13318 | 50.7% | -6.7508% | -14.7% |  |
| 2013-11-12 | VNDA@2006-04-12 | VNDA | -0.04990 | 95.9% | -4.7866% | -10.5% |  |
| 2019-01-04 | EPZM@2013-05-31 | EPZM | -0.10029 | 32.8% | -3.2871% | -7.2% |  |
| 2021-03-26 | DISCA@2005-07-21 | DISCA | -0.10050 | -27.4% | 2.7582% | 6.0% |  |
| 2013-10-29 | DAN@2008-02-01 | DAN | -0.17956 | -14.8% | 2.6648% | 5.8% |  |
| 2018-12-20 | GTHX@2017-05-17 | GTHX | -0.06175 | -42.6% | 2.6288% | 5.7% |  |
| 2013-10-08 | CLNE@2007-05-25 | CLNE | -0.20839 | -12.4% | 2.5828% | 5.6% |  |
| 2017-06-30 | CARA@2014-01-31 | CARA | -0.05973 | -39.7% | 2.3695% | 5.2% |  |
| 2020-03-23 | AXSM@2015-11-19 | AXSM | -0.12747 | 17.5% | -2.2284% | -4.9% |  |
| 2012-08-23 | ROSG@2007-02-27 | ROSG | -0.06361 | 34.5% | -2.1920% | -4.8% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.51 | -0.33 | -0.34 |

## Trials

Trials in this window, every evaluation counted: **69,554**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
