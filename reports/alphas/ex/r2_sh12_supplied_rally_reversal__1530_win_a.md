# r2_sh12_supplied_rally_reversal__1530_win_a

SH12: a rise that short sellers leaned against reverses; raw = -up * A, up = max(RR_w / (sigma_63 sqrt w), 0) with RR_w the industry-relative (leave-one-out SIC2) log return over w sessions, A = mean over the same w sessions of the abnormal FINRA short ratio a = Z_63(q*) (q* = logit SV/TV minus its daily median, against the stock's previous 63 sessions); 0 where RR_w <= 0; FINRA files and bars through t-1; 15:30: among the top fifth of z1530 only, score -a of d (not weighted by the size of the rise; gated).

Family SH, catalogue idea SH12; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **1.55** |
| Sharpe, gross, unsmoothed | 1.55 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 1.50 / 1.50 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 1.65 / 1.65 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 37% / 11% / -4% |
| rank IC (1 session ahead), mean | 0.0022 |
| IC information ratio, annualised | 1.61 |
| IC t-stat (Newey-West, 10 lags) | 4.81 |
| years with positive IC | 90% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0047 / 4.45 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 4.81 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.55 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.47 |
| Sharpe, net of 5 bps/side, best-gross half-life | -8.63 |
| Sharpe, net, traded one session later | -0.69 |
| Sharpe, net of the cost model ($100M) | -2.23 |
| annual return, net of 5 bps | -0.66% |
| daily turnover | 9.4% |
| cost-model cost a year | 3.66% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.39% / 0.38% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.94.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.55 | 1.56 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 1.55 | 1.56 |
| residual Sharpe after momentum and reversal | 1.50 | 1.52 |
| Sharpe, gross, returns clipped at ±30% | 1.65 | 1.64 |
| rank IC x 100 | 0.22 | 0.23 |
| IC t-stat | 4.81 | 4.77 |
| P&L t-stat, gross, unsmoothed | 4.81 | 4.90 |
| Sharpe, gross, best-net half-life | 0.55 | 0.50 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.47 | -0.40 |
| best-net half-life | 60 | 60 |
| style R² | 0.05 | 0.13 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 1.55 | **1.50** | 0.01 | 0.05 | 0.01 |
| unsmoothed (h0) | 1.55 | 1.50 | 0.01 | 0.05 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.08 | -0.11 | -0.02 | 0.04 | -0.01 | 0.01 | 0.08 | -0.10 | -0.02 | 0.14 | -0.01 | -0.01 | 0.01 | 0.00 | 0.01 | 0.05 | -0.64 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -8.63 | 1.55 | -19.41% | 22.66% | 179.9% |
| 2 | -4.83 | 0.97 | -6.45% | 7.50% | 59.5% |
| 5 | -2.93 | 0.63 | -3.47% | 3.96% | 31.5% |
| 10 | -1.85 | 0.55 | -2.14% | 2.52% | 20.0% |
| 20 | -1.18 | 0.50 | -1.39% | 1.73% | 13.7% |
| 40 | -0.68 | 0.54 | -0.87% | 1.31% | 10.4% |
| 60 | -0.47 | 0.55 | -0.66% | 1.18% | 9.4% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.22 | 0.03 | -0.06 | -0.07 | -0.05 | -0.08 | -0.01 | -0.03 | -0.06 | 0.04 | 0.02 | -0.04 | -0.04 | -0.01 | -0.03 | -0.00 | -0.06 | 0.04 | 0.09 | -0.01 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.42 | 3.25 | -8.95 | 3.25 | -8.95 | 1.40 | 0.12 |
| 2013 | 0.30 | 1.66 | -10.97 | 1.66 | -10.97 | -0.31 | -1.64 |
| 2014 | 0.52 | 3.52 | -7.80 | 3.52 | -7.80 | 1.92 | 0.89 |
| 2015 | 0.17 | 0.92 | -10.24 | 0.92 | -10.24 | 0.91 | -0.32 |
| 2016 | 0.10 | 1.79 | -8.86 | 1.79 | -8.86 | 0.81 | -0.45 |
| 2017 | 0.46 | 2.02 | -8.88 | 2.02 | -8.88 | -0.17 | -1.37 |
| 2018 | 0.08 | 0.87 | -10.14 | 0.87 | -10.14 | -1.51 | -2.68 |
| 2019 | 0.10 | 1.17 | -9.26 | 1.17 | -9.26 | 0.19 | -0.93 |
| 2020 | -0.01 | 1.09 | -5.87 | 1.09 | -5.87 | 0.97 | 0.10 |
| 2021 | 0.10 | 0.28 | -8.60 | 0.28 | -8.60 | 0.84 | 0.21 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 1.55

- Top 1% of name-days: 37% of the gross P&L (11% of the absolute contributions); top 10 names: -4%.
- Returns clipped at ±30%: gross Sharpe 1.65 (return a year 3.54% against 3.50%).
- Against the market: long side 1.37% a year (Sharpe 0.45), short side 2.12% (Sharpe 0.67; positive = its names lagged the market); long share 39%. Raw: long 9.26%, short -5.76%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 50% | 1.76% | 1.13 | 0.32 |
| mid | 32% | 1.12% | 0.75 | 0.34 |
| high | 18% | 0.61% | 0.54 | 0.35 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| STRP@2013-08-01 | STRP | -0.088% | -2.5% | 116 |
| ASPS@2009-08-10 | ASPS | -0.080% | -2.3% | 491 |
| AVII@2004-01-02 | SRPT | 0.077% | 2.2% | 417 |
| UNFI@2004-01-02 | UNFI | 0.073% | 2.1% | 492 |
| GME@2004-01-02 | GME | -0.070% | -2.0% | 406 |
| TLRY@2018-07-19 | TLRY | -0.065% | -1.9% | 103 |
| ESPR@2013-06-26 | ESPR | -0.064% | -1.8% | 345 |
| LCI@2004-01-02 | LCI | 0.061% | 1.7% | 316 |
| VPRT@2005-09-30 | CMPR | 0.060% | 1.7% | 497 |
| CWH@2016-10-07 | CWH | -0.059% | -1.7% | 239 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2017-04-10 | STRP@2013-08-01 | STRP | -0.00522 | 151.2% | -0.7897% | -2.3% |  |
| 2016-12-12 | OPHT@2013-09-25 | OPHT | -0.00534 | -86.4% | 0.4609% | 1.3% | yes |
| 2021-12-22 | ALLK@2018-07-19 | ALLK | 0.00503 | -89.9% | -0.4521% | -1.3% | yes |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | 0.00306 | 130.0% | 0.3979% | 1.1% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | -0.00232 | 168.1% | -0.3892% | -1.1% |  |
| 2021-07-20 | ARDX@2014-06-19 | ARDX | -0.00465 | -73.9% | 0.3435% | 1.0% |  |
| 2020-02-20 | STMP@2004-01-02 | STMP | -0.00505 | 65.5% | -0.3310% | -0.9% |  |
| 2016-06-01 | DWRE@2012-03-15 | DWRE | -0.00583 | 55.9% | -0.3256% | -0.9% |  |
| 2015-05-20 | AVII@2004-01-02 | SRPT | 0.00540 | 60.2% | 0.3251% | 0.9% |  |
| 2021-01-27 | GME@2004-01-02 | GME | -0.00237 | 134.8% | -0.3191% | -0.9% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.30 | 0.31 | 0.10 |

## Trials

Trials in this window, every evaluation counted: **35,464**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
