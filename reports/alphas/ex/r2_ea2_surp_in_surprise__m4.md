# r2_ea2_surp_in_surprise__m4

EA2 with the usual surprise as the median of the previous 4 surprises (all 4); linear decay over 42 sessions.

Family EA, catalogue idea EA2; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.12** |
| Sharpe, gross, unsmoothed | 0.12 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.13 / 0.13 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | -0.01 / -0.01 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -350% / 15% / 55% |
| rank IC (1 session ahead), mean | 0.0017 |
| IC information ratio, annualised | 1.16 |
| IC t-stat (Newey-West, 10 lags) | 3.27 |
| years with positive IC | 70% |
| share of names scored exactly 0 (sparse above 50%) | 1% |
| event IC (scored names only), mean / t-stat | 0.0025 / 3.11 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.34 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | -0.30 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.75 |
| Sharpe, net of 5 bps/side, best-gross half-life | -1.18 |
| Sharpe, net, traded one session later | -0.72 |
| Sharpe, net of the cost model ($100M) | -1.24 |
| annual return, net of 5 bps | -1.06% |
| daily turnover | 3.2% |
| cost-model cost a year | 1.27% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -0.00% / -0.44% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 96% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.91.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.12 | 0.15 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.12 | 0.15 |
| residual Sharpe after momentum and reversal | 0.13 | 0.15 |
| Sharpe, gross, returns clipped at ±30% | -0.01 | 0.02 |
| rank IC x 100 | 0.17 | 0.16 |
| IC t-stat | 3.27 | 2.80 |
| P&L t-stat, gross, unsmoothed | 0.34 | 0.43 |
| Sharpe, gross, best-net half-life | -0.30 | -0.10 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.75 | -0.50 |
| best-net half-life | 60 | 60 |
| style R² | 0.09 | 0.12 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.12 | **0.13** | 0.02 | -0.02 | 0.01 |
| unsmoothed (h0) | 0.12 | 0.13 | 0.02 | -0.02 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.04 | -0.09 | -0.04 | -0.04 | -0.00 | -0.04 | 0.16 | 0.09 | -0.13 | 0.11 | -0.05 | -0.04 | 0.02 | 0.05 | -0.02 | 0.09 | -0.75 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.18 | 0.12 | -1.78% | 1.72% | 13.7% |
| 2 | -1.32 | -0.28 | -1.78% | 1.16% | 9.2% |
| 5 | -1.33 | -0.48 | -1.65% | 0.82% | 6.5% |
| 10 | -1.26 | -0.56 | -1.52% | 0.60% | 4.8% |
| 20 | -1.07 | -0.50 | -1.35% | 0.49% | 3.9% |
| 40 | -0.86 | -0.37 | -1.15% | 0.42% | 3.4% |
| 60 | -0.75 | -0.30 | -1.06% | 0.40% | 3.2% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.17 | 0.11 | 0.11 | 0.09 | 0.08 | 0.11 | 0.10 | 0.11 | 0.10 | 0.08 | 0.08 | 0.07 | 0.08 | 0.03 | 0.02 | 0.02 | 0.01 | -0.01 | -0.03 | -0.05 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.20 | -1.06 | -1.57 | -1.06 | -1.57 | -1.51 | -1.77 |
| 2013 | 0.36 | 2.96 | 1.28 | 2.96 | 1.28 | 0.38 | -0.21 |
| 2014 | 0.02 | -0.45 | -2.36 | -0.45 | -2.36 | -0.45 | -1.07 |
| 2015 | 0.45 | 2.14 | 0.54 | 2.14 | 0.54 | 0.12 | -0.44 |
| 2016 | 0.37 | 0.68 | -0.88 | 0.68 | -0.88 | -1.48 | -2.05 |
| 2017 | 0.33 | 1.35 | -0.49 | 1.35 | -0.49 | 0.77 | 0.17 |
| 2018 | 0.04 | -0.95 | -2.50 | -0.95 | -2.50 | -1.46 | -2.00 |
| 2019 | -0.28 | -2.02 | -3.60 | -2.02 | -3.60 | -0.90 | -1.42 |
| 2020 | -0.00 | -1.84 | -2.95 | -1.84 | -2.95 | 0.12 | -0.27 |
| 2021 | 0.49 | 2.54 | 1.15 | 2.54 | 1.15 | 1.41 | 1.02 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.12

- Top 1% of name-days: -350% of the gross P&L (15% of the absolute contributions); top 10 names: 55%.
- Returns clipped at ±30%: gross Sharpe -0.01 (return a year -0.01% against 0.18%).
- Against the market: long side 0.95% a year (Sharpe 0.64), short side -0.78% (Sharpe -0.50; positive = its names lagged the market); long share 553%. Raw: long 8.63%, short -8.44%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -106% | -0.19% | -0.20 | 0.31 |
| mid | -30% | -0.06% | -0.06 | 0.32 |
| high | 236% | 0.44% | 0.40 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | 0.208% | 112.6% | 1420 |
| NAV@2004-01-02 |  | -0.139% | -75.4% | 1550 |
| AVII@2004-01-02 | SRPT | 0.077% | 41.6% | 1513 |
| ADM@2004-01-02 | ADM | -0.069% | -37.6% | 1529 |
| SCHN@2004-01-02 | SCHN | 0.067% | 36.5% | 1596 |
| MODI@2004-01-02 | MOD | 0.059% | 31.9% | 1169 |
| PEGA@2004-01-02 | PEGA | -0.055% | -29.9% | 1490 |
| WOR@2004-01-02 | WOR | 0.054% | 29.5% | 1470 |
| APOL@2004-01-02 |  | -0.052% | -28.2% | 748 |
| OLLI@2015-07-16 | OLLI | -0.049% | -26.3% | 880 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-06-08 | NAV@2004-01-02 | NAV | -0.09818 | 17.6% | -1.7308% | -94.0% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00459 | 199.7% | 0.9161% | 49.7% |  |
| 2021-01-27 | GME@2004-01-02 | GME | 0.00450 | 134.8% | 0.6062% | 32.9% |  |
| 2012-07-06 | NAV@2004-01-02 | NAV | -0.03703 | -15.2% | 0.5621% | 30.5% |  |
| 2012-06-07 | PEGA@2004-01-02 | PEGA | 0.13877 | -4.0% | -0.5591% | -30.4% |  |
| 2021-01-26 | GME@2004-01-02 | GME | 0.00541 | 92.7% | 0.5012% | 27.2% |  |
| 2012-06-29 | NAV@2004-01-02 | NAV | -0.04049 | 11.0% | -0.4451% | -24.2% |  |
| 2012-06-15 | NAV@2004-01-02 | NAV | -0.05412 | 7.6% | -0.4122% | -22.4% |  |
| 2012-06-21 | MIND@2004-01-02 | MIND | -0.08156 | -5.0% | 0.4112% | 22.3% |  |
| 2012-06-14 | NAV@2004-01-02 | NAV | -0.05591 | 7.3% | -0.4097% | -22.2% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.01 | 0.22 | 0.33 |

## Trials

Trials in this window, every evaluation counted: **21,212**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
