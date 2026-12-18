# r2_ea2_surp_in_surprise

EA2: consensus EPS surprise over the close before the release less the firm's usual surprise (median of its previous 8, at least 4; else the median of all releases in the trailing 252 sessions), over EA1's scale (std of the previous 8 surprises), clipped at +-6, from the release's known session; linear decay over 42 sessions.

Family EA, catalogue idea EA2; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.11** |
| Sharpe, gross, unsmoothed | 0.11 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.11 / 0.11 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.04 / 0.04 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -452% / 15% / 58% |
| rank IC (1 session ahead), mean | 0.0020 |
| IC information ratio, annualised | 1.26 |
| IC t-stat (Newey-West, 10 lags) | 3.59 |
| years with positive IC | 80% |
| share of names scored exactly 0 (sparse above 50%) | 1% |
| event IC (scored names only), mean / t-stat | 0.0029 / 3.41 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.32 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | -0.45 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.88 |
| Sharpe, net of 5 bps/side, best-gross half-life | -1.15 |
| Sharpe, net, traded one session later | -0.86 |
| Sharpe, net of the cost model ($100M) | -1.34 |
| annual return, net of 5 bps | -1.26% |
| daily turnover | 3.0% |
| cost-model cost a year | 1.22% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -0.01% / -0.64% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 96% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.89.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.11 | 0.16 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.11 | 0.16 |
| residual Sharpe after momentum and reversal | 0.11 | 0.21 |
| Sharpe, gross, returns clipped at ±30% | 0.04 | 0.09 |
| rank IC x 100 | 0.20 | 0.21 |
| IC t-stat | 3.59 | 3.37 |
| P&L t-stat, gross, unsmoothed | 0.32 | 0.46 |
| Sharpe, gross, best-net half-life | -0.45 | -0.21 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.88 | -0.56 |
| best-net half-life | 60 | 60 |
| style R² | 0.12 | 0.21 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.11 | **0.11** | 0.04 | -0.02 | 0.02 |
| unsmoothed (h0) | 0.11 | 0.11 | 0.04 | -0.02 | 0.02 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.05 | -0.11 | -0.08 | -0.04 | 0.00 | -0.06 | 0.19 | 0.08 | -0.14 | 0.13 | -0.04 | -0.04 | 0.04 | 0.04 | -0.00 | 0.12 | -0.92 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.15 | 0.11 | -1.79% | 1.72% | 13.7% |
| 2 | -1.35 | -0.35 | -1.88% | 1.16% | 9.2% |
| 5 | -1.40 | -0.58 | -1.80% | 0.82% | 6.5% |
| 10 | -1.33 | -0.67 | -1.68% | 0.60% | 4.7% |
| 20 | -1.16 | -0.61 | -1.51% | 0.47% | 3.8% |
| 40 | -0.96 | -0.50 | -1.33% | 0.41% | 3.2% |
| 60 | -0.88 | -0.45 | -1.26% | 0.38% | 3.0% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.20 | 0.13 | 0.13 | 0.10 | 0.08 | 0.11 | 0.12 | 0.11 | 0.10 | 0.07 | 0.07 | 0.07 | 0.07 | 0.05 | 0.04 | 0.03 | -0.00 | -0.00 | 0.00 | -0.03 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.20 | -1.06 | -1.57 | -1.06 | -1.57 | -1.51 | -1.77 |
| 2013 | 0.35 | 2.82 | 1.12 | 2.82 | 1.12 | 0.36 | -0.23 |
| 2014 | 0.17 | -0.26 | -2.13 | -0.26 | -2.13 | -0.23 | -0.85 |
| 2015 | 0.41 | 1.82 | 0.26 | 1.82 | 0.26 | 0.15 | -0.41 |
| 2016 | 0.42 | 0.44 | -1.07 | 0.44 | -1.07 | -2.00 | -2.53 |
| 2017 | 0.34 | 1.33 | -0.36 | 1.33 | -0.36 | 0.06 | -0.49 |
| 2018 | 0.05 | -0.75 | -2.22 | -0.75 | -2.22 | -1.53 | -2.04 |
| 2019 | -0.37 | -2.18 | -3.74 | -2.18 | -3.74 | -1.56 | -2.08 |
| 2020 | 0.08 | -1.50 | -2.59 | -1.50 | -2.59 | -0.02 | -0.40 |
| 2021 | 0.56 | 2.26 | 1.00 | 2.26 | 1.00 | 1.42 | 1.07 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.11

- Top 1% of name-days: -452% of the gross P&L (15% of the absolute contributions); top 10 names: 58%.
- Returns clipped at ±30%: gross Sharpe 0.04 (return a year 0.05% against 0.18%).
- Against the market: long side 0.99% a year (Sharpe 0.67), short side -0.82% (Sharpe -0.52; positive = its names lagged the market); long share 586%. Raw: long 8.66%, short -8.49%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -138% | -0.24% | -0.25 | 0.31 |
| mid | 20% | 0.04% | 0.04 | 0.32 |
| high | 218% | 0.38% | 0.36 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| NAV@2004-01-02 |  | -0.166% | -94.4% | 1550 |
| GME@2004-01-02 | GME | 0.158% | 89.8% | 1420 |
| AVII@2004-01-02 | SRPT | 0.075% | 42.5% | 1513 |
| ADM@2004-01-02 | ADM | -0.070% | -40.0% | 1529 |
| PEGA@2004-01-02 | PEGA | -0.057% | -32.5% | 1490 |
| SIG@2004-11-16 | SIG | 0.055% | 31.5% | 1526 |
| MODI@2004-01-02 | MOD | 0.054% | 31.0% | 1169 |
| WOR@2004-01-02 | WOR | 0.054% | 30.7% | 1470 |
| APOL@2004-01-02 |  | -0.052% | -29.7% | 748 |
| ZUMZ@2005-05-06 | ZUMZ | 0.051% | 29.2% | 1489 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-06-08 | NAV@2004-01-02 | NAV | -0.09818 | 17.6% | -1.7308% | -98.5% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00459 | 199.7% | 0.9161% | 52.1% |  |
| 2012-07-06 | NAV@2004-01-02 | NAV | -0.03703 | -15.2% | 0.5621% | 32.0% |  |
| 2012-06-07 | PEGA@2004-01-02 | PEGA | 0.13877 | -4.0% | -0.5591% | -31.8% |  |
| 2012-06-29 | NAV@2004-01-02 | NAV | -0.04049 | 11.0% | -0.4451% | -25.3% |  |
| 2021-01-27 | GME@2004-01-02 | GME | 0.00311 | 134.8% | 0.4196% | 23.9% |  |
| 2012-06-15 | NAV@2004-01-02 | NAV | -0.05412 | 7.6% | -0.4122% | -23.5% |  |
| 2012-06-21 | MIND@2004-01-02 | MIND | -0.08156 | -5.0% | 0.4112% | 23.4% |  |
| 2012-06-14 | NAV@2004-01-02 | NAV | -0.05591 | 7.3% | -0.4097% | -23.3% |  |
| 2012-06-15 | MIND@2004-01-02 | MIND | -0.08827 | 4.6% | -0.4039% | -23.0% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.03 | 0.29 | 0.37 |

## Trials

Trials in this window, every evaluation counted: **21,170**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
