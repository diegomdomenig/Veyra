# r2_fs29_cover_vs_bs_gap__cont01

Continuing-buyback leg with both thresholds at -0.1% (after and inside the quarter); 1 / 0 for other filers in the 42-session hold.

Family FU-S, catalogue idea FS29; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.71** |
| Sharpe, gross, unsmoothed | 0.71 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.84 / 0.84 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.74 / 0.74 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 226% / 23% / 83% |
| rank IC (1 session ahead), mean | -0.0058 |
| IC information ratio, annualised | -1.09 |
| IC t-stat (Newey-West, 10 lags) | -3.50 |
| years with positive IC | 10% |
| share of names scored exactly 0 (sparse above 50%) | 90% |
| event IC (scored names only), mean / t-stat | 0.0015 / 0.39 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.21 |
| best-net smoothing half-life (sessions) | 20 |
| Sharpe, gross, best-net half-life | 0.54 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.18 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.24 |
| Sharpe, net, traded one session later | 0.17 |
| Sharpe, net of the cost model ($100M) | -0.12 |
| annual return, net of 5 bps | 0.32% |
| daily turnover | 3.0% |
| cost-model cost a year | 0.91% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.44% / -0.52% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 35% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.71.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.71 | 0.47 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.71 | 0.47 |
| residual Sharpe after momentum and reversal | 0.84 | 0.55 |
| Sharpe, gross, returns clipped at ±30% | 0.74 | 0.61 |
| rank IC x 100 | -0.58 | -0.07 |
| IC t-stat | -3.50 | -0.44 |
| P&L t-stat, gross, unsmoothed | 2.21 | 1.42 |
| Sharpe, gross, best-net half-life | 0.54 | 0.39 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.18 | 0.15 |
| best-net half-life | 20 | 20 |
| style R² | 0.23 | 0.55 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.71 | **0.84** | -0.12 | -0.02 | 0.05 |
| unsmoothed (h0) | 0.71 | 0.84 | -0.12 | -0.02 | 0.05 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.03 | 0.03 | -0.22 | 0.02 | 0.00 | -0.03 | -0.34 | 0.03 | -0.29 | 0.03 | 0.22 | 0.27 | 0.31 | 0.26 | -0.25 | 0.23 | 0.17 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.24 | 0.71 | -0.57% | 2.04% | 16.2% |
| 2 | -0.30 | 0.57 | -0.67% | 1.72% | 13.6% |
| 5 | -0.21 | 0.60 | -0.44% | 1.45% | 11.5% |
| 10 | -0.06 | 0.57 | -0.11% | 0.91% | 7.3% |
| 20 | 0.18 | 0.54 | 0.32% | 0.37% | 3.0% |
| 40 | 0.13 | 0.47 | 0.22% | 0.32% | 2.5% |
| 60 | 0.08 | 0.41 | 0.13% | 0.30% | 2.3% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.58 | -0.51 | -0.57 | -0.62 | -0.64 | -0.59 | -0.58 | -0.59 | -0.61 | -0.63 | -0.69 | -0.75 | -0.78 | -0.75 | -0.81 | -0.81 | -0.78 | -0.77 | -0.82 | -0.86 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=20).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.79 | 0.80 | -0.04 | 0.80 | -0.04 | 0.21 | -0.19 |
| 2013 | -0.06 | 0.49 | -0.66 | 0.49 | -0.66 | 0.75 | 0.32 |
| 2014 | -0.94 | 0.94 | -0.05 | 0.94 | -0.05 | 1.21 | 0.77 |
| 2015 | -1.14 | 0.43 | -0.50 | 0.43 | -0.50 | -0.09 | -0.42 |
| 2016 | 0.51 | 2.05 | 0.98 | 2.05 | 0.98 | 2.73 | 2.37 |
| 2017 | -0.67 | 0.06 | -1.14 | 0.06 | -1.14 | -0.24 | -0.65 |
| 2018 | -0.16 | 0.07 | -1.06 | 0.07 | -1.06 | -0.07 | -0.48 |
| 2019 | -1.18 | -0.28 | -1.33 | -0.28 | -1.33 | 0.71 | 0.40 |
| 2020 | -0.02 | 1.06 | 0.27 | 1.06 | 0.27 | -0.63 | -0.95 |
| 2021 | -1.32 | 1.16 | 0.39 | 1.16 | 0.39 | 1.11 | 0.82 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.71

- Top 1% of name-days: 226% of the gross P&L (23% of the absolute contributions); top 10 names: 83%.
- Returns clipped at ±30%: gross Sharpe 0.74 (return a year 1.77% against 1.72%).
- Against the market: long side 1.70% a year (Sharpe 0.61), short side -0.00% (Sharpe -0.00; positive = its names lagged the market); long share 100%. Raw: long 9.59%, short -7.87%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 34% | 0.58% | 0.43 | 0.26 |
| mid | 13% | 0.23% | 0.15 | 0.31 |
| high | 53% | 0.92% | 0.55 | 0.43 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| AGO@2004-04-23 | AGO | 0.198% | 11.5% | 1682 |
| WRLD@2004-01-02 | WRLD | 0.166% | 9.7% | 1346 |
| PLCE@2004-01-02 | PLCE | 0.164% | 9.5% | 1649 |
| KMX@2004-01-02 | KMX | 0.150% | 8.7% | 1590 |
| ABMD@2004-01-02 | ABMD | 0.141% | 8.2% | 1685 |
| FLEX@2004-01-02 | FLEX | 0.140% | 8.1% | 1677 |
| LOW@2004-01-02 | LOW | 0.124% | 7.2% | 1636 |
| FFIV@2004-01-02 | FFIV | 0.117% | 6.8% | 1685 |
| BBY@2004-01-02 | BBY | 0.111% | 6.5% | 1623 |
| ZUMZ@2005-05-06 | ZUMZ | 0.111% | 6.5% | 1679 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-10-02 | AGO@2004-04-23 | AGO | 0.06506 | 16.4% | 1.0675% | 6.2% |  |
| 2020-10-02 | HMST@2012-02-10 | HMST | 0.07363 | 12.4% | 0.9130% | 5.3% |  |
| 2021-01-27 | GME@2004-01-02 | GME | -0.00501 | 134.8% | -0.6751% | -3.9% |  |
| 2012-02-02 | GPS@2004-01-02 | GPS | 0.05902 | 10.6% | 0.6281% | 3.7% |  |
| 2021-02-02 | GME@2004-01-02 | GME | -0.00977 | -60.0% | 0.5862% | 3.4% |  |
| 2020-07-15 | AGYS@2004-01-02 | AGYS | 0.11681 | 5.0% | 0.5806% | 3.4% |  |
| 2015-11-02 | HPQ@2004-01-02 | HPQ | 0.01171 | -48.7% | -0.5704% | -3.3% |  |
| 2012-10-26 | DV@2004-01-02 | DV | 0.02230 | 24.9% | 0.5560% | 3.2% |  |
| 2020-07-30 | WRLD@2004-01-02 | WRLD | 0.07431 | 7.2% | 0.5364% | 3.1% |  |
| 2018-01-30 | SMG@2004-01-02 | SMG | 0.03732 | -14.2% | -0.5296% | -3.1% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.52 | -0.33 | -0.42 |

## Trials

Trials in this window, every evaluation counted: **12,280**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
