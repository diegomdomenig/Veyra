# r2_ea2_surp_in_surprise__m12

EA2 with the usual surprise as the median of the previous 12 surprises (at least 4); linear decay over 42 sessions.

Family EA, catalogue idea EA2; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **-0.05** |
| Sharpe, gross, unsmoothed | -0.05 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | -0.04 / -0.04 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | -0.13 / -0.13 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 1139% / 15% / -74% |
| rank IC (1 session ahead), mean | 0.0016 |
| IC information ratio, annualised | 1.02 |
| IC t-stat (Newey-West, 10 lags) | 2.85 |
| years with positive IC | 80% |
| share of names scored exactly 0 (sparse above 50%) | 1% |
| event IC (scored names only), mean / t-stat | 0.0024 / 2.75 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.13 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | -0.55 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.98 |
| Sharpe, net of 5 bps/side, best-gross half-life | -1.30 |
| Sharpe, net, traded one session later | -0.95 |
| Sharpe, net of the cost model ($100M) | -1.42 |
| annual return, net of 5 bps | -1.40% |
| daily turnover | 3.0% |
| cost-model cost a year | 1.20% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -0.10% / -0.69% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 96% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.88.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | -0.05 | 0.02 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | -0.05 | 0.02 |
| residual Sharpe after momentum and reversal | -0.04 | 0.08 |
| Sharpe, gross, returns clipped at ±30% | -0.13 | -0.04 |
| rank IC x 100 | 0.16 | 0.18 |
| IC t-stat | 2.85 | 2.77 |
| P&L t-stat, gross, unsmoothed | -0.13 | 0.06 |
| Sharpe, gross, best-net half-life | -0.55 | -0.28 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.98 | -0.62 |
| best-net half-life | 60 | 60 |
| style R² | 0.12 | 0.23 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | -0.05 | **-0.04** | 0.04 | -0.03 | 0.01 |
| unsmoothed (h0) | -0.05 | -0.04 | 0.04 | -0.03 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.03 | -0.09 | -0.11 | -0.05 | 0.01 | -0.07 | 0.14 | 0.07 | -0.18 | 0.11 | -0.01 | -0.01 | 0.07 | 0.07 | -0.03 | 0.12 | -1.04 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.30 | -0.05 | -2.04% | 1.73% | 13.7% |
| 2 | -1.50 | -0.51 | -2.12% | 1.16% | 9.2% |
| 5 | -1.51 | -0.71 | -1.98% | 0.82% | 6.5% |
| 10 | -1.43 | -0.78 | -1.82% | 0.60% | 4.7% |
| 20 | -1.25 | -0.71 | -1.65% | 0.47% | 3.7% |
| 40 | -1.06 | -0.60 | -1.47% | 0.40% | 3.2% |
| 60 | -0.98 | -0.55 | -1.40% | 0.38% | 3.0% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.16 | 0.09 | 0.08 | 0.05 | 0.05 | 0.07 | 0.09 | 0.08 | 0.06 | 0.04 | 0.04 | 0.03 | 0.03 | -0.00 | 0.00 | 0.00 | -0.03 | -0.04 | -0.04 | -0.08 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.20 | -1.06 | -1.57 | -1.06 | -1.57 | -1.51 | -1.77 |
| 2013 | 0.35 | 2.82 | 1.12 | 2.82 | 1.12 | 0.36 | -0.23 |
| 2014 | 0.17 | -0.18 | -2.04 | -0.18 | -2.04 | -0.22 | -0.84 |
| 2015 | 0.43 | 1.97 | 0.35 | 1.97 | 0.35 | 0.19 | -0.35 |
| 2016 | 0.34 | 0.10 | -1.42 | 0.10 | -1.42 | -1.94 | -2.48 |
| 2017 | 0.31 | 1.15 | -0.60 | 1.15 | -0.60 | -0.15 | -0.71 |
| 2018 | 0.01 | -1.13 | -2.61 | -1.13 | -2.61 | -1.71 | -2.22 |
| 2019 | -0.45 | -2.75 | -4.32 | -2.75 | -4.32 | -1.88 | -2.40 |
| 2020 | 0.01 | -1.57 | -2.63 | -1.57 | -2.63 | -0.52 | -0.91 |
| 2021 | 0.49 | 1.74 | 0.58 | 1.74 | 0.58 | 1.31 | 1.00 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe -0.05

- Top 1% of name-days: 1139% of the gross P&L (15% of the absolute contributions); top 10 names: -74%.
- Returns clipped at ±30%: gross Sharpe -0.13 (return a year -0.20% against -0.08%).
- Against the market: long side 0.89% a year (Sharpe 0.61), short side -0.97% (Sharpe -0.61; positive = its names lagged the market); long share -1007%. Raw: long 8.56%, short -8.64%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 423% | -0.32% | -0.33 | 0.31 |
| mid | 28% | -0.02% | -0.02 | 0.32 |
| high | -351% | 0.26% | 0.25 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| NAV@2004-01-02 |  | -0.167% | 222.0% | 1550 |
| GME@2004-01-02 | GME | 0.120% | -159.2% | 1420 |
| AVII@2004-01-02 | SRPT | 0.073% | -97.4% | 1513 |
| ADM@2004-01-02 | ADM | -0.071% | 94.5% | 1529 |
| PEGA@2004-01-02 | PEGA | -0.058% | 77.6% | 1490 |
| SIG@2004-11-16 | SIG | 0.056% | -74.0% | 1526 |
| WOR@2004-01-02 | WOR | 0.055% | -72.5% | 1470 |
| APOL@2004-01-02 |  | -0.054% | 71.7% | 748 |
| WDAY@2012-10-12 | WDAY | 0.052% | -69.4% | 1391 |
| MODI@2004-01-02 | MOD | 0.051% | -67.4% | 1169 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-06-08 | NAV@2004-01-02 | NAV | -0.09818 | 17.6% | -1.7308% | 230.3% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00459 | 199.7% | 0.9161% | -121.9% |  |
| 2012-07-06 | NAV@2004-01-02 | NAV | -0.03703 | -15.2% | 0.5621% | -74.8% |  |
| 2012-06-07 | PEGA@2004-01-02 | PEGA | 0.13877 | -4.0% | -0.5591% | 74.4% |  |
| 2012-06-29 | NAV@2004-01-02 | NAV | -0.04049 | 11.0% | -0.4451% | 59.2% |  |
| 2012-06-15 | NAV@2004-01-02 | NAV | -0.05412 | 7.6% | -0.4122% | 54.8% |  |
| 2012-06-21 | MIND@2004-01-02 | MIND | -0.08156 | -5.0% | 0.4112% | -54.7% |  |
| 2012-06-14 | NAV@2004-01-02 | NAV | -0.05591 | 7.3% | -0.4097% | 54.5% |  |
| 2012-06-15 | MIND@2004-01-02 | MIND | -0.08827 | 4.6% | -0.4039% | 53.7% |  |
| 2012-06-08 | MODI@2004-01-02 | MOD | 0.09818 | 3.8% | 0.3770% | -50.2% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.06 | 0.21 | 0.36 |

## Trials

Trials in this window, every evaluation counted: **21,268**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
