# r2_sh77_short_constraint_index__small_z

SH77: a short-constraint index CI = mean of the available xz components (fd_42(0.05%) persistent fails; ln(fm_126 + 0.001%) fails level; 1(frun_42 >= 5) rebuilt threshold status; max(-M_21(a), 0) * 1(fd_42 > 0) shorting fell while fails present; a young-stock flag (< 252 sessions since the first bar); from 2018 ln(sir + 0.001)); raw = -CI; SEC fails files and FINRA short interest used from their known session; the catalogue's index, the less liquid half only (gated), z transform.

Family SH, catalogue idea SH77; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=40)** | **0.81** |
| Sharpe, gross, unsmoothed | 0.75 |
| Sharpe, gross, after momentum and reversal (h=40 / h0) | 0.87 / 0.76 |
| Sharpe, gross, returns clipped at ±30% (h=40 / h0) | 0.85 / 0.79 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -32% / 17% / -13% |
| rank IC (1 session ahead), mean | 0.0010 |
| IC information ratio, annualised | 0.28 |
| IC t-stat (Newey-West, 10 lags) | 0.90 |
| years with positive IC | 70% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0016 / 1.49 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.21 |
| best-net smoothing half-life (sessions) | 40 |
| Sharpe, gross, best-net half-life | 0.81 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.60 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.60 |
| Sharpe, net, traded one session later | 0.60 |
| Sharpe, net of the cost model ($100M) | 0.20 |
| annual return, net of 5 bps | 1.81% |
| daily turnover | 3.1% |
| cost-model cost a year | 1.58% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.20% / 1.24% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.81.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.81 | 0.57 |
| best-gross half-life | 40 | 40 |
| Sharpe, gross, unsmoothed | 0.75 | 0.51 |
| residual Sharpe after momentum and reversal | 0.87 | 0.70 |
| Sharpe, gross, returns clipped at ±30% | 0.85 | 0.66 |
| rank IC x 100 | 0.10 | 0.31 |
| IC t-stat | 0.90 | 2.67 |
| P&L t-stat, gross, unsmoothed | 2.21 | 1.48 |
| Sharpe, gross, best-net half-life | 0.81 | 0.57 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.60 | 0.45 |
| best-net half-life | 40 | 60 |
| style R² | 0.48 | 0.68 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=40) | 0.81 | **0.87** | -0.07 | -0.01 | 0.01 |
| unsmoothed (h0) | 0.75 | 0.76 | -0.07 | 0.04 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.09 | 0.01 | -0.38 | -0.05 | 0.17 | -0.57 | -0.09 | -0.03 | -0.04 | 0.13 | 0.13 | 0.19 | 0.29 | 0.13 | -0.24 | 0.48 | 0.68 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.32 | 0.75 | 0.97% | 1.08% | 8.5% |
| 2 | 0.38 | 0.70 | 1.16% | 0.72% | 5.7% |
| 5 | 0.44 | 0.71 | 1.34% | 0.58% | 4.6% |
| 10 | 0.51 | 0.75 | 1.55% | 0.49% | 3.9% |
| 20 | 0.58 | 0.80 | 1.75% | 0.42% | 3.4% |
| 40 | 0.60 | 0.81 | 1.81% | 0.39% | 3.1% |
| 60 | 0.60 | 0.80 | 1.79% | 0.38% | 3.0% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.10 | 0.08 | 0.07 | 0.05 | 0.04 | 0.06 | 0.06 | 0.06 | 0.08 | 0.09 | 0.11 | 0.09 | 0.07 | 0.08 | 0.07 | 0.07 | 0.07 | 0.06 | 0.08 | 0.08 |

## By year

Sharpe gross / net at the best-gross half-life (h=40), unsmoothed (h0) and at the best-net half-life (h=40).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.41 | 2.88 | 2.63 | 2.80 | 2.20 | 2.88 | 2.63 |
| 2013 | 0.34 | 0.49 | 0.23 | 0.15 | -0.47 | 0.49 | 0.23 |
| 2014 | -0.19 | 1.71 | 1.45 | 1.90 | 1.30 | 1.71 | 1.45 |
| 2015 | 0.03 | 1.57 | 1.32 | 0.94 | 0.43 | 1.57 | 1.32 |
| 2016 | 0.97 | 2.84 | 2.61 | 2.97 | 2.48 | 2.84 | 2.61 |
| 2017 | -0.16 | -0.12 | -0.35 | -0.11 | -0.56 | -0.12 | -0.35 |
| 2018 | 0.08 | 0.33 | 0.08 | 0.76 | 0.28 | 0.33 | 0.08 |
| 2019 | 0.00 | 1.34 | 1.06 | 1.79 | 1.28 | 1.34 | 1.06 |
| 2020 | -0.76 | -1.80 | -1.96 | -1.94 | -2.23 | -1.80 | -1.96 |
| 2021 | 0.25 | 1.26 | 1.12 | 0.97 | 0.68 | 1.26 | 1.12 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=40), gross Sharpe 0.81

- Top 1% of name-days: -32% of the gross P&L (17% of the absolute contributions); top 10 names: -13%.
- Returns clipped at ±30%: gross Sharpe 0.85 (return a year 2.47% against 2.45%).
- Against the market: long side 1.20% a year (Sharpe 0.51), short side 1.24% (Sharpe 0.48; positive = its names lagged the market); long share 49%. Raw: long 9.07%, short -6.62%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 158% | 3.86% | 1.03 | 0.65 |
| mid | -59% | -1.44% | -0.49 | 0.34 |
| high | 1% | 0.03% | 0.18 | 0.01 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| STRP@2013-08-01 |  | -0.109% | -4.5% | 564 |
| PRTA@2012-12-21 | PRTA | 0.107% | 4.4% | 1910 |
| USNA@2004-01-02 | USNA | -0.079% | -3.2% | 2517 |
| TRUP@2014-07-18 | TRUP | -0.078% | -3.2% | 945 |
| PTC@2004-01-02 | PAR | -0.075% | -3.1% | 441 |
| SEDG@2015-03-26 | SEDG | -0.073% | -3.0% | 1424 |
| EBIX@2004-01-02 | EBIX | -0.067% | -2.7% | 2517 |
| ITCI@2014-01-31 | ITCI | -0.066% | -2.7% | 1594 |
| KERX@2004-01-02 | KERX | 0.064% | 2.6% | 926 |
| ESPR@2013-06-26 | ESPR | 0.064% | 2.6% | 1761 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00319 | 171.6% | -0.5482% | -2.2% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | -0.00281 | 168.1% | -0.4717% | -1.9% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | -0.00299 | 151.2% | -0.4528% | -1.9% |  |
| 2014-01-09 | ICPT@2012-10-11 | ICPT | 0.00157 | 281.1% | 0.4424% | 1.8% |  |
| 2015-09-16 | ITCI@2014-01-31 | ITCI | -0.00421 | 86.9% | -0.3661% | -1.5% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00156 | 230.9% | 0.3597% | 1.5% |  |
| 2013-07-15 | LEAP@2005-06-29 | LEAP | -0.00314 | 112.4% | -0.3533% | -1.4% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | -0.00253 | 130.0% | -0.3295% | -1.3% |  |
| 2013-09-25 | MAKO@2008-02-14 | MAKO | -0.00371 | 82.2% | -0.3049% | -1.2% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | 0.00169 | 172.2% | 0.2919% | 1.2% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.75

- Top 1% of name-days: -72% of the gross P&L (15% of the absolute contributions); top 10 names: -23%.
- Returns clipped at ±30%: gross Sharpe 0.79 (return a year 2.33% against 2.30%).
- Against the market: long side 1.08% a year (Sharpe 0.43), short side 1.20% (Sharpe 0.44; positive = its names lagged the market); long share 47%. Raw: long 8.96%, short -6.66%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 173% | 3.97% | 1.02 | 0.66 |
| mid | -73% | -1.69% | -0.55 | 0.34 |
| high | 1% | 0.01% | 0.34 | 0.00 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| STRP@2013-08-01 |  | -0.119% | -5.2% | 495 |
| ITCI@2014-01-31 | ITCI | -0.088% | -3.8% | 1410 |
| GHQ@2008-03-20 | IRDM | -0.084% | -3.6% | 2458 |
| EBIX@2004-01-02 | EBIX | -0.082% | -3.6% | 2517 |
| MXWL@2004-01-02 | MXWL | 0.080% | 3.5% | 811 |
| ALLK@2018-07-19 | ALLK | -0.080% | -3.5% | 485 |
| PTC@2004-01-02 | PAR | -0.077% | -3.4% | 441 |
| USNA@2004-01-02 | USNA | -0.072% | -3.1% | 2517 |
| SPWRA@2008-09-30 | SPWR | -0.071% | -3.1% | 819 |
| GTT@2013-06-17 | GTT | 0.070% | 3.0% | 818 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00302 | 171.6% | -0.5174% | -2.3% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | -0.00329 | 151.2% | -0.4977% | -2.2% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | -0.00291 | 168.1% | -0.4894% | -2.1% |  |
| 2014-01-09 | ICPT@2012-10-11 | ICPT | 0.00150 | 281.1% | 0.4220% | 1.8% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00181 | 230.9% | 0.4180% | 1.8% |  |
| 2013-09-25 | MAKO@2008-02-14 | MAKO | -0.00463 | 82.2% | -0.3801% | -1.7% |  |
| 2015-09-16 | ITCI@2014-01-31 | ITCI | -0.00419 | 86.9% | -0.3641% | -1.6% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | -0.00268 | 130.0% | -0.3488% | -1.5% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | 0.00233 | 146.0% | 0.3402% | 1.5% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | 0.00182 | 172.2% | 0.3141% | 1.4% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.35 | 0.21 | 0.08 |

## Trials

Trials in this window, every evaluation counted: **76,526**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
