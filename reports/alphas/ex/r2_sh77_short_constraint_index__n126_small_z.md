# r2_sh77_short_constraint_index__n126_small_z

SH77: a short-constraint index CI = mean of the available xz components (fd_42(0.05%) persistent fails; ln(fm_126 + 0.001%) fails level; 1(frun_42 >= 5) rebuilt threshold status; max(-M_21(a), 0) * 1(fd_42 > 0) shorting fell while fails present; a young-stock flag (< 252 sessions since the first bar); from 2018 ln(sir + 0.001)); raw = -CI; SEC fails files and FINRA short interest used from their known session; fd_126 in components 1 and 4, the less liquid half only (gated), z transform.

Family SH, catalogue idea SH77; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.83** |
| Sharpe, gross, unsmoothed | 0.83 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.87 / 0.87 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.85 / 0.85 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -51% / 14% / -12% |
| rank IC (1 session ahead), mean | 0.0019 |
| IC information ratio, annualised | 0.56 |
| IC t-stat (Newey-West, 10 lags) | 1.80 |
| years with positive IC | 70% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0029 / 2.64 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.50 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.77 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.56 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.38 |
| Sharpe, net, traded one session later | 0.54 |
| Sharpe, net of the cost model ($100M) | 0.17 |
| annual return, net of 5 bps | 1.65% |
| daily turnover | 3.0% |
| cost-model cost a year | 1.52% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.17% / 1.10% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.82.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.83 | 0.56 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.83 | 0.56 |
| residual Sharpe after momentum and reversal | 0.87 | 0.69 |
| Sharpe, gross, returns clipped at ±30% | 0.85 | 0.63 |
| rank IC x 100 | 0.19 | 0.37 |
| IC t-stat | 1.80 | 3.16 |
| P&L t-stat, gross, unsmoothed | 2.50 | 1.63 |
| Sharpe, gross, best-net half-life | 0.77 | 0.55 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.56 | 0.43 |
| best-net half-life | 60 | 60 |
| style R² | 0.48 | 0.69 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.83 | **0.87** | -0.08 | 0.02 | 0.01 |
| unsmoothed (h0) | 0.83 | 0.87 | -0.08 | 0.02 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.08 | -0.00 | -0.38 | -0.05 | 0.17 | -0.57 | -0.08 | -0.02 | -0.04 | 0.14 | 0.13 | 0.18 | 0.30 | 0.12 | -0.23 | 0.48 | 0.64 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.38 | 0.83 | 1.14% | 1.10% | 8.7% |
| 2 | 0.45 | 0.77 | 1.35% | 0.71% | 5.7% |
| 5 | 0.48 | 0.75 | 1.43% | 0.58% | 4.6% |
| 10 | 0.51 | 0.75 | 1.52% | 0.49% | 3.9% |
| 20 | 0.54 | 0.76 | 1.60% | 0.42% | 3.3% |
| 40 | 0.55 | 0.77 | 1.64% | 0.38% | 3.0% |
| 60 | 0.56 | 0.77 | 1.65% | 0.37% | 3.0% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.19 | 0.16 | 0.15 | 0.15 | 0.14 | 0.13 | 0.13 | 0.14 | 0.14 | 0.14 | 0.13 | 0.13 | 0.12 | 0.11 | 0.13 | 0.14 | 0.13 | 0.13 | 0.13 | 0.13 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.58 | 2.60 | 1.96 | 2.60 | 1.96 | 3.07 | 2.79 |
| 2013 | 0.42 | 0.37 | -0.35 | 0.37 | -0.35 | 0.56 | 0.30 |
| 2014 | -0.10 | 1.56 | 0.93 | 1.56 | 0.93 | 1.63 | 1.37 |
| 2015 | 0.05 | 0.77 | 0.27 | 0.77 | 0.27 | 1.62 | 1.37 |
| 2016 | 1.07 | 3.33 | 2.81 | 3.33 | 2.81 | 2.70 | 2.47 |
| 2017 | -0.09 | 0.06 | -0.44 | 0.06 | -0.44 | -0.20 | -0.43 |
| 2018 | 0.07 | 0.65 | 0.18 | 0.65 | 0.18 | 0.31 | 0.05 |
| 2019 | 0.09 | 1.60 | 1.08 | 1.60 | 1.08 | 0.75 | 0.47 |
| 2020 | -0.60 | -1.56 | -1.86 | -1.56 | -1.86 | -1.71 | -1.87 |
| 2021 | 0.41 | 1.29 | 0.99 | 1.29 | 0.99 | 1.34 | 1.19 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.83

- Top 1% of name-days: -51% of the gross P&L (14% of the absolute contributions); top 10 names: -12%.
- Returns clipped at ±30%: gross Sharpe 0.85 (return a year 2.46% against 2.49%).
- Against the market: long side 1.30% a year (Sharpe 0.52), short side 1.18% (Sharpe 0.46; positive = its names lagged the market); long share 52%. Raw: long 9.17%, short -6.68%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 161% | 4.02% | 1.07 | 0.66 |
| mid | -62% | -1.54% | -0.53 | 0.34 |
| high | 0% | 0.01% | 0.28 | 0.00 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| STRP@2013-08-01 |  | -0.105% | -4.2% | 495 |
| PRTA@2012-12-21 | PRTA | 0.082% | 3.3% | 1907 |
| ALLK@2018-07-19 | ALLK | -0.078% | -3.1% | 485 |
| MGNX@2013-10-10 | MGNX | 0.077% | 3.1% | 1658 |
| EBIX@2004-01-02 | EBIX | -0.074% | -3.0% | 2490 |
| ZGNX@2010-11-23 | ZGNX | 0.072% | 2.9% | 1335 |
| VPRT@2005-09-30 | CMPR | -0.072% | -2.9% | 2165 |
| ITCI@2014-01-31 | ITCI | -0.070% | -2.8% | 1410 |
| PTC@2004-01-02 | PAR | -0.069% | -2.8% | 441 |
| RUN@2015-08-05 | RUN | -0.067% | -2.7% | 795 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00330 | 171.6% | -0.5668% | -2.3% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00198 | 230.9% | 0.4575% | 1.8% |  |
| 2014-01-09 | ICPT@2012-10-11 | ICPT | 0.00159 | 281.1% | 0.4481% | 1.8% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | -0.00253 | 168.1% | -0.4259% | -1.7% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | -0.00249 | 151.2% | -0.3772% | -1.5% |  |
| 2015-09-16 | ITCI@2014-01-31 | ITCI | -0.00407 | 86.9% | -0.3533% | -1.4% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | 0.00203 | 172.2% | 0.3499% | 1.4% |  |
| 2013-09-25 | MAKO@2008-02-14 | MAKO | -0.00419 | 82.2% | -0.3447% | -1.4% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | 0.00227 | 146.0% | 0.3317% | 1.3% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | -0.00187 | 170.8% | -0.3199% | -1.3% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.47 | 0.29 | 0.06 |

## Trials

Trials in this window, every evaluation counted: **76,792**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
