# r2_sh77_short_constraint_index__fails_small_z

SH77: a short-constraint index CI = mean of the available xz components (fd_42(0.05%) persistent fails; ln(fm_126 + 0.001%) fails level; 1(frun_42 >= 5) rebuilt threshold status; max(-M_21(a), 0) * 1(fd_42 > 0) shorting fell while fails present; a young-stock flag (< 252 sessions since the first bar); from 2018 ln(sir + 0.001)); raw = -CI; SEC fails files and FINRA short interest used from their known session; fails only (components 1-3), the less liquid half only (gated), z transform.

Family SH, catalogue idea SH77; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.88** |
| Sharpe, gross, unsmoothed | 0.88 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.89 / 0.89 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.95 / 0.95 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -45% / 16% / -13% |
| rank IC (1 session ahead), mean | 0.0010 |
| IC information ratio, annualised | 0.30 |
| IC t-stat (Newey-West, 10 lags) | 0.97 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0017 / 1.63 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.60 |
| best-net smoothing half-life (sessions) | 20 |
| Sharpe, gross, best-net half-life | 0.88 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.66 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.56 |
| Sharpe, net, traded one session later | 0.66 |
| Sharpe, net of the cost model ($100M) | 0.25 |
| annual return, net of 5 bps | 2.03% |
| daily turnover | 3.2% |
| cost-model cost a year | 1.67% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.00% / 1.67% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.83.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.88 | 0.60 |
| best-gross half-life | 0 | 20 |
| Sharpe, gross, unsmoothed | 0.88 | 0.58 |
| residual Sharpe after momentum and reversal | 0.89 | 0.71 |
| Sharpe, gross, returns clipped at ±30% | 0.95 | 0.69 |
| rank IC x 100 | 0.10 | 0.29 |
| IC t-stat | 0.97 | 2.63 |
| P&L t-stat, gross, unsmoothed | 2.60 | 1.66 |
| Sharpe, gross, best-net half-life | 0.88 | 0.60 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.66 | 0.47 |
| best-net half-life | 20 | 20 |
| style R² | 0.46 | 0.65 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.88 | **0.89** | -0.07 | 0.04 | 0.01 |
| unsmoothed (h0) | 0.88 | 0.89 | -0.07 | 0.04 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.08 | 0.00 | -0.39 | -0.04 | 0.18 | -0.55 | -0.10 | -0.02 | -0.04 | 0.15 | 0.12 | 0.19 | 0.30 | 0.14 | -0.23 | 0.46 | 0.72 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.56 | 0.88 | 1.75% | 0.77% | 6.1% |
| 2 | 0.58 | 0.85 | 1.82% | 0.58% | 4.6% |
| 5 | 0.61 | 0.85 | 1.91% | 0.50% | 3.9% |
| 10 | 0.65 | 0.87 | 2.00% | 0.44% | 3.5% |
| 20 | 0.66 | 0.88 | 2.03% | 0.40% | 3.2% |
| 40 | 0.63 | 0.84 | 1.92% | 0.38% | 3.0% |
| 60 | 0.60 | 0.81 | 1.83% | 0.37% | 2.9% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.10 | 0.09 | 0.09 | 0.08 | 0.07 | 0.08 | 0.07 | 0.09 | 0.10 | 0.10 | 0.09 | 0.09 | 0.08 | 0.07 | 0.08 | 0.09 | 0.09 | 0.09 | 0.09 | 0.08 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=20).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.45 | 3.13 | 2.74 | 3.13 | 2.74 | 2.97 | 2.72 |
| 2013 | 0.24 | 0.46 | 0.06 | 0.46 | 0.06 | 0.38 | 0.13 |
| 2014 | -0.14 | 2.06 | 1.65 | 2.06 | 1.65 | 1.75 | 1.49 |
| 2015 | -0.01 | 1.04 | 0.68 | 1.04 | 0.68 | 1.40 | 1.16 |
| 2016 | 0.91 | 2.80 | 2.46 | 2.80 | 2.46 | 2.90 | 2.67 |
| 2017 | -0.16 | 0.22 | -0.12 | 0.22 | -0.12 | -0.07 | -0.30 |
| 2018 | 0.09 | 0.53 | 0.14 | 0.53 | 0.14 | 0.65 | 0.40 |
| 2019 | -0.06 | 0.97 | 0.58 | 0.97 | 0.58 | 0.88 | 0.62 |
| 2020 | -0.67 | -1.55 | -1.80 | -1.55 | -1.80 | -1.55 | -1.72 |
| 2021 | 0.35 | 1.18 | 0.94 | 1.18 | 0.94 | 1.29 | 1.13 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.88

- Top 1% of name-days: -45% of the gross P&L (16% of the absolute contributions); top 10 names: -13%.
- Returns clipped at ±30%: gross Sharpe 0.95 (return a year 2.87% against 2.78%).
- Against the market: long side 1.08% a year (Sharpe 0.43), short side 1.68% (Sharpe 0.58; positive = its names lagged the market); long share 39%. Raw: long 8.96%, short -6.18%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 137% | 3.80% | 1.03 | 0.66 |
| mid | -38% | -1.04% | -0.37 | 0.34 |
| high | 1% | 0.02% | 0.43 | 0.00 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| STRP@2013-08-01 |  | -0.116% | -4.2% | 495 |
| MGNX@2013-10-10 | MGNX | 0.086% | 3.1% | 1658 |
| USNA@2004-01-02 | USNA | -0.085% | -3.1% | 2517 |
| ALLK@2018-07-19 | ALLK | -0.083% | -3.0% | 485 |
| PTC@2004-01-02 | PAR | -0.080% | -2.9% | 441 |
| SPWRA@2008-09-30 | SPWR | -0.079% | -2.8% | 819 |
| PRTA@2012-12-21 | PRTA | 0.079% | 2.8% | 1907 |
| ITCI@2014-01-31 | ITCI | -0.075% | -2.7% | 1410 |
| PLT@2004-01-02 | POLY | -0.074% | -2.7% | 2470 |
| KERX@2004-01-02 | KERX | 0.074% | 2.7% | 695 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00367 | 171.6% | -0.6293% | -2.3% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | -0.00330 | 168.1% | -0.5553% | -2.0% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | -0.00345 | 151.2% | -0.5214% | -1.9% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00225 | 230.9% | 0.5185% | 1.9% |  |
| 2019-08-05 | ALLK@2018-07-19 | ALLK | -0.00432 | 110.5% | -0.4775% | -1.7% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | 0.00301 | 146.0% | 0.4395% | 1.6% |  |
| 2014-01-09 | ICPT@2012-10-11 | ICPT | 0.00154 | 281.1% | 0.4328% | 1.6% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00211 | 193.5% | -0.4076% | -1.5% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | -0.00306 | 130.0% | -0.3974% | -1.4% |  |
| 2013-09-25 | MAKO@2008-02-14 | MAKO | -0.00468 | 82.2% | -0.3846% | -1.4% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.31 | 0.25 | 0.19 |

## Trials

Trials in this window, every evaluation counted: **76,652**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
