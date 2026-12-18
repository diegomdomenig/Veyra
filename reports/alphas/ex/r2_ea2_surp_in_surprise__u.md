# r2_ea2_surp_in_surprise__u

EA2 unscaled: price-scaled surprise less the firm's usual price-scaled surprise (median of the previous 8); linear decay over 42 sessions.

Family EA, catalogue idea EA2; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.16** |
| Sharpe, gross, unsmoothed | 0.16 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.15 / 0.15 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.02 / 0.02 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -319% / 15% / 24% |
| rank IC (1 session ahead), mean | 0.0021 |
| IC information ratio, annualised | 1.23 |
| IC t-stat (Newey-West, 10 lags) | 3.52 |
| years with positive IC | 70% |
| share of names scored exactly 0 (sparse above 50%) | 1% |
| event IC (scored names only), mean / t-stat | 0.0031 / 3.51 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.42 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | -0.46 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.86 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.98 |
| Sharpe, net, traded one session later | -0.80 |
| Sharpe, net of the cost model ($100M) | -1.32 |
| annual return, net of 5 bps | -1.36% |
| daily turnover | 3.1% |
| cost-model cost a year | 1.33% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -0.24% / -0.51% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 96% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.89.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.16 | 0.44 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.16 | 0.44 |
| residual Sharpe after momentum and reversal | 0.15 | 0.49 |
| Sharpe, gross, returns clipped at ±30% | 0.02 | 0.33 |
| rank IC x 100 | 0.21 | 0.24 |
| IC t-stat | 3.52 | 3.62 |
| P&L t-stat, gross, unsmoothed | 0.42 | 1.25 |
| Sharpe, gross, best-net half-life | -0.46 | -0.05 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.86 | -0.40 |
| best-net half-life | 60 | 60 |
| style R² | 0.12 | 0.18 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.16 | **0.15** | 0.04 | -0.02 | 0.02 |
| unsmoothed (h0) | 0.16 | 0.15 | 0.04 | -0.02 | 0.02 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.06 | -0.11 | -0.08 | -0.04 | -0.02 | -0.06 | 0.17 | 0.10 | -0.17 | 0.13 | -0.02 | -0.03 | 0.05 | 0.05 | -0.01 | 0.12 | -0.86 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.98 | 0.16 | -1.71% | 1.74% | 13.8% |
| 2 | -1.23 | -0.33 | -1.94% | 1.18% | 9.3% |
| 5 | -1.39 | -0.64 | -1.97% | 0.83% | 6.6% |
| 10 | -1.33 | -0.73 | -1.84% | 0.60% | 4.8% |
| 20 | -1.14 | -0.64 | -1.63% | 0.48% | 3.8% |
| 40 | -0.93 | -0.50 | -1.43% | 0.42% | 3.3% |
| 60 | -0.86 | -0.46 | -1.36% | 0.39% | 3.1% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.21 | 0.14 | 0.14 | 0.10 | 0.09 | 0.11 | 0.12 | 0.11 | 0.08 | 0.07 | 0.08 | 0.07 | 0.07 | 0.05 | 0.04 | 0.03 | -0.00 | -0.01 | 0.00 | -0.01 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.26 | -1.35 | -1.83 | -1.35 | -1.83 | -1.65 | -1.88 |
| 2013 | 0.37 | 2.93 | 1.25 | 2.93 | 1.25 | 0.19 | -0.38 |
| 2014 | 0.23 | -0.49 | -2.19 | -0.49 | -2.19 | 0.11 | -0.45 |
| 2015 | 0.43 | 1.84 | 0.42 | 1.84 | 0.42 | 0.06 | -0.45 |
| 2016 | 0.41 | 0.66 | -0.75 | 0.66 | -0.75 | -1.90 | -2.39 |
| 2017 | 0.21 | 0.85 | -0.68 | 0.85 | -0.68 | -0.20 | -0.70 |
| 2018 | -0.03 | -1.20 | -2.58 | -1.20 | -2.58 | -2.20 | -2.66 |
| 2019 | -0.28 | -1.77 | -3.23 | -1.77 | -3.23 | -1.48 | -1.95 |
| 2020 | 0.14 | -1.09 | -2.00 | -1.09 | -2.00 | 0.06 | -0.27 |
| 2021 | 0.64 | 2.51 | 1.54 | 2.51 | 1.54 | 1.64 | 1.34 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.16

- Top 1% of name-days: -319% of the gross P&L (15% of the absolute contributions); top 10 names: 24%.
- Returns clipped at ±30%: gross Sharpe 0.02 (return a year 0.03% against 0.27%).
- Against the market: long side 0.91% a year (Sharpe 0.51), short side -0.65% (Sharpe -0.36; positive = its names lagged the market); long share 347%. Raw: long 8.58%, short -8.31%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -130% | -0.35% | -0.32 | 0.34 |
| mid | 19% | 0.05% | 0.05 | 0.32 |
| high | 210% | 0.57% | 0.49 | 0.29 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | 0.286% | 106.0% | 1420 |
| NAV@2004-01-02 |  | -0.176% | -65.2% | 1550 |
| TITN@2007-12-06 | TITN | -0.114% | -42.4% | 646 |
| SIG@2004-11-16 | SIG | 0.075% | 27.7% | 1526 |
| ADM@2004-01-02 | ADM | -0.068% | -25.1% | 1529 |
| AVII@2004-01-02 | SRPT | 0.060% | 22.1% | 1513 |
| ZUMZ@2005-05-06 | ZUMZ | 0.055% | 20.5% | 1489 |
| BBBY@2004-01-02 | BBBY | -0.054% | -20.0% | 1478 |
| MOV@2004-01-02 | MOV | 0.053% | 19.8% | 1569 |
| PEGA@2004-01-02 | PEGA | -0.052% | -19.1% | 1490 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-06-08 | NAV@2004-01-02 | NAV | -0.09732 | 17.6% | -1.7155% | -63.7% |  |
| 2021-01-27 | GME@2004-01-02 | GME | 0.00787 | 134.8% | 1.0618% | 39.4% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00467 | 199.7% | 0.9337% | 34.7% |  |
| 2021-01-26 | GME@2004-01-02 | GME | 0.00867 | 92.7% | 0.8035% | 29.8% |  |
| 2012-06-07 | TITN@2007-12-06 | TITN | 0.03400 | -21.8% | -0.7400% | -27.5% |  |
| 2012-06-07 | PEGA@2004-01-02 | PEGA | 0.14043 | -4.0% | -0.5658% | -21.0% |  |
| 2012-07-06 | NAV@2004-01-02 | NAV | -0.03487 | -15.2% | 0.5292% | 19.7% |  |
| 2021-01-13 | GME@2004-01-02 | GME | 0.00739 | 57.4% | 0.4241% | 15.7% |  |
| 2021-01-22 | GME@2004-01-02 | GME | 0.00816 | 51.1% | 0.4166% | 15.5% |  |
| 2021-01-29 | GME@2004-01-02 | GME | 0.00601 | 67.9% | 0.4082% | 15.2% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.03 | 0.29 | 0.40 |

## Trials

Trials in this window, every evaluation counted: **21,408**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
