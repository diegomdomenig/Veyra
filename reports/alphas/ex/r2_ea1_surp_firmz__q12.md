# r2_ea1_surp_firmz__q12

EA1 with the scale over the previous 12 surprises (variant e, at least 4); linear decay over 42 sessions.

Family EA, catalogue idea EA1; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.28** |
| Sharpe, gross, unsmoothed | 0.11 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.22 / 0.08 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.25 / 0.12 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -267% / 14% / -95% |
| rank IC (1 session ahead), mean | 0.0028 |
| IC information ratio, annualised | 1.61 |
| IC t-stat (Newey-West, 10 lags) | 4.31 |
| years with positive IC | 80% |
| share of names scored exactly 0 (sparse above 50%) | 8% |
| event IC (scored names only), mean / t-stat | 0.0040 / 4.00 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.32 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.28 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.10 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.10 |
| Sharpe, net, traded one session later | -0.05 |
| Sharpe, net of the cost model ($100M) | -0.57 |
| annual return, net of 5 bps | -0.16% |
| daily turnover | 2.9% |
| cost-model cost a year | 1.16% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.51% / -0.09% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 96% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.82.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.28 | 0.34 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | 0.11 | 0.15 |
| residual Sharpe after momentum and reversal | 0.22 | 0.51 |
| Sharpe, gross, returns clipped at ±30% | 0.25 | 0.37 |
| rank IC x 100 | 0.28 | 0.34 |
| IC t-stat | 4.31 | 4.26 |
| P&L t-stat, gross, unsmoothed | 0.32 | 0.42 |
| Sharpe, gross, best-net half-life | 0.28 | 0.34 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.10 | 0.08 |
| best-net half-life | 60 | 60 |
| style R² | 0.19 | 0.44 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.28 | **0.22** | 0.13 | -0.04 | 0.15 |
| unsmoothed (h0) | 0.11 | 0.08 | 0.09 | -0.03 | 0.06 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.08 | -0.16 | -0.15 | 0.03 | 0.00 | -0.09 | 0.31 | 0.08 | 0.06 | 0.16 | -0.17 | -0.15 | 0.03 | -0.06 | 0.09 | 0.19 | -0.28 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.15 | 0.11 | -1.91% | 1.86% | 14.7% |
| 2 | -1.15 | -0.17 | -1.71% | 1.22% | 9.7% |
| 5 | -0.96 | -0.18 | -1.33% | 0.84% | 6.7% |
| 10 | -0.71 | -0.10 | -0.98% | 0.60% | 4.8% |
| 20 | -0.46 | 0.03 | -0.67% | 0.47% | 3.7% |
| 40 | -0.22 | 0.19 | -0.34% | 0.39% | 3.1% |
| 60 | -0.10 | 0.28 | -0.16% | 0.36% | 2.9% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.28 | 0.25 | 0.25 | 0.21 | 0.21 | 0.22 | 0.24 | 0.24 | 0.24 | 0.24 | 0.27 | 0.25 | 0.24 | 0.22 | 0.22 | 0.22 | 0.19 | 0.19 | 0.18 | 0.17 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.24 | -1.36 | -1.62 | -0.91 | -1.42 | -1.36 | -1.62 |
| 2013 | 0.34 | 0.67 | 0.08 | 2.81 | 1.04 | 0.67 | 0.08 |
| 2014 | 0.21 | 0.88 | 0.35 | 0.33 | -1.52 | 0.88 | 0.35 |
| 2015 | 0.76 | 1.87 | 1.47 | 2.44 | 1.09 | 1.87 | 1.47 |
| 2016 | 0.11 | -1.64 | -2.04 | -0.69 | -2.28 | -1.64 | -2.04 |
| 2017 | 0.36 | 0.98 | 0.53 | 0.88 | -0.83 | 0.98 | 0.53 |
| 2018 | 0.33 | 0.78 | 0.34 | -0.51 | -2.07 | 0.78 | 0.34 |
| 2019 | -0.17 | -1.70 | -2.15 | -2.19 | -3.68 | -1.70 | -2.15 |
| 2020 | 0.06 | -0.26 | -0.61 | -1.72 | -2.83 | -0.26 | -0.61 |
| 2021 | 0.82 | 3.00 | 2.69 | 2.29 | 1.00 | 3.00 | 2.69 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.28

- Top 1% of name-days: -267% of the gross P&L (14% of the absolute contributions); top 10 names: -95%.
- Returns clipped at ±30%: gross Sharpe 0.25 (return a year 0.39% against 0.44%).
- Against the market: long side 0.51% a year (Sharpe 0.55), short side -0.09% (Sharpe -0.08; positive = its names lagged the market); long share 122%. Raw: long 8.18%, short -7.75%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 62% | 0.27% | 0.28 | 0.32 |
| mid | 68% | 0.30% | 0.30 | 0.32 |
| high | -31% | -0.13% | -0.14 | 0.31 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ADM@2004-01-02 | ADM | -0.114% | -26.3% | 2409 |
| PEGA@2004-01-02 | PEGA | -0.092% | -21.2% | 2409 |
| NAV@2004-01-02 |  | -0.075% | -17.1% | 2302 |
| STMP@2004-01-02 |  | 0.058% | 13.4% | 2332 |
| SGMS@2004-01-02 | SGMS | -0.058% | -13.2% | 2366 |
| MODI@2004-01-02 | MOD | 0.053% | 12.2% | 1966 |
| APOL@2004-01-02 |  | -0.053% | -12.1% | 1176 |
| TSLA@2010-06-29 | TSLA | -0.045% | -10.3% | 2374 |
| BF.B@2004-01-02 | BF.B | -0.044% | -10.1% | 2409 |
| OCZ@2010-04-23 | OCZ | -0.043% | -9.8% | 57 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-06-08 | NAV@2004-01-02 | NAV | -0.06568 | 17.6% | -1.1578% | -26.6% |  |
| 2012-07-06 | NAV@2004-01-02 | NAV | -0.04572 | -15.2% | 0.6940% | 16.0% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00285 | 199.7% | 0.5688% | 13.1% |  |
| 2012-06-07 | PEGA@2004-01-02 | PEGA | 0.13424 | -4.0% | -0.5409% | -12.4% |  |
| 2012-06-29 | NAV@2004-01-02 | NAV | -0.04903 | 11.0% | -0.5391% | -12.4% |  |
| 2012-06-21 | MIND@2004-01-02 | MIND | -0.08856 | -5.0% | 0.4465% | 10.3% |  |
| 2012-06-15 | MIND@2004-01-02 | MIND | -0.09056 | 4.6% | -0.4143% | -9.5% |  |
| 2012-06-19 | PEGA@2004-01-02 | PEGA | 0.06409 | 6.3% | 0.4027% | 9.3% |  |
| 2012-06-15 | NAV@2004-01-02 | NAV | -0.05210 | 7.6% | -0.3969% | -9.1% |  |
| 2012-06-14 | NAV@2004-01-02 | NAV | -0.05311 | 7.3% | -0.3892% | -9.0% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.11

- Top 1% of name-days: -326% of the gross P&L (15% of the absolute contributions); top 10 names: -119%.
- Returns clipped at ±30%: gross Sharpe 0.12 (return a year 0.18% against 0.19%).
- Against the market: long side 1.02% a year (Sharpe 0.69), short side -0.85% (Sharpe -0.53; positive = its names lagged the market); long share 598%. Raw: long 8.70%, short -8.51%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -142% | -0.26% | -0.27 | 0.32 |
| mid | 34% | 0.06% | 0.06 | 0.32 |
| high | 208% | 0.39% | 0.36 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| NAV@2004-01-02 |  | -0.160% | -86.2% | 1550 |
| AVII@2004-01-02 | SRPT | 0.090% | 48.3% | 1513 |
| PEGA@2004-01-02 | PEGA | -0.074% | -40.0% | 1490 |
| ADM@2004-01-02 | ADM | -0.072% | -38.5% | 1529 |
| AZZ@2004-01-02 | AZZ | -0.060% | -32.3% | 1434 |
| SIG@2004-11-16 | SIG | 0.057% | 30.7% | 1526 |
| MODI@2004-01-02 | MOD | 0.052% | 28.1% | 1169 |
| APOL@2004-01-02 |  | -0.052% | -28.1% | 748 |
| VRA@2010-10-21 | VRA | -0.052% | -27.8% | 1182 |
| WOR@2004-01-02 | WOR | 0.051% | 27.3% | 1470 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-06-08 | NAV@2004-01-02 | NAV | -0.09722 | 17.6% | -1.7137% | -92.2% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00511 | 199.7% | 1.0216% | 55.0% |  |
| 2012-07-06 | NAV@2004-01-02 | NAV | -0.03726 | -15.2% | 0.5655% | 30.4% |  |
| 2012-06-07 | PEGA@2004-01-02 | PEGA | 0.13424 | -4.0% | -0.5409% | -29.1% |  |
| 2012-06-29 | NAV@2004-01-02 | NAV | -0.03883 | 11.0% | -0.4269% | -23.0% |  |
| 2012-06-15 | NAV@2004-01-02 | NAV | -0.05344 | 7.6% | -0.4071% | -21.9% |  |
| 2012-06-14 | NAV@2004-01-02 | NAV | -0.05553 | 7.3% | -0.4069% | -21.9% |  |
| 2012-06-21 | MIND@2004-01-02 | MIND | -0.08051 | -5.0% | 0.4059% | 21.8% |  |
| 2012-06-15 | MIND@2004-01-02 | MIND | -0.08550 | 4.6% | -0.3912% | -21.1% |  |
| 2012-06-08 | MODI@2004-01-02 | MOD | 0.09722 | 3.8% | 0.3733% | 20.1% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.08 | 0.27 | 0.50 |

## Trials

Trials in this window, every evaluation counted: **12,658**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
