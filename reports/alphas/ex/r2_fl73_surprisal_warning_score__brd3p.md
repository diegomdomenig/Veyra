# r2_fl73_surprisal_warning_score__brd3p

FL73 breadth bucket: -1 for a firm with 3 or more distinct warning kinds (the full set of the main) with an event known on rows t-251 .. t; others 0, sessions with none NaN.

Family FL, catalogue idea FL73; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.92** |
| Sharpe, gross, unsmoothed | 0.92 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.91 / 0.91 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.85 / 0.85 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -90% / 39% / -16% |
| rank IC (1 session ahead), mean | -0.0027 |
| IC information ratio, annualised | -0.53 |
| IC t-stat (Newey-West, 10 lags) | -1.77 |
| years with positive IC | 40% |
| share of names scored exactly 0 (sparse above 50%) | 97% |
| event IC (scored names only), mean / t-stat | -0.0080 / -2.50 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.91 |
| best-net smoothing half-life (sessions) | 2 |
| Sharpe, gross, best-net half-life | 0.90 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.68 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.65 |
| Sharpe, net, traded one session later | 0.66 |
| Sharpe, net of the cost model ($100M) | 0.32 |
| annual return, net of 5 bps | 2.13% |
| daily turnover | 3.6% |
| cost-model cost a year | 1.59% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -0.07% / 2.84% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.93.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.92 | 0.80 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.92 | 0.80 |
| residual Sharpe after momentum and reversal | 0.91 | 0.87 |
| Sharpe, gross, returns clipped at ±30% | 0.85 | 0.76 |
| rank IC x 100 | -0.27 | 0.10 |
| IC t-stat | -1.77 | 0.78 |
| P&L t-stat, gross, unsmoothed | 2.91 | 2.58 |
| Sharpe, gross, best-net half-life | 0.90 | 0.79 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.68 | 0.62 |
| best-net half-life | 2 | 2 |
| style R² | 0.07 | 0.17 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.92 | **0.91** | 0.12 | -0.05 | 0.03 |
| unsmoothed (h0) | 0.92 | 0.91 | 0.12 | -0.05 | 0.03 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.06 | -0.05 | -0.04 | 0.07 | -0.04 | -0.08 | 0.15 | 0.09 | 0.10 | 0.11 | -0.15 | -0.11 | -0.12 | -0.11 | 0.05 | 0.07 | 0.77 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.65 | 0.92 | 2.04% | 0.57% | 4.5% |
| 2 | 0.68 | 0.90 | 2.13% | 0.45% | 3.6% |
| 5 | 0.62 | 0.84 | 1.91% | 0.41% | 3.2% |
| 10 | 0.53 | 0.74 | 1.59% | 0.38% | 3.0% |
| 20 | 0.46 | 0.67 | 1.32% | 0.35% | 2.7% |
| 40 | 0.46 | 0.67 | 1.22% | 0.32% | 2.5% |
| 60 | 0.46 | 0.68 | 1.15% | 0.30% | 2.4% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.27 | -0.26 | -0.28 | -0.30 | -0.32 | -0.30 | -0.28 | -0.24 | -0.25 | -0.23 | -0.21 | -0.18 | -0.20 | -0.17 | -0.17 | -0.16 | -0.17 | -0.17 | -0.17 | -0.18 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=2).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.84 | -0.73 | -1.14 | -0.73 | -1.14 | -0.68 | -1.03 |
| 2013 | 0.10 | 2.34 | 1.89 | 2.34 | 1.89 | 2.36 | 1.98 |
| 2014 | -0.58 | 1.04 | 0.69 | 1.04 | 0.69 | 1.00 | 0.70 |
| 2015 | -0.16 | 1.51 | 1.20 | 1.51 | 1.20 | 1.46 | 1.19 |
| 2016 | 0.23 | -0.46 | -0.76 | -0.46 | -0.76 | -0.45 | -0.71 |
| 2017 | -0.40 | 2.11 | 1.82 | 2.11 | 1.82 | 1.94 | 1.70 |
| 2018 | 0.42 | 2.08 | 1.82 | 2.08 | 1.82 | 2.18 | 1.96 |
| 2019 | -0.07 | -0.79 | -1.07 | -0.79 | -1.07 | -0.85 | -1.09 |
| 2020 | 0.44 | 2.37 | 2.18 | 2.37 | 2.18 | 2.27 | 2.11 |
| 2021 | -1.85 | -0.27 | -0.47 | -0.27 | -0.47 | -0.15 | -0.33 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.92

- Top 1% of name-days: -90% of the gross P&L (39% of the absolute contributions); top 10 names: -16%.
- Returns clipped at ±30%: gross Sharpe 0.85 (return a year 2.58% against 2.86%).
- Against the market: long side -0.04% a year (Sharpe -0.03), short side 2.82% (Sharpe 0.85; positive = its names lagged the market); long share -1%. Raw: long 7.83%, short -4.97%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 69% | 1.97% | 0.84 | 0.36 |
| mid | 14% | 0.40% | 0.19 | 0.32 |
| high | 17% | 0.49% | 0.28 | 0.32 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| PLT@2004-01-02 | POLY | -0.236% | -8.2% | 2517 |
| FLR@2004-01-02 | FLR | -0.235% | -8.2% | 2517 |
| TRGP@2010-12-07 | TRGP | 0.204% | 7.1% | 2517 |
| GVA@2004-01-02 | GVA | -0.201% | -7.0% | 2517 |
| MDP@2004-01-02 |  | 0.199% | 6.9% | 2517 |
| PUMP@2017-03-17 | PUMP | 0.183% | 6.4% | 525 |
| RCII@2004-01-02 | RCII | -0.182% | -6.3% | 2517 |
| NVCR@2015-10-02 | NVCR | -0.180% | -6.3% | 1113 |
| CIR@2004-01-02 | CIR | -0.169% | -5.9% | 2454 |
| GME@2004-01-02 | GME | 0.167% | 5.8% | 2285 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-01-29 | NVAX@2004-01-02 | NVAX | -0.01545 | 64.9% | -1.0023% | -3.5% |  |
| 2020-03-09 | TRGP@2010-12-07 | TRGP | -0.01779 | -52.9% | 0.9410% | 3.3% |  |
| 2021-01-25 | AXK@2004-01-02 | AXDX | -0.01590 | 47.6% | -0.7568% | -2.6% |  |
| 2020-03-09 | PUMP@2017-03-17 | PUMP | -0.01752 | -41.8% | 0.7319% | 2.6% |  |
| 2021-09-13 | MWK@2019-06-12 | ATER | -0.01344 | 52.4% | -0.7042% | -2.5% |  |
| 2021-04-13 | NVCR@2015-10-02 | NVCR | -0.01408 | 49.6% | -0.6987% | -2.4% |  |
| 2020-03-19 | PUMP@2017-03-17 | PUMP | -0.01697 | 39.7% | -0.6743% | -2.4% |  |
| 2020-03-19 | RDN@2004-01-02 | RDN | -0.01695 | 37.3% | -0.6325% | -2.2% |  |
| 2020-05-13 | VREX@2017-01-30 | VREX | -0.01926 | -32.6% | 0.6280% | 2.2% |  |
| 2020-03-18 | TRGP@2010-12-07 | TRGP | -0.01805 | -34.4% | 0.6208% | 2.2% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.17 | -0.31 | -0.19 |

## Trials

Trials in this window, every evaluation counted: **63,394**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
