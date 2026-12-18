# r2_ea1_surp_firmz__blend_ear

EA1 main score blended with the 15:30 announcement reaction (equal-weight mean of their cross-sectional ranks, both decayed over 42 sessions).

Family EA, catalogue idea EA1; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.22** |
| Sharpe, gross, unsmoothed | 0.22 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.18 / 0.18 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.31 / 0.31 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -315% / 14% / -78% |
| rank IC (1 session ahead), mean | 0.0039 |
| IC information ratio, annualised | 2.02 |
| IC t-stat (Newey-West, 10 lags) | 5.14 |
| years with positive IC | 80% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0049 / 4.50 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.61 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.18 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.16 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.96 |
| Sharpe, net, traded one session later | -0.12 |
| Sharpe, net of the cost model ($100M) | -0.51 |
| annual return, net of 5 bps | -0.28% |
| daily turnover | 2.9% |
| cost-model cost a year | 1.03% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.66% / -0.35% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 96% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.87.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.22 | 0.33 |
| best-gross half-life | 0 | 60 |
| Sharpe, gross, unsmoothed | 0.22 | 0.22 |
| residual Sharpe after momentum and reversal | 0.18 | 0.46 |
| Sharpe, gross, returns clipped at ±30% | 0.31 | 0.39 |
| rank IC x 100 | 0.39 | 0.45 |
| IC t-stat | 5.14 | 5.22 |
| P&L t-stat, gross, unsmoothed | 0.61 | 0.59 |
| Sharpe, gross, best-net half-life | 0.18 | 0.33 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.16 | 0.06 |
| best-net half-life | 60 | 60 |
| style R² | 0.44 | 0.53 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.22 | **0.18** | 0.15 | -0.06 | 0.18 |
| unsmoothed (h0) | 0.22 | 0.18 | 0.15 | -0.06 | 0.18 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.07 | -0.17 | -0.03 | 0.04 | -0.03 | -0.11 | 0.59 | 0.02 | 0.20 | 0.21 | -0.28 | -0.24 | -0.08 | -0.15 | 0.19 | 0.44 | -0.49 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.96 | 0.22 | -1.65% | 1.79% | 14.2% |
| 2 | -1.00 | -0.11 | -1.60% | 1.18% | 9.4% |
| 5 | -0.87 | -0.17 | -1.31% | 0.82% | 6.5% |
| 10 | -0.69 | -0.14 | -1.04% | 0.59% | 4.7% |
| 20 | -0.51 | -0.06 | -0.81% | 0.47% | 3.7% |
| 40 | -0.28 | 0.09 | -0.48% | 0.40% | 3.2% |
| 60 | -0.16 | 0.18 | -0.28% | 0.37% | 2.9% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.39 | 0.36 | 0.35 | 0.32 | 0.32 | 0.34 | 0.32 | 0.30 | 0.30 | 0.30 | 0.32 | 0.29 | 0.27 | 0.25 | 0.25 | 0.24 | 0.22 | 0.19 | 0.20 | 0.18 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.27 | -0.90 | -1.49 | -0.90 | -1.49 | -1.46 | -1.72 |
| 2013 | 0.48 | 2.37 | 0.74 | 2.37 | 0.74 | 0.75 | 0.23 |
| 2014 | 0.39 | 1.39 | -0.17 | 1.39 | -0.17 | 0.97 | 0.51 |
| 2015 | 0.96 | 2.54 | 1.23 | 2.54 | 1.23 | 1.13 | 0.78 |
| 2016 | 0.40 | 0.40 | -1.04 | 0.40 | -1.04 | -1.23 | -1.60 |
| 2017 | 0.52 | 1.27 | -0.32 | 1.27 | -0.32 | 0.84 | 0.48 |
| 2018 | 0.37 | -0.91 | -2.20 | -0.91 | -2.20 | 1.11 | 0.74 |
| 2019 | -0.07 | -1.47 | -2.71 | -1.47 | -2.71 | -1.92 | -2.29 |
| 2020 | 0.19 | -1.39 | -2.33 | -1.39 | -2.33 | -0.37 | -0.64 |
| 2021 | 0.68 | 0.91 | -0.15 | 0.91 | -0.15 | 2.39 | 2.09 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.22

- Top 1% of name-days: -315% of the gross P&L (14% of the absolute contributions); top 10 names: -78%.
- Returns clipped at ±30%: gross Sharpe 0.31 (return a year 0.51% against 0.38%).
- Against the market: long side 0.96% a year (Sharpe 0.68), short side -0.59% (Sharpe -0.38; positive = its names lagged the market); long share 263%. Raw: long 8.66%, short -8.28%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -30% | -0.11% | -0.12 | 0.31 |
| mid | 13% | 0.05% | 0.05 | 0.32 |
| high | 117% | 0.44% | 0.39 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| NAV@2004-01-02 |  | -0.139% | -36.7% | 1550 |
| MODI@2004-01-02 | MOD | 0.073% | 19.3% | 500 |
| GME@2004-01-02 | GME | -0.069% | -18.3% | 1387 |
| APOL@2004-01-02 |  | -0.055% | -14.5% | 748 |
| AZZ@2004-01-02 | AZZ | -0.054% | -14.4% | 1434 |
| RECN@2004-01-02 | RGP | -0.054% | -14.3% | 1386 |
| WOR@2004-01-02 | WOR | 0.051% | 13.6% | 1469 |
| ADM@2004-01-02 | ADM | -0.051% | -13.5% | 1528 |
| SVU@2004-01-02 |  | 0.051% | 13.5% | 698 |
| OXM@2004-01-02 | OXM | -0.048% | -12.6% | 1568 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-06-08 | NAV@2004-01-02 | NAV | -0.09398 | 17.6% | -1.6565% | -43.9% |  |
| 2012-07-06 | NAV@2004-01-02 | NAV | -0.03313 | -15.2% | 0.5029% | 13.3% |  |
| 2012-06-29 | NAV@2004-01-02 | NAV | -0.03322 | 11.0% | -0.3652% | -9.7% |  |
| 2012-06-08 | MODI@2004-01-02 | MOD | 0.09398 | 3.8% | 0.3608% | 9.6% |  |
| 2012-07-13 | SVU@2004-01-02 | SVU | -0.02608 | -13.8% | 0.3588% | 9.5% |  |
| 2012-06-21 | MIND@2004-01-02 | MIND | -0.06704 | -5.0% | 0.3380% | 9.0% |  |
| 2012-06-14 | NAV@2004-01-02 | NAV | -0.04393 | 7.3% | -0.3219% | -8.5% |  |
| 2012-06-15 | MIND@2004-01-02 | MIND | -0.06870 | 4.6% | -0.3143% | -8.3% |  |
| 2012-06-15 | NAV@2004-01-02 | NAV | -0.03868 | 7.6% | -0.2947% | -7.8% |  |
| 2012-06-19 | PEGA@2004-01-02 | PEGA | 0.04661 | 6.3% | 0.2929% | 7.8% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.16 | 0.40 | 0.61 |

## Trials

Trials in this window, every evaluation counted: **13,162**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
