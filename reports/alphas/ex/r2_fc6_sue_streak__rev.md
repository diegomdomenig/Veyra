# r2_fc6_sue_streak__rev

The same on revenue: sign(revenue_sue) x min(Lr, 6)/6 x min(|revenue_sue|, 3)/3; held 60 sessions from the release (FC6 c).

Family FU-C, catalogue idea FC6; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.48** |
| Sharpe, gross, unsmoothed | 0.48 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.21 / 0.21 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.56 / 0.56 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -103% / 11% / 9% |
| rank IC (1 session ahead), mean | 0.0090 |
| IC information ratio, annualised | 1.96 |
| IC t-stat (Newey-West, 10 lags) | 5.92 |
| years with positive IC | 90% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0090 / 5.86 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.52 |
| best-net smoothing half-life (sessions) | 10 |
| Sharpe, gross, best-net half-life | 0.46 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.26 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.09 |
| Sharpe, net, traded one session later | 0.26 |
| Sharpe, net of the cost model ($100M) | 0.09 |
| annual return, net of 5 bps | 0.76% |
| daily turnover | 2.5% |
| cost-model cost a year | 0.82% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.33% / -0.02% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 73% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.94.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.48 | 0.30 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.48 | 0.30 |
| residual Sharpe after momentum and reversal | 0.21 | 0.28 |
| Sharpe, gross, returns clipped at ±30% | 0.56 | 0.36 |
| rank IC x 100 | 0.90 | 0.95 |
| IC t-stat | 5.92 | 5.43 |
| P&L t-stat, gross, unsmoothed | 1.52 | 0.98 |
| Sharpe, gross, best-net half-life | 0.46 | 0.28 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.26 | 0.14 |
| best-net half-life | 10 | 20 |
| style R² | 0.77 | 0.76 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.48 | **0.21** | 0.50 | 0.06 | 0.58 |
| unsmoothed (h0) | 0.48 | 0.21 | 0.50 | 0.06 | 0.58 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.05 | -0.15 | 0.22 | 0.03 | -0.03 | 0.10 | 0.66 | -0.10 | 0.53 | 0.07 | -0.44 | -0.42 | -0.29 | -0.33 | 0.58 | 0.77 | -0.22 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.09 | 0.48 | 0.26% | 0.89% | 7.1% |
| 2 | 0.19 | 0.46 | 0.57% | 0.54% | 4.3% |
| 5 | 0.24 | 0.46 | 0.69% | 0.40% | 3.2% |
| 10 | 0.26 | 0.46 | 0.76% | 0.31% | 2.5% |
| 20 | 0.25 | 0.44 | 0.72% | 0.29% | 2.3% |
| 40 | 0.20 | 0.39 | 0.58% | 0.27% | 2.2% |
| 60 | 0.19 | 0.37 | 0.54% | 0.27% | 2.2% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.90 | 0.91 | 0.91 | 0.92 | 0.92 | 0.92 | 0.91 | 0.89 | 0.87 | 0.86 | 0.87 | 0.87 | 0.87 | 0.85 | 0.84 | 0.85 | 0.85 | 0.84 | 0.85 | 0.82 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=10).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.44 | 0.25 | -0.42 | 0.25 | -0.42 | 0.14 | -0.19 |
| 2013 | 0.31 | -0.61 | -1.43 | -0.61 | -1.43 | -0.28 | -0.67 |
| 2014 | 0.73 | 1.26 | 0.44 | 1.26 | 0.44 | 1.67 | 1.28 |
| 2015 | 1.55 | 1.66 | 1.22 | 1.66 | 1.22 | 1.77 | 1.55 |
| 2016 | -0.27 | -1.59 | -1.98 | -1.59 | -1.98 | -1.79 | -1.98 |
| 2017 | 1.79 | 2.55 | 2.01 | 2.55 | 2.01 | 2.69 | 2.45 |
| 2018 | 1.34 | 1.71 | 1.14 | 1.71 | 1.14 | 1.33 | 1.07 |
| 2019 | 0.81 | -0.08 | -0.55 | -0.08 | -0.55 | -0.19 | -0.43 |
| 2020 | 1.18 | 0.48 | 0.27 | 0.48 | 0.27 | 0.55 | 0.42 |
| 2021 | 1.15 | 0.46 | 0.13 | 0.46 | 0.13 | 0.16 | -0.01 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.48

- Top 1% of name-days: -103% of the gross P&L (11% of the absolute contributions); top 10 names: 9%.
- Returns clipped at ±30%: gross Sharpe 0.56 (return a year 1.63% against 1.41%).
- Against the market: long side 1.37% a year (Sharpe 0.77), short side 0.03% (Sharpe 0.02; positive = its names lagged the market); long share 98%. Raw: long 9.24%, short -7.83%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 23% | 0.32% | 0.32 | 0.30 |
| mid | 73% | 1.03% | 0.80 | 0.34 |
| high | 4% | 0.06% | 0.04 | 0.36 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | -0.128% | -9.1% | 1858 |
| W@2014-10-02 | W | 0.045% | 3.2% | 1413 |
| NFLX@2004-01-02 | NFLX | 0.044% | 3.1% | 2371 |
| SGMS@2004-01-02 | SGMS | -0.041% | -2.9% | 2247 |
| MPWR@2004-11-19 | MPWR | 0.037% | 2.6% | 2214 |
| GPAC@2015-10-29 | PRPL | 0.036% | 2.5% | 413 |
| ABMD@2004-01-02 | ABMD | 0.036% | 2.5% | 2252 |
| PTCT@2013-06-20 | PTCT | 0.036% | 2.5% | 1631 |
| FTNT@2009-11-18 | FTNT | 0.034% | 2.4% | 2244 |
| EXAS@2004-01-02 | EXAS | 0.034% | 2.4% | 1767 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-02-24 | GME@2004-01-02 | GME | -0.00318 | 103.9% | -0.3307% | -2.4% |  |
| 2021-01-27 | GME@2004-01-02 | GME | -0.00240 | 134.8% | -0.3231% | -2.3% |  |
| 2021-01-29 | GME@2004-01-02 | GME | -0.00317 | 67.9% | -0.2153% | -1.5% |  |
| 2021-01-26 | GME@2004-01-02 | GME | -0.00226 | 92.7% | -0.2097% | -1.5% |  |
| 2021-02-02 | GME@2004-01-02 | GME | -0.00344 | -60.0% | 0.2063% | 1.5% |  |
| 2021-06-02 | KOSS@2004-01-02 | KOSS | -0.00260 | 68.6% | -0.1782% | -1.3% |  |
| 2021-02-04 | GME@2004-01-02 | GME | -0.00387 | -42.1% | 0.1628% | 1.2% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | -0.00167 | 95.2% | -0.1592% | -1.1% |  |
| 2014-10-06 | SOLR@2008-07-24 | GTAT | -0.00159 | -92.8% | 0.1474% | 1.0% | yes |
| 2016-01-29 | GGC@2004-01-02 | AXLL | -0.00177 | 83.0% | -0.1465% | -1.0% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.90 | 0.95 | 0.85 |

## Trials

Trials in this window, every evaluation counted: **47,980**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
