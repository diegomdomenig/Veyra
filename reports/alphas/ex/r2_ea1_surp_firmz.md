# r2_ea1_surp_firmz

EA1: consensus EPS surprise over the close before the release, scaled by the std of the firm's previous 8 surprises (at least 4; else the median scale of the trailing 252 sessions), clipped at +-6, from the release's known session; linear decay over 42 sessions.

Family EA, catalogue idea EA1; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.33** |
| Sharpe, gross, unsmoothed | 0.12 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.26 / 0.07 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.31 / 0.13 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -236% / 14% / -80% |
| rank IC (1 session ahead), mean | 0.0029 |
| IC information ratio, annualised | 1.67 |
| IC t-stat (Newey-West, 10 lags) | 4.50 |
| years with positive IC | 80% |
| share of names scored exactly 0 (sparse above 50%) | 8% |
| event IC (scored names only), mean / t-stat | 0.0042 / 4.18 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.34 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.33 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.06 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.06 |
| Sharpe, net, traded one session later | -0.00 |
| Sharpe, net of the cost model ($100M) | -0.52 |
| annual return, net of 5 bps | -0.09% |
| daily turnover | 2.9% |
| cost-model cost a year | 1.16% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.52% / -0.02% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 96% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.82.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.33 | 0.37 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | 0.12 | 0.15 |
| residual Sharpe after momentum and reversal | 0.26 | 0.53 |
| Sharpe, gross, returns clipped at ±30% | 0.31 | 0.40 |
| rank IC x 100 | 0.29 | 0.35 |
| IC t-stat | 4.50 | 4.51 |
| P&L t-stat, gross, unsmoothed | 0.34 | 0.42 |
| Sharpe, gross, best-net half-life | 0.33 | 0.37 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.06 | 0.11 |
| best-net half-life | 60 | 60 |
| style R² | 0.20 | 0.43 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.33 | **0.26** | 0.14 | -0.03 | 0.17 |
| unsmoothed (h0) | 0.12 | 0.07 | 0.10 | -0.03 | 0.07 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.08 | -0.16 | -0.14 | 0.04 | 0.00 | -0.08 | 0.34 | 0.07 | 0.11 | 0.16 | -0.20 | -0.16 | 0.01 | -0.07 | 0.11 | 0.20 | -0.26 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.15 | 0.12 | -1.90% | 1.86% | 14.7% |
| 2 | -1.15 | -0.17 | -1.71% | 1.22% | 9.7% |
| 5 | -0.95 | -0.17 | -1.31% | 0.84% | 6.7% |
| 10 | -0.69 | -0.08 | -0.95% | 0.60% | 4.8% |
| 20 | -0.44 | 0.05 | -0.63% | 0.47% | 3.7% |
| 40 | -0.18 | 0.23 | -0.28% | 0.39% | 3.1% |
| 60 | -0.06 | 0.33 | -0.09% | 0.36% | 2.9% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.29 | 0.26 | 0.27 | 0.24 | 0.23 | 0.24 | 0.25 | 0.25 | 0.24 | 0.25 | 0.27 | 0.26 | 0.24 | 0.22 | 0.22 | 0.22 | 0.19 | 0.18 | 0.19 | 0.18 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.24 | -1.36 | -1.62 | -0.91 | -1.42 | -1.36 | -1.62 |
| 2013 | 0.34 | 0.67 | 0.08 | 2.81 | 1.04 | 0.67 | 0.08 |
| 2014 | 0.21 | 0.90 | 0.37 | 0.39 | -1.45 | 0.90 | 0.37 |
| 2015 | 0.69 | 1.82 | 1.42 | 2.36 | 1.03 | 1.82 | 1.42 |
| 2016 | 0.14 | -1.58 | -1.97 | -0.79 | -2.36 | -1.58 | -1.97 |
| 2017 | 0.46 | 1.08 | 0.66 | 1.09 | -0.60 | 1.08 | 0.66 |
| 2018 | 0.31 | 1.01 | 0.57 | -0.33 | -1.91 | 1.01 | 0.57 |
| 2019 | -0.17 | -1.61 | -2.06 | -2.17 | -3.63 | -1.61 | -2.06 |
| 2020 | 0.10 | -0.13 | -0.48 | -1.77 | -2.88 | -0.13 | -0.48 |
| 2021 | 0.85 | 3.05 | 2.73 | 2.25 | 0.93 | 3.05 | 2.73 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.33

- Top 1% of name-days: -236% of the gross P&L (14% of the absolute contributions); top 10 names: -80%.
- Returns clipped at ±30%: gross Sharpe 0.31 (return a year 0.48% against 0.51%).
- Against the market: long side 0.52% a year (Sharpe 0.56), short side -0.02% (Sharpe -0.02; positive = its names lagged the market); long share 105%. Raw: long 8.19%, short -7.68%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 64% | 0.33% | 0.34 | 0.33 |
| mid | 61% | 0.31% | 0.32 | 0.32 |
| high | -25% | -0.13% | -0.13 | 0.31 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ADM@2004-01-02 | ADM | -0.115% | -22.6% | 2409 |
| PEGA@2004-01-02 | PEGA | -0.093% | -18.2% | 2409 |
| NAV@2004-01-02 |  | -0.076% | -14.8% | 2302 |
| STMP@2004-01-02 |  | 0.061% | 12.0% | 2332 |
| SGMS@2004-01-02 | SGMS | -0.057% | -11.2% | 2366 |
| MODI@2004-01-02 | MOD | 0.054% | 10.5% | 1966 |
| APOL@2004-01-02 |  | -0.053% | -10.3% | 1176 |
| TSLA@2010-06-29 | TSLA | -0.045% | -8.8% | 2374 |
| BF.B@2004-01-02 | BF.B | -0.044% | -8.7% | 2409 |
| OCZ@2010-04-23 | OCZ | -0.043% | -8.3% | 57 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-06-08 | NAV@2004-01-02 | NAV | -0.06568 | 17.6% | -1.1578% | -22.7% |  |
| 2012-07-06 | NAV@2004-01-02 | NAV | -0.04572 | -15.2% | 0.6940% | 13.6% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00285 | 199.7% | 0.5688% | 11.1% |  |
| 2012-06-07 | PEGA@2004-01-02 | PEGA | 0.13424 | -4.0% | -0.5409% | -10.6% |  |
| 2012-06-29 | NAV@2004-01-02 | NAV | -0.04903 | 11.0% | -0.5391% | -10.6% |  |
| 2012-06-21 | MIND@2004-01-02 | MIND | -0.08856 | -5.0% | 0.4465% | 8.7% |  |
| 2012-06-15 | MIND@2004-01-02 | MIND | -0.09056 | 4.6% | -0.4143% | -8.1% |  |
| 2012-06-19 | PEGA@2004-01-02 | PEGA | 0.06409 | 6.3% | 0.4027% | 7.9% |  |
| 2012-06-15 | NAV@2004-01-02 | NAV | -0.05210 | 7.6% | -0.3969% | -7.8% |  |
| 2012-06-14 | NAV@2004-01-02 | NAV | -0.05311 | 7.3% | -0.3892% | -7.6% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.12

- Top 1% of name-days: -378% of the gross P&L (15% of the absolute contributions); top 10 names: -105%.
- Returns clipped at ±30%: gross Sharpe 0.13 (return a year 0.21% against 0.20%).
- Against the market: long side 1.02% a year (Sharpe 0.69), short side -0.83% (Sharpe -0.52; positive = its names lagged the market); long share 553%. Raw: long 8.69%, short -8.50%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -112% | -0.22% | -0.22 | 0.32 |
| mid | 14% | 0.03% | 0.03 | 0.32 |
| high | 198% | 0.39% | 0.36 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| NAV@2004-01-02 |  | -0.152% | -77.0% | 1550 |
| AVII@2004-01-02 | SRPT | 0.093% | 47.0% | 1513 |
| PEGA@2004-01-02 | PEGA | -0.075% | -38.0% | 1490 |
| ADM@2004-01-02 | ADM | -0.072% | -36.4% | 1529 |
| AZZ@2004-01-02 | AZZ | -0.059% | -30.0% | 1434 |
| SIG@2004-11-16 | SIG | 0.059% | 29.9% | 1526 |
| APOL@2004-01-02 |  | -0.054% | -27.4% | 748 |
| SCHN@2004-01-02 | SCHN | 0.053% | 26.7% | 1596 |
| MODI@2004-01-02 | MOD | 0.053% | 26.6% | 1169 |
| HRB@2004-01-02 | HRB | -0.052% | -26.0% | 1561 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-06-08 | NAV@2004-01-02 | NAV | -0.09722 | 17.6% | -1.7137% | -86.8% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00511 | 199.7% | 1.0216% | 51.7% |  |
| 2012-07-06 | NAV@2004-01-02 | NAV | -0.03726 | -15.2% | 0.5655% | 28.6% |  |
| 2012-06-07 | PEGA@2004-01-02 | PEGA | 0.13424 | -4.0% | -0.5409% | -27.4% |  |
| 2012-06-29 | NAV@2004-01-02 | NAV | -0.03883 | 11.0% | -0.4269% | -21.6% |  |
| 2012-06-15 | NAV@2004-01-02 | NAV | -0.05344 | 7.6% | -0.4071% | -20.6% |  |
| 2012-06-14 | NAV@2004-01-02 | NAV | -0.05553 | 7.3% | -0.4069% | -20.6% |  |
| 2012-06-21 | MIND@2004-01-02 | MIND | -0.08051 | -5.0% | 0.4059% | 20.5% |  |
| 2012-06-15 | MIND@2004-01-02 | MIND | -0.08550 | 4.6% | -0.3912% | -19.8% |  |
| 2012-06-08 | MODI@2004-01-02 | MOD | 0.09722 | 3.8% | 0.3733% | 18.9% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.10 | 0.30 | 0.49 |

## Trials

Trials in this window, every evaluation counted: **12,420**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
