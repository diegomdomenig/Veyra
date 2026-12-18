# r2_fl73_surprisal_warning_score__brd3p_small

FL73 breadth bucket: -1 for a firm with 3 or more distinct warning kinds (the full set of the main) with an event known on rows t-251 .. t; others 0, sessions with none NaN; the less liquid half only (ranks 1,001-2,000 by 63-session dollar volume through t-1; others neutral).

Family FL, catalogue idea FL73; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.90** |
| Sharpe, gross, unsmoothed | 0.90 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.91 / 0.91 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.86 / 0.86 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -54% / 37% / -25% |
| rank IC (1 session ahead), mean | -0.0021 |
| IC information ratio, annualised | -0.43 |
| IC t-stat (Newey-West, 10 lags) | -1.44 |
| years with positive IC | 40% |
| share of names scored exactly 0 (sparse above 50%) | 97% |
| event IC (scored names only), mean / t-stat | -0.0080 / -2.02 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.92 |
| best-net smoothing half-life (sessions) | 2 |
| Sharpe, gross, best-net half-life | 0.86 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.67 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.66 |
| Sharpe, net, traded one session later | 0.64 |
| Sharpe, net of the cost model ($100M) | 0.11 |
| annual return, net of 5 bps | 2.85% |
| daily turnover | 4.5% |
| cost-model cost a year | 2.96% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.59% / 3.04% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.98.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.90 | 0.80 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.90 | 0.80 |
| residual Sharpe after momentum and reversal | 0.91 | 0.83 |
| Sharpe, gross, returns clipped at ±30% | 0.86 | 0.77 |
| rank IC x 100 | -0.21 | -0.26 |
| IC t-stat | -1.44 | -1.79 |
| P&L t-stat, gross, unsmoothed | 2.92 | 2.60 |
| Sharpe, gross, best-net half-life | 0.86 | 0.77 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.67 | 0.62 |
| best-net half-life | 2 | 2 |
| style R² | 0.02 | 0.05 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.90 | **0.91** | 0.06 | -0.05 | 0.01 |
| unsmoothed (h0) | 0.90 | 0.91 | 0.06 | -0.05 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.05 | -0.04 | -0.01 | 0.05 | -0.03 | -0.06 | 0.05 | 0.06 | 0.06 | 0.03 | -0.07 | -0.06 | -0.04 | -0.08 | 0.04 | 0.02 | 0.77 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.66 | 0.90 | 2.77% | 0.78% | 6.2% |
| 2 | 0.67 | 0.86 | 2.85% | 0.56% | 4.5% |
| 5 | 0.64 | 0.82 | 2.66% | 0.49% | 3.9% |
| 10 | 0.58 | 0.75 | 2.36% | 0.44% | 3.5% |
| 20 | 0.54 | 0.70 | 2.05% | 0.40% | 3.1% |
| 40 | 0.51 | 0.68 | 1.80% | 0.36% | 2.8% |
| 60 | 0.47 | 0.65 | 1.55% | 0.34% | 2.7% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.21 | -0.22 | -0.21 | -0.20 | -0.21 | -0.19 | -0.19 | -0.17 | -0.18 | -0.18 | -0.19 | -0.17 | -0.19 | -0.16 | -0.17 | -0.18 | -0.19 | -0.20 | -0.20 | -0.19 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=2).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.47 | -0.84 | -1.16 | -0.84 | -1.16 | -0.79 | -1.04 |
| 2013 | 0.31 | 3.07 | 2.71 | 3.07 | 2.71 | 3.01 | 2.71 |
| 2014 | -1.04 | 0.61 | 0.27 | 0.61 | 0.27 | 0.60 | 0.32 |
| 2015 | -0.08 | 1.12 | 0.84 | 1.12 | 0.84 | 1.05 | 0.83 |
| 2016 | 0.19 | -0.56 | -0.86 | -0.56 | -0.86 | -0.54 | -0.78 |
| 2017 | -0.36 | 1.79 | 1.52 | 1.79 | 1.52 | 1.57 | 1.37 |
| 2018 | 0.23 | 1.86 | 1.63 | 1.86 | 1.63 | 1.88 | 1.69 |
| 2019 | -0.04 | -0.69 | -0.93 | -0.69 | -0.93 | -0.65 | -0.84 |
| 2020 | 0.03 | 2.12 | 1.94 | 2.12 | 1.94 | 2.09 | 1.95 |
| 2021 | -0.85 | 0.49 | 0.28 | 0.49 | 0.28 | 0.37 | 0.21 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.90

- Top 1% of name-days: -54% of the gross P&L (37% of the absolute contributions); top 10 names: -25%.
- Returns clipped at ±30%: gross Sharpe 0.86 (return a year 3.53% against 3.80%).
- Against the market: long side 0.65% a year (Sharpe 0.27), short side 3.13% (Sharpe 0.67; positive = its names lagged the market); long share 17%. Raw: long 8.52%, short -4.73%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 94% | 3.55% | 0.91 | 0.68 |
| mid | 6% | 0.24% | 0.10 | 0.32 |
| high | 0% | 0.00% | 0.33 | 0.00 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| PLT@2004-01-02 | POLY | -0.480% | -12.6% | 2465 |
| GVA@2004-01-02 | GVA | -0.351% | -9.2% | 2495 |
| PUMP@2017-03-17 | PUMP | 0.300% | 7.9% | 457 |
| CIR@2004-01-02 | CIR | -0.296% | -7.8% | 2454 |
| FLR@2004-01-02 | FLR | -0.295% | -7.8% | 280 |
| RCII@2004-01-02 | RCII | -0.280% | -7.4% | 2195 |
| NTRA@2015-07-02 | NTRA | -0.265% | -7.0% | 423 |
| XON@2013-08-08 |  | 0.256% | 6.7% | 797 |
| BWS@2004-01-02 | CAL | 0.241% | 6.4% | 2517 |
| AEGR@2010-10-22 | AEGR | 0.230% | 6.0% | 385 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-01-25 | AXK@2004-01-02 | AXDX | -0.03628 | 47.6% | -1.7272% | -4.6% |  |
| 2020-03-09 | PUMP@2017-03-17 | PUMP | -0.03031 | -41.8% | 1.2658% | 3.3% |  |
| 2021-08-27 | MWK@2019-06-12 | ATER | -0.02488 | 47.2% | -1.1749% | -3.1% |  |
| 2019-05-21 | CIR@2004-01-02 | CIR | -0.02806 | 40.2% | -1.1292% | -3.0% |  |
| 2020-03-19 | PUMP@2017-03-17 | PUMP | -0.02817 | 39.7% | -1.1194% | -3.0% |  |
| 2021-01-28 | AXK@2004-01-02 | AXDX | -0.03527 | -31.1% | 1.0974% | 2.9% |  |
| 2018-11-07 | MDXG@2013-04-25 | MDXG | -0.02505 | -41.2% | 1.0312% | 2.7% |  |
| 2020-03-18 | HAFC@2004-01-02 | HAFC | -0.02961 | -33.5% | 0.9932% | 2.6% |  |
| 2021-09-13 | IRTC@2016-10-20 | IRTC | -0.02736 | 35.0% | -0.9576% | -2.5% |  |
| 2020-03-16 | PUMP@2017-03-17 | PUMP | -0.02856 | -33.5% | 0.9569% | 2.5% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.02 | -0.09 | 1.93 |

## Trials

Trials in this window, every evaluation counted: **64,486**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
