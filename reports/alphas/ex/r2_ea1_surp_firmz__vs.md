# r2_ea1_surp_firmz__vs

EA1: consensus EPS surprise over the close before the release, scaled by the std of the firm's previous 8 surprises (at least 4; else the median scale of the trailing 252 sessions), clipped at +-6, from the release's known session; linear decay over 42 sessions; inverse-volatility sizing.

Family EA, catalogue idea EA1; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.41** |
| Sharpe, gross, unsmoothed | 0.28 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.33 / 0.23 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.42 / 0.32 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -172% / 12% / -38% |
| rank IC (1 session ahead), mean | 0.0029 |
| IC information ratio, annualised | 1.67 |
| IC t-stat (Newey-West, 10 lags) | 4.50 |
| years with positive IC | 80% |
| share of names scored exactly 0 (sparse above 50%) | 8% |
| event IC (scored names only), mean / t-stat | 0.0042 / 4.18 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.77 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.41 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.07 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.07 |
| Sharpe, net, traded one session later | -0.03 |
| Sharpe, net of the cost model ($100M) | -0.49 |
| annual return, net of 5 bps | -0.10% |
| daily turnover | 3.2% |
| cost-model cost a year | 0.99% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.51% / 0.02% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 96% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.83.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.41 | 0.47 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | 0.28 | 0.33 |
| residual Sharpe after momentum and reversal | 0.33 | 0.62 |
| Sharpe, gross, returns clipped at ±30% | 0.42 | 0.51 |
| rank IC x 100 | 0.29 | 0.35 |
| IC t-stat | 4.50 | 4.51 |
| P&L t-stat, gross, unsmoothed | 0.77 | 0.92 |
| Sharpe, gross, best-net half-life | 0.41 | 0.47 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.07 | 0.11 |
| best-net half-life | 60 | 60 |
| style R² | 0.23 | 0.43 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.41 | **0.33** | 0.13 | -0.03 | 0.21 |
| unsmoothed (h0) | 0.28 | 0.23 | 0.09 | -0.03 | 0.08 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.06 | -0.15 | -0.10 | 0.02 | 0.01 | -0.08 | 0.38 | 0.06 | 0.12 | 0.16 | -0.21 | -0.18 | -0.00 | -0.09 | 0.13 | 0.23 | -0.32 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.29 | 0.28 | -1.80% | 1.95% | 15.5% |
| 2 | -1.24 | -0.04 | -1.54% | 1.25% | 9.9% |
| 5 | -0.98 | -0.03 | -1.14% | 0.87% | 6.9% |
| 10 | -0.71 | 0.03 | -0.83% | 0.63% | 5.0% |
| 20 | -0.47 | 0.14 | -0.57% | 0.50% | 3.9% |
| 40 | -0.21 | 0.31 | -0.27% | 0.43% | 3.4% |
| 60 | -0.07 | 0.41 | -0.10% | 0.40% | 3.2% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.29 | 0.26 | 0.27 | 0.24 | 0.23 | 0.24 | 0.25 | 0.25 | 0.24 | 0.25 | 0.27 | 0.26 | 0.24 | 0.22 | 0.22 | 0.22 | 0.19 | 0.18 | 0.19 | 0.18 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.24 | -2.00 | -2.30 | -1.43 | -2.05 | -2.00 | -2.30 |
| 2013 | 0.34 | 1.49 | 0.72 | 2.89 | 0.72 | 1.49 | 0.72 |
| 2014 | 0.21 | 0.84 | 0.13 | 0.94 | -1.39 | 0.84 | 0.13 |
| 2015 | 0.69 | 2.18 | 1.68 | 2.75 | 1.16 | 2.18 | 1.68 |
| 2016 | 0.14 | -1.19 | -1.70 | -0.55 | -2.50 | -1.19 | -1.70 |
| 2017 | 0.46 | 1.32 | 0.75 | 1.24 | -0.95 | 1.32 | 0.75 |
| 2018 | 0.31 | 0.94 | 0.39 | -0.21 | -2.06 | 0.94 | 0.39 |
| 2019 | -0.17 | -1.28 | -1.85 | -1.83 | -3.66 | -1.28 | -1.85 |
| 2020 | 0.10 | 0.09 | -0.32 | -1.34 | -2.68 | 0.09 | -0.32 |
| 2021 | 0.85 | 2.98 | 2.58 | 2.54 | 0.89 | 2.98 | 2.58 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.41

- Top 1% of name-days: -172% of the gross P&L (12% of the absolute contributions); top 10 names: -38%.
- Returns clipped at ±30%: gross Sharpe 0.42 (return a year 0.55% against 0.54%).
- Against the market: long side 0.51% a year (Sharpe 0.38), short side 0.02% (Sharpe 0.01; positive = its names lagged the market); long share 97%. Raw: long 8.17%, short -7.63%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 63% | 0.34% | 0.44 | 0.31 |
| mid | 46% | 0.25% | 0.31 | 0.32 |
| high | -9% | -0.05% | -0.06 | 0.34 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ADM@2004-01-02 | ADM | -0.159% | -29.4% | 2409 |
| PEGA@2004-01-02 | PEGA | -0.070% | -12.9% | 2409 |
| BF.B@2004-01-02 | BF.B | -0.069% | -12.7% | 2409 |
| APOL@2004-01-02 |  | -0.050% | -9.2% | 1176 |
| NAV@2004-01-02 |  | -0.050% | -9.1% | 2302 |
| STMP@2004-01-02 |  | 0.042% | 7.7% | 2332 |
| CYBX@2004-01-02 | LIVN | 0.041% | 7.6% | 2409 |
| MODI@2004-01-02 | MOD | 0.037% | 6.9% | 1966 |
| ABM@2004-01-02 | ABM | 0.036% | 6.7% | 2408 |
| NVDA@2004-01-02 | NVDA | 0.035% | 6.4% | 2363 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-06-08 | NAV@2004-01-02 | NAV | -0.04308 | 17.6% | -0.7593% | -14.0% |  |
| 2012-06-19 | ADM@2004-01-02 | ADM | 0.11558 | -3.6% | -0.4211% | -7.8% |  |
| 2012-07-06 | NAV@2004-01-02 | NAV | -0.02631 | -15.2% | 0.3993% | 7.4% |  |
| 2012-06-07 | PEGA@2004-01-02 | PEGA | 0.09219 | -4.0% | -0.3714% | -6.9% |  |
| 2012-06-29 | NAV@2004-01-02 | NAV | -0.02862 | 11.0% | -0.3147% | -5.8% |  |
| 2012-07-11 | SONC@2004-01-02 | SONC | 0.03332 | -9.4% | -0.3124% | -5.8% |  |
| 2012-06-21 | MIND@2004-01-02 | MIND | -0.06007 | -5.0% | 0.3029% | 5.6% |  |
| 2012-06-19 | PEGA@2004-01-02 | PEGA | 0.04710 | 6.3% | 0.2960% | 5.5% |  |
| 2012-06-15 | MIND@2004-01-02 | MIND | -0.06370 | 4.6% | -0.2914% | -5.4% |  |
| 2012-06-14 | BF.B@2004-01-02 | BF.B | -0.09764 | 2.9% | -0.2848% | -5.3% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.28

- Top 1% of name-days: -142% of the gross P&L (14% of the absolute contributions); top 10 names: -86%.
- Returns clipped at ±30%: gross Sharpe 0.32 (return a year 0.44% against 0.39%).
- Against the market: long side 0.81% a year (Sharpe 0.48), short side -0.44% (Sharpe -0.27; positive = its names lagged the market); long share 218%. Raw: long 8.48%, short -8.10%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 6% | 0.02% | 0.03 | 0.30 |
| mid | -13% | -0.05% | -0.06 | 0.31 |
| high | 107% | 0.41% | 0.45 | 0.35 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| NAV@2004-01-02 |  | -0.103% | -26.7% | 1550 |
| ADM@2004-01-02 | ADM | -0.102% | -26.3% | 1529 |
| AZZ@2004-01-02 | AZZ | -0.064% | -16.6% | 1434 |
| HRB@2004-01-02 | HRB | -0.061% | -15.8% | 1561 |
| PEGA@2004-01-02 | PEGA | -0.055% | -14.2% | 1490 |
| WOR@2004-01-02 | WOR | 0.050% | 12.8% | 1470 |
| SVU@2004-01-02 |  | 0.048% | 12.5% | 728 |
| BF.B@2004-01-02 | BF.B | -0.047% | -12.3% | 730 |
| CMTL@2004-01-02 | CMTL | 0.047% | 12.2% | 1442 |
| APOL@2004-01-02 |  | -0.047% | -12.2% | 748 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-06-08 | NAV@2004-01-02 | NAV | -0.07079 | 17.6% | -1.2478% | -32.3% |  |
| 2012-07-13 | SVU@2004-01-02 | SVU | -0.02888 | -13.8% | 0.3972% | 10.3% |  |
| 2012-07-06 | NAV@2004-01-02 | NAV | -0.02527 | -15.2% | 0.3836% | 9.9% |  |
| 2012-06-07 | PEGA@2004-01-02 | PEGA | 0.09219 | -4.0% | -0.3714% | -9.6% |  |
| 2012-06-19 | ADM@2004-01-02 | ADM | 0.09828 | -3.6% | -0.3581% | -9.3% |  |
| 2020-10-08 | EV@2004-01-02 | EV | 0.00648 | 48.1% | 0.3119% | 8.1% |  |
| 2012-07-11 | SONC@2004-01-02 | SONC | 0.03151 | -9.4% | -0.2954% | -7.6% |  |
| 2012-06-15 | MIND@2004-01-02 | MIND | -0.06222 | 4.6% | -0.2847% | -7.4% |  |
| 2012-06-15 | NAV@2004-01-02 | NAV | -0.03685 | 7.6% | -0.2807% | -7.3% |  |
| 2012-06-21 | MIND@2004-01-02 | MIND | -0.05547 | -5.0% | 0.2797% | 7.2% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.10 | 0.30 | 0.49 |

## Trials

Trials in this window, every evaluation counted: **13,120**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
