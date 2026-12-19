# r2_fc32_cash_confirmation__rev_fade

__fade with revenue_sue in place of eps_sue: |r| c, r = clip(revenue_sue, +-3) / 3; held 60 sessions from the 10-Q; other names neutral; no position on sessions with fewer than 50 live names.

Family FU-C, catalogue idea FC32; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.64** |
| Sharpe, gross, unsmoothed | 0.64 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.50 / 0.50 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.70 / 0.70 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -78% / 12% / 21% |
| rank IC (1 session ahead), mean | 0.0037 |
| IC information ratio, annualised | 2.12 |
| IC t-stat (Newey-West, 10 lags) | 6.00 |
| years with positive IC | 80% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0054 / 6.59 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.96 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.59 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.22 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.21 |
| Sharpe, net, traded one session later | 0.21 |
| Sharpe, net of the cost model ($100M) | -0.05 |
| annual return, net of 5 bps | 0.35% |
| daily turnover | 2.8% |
| cost-model cost a year | 0.79% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.11% / -0.16% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.94.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.64 | 0.47 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.64 | 0.47 |
| residual Sharpe after momentum and reversal | 0.50 | 0.47 |
| Sharpe, gross, returns clipped at ±30% | 0.70 | 0.52 |
| rank IC x 100 | 0.37 | 0.39 |
| IC t-stat | 6.00 | 6.03 |
| P&L t-stat, gross, unsmoothed | 1.96 | 1.43 |
| Sharpe, gross, best-net half-life | 0.59 | 0.42 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.22 | 0.07 |
| best-net half-life | 60 | 40 |
| style R² | 0.37 | 0.41 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.64 | **0.50** | 0.17 | 0.00 | 0.27 |
| unsmoothed (h0) | 0.64 | 0.50 | 0.17 | 0.00 | 0.27 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.09 | -0.15 | 0.04 | 0.01 | -0.03 | -0.10 | 0.53 | 0.03 | 0.19 | 0.11 | -0.19 | -0.22 | -0.09 | -0.16 | 0.32 | 0.37 | 0.21 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.21 | 0.64 | -0.32% | 1.01% | 8.0% |
| 2 | -0.28 | 0.36 | -0.42% | 0.71% | 5.6% |
| 5 | -0.22 | 0.33 | -0.33% | 0.56% | 4.5% |
| 10 | -0.08 | 0.41 | -0.11% | 0.48% | 3.8% |
| 20 | 0.10 | 0.54 | 0.14% | 0.42% | 3.4% |
| 40 | 0.21 | 0.61 | 0.33% | 0.37% | 3.0% |
| 60 | 0.22 | 0.59 | 0.35% | 0.35% | 2.8% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.37 | 0.31 | 0.29 | 0.28 | 0.26 | 0.26 | 0.25 | 0.26 | 0.26 | 0.28 | 0.27 | 0.26 | 0.27 | 0.28 | 0.27 | 0.27 | 0.27 | 0.27 | 0.26 | 0.27 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.50 | 2.51 | 1.68 | 2.51 | 1.68 | 2.78 | 2.43 |
| 2013 | 0.10 | -1.35 | -2.67 | -1.35 | -2.67 | 0.06 | -0.48 |
| 2014 | 0.35 | 1.47 | 0.27 | 1.47 | 0.27 | 0.51 | -0.03 |
| 2015 | 0.67 | 2.26 | 1.22 | 2.26 | 1.22 | 1.50 | 1.09 |
| 2016 | 0.35 | 0.11 | -0.92 | 0.11 | -0.92 | 0.16 | -0.27 |
| 2017 | 0.68 | 0.92 | -0.07 | 0.92 | -0.07 | 0.57 | 0.23 |
| 2018 | 0.51 | 2.08 | 1.12 | 2.08 | 1.12 | 1.60 | 1.21 |
| 2019 | -0.23 | -1.59 | -2.68 | -1.59 | -2.68 | -1.91 | -2.34 |
| 2020 | -0.00 | -1.46 | -1.94 | -1.46 | -1.94 | -0.88 | -1.15 |
| 2021 | 0.81 | 2.90 | 2.06 | 2.90 | 2.06 | 1.82 | 1.50 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.64

- Top 1% of name-days: -78% of the gross P&L (12% of the absolute contributions); top 10 names: 21%.
- Returns clipped at ±30%: gross Sharpe 0.70 (return a year 1.01% against 0.95%).
- Against the market: long side 1.03% a year (Sharpe 0.80), short side -0.09% (Sharpe -0.08; positive = its names lagged the market); long share 109%. Raw: long 8.90%, short -7.95%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 28% | 0.26% | 0.36 | 0.27 |
| mid | 33% | 0.31% | 0.38 | 0.32 |
| high | 40% | 0.37% | 0.42 | 0.41 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | -0.069% | -7.3% | 1858 |
| ANR@2005-02-15 | ANR | 0.047% | 5.0% | 503 |
| KMRT@2004-01-02 | SHLD | 0.044% | 4.7% | 1333 |
| HPQ@2004-01-02 | HPQ | 0.044% | 4.7% | 2334 |
| CD@2004-01-02 | CAR | -0.037% | -3.9% | 2172 |
| AAPL@2004-01-02 | AAPL | 0.035% | 3.7% | 2391 |
| GMCR@2004-01-02 |  | 0.035% | 3.7% | 778 |
| NVAX@2004-01-02 | NVAX | 0.033% | 3.5% | 878 |
| NVCR@2015-10-02 | NVCR | 0.033% | 3.5% | 937 |
| CRS@2004-01-02 | CRS | 0.033% | 3.4% | 2074 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-02-24 | GME@2004-01-02 | GME | -0.00334 | 103.9% | -0.3469% | -3.7% |  |
| 2021-01-27 | GME@2004-01-02 | GME | -0.00152 | 134.8% | -0.2043% | -2.2% |  |
| 2016-08-08 | MFRM@2011-11-18 | MFRM | -0.00139 | 114.4% | -0.1595% | -1.7% |  |
| 2012-02-14 | BKS@2004-01-02 | BKS | 0.01656 | 9.3% | 0.1536% | 1.6% |  |
| 2014-02-20 | CONN@2004-01-02 | CONN | -0.00327 | -42.8% | 0.1400% | 1.5% |  |
| 2021-01-26 | GME@2004-01-02 | GME | -0.00146 | 92.7% | -0.1354% | -1.4% |  |
| 2012-07-26 | WDC@2004-01-02 | WDC | 0.00639 | 20.9% | 0.1338% | 1.4% |  |
| 2021-02-02 | GME@2004-01-02 | GME | -0.00207 | -60.0% | 0.1242% | 1.3% |  |
| 2013-02-08 | NUAN@2004-01-02 | NUAN | 0.00664 | -18.5% | -0.1231% | -1.3% |  |
| 2021-01-29 | GME@2004-01-02 | GME | -0.00178 | 67.9% | -0.1210% | -1.3% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.33 | 0.38 | 0.44 |

## Trials

Trials in this window, every evaluation counted: **79,081**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
