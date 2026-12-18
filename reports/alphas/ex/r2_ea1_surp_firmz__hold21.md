# r2_ea1_surp_firmz__hold21

EA1: consensus EPS surprise over the close before the release, scaled by the std of the firm's previous 8 surprises (at least 4; else the median scale of the trailing 252 sessions), clipped at +-6, from the release's known session; held 21 sessions (variant b).

Family EA, catalogue idea EA1; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.29** |
| Sharpe, gross, unsmoothed | -0.18 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.24 / -0.19 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.33 / -0.13 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -273% / 14% / -77% |
| rank IC (1 session ahead), mean | 0.0024 |
| IC information ratio, annualised | 1.51 |
| IC t-stat (Newey-West, 10 lags) | 4.22 |
| years with positive IC | 70% |
| share of names scored exactly 0 (sparse above 50%) | 8% |
| event IC (scored names only), mean / t-stat | 0.0048 / 3.18 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.58 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.29 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.11 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.11 |
| Sharpe, net, traded one session later | -0.03 |
| Sharpe, net of the cost model ($100M) | -0.57 |
| annual return, net of 5 bps | -0.18% |
| daily turnover | 3.2% |
| cost-model cost a year | 1.24% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.84% / -0.39% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 96% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.81.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.29 | 0.29 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | -0.18 | -0.20 |
| residual Sharpe after momentum and reversal | 0.24 | 0.44 |
| Sharpe, gross, returns clipped at ±30% | 0.33 | 0.35 |
| rank IC x 100 | 0.24 | 0.26 |
| IC t-stat | 4.22 | 3.89 |
| P&L t-stat, gross, unsmoothed | -0.58 | -0.64 |
| Sharpe, gross, best-net half-life | 0.29 | 0.29 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.11 | 0.02 |
| best-net half-life | 60 | 60 |
| style R² | 0.16 | 0.41 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.29 | **0.24** | 0.12 | -0.03 | 0.12 |
| unsmoothed (h0) | -0.18 | -0.19 | 0.08 | -0.04 | 0.02 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.08 | -0.15 | -0.15 | 0.03 | 0.02 | -0.10 | 0.28 | 0.07 | 0.07 | 0.14 | -0.17 | -0.13 | 0.03 | -0.04 | 0.08 | 0.16 | -0.28 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.41 | -0.18 | -4.10% | 3.33% | 26.5% |
| 2 | -1.26 | -0.28 | -2.91% | 2.03% | 16.1% |
| 5 | -0.99 | -0.12 | -1.69% | 1.24% | 9.9% |
| 10 | -0.75 | -0.05 | -1.09% | 0.78% | 6.2% |
| 20 | -0.49 | 0.06 | -0.71% | 0.55% | 4.4% |
| 40 | -0.23 | 0.22 | -0.35% | 0.44% | 3.5% |
| 60 | -0.11 | 0.29 | -0.18% | 0.40% | 3.2% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.24 | 0.19 | 0.20 | 0.19 | 0.16 | 0.19 | 0.19 | 0.17 | 0.16 | 0.16 | 0.18 | 0.18 | 0.15 | 0.14 | 0.14 | 0.13 | 0.15 | 0.13 | 0.14 | 0.14 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.30 | -1.10 | -1.32 | -1.65 | -2.29 | -1.10 | -1.32 |
| 2013 | 0.25 | 0.46 | -0.17 | -0.22 | -1.73 | 0.46 | -0.17 |
| 2014 | 0.20 | 0.89 | 0.32 | 0.77 | -0.85 | 0.89 | 0.32 |
| 2015 | 0.49 | 2.01 | 1.56 | 1.58 | 0.20 | 2.01 | 1.56 |
| 2016 | 0.18 | -1.57 | -2.01 | -0.69 | -1.85 | -1.57 | -2.01 |
| 2017 | 0.49 | 1.48 | 1.00 | 1.83 | 0.22 | 1.48 | 1.00 |
| 2018 | 0.34 | 0.91 | 0.42 | 0.57 | -0.97 | 0.91 | 0.42 |
| 2019 | -0.11 | -1.77 | -2.27 | -2.71 | -4.14 | -1.77 | -2.27 |
| 2020 | -0.15 | -0.48 | -0.87 | -2.11 | -3.06 | -0.48 | -0.87 |
| 2021 | 0.74 | 2.84 | 2.51 | 2.13 | 0.92 | 2.84 | 2.51 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.29

- Top 1% of name-days: -273% of the gross P&L (14% of the absolute contributions); top 10 names: -77%.
- Returns clipped at ±30%: gross Sharpe 0.33 (return a year 0.51% against 0.46%).
- Against the market: long side 0.84% a year (Sharpe 0.88), short side -0.39% (Sharpe -0.31; positive = its names lagged the market); long share 189%. Raw: long 8.53%, short -8.07%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 83% | 0.38% | 0.41 | 0.32 |
| mid | 37% | 0.17% | 0.18 | 0.32 |
| high | -20% | -0.09% | -0.09 | 0.31 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| NAV@2004-01-02 |  | -0.171% | -36.9% | 2302 |
| MODI@2004-01-02 | MOD | 0.087% | 18.9% | 1966 |
| STMP@2004-01-02 |  | 0.060% | 12.9% | 2332 |
| SGMS@2004-01-02 | SGMS | -0.056% | -12.1% | 2366 |
| APOL@2004-01-02 |  | -0.054% | -11.8% | 1176 |
| BF.B@2004-01-02 | BF.B | -0.049% | -10.6% | 2408 |
| TSLA@2010-06-29 | TSLA | -0.046% | -9.9% | 2374 |
| OCZ@2010-04-23 | OCZ | -0.044% | -9.6% | 57 |
| GME@2004-01-02 | GME | -0.044% | -9.6% | 2101 |
| MIND@2004-01-02 | MIND | -0.036% | -7.9% | 353 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-06-08 | NAV@2004-01-02 | NAV | -0.12605 | 17.6% | -2.2220% | -48.2% |  |
| 2012-07-06 | NAV@2004-01-02 | NAV | -0.04838 | -15.2% | 0.7344% | 15.9% |  |
| 2012-06-29 | NAV@2004-01-02 | NAV | -0.05450 | 11.0% | -0.5991% | -13.0% |  |
| 2012-06-15 | NAV@2004-01-02 | NAV | -0.06376 | 7.6% | -0.4857% | -10.5% |  |
| 2012-06-08 | MODI@2004-01-02 | MOD | 0.12605 | 3.8% | 0.4840% | 10.5% |  |
| 2012-06-14 | NAV@2004-01-02 | NAV | -0.06582 | 7.3% | -0.4823% | -10.5% |  |
| 2012-07-27 | OCZ@2010-04-23 | OCZ | -0.01433 | 30.1% | -0.4321% | -9.4% |  |
| 2012-06-21 | MIND@2004-01-02 | MIND | -0.08505 | -5.0% | 0.4288% | 9.3% |  |
| 2012-06-29 | MODI@2004-01-02 | MOD | 0.07036 | 6.0% | 0.4196% | 9.1% |  |
| 2012-06-21 | NAV@2004-01-02 | NAV | -0.06097 | -6.8% | 0.4146% | 9.0% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.18

- Top 1% of name-days: 210% of the gross P&L (23% of the absolute contributions); top 10 names: 134%.
- Returns clipped at ±30%: gross Sharpe -0.13 (return a year -0.37% against -0.53%).
- Against the market: long side 0.15% a year (Sharpe 0.06), short side -0.69% (Sharpe -0.24; positive = its names lagged the market); long share -28%. Raw: long 7.85%, short -8.38%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 18% | -0.09% | -0.05 | 0.31 |
| mid | 7% | -0.04% | -0.02 | 0.31 |
| high | 75% | -0.40% | -0.24 | 0.34 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| MW@2004-01-02 | TLRD | -0.241% | 45.7% | 598 |
| SGH@2017-05-24 | SGH | -0.210% | 39.9% | 294 |
| NAV@2004-01-02 |  | -0.178% | 33.7% | 777 |
| ZUMZ@2005-05-06 | ZUMZ | 0.151% | -28.7% | 747 |
| WGO@2004-01-02 | WGO | 0.134% | -25.5% | 631 |
| PLCE@2004-01-02 | PLCE | -0.132% | 25.0% | 775 |
| AZZ@2004-01-02 | AZZ | -0.119% | 22.7% | 735 |
| MJES@2005-01-26 | PTE | 0.115% | -21.9% | 73 |
| MU@2004-01-02 | MU | -0.115% | 21.7% | 742 |
| OXM@2004-01-02 | OXM | -0.114% | 21.6% | 777 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-06-08 | NAV@2004-01-02 | NAV | -0.12605 | 17.6% | -2.2220% | 42.2% |  |
| 2016-12-20 | FRED@2004-01-02 | FRED | -0.01624 | 81.1% | -1.3164% | 25.0% |  |
| 2013-10-09 | MW@2004-01-02 | MW | -0.04675 | 27.8% | -1.2988% | 24.7% |  |
| 2013-04-11 | ACAD@2004-05-27 | ACAD | -0.01444 | 64.4% | -0.9291% | 17.6% |  |
| 2015-01-14 | RIMM@2004-01-02 | BBRY | -0.02660 | 29.7% | -0.7905% | 15.0% |  |
| 2019-12-27 | MIK@2014-06-27 | MIK | -0.02248 | 32.9% | -0.7392% | 14.0% |  |
| 2012-07-13 | SVU@2004-01-02 | SVU | -0.04433 | -13.8% | 0.6098% | -11.6% |  |
| 2019-07-10 | SGH@2017-05-24 | SGH | -0.02342 | 24.8% | -0.5811% | 11.0% |  |
| 2016-01-12 | SHLM@2004-01-02 | SHLM | -0.03821 | 15.1% | -0.5760% | 10.9% |  |
| 2018-04-12 | BLCM@2014-12-18 | BLCM | 0.02718 | 20.3% | 0.5516% | -10.5% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.14 | 0.19 | 0.36 |

## Trials

Trials in this window, every evaluation counted: **12,462**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
