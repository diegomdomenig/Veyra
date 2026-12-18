# r2_ea4_rev_surp_z__xsz

EA4 variant (c): the scaled revenue surprise less its cross-sectional fit on EA1's scaled EPS surprise (both decayed over 42 sessions, among names where both are live).

Family EA, catalogue idea EA4; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.49** |
| Sharpe, gross, unsmoothed | 0.18 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.27 / -0.03 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.59 / 0.29 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -70% / 14% / 9% |
| rank IC (1 session ahead), mean | 0.0027 |
| IC information ratio, annualised | 1.24 |
| IC t-stat (Newey-West, 10 lags) | 3.50 |
| years with positive IC | 80% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0036 / 3.44 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.56 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.49 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.21 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.21 |
| Sharpe, net, traded one session later | 0.20 |
| Sharpe, net of the cost model ($100M) | -0.10 |
| annual return, net of 5 bps | 0.45% |
| daily turnover | 2.8% |
| cost-model cost a year | 1.02% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.08% / -0.05% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 96% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.96.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.49 | 0.41 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | 0.18 | 0.16 |
| residual Sharpe after momentum and reversal | 0.27 | 0.36 |
| Sharpe, gross, returns clipped at ±30% | 0.59 | 0.48 |
| rank IC x 100 | 0.27 | 0.27 |
| IC t-stat | 3.50 | 3.45 |
| P&L t-stat, gross, unsmoothed | 0.56 | 0.50 |
| Sharpe, gross, best-net half-life | 0.49 | 0.41 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.21 | 0.17 |
| best-net half-life | 60 | 60 |
| style R² | 0.58 | 0.61 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.49 | **0.27** | 0.33 | 0.03 | 0.50 |
| unsmoothed (h0) | 0.18 | -0.03 | 0.22 | -0.00 | 0.30 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.01 | -0.06 | 0.21 | 0.04 | -0.07 | 0.08 | 0.66 | -0.06 | 0.44 | 0.08 | -0.37 | -0.33 | -0.29 | -0.27 | 0.42 | 0.58 | -0.09 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.93 | 0.18 | -1.72% | 1.81% | 14.4% |
| 2 | -0.53 | 0.28 | -0.93% | 1.19% | 9.4% |
| 5 | -0.18 | 0.44 | -0.31% | 0.83% | 6.6% |
| 10 | 0.00 | 0.48 | 0.00% | 0.59% | 4.7% |
| 20 | 0.09 | 0.46 | 0.16% | 0.46% | 3.6% |
| 40 | 0.17 | 0.48 | 0.34% | 0.38% | 3.0% |
| 60 | 0.21 | 0.49 | 0.45% | 0.35% | 2.8% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.27 | 0.30 | 0.27 | 0.29 | 0.28 | 0.32 | 0.33 | 0.35 | 0.35 | 0.34 | 0.34 | 0.33 | 0.33 | 0.33 | 0.31 | 0.30 | 0.29 | 0.32 | 0.32 | 0.32 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.49 | -0.53 | -0.80 | -0.23 | -0.85 | -0.53 | -0.80 |
| 2013 | 0.19 | 1.12 | 0.61 | 0.47 | -1.12 | 1.12 | 0.61 |
| 2014 | 0.29 | 1.77 | 1.29 | 2.39 | 0.48 | 1.77 | 1.29 |
| 2015 | 0.45 | 1.48 | 1.15 | -0.12 | -1.47 | 1.48 | 1.15 |
| 2016 | -0.05 | -2.33 | -2.66 | -2.47 | -3.82 | -2.33 | -2.66 |
| 2017 | 0.31 | 2.38 | 2.02 | -0.29 | -1.77 | 2.38 | 2.02 |
| 2018 | 0.35 | 1.67 | 1.35 | 0.03 | -1.38 | 1.67 | 1.35 |
| 2019 | 0.47 | -0.41 | -0.70 | 0.53 | -0.59 | -0.41 | -0.70 |
| 2020 | 0.65 | 0.81 | 0.62 | 1.57 | 0.83 | 0.81 | 0.62 |
| 2021 | 0.18 | 0.29 | 0.06 | -0.33 | -1.31 | 0.29 | 0.06 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.49

- Top 1% of name-days: -70% of the gross P&L (14% of the absolute contributions); top 10 names: 9%.
- Returns clipped at ±30%: gross Sharpe 0.59 (return a year 1.22% against 1.04%).
- Against the market: long side 1.08% a year (Sharpe 0.84), short side -0.05% (Sharpe -0.04; positive = its names lagged the market); long share 105%. Raw: long 8.76%, short -7.72%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -9% | -0.09% | -0.11 | 0.31 |
| mid | 72% | 0.75% | 0.70 | 0.32 |
| high | 36% | 0.38% | 0.35 | 0.32 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| CYBX@2004-01-02 | LIVN | 0.060% | 5.8% | 2408 |
| AVII@2004-01-02 | SRPT | -0.058% | -5.6% | 2328 |
| TITN@2007-12-06 | TITN | 0.058% | 5.6% | 1043 |
| GME@2004-01-02 | GME | -0.057% | -5.5% | 2127 |
| SHOP@2015-05-21 | SHOP | 0.050% | 4.8% | 1407 |
| NAV@2004-01-02 |  | 0.048% | 4.6% | 2302 |
| BLNK@2018-02-14 | BLNK | -0.045% | -4.3% | 336 |
| DXCM@2005-04-14 | DXCM | 0.039% | 3.7% | 2366 |
| OCZ@2010-04-23 | OCZ | -0.038% | -3.7% | 57 |
| TASR@2004-01-02 | AXON | 0.038% | 3.7% | 2232 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-06-08 | NAV@2004-01-02 | NAV | 0.03242 | 17.6% | 0.5716% | 5.5% |  |
| 2012-06-18 | CYBX@2004-01-02 | CYBX | 0.08530 | 5.6% | 0.4754% | 4.6% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | -0.00209 | 199.7% | -0.4184% | -4.0% |  |
| 2012-06-26 | TITN@2007-12-06 | TITN | 0.05566 | 7.3% | 0.4070% | 3.9% |  |
| 2012-06-21 | TITN@2007-12-06 | TITN | 0.05349 | -6.4% | -0.3416% | -3.3% |  |
| 2012-06-29 | TITN@2007-12-06 | TITN | 0.05288 | 6.4% | 0.3371% | 3.2% |  |
| 2012-06-29 | BKS@2004-01-02 | BKS | -0.03522 | 7.9% | -0.2795% | -2.7% |  |
| 2012-06-22 | TITN@2007-12-06 | TITN | 0.05438 | 5.0% | 0.2720% | 2.6% |  |
| 2012-07-19 | OCZ@2010-04-23 | OCZ | -0.01176 | 23.0% | -0.2708% | -2.6% |  |
| 2012-06-08 | UNFI@2004-01-02 | UNFI | 0.09597 | 2.7% | 0.2632% | 2.5% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.18

- Top 1% of name-days: -130% of the gross P&L (15% of the absolute contributions); top 10 names: -59%.
- Returns clipped at ±30%: gross Sharpe 0.29 (return a year 0.53% against 0.33%).
- Against the market: long side 1.23% a year (Sharpe 0.82), short side -0.92% (Sharpe -0.58; positive = its names lagged the market); long share 391%. Raw: long 8.93%, short -8.60%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 30% | 0.10% | 0.11 | 0.30 |
| mid | 95% | 0.32% | 0.29 | 0.32 |
| high | -25% | -0.08% | -0.08 | 0.34 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | -0.151% | -45.7% | 1420 |
| AVII@2004-01-02 | SRPT | -0.105% | -31.8% | 1429 |
| TITN@2007-12-06 | TITN | 0.095% | 28.8% | 645 |
| NAV@2004-01-02 |  | 0.083% | 25.0% | 1508 |
| CMTL@2004-01-02 | CMTL | -0.063% | -19.1% | 1442 |
| RIMM@2004-01-02 | BB | -0.055% | -16.7% | 1196 |
| AVAV@2007-01-23 | AVAV | 0.049% | 14.9% | 1526 |
| OXM@2004-01-02 | OXM | -0.048% | -14.6% | 1568 |
| CIEN@2004-01-02 | CIEN | 0.048% | 14.6% | 1605 |
| BBBY@2004-01-02 | BBBY | -0.048% | -14.4% | 1478 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-06-08 | NAV@2004-01-02 | NAV | 0.04648 | 17.6% | 0.8193% | 24.8% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | -0.00336 | 199.7% | -0.6714% | -20.3% |  |
| 2012-06-21 | TITN@2007-12-06 | TITN | 0.07193 | -6.4% | -0.4593% | -13.9% |  |
| 2012-06-26 | TITN@2007-12-06 | TITN | 0.05904 | 7.3% | 0.4318% | 13.1% |  |
| 2012-06-13 | FNSR@2004-01-02 | FNSR | -0.06181 | -6.9% | 0.4259% | 12.9% |  |
| 2021-01-27 | GME@2004-01-02 | GME | -0.00308 | 134.8% | -0.4149% | -12.5% |  |
| 2020-01-16 | SIG@2004-11-16 | SIG | 0.00977 | 40.2% | 0.3930% | 11.9% |  |
| 2021-01-26 | GME@2004-01-02 | GME | -0.00403 | 92.7% | -0.3736% | -11.3% |  |
| 2012-06-18 | CYBX@2004-01-02 | CYBX | 0.06563 | 5.6% | 0.3658% | 11.1% |  |
| 2012-06-18 | FNSR@2004-01-02 | FNSR | -0.06197 | 5.7% | -0.3529% | -10.7% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.11 | 0.36 | 0.36 |

## Trials

Trials in this window, every evaluation counted: **29,976**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
