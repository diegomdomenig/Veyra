# r2_ma15_overnight_macro_gap__rel_f1530_b

Overnight macro gap: the move a stock's within-industry joint exposures to market-purged DUR, CRD, OIL, GLD and USD imply from today's overnight ETF moves, the part not in its own open: ``__rel_f1530`` on PPI, retail sales and GDP sessions only.

Family MA, catalogue idea MA15; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=20)** | **0.68** |
| Sharpe, gross, unsmoothed | 0.33 |
| Sharpe, gross, after momentum and reversal (h=20 / h0) | 0.72 / 0.37 |
| Sharpe, gross, returns clipped at ±30% (h=20 / h0) | 0.69 / 0.34 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 48% / 13% / 3% |
| rank IC (1 session ahead), mean | 0.0013 |
| IC information ratio, annualised | 0.47 |
| IC t-stat (Newey-West, 10 lags) | 0.56 |
| years with positive IC | 60% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0015 / 0.57 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.98 |
| best-net smoothing half-life (sessions) | 40 |
| Sharpe, gross, best-net half-life | 0.67 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.24 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.24 |
| Sharpe, net, traded one session later | 0.26 |
| Sharpe, net of the cost model ($100M) | -0.22 |
| annual return, net of 5 bps | 0.43% |
| daily turnover | 4.0% |
| cost-model cost a year | 1.34% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.10% / 0.09% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 14% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.67.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.68 | 0.40 |
| best-gross half-life | 20 | 10 |
| Sharpe, gross, unsmoothed | 0.33 | 0.36 |
| residual Sharpe after momentum and reversal | 0.72 | 0.68 |
| Sharpe, gross, returns clipped at ±30% | 0.69 | 0.44 |
| rank IC x 100 | 0.13 | 0.23 |
| IC t-stat | 0.56 | 0.72 |
| P&L t-stat, gross, unsmoothed | 0.98 | 1.07 |
| Sharpe, gross, best-net half-life | 0.67 | 0.40 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.24 | 0.03 |
| best-net half-life | 40 | 10 |
| style R² | 0.13 | 0.32 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=20) | 0.68 | **0.72** | 0.09 | -0.06 | 0.06 |
| unsmoothed (h0) | 0.33 | 0.37 | -0.01 | -0.00 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.12 | -0.15 | 0.03 | 0.01 | 0.07 | -0.05 | 0.24 | 0.10 | 0.15 | 0.05 | -0.16 | -0.20 | -0.22 | -0.17 | 0.10 | 0.13 | 0.39 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -3.76 | 0.33 | -3.19% | 3.41% | 27.1% |
| 2 | -2.07 | -0.15 | -3.31% | 2.93% | 23.3% |
| 5 | -0.72 | 0.10 | -1.44% | 1.40% | 11.1% |
| 10 | 0.07 | 0.59 | 0.14% | 0.81% | 6.4% |
| 20 | 0.24 | 0.68 | 0.46% | 0.61% | 4.9% |
| 40 | 0.24 | 0.67 | 0.43% | 0.51% | 4.0% |
| 60 | 0.23 | 0.64 | 0.39% | 0.47% | 3.7% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.13 | -0.22 | -0.23 | 0.06 | 0.31 | 0.02 | 0.18 | 0.10 | 0.24 | 0.14 | -0.01 | -0.15 | 0.33 | -0.24 | 0.35 | 0.31 | -0.27 | 0.09 | 0.20 | 0.36 |

## By year

Sharpe gross / net at the best-gross half-life (h=20), unsmoothed (h0) and at the best-net half-life (h=40).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.52 | 0.41 | -0.49 | 0.44 | -5.53 | 0.10 | -0.68 |
| 2013 | 0.01 | 1.39 | 0.60 | -0.24 | -6.43 | 1.16 | 0.47 |
| 2014 | 0.22 | 1.27 | 0.52 | 0.74 | -6.84 | 1.07 | 0.40 |
| 2015 | 2.23 | 1.45 | 1.10 | 2.32 | -1.63 | 1.45 | 1.10 |
| 2016 | 0.65 | -0.17 | -0.53 | 0.21 | -3.02 | -0.67 | -0.99 |
| 2017 | -0.45 | 0.06 | -0.58 | -1.23 | -6.58 | 0.02 | -0.61 |
| 2018 | -0.76 | 0.23 | -0.42 | -1.97 | -7.43 | 0.47 | -0.07 |
| 2019 | -0.48 | -0.07 | -0.47 | -0.28 | -4.93 | 0.05 | -0.33 |
| 2020 | 0.66 | 2.03 | 1.68 | 1.31 | -0.92 | 2.49 | 2.15 |
| 2021 | -0.84 | 0.39 | 0.05 | -0.53 | -4.62 | 0.30 | -0.06 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=20), gross Sharpe 0.68

- Top 1% of name-days: 48% of the gross P&L (13% of the absolute contributions); top 10 names: 3%.
- Returns clipped at ±30%: gross Sharpe 0.69 (return a year 1.32% against 1.33%).
- Against the market: long side 1.27% a year (Sharpe 0.96), short side 0.05% (Sharpe 0.04; positive = its names lagged the market); long share 96%. Raw: long 9.14%, short -7.81%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 26% | 0.34% | 0.36 | 0.30 |
| mid | 22% | 0.29% | 0.29 | 0.33 |
| high | 53% | 0.70% | 0.67 | 0.38 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| CLF@2004-01-02 | CLF | 0.078% | 5.9% | 2206 |
| OSTK@2004-01-02 | OSTK | -0.063% | -4.7% | 2166 |
| NVAX@2004-01-02 | NVAX | 0.063% | 4.7% | 962 |
| PLUG@2004-01-02 | PLUG | -0.045% | -3.4% | 373 |
| NTLA@2016-05-06 | NTLA | 0.042% | 3.2% | 728 |
| GERN@2004-01-02 | GERN | -0.039% | -3.0% | 64 |
| TROX@2012-06-18 | TROX | 0.039% | 2.9% | 1315 |
| CLNE@2007-05-25 | CLNE | -0.039% | -2.9% | 1119 |
| MTDR@2012-02-02 | MTDR | -0.036% | -2.7% | 1665 |
| SIG@2004-11-16 | SIG | 0.036% | 2.7% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2013-03-28 | ZONA@2004-01-02 | RPRX | 0.00428 | 76.3% | 0.3267% | 2.5% |  |
| 2018-09-27 | GERN@2004-01-02 | GERN | 0.00457 | -62.9% | -0.2875% | -2.2% |  |
| 2016-09-16 | NVAX@2004-01-02 | NVAX | -0.00318 | -84.5% | 0.2692% | 2.0% | yes |
| 2020-03-17 | NVAX@2004-01-02 | NVAX | 0.00656 | 37.5% | 0.2459% | 1.9% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00141 | 171.6% | -0.2427% | -1.8% |  |
| 2020-07-30 | OSTK@2004-01-02 | OSTK | -0.00846 | 25.4% | -0.2152% | -1.6% |  |
| 2020-08-24 | NBR@2004-01-02 | NBR | 0.00929 | 17.8% | 0.1651% | 1.2% |  |
| 2016-04-11 | UEPS@2005-08-03 | UEPS | -0.00520 | 30.5% | -0.1587% | -1.2% |  |
| 2020-08-18 | NBR@2004-01-02 | NBR | 0.00928 | -17.0% | -0.1579% | -1.2% |  |
| 2019-09-16 | ALDR@2014-05-08 | ALDR | 0.00185 | 83.9% | 0.1550% | 1.2% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.33

- Top 1% of name-days: 72% of the gross P&L (11% of the absolute contributions); top 10 names: 6%.
- Returns clipped at ±30%: gross Sharpe 0.34 (return a year 0.26% against 0.25%).
- Against the market: long side 0.00% a year (Sharpe 0.00), short side 0.25% (Sharpe 0.61; positive = its names lagged the market); long share 1%. Raw: long 0.61%, short -0.36%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -17% | -0.04% | -0.12 | 0.04 |
| mid | 79% | 0.20% | 0.60 | 0.05 |
| high | 38% | 0.10% | 0.21 | 0.05 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| NVAX@2004-01-02 | NVAX | -0.016% | -6.2% | 141 |
| SM@2004-01-02 | SM | -0.013% | -5.1% | 330 |
| TCBI@2004-01-02 | TCBI | 0.011% | 4.5% | 360 |
| PENN@2004-01-02 | PENN | 0.011% | 4.4% | 360 |
| PCR@2004-01-02 | TPC | 0.011% | 4.3% | 360 |
| VRX@2004-01-02 | BHC | 0.010% | 4.0% | 360 |
| CFX@2008-05-08 | CFX | 0.010% | 3.9% | 329 |
| CMTL@2004-01-02 | CMTL | 0.009% | 3.7% | 360 |
| MRO@2004-01-02 | MRO | -0.009% | -3.7% | 350 |
| PNFP@2004-01-02 | PNFP | -0.009% | -3.6% | 360 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2016-09-16 | NVAX@2004-01-02 | NVAX | 0.00120 | -84.5% | -0.1018% | -4.0% | yes |
| 2015-06-01 | IMGN@2004-01-02 | IMGN | 0.00109 | 71.9% | 0.0781% | 3.1% |  |
| 2016-06-29 | TSRO@2012-06-28 | TSRO | -0.00060 | 108.0% | -0.0644% | -2.5% |  |
| 2020-03-13 | EQT@2004-01-02 | EQT | 0.00168 | 37.3% | 0.0626% | 2.5% |  |
| 2017-10-30 | CAND@2004-01-02 | ICON | 0.00096 | -62.3% | -0.0597% | -2.4% |  |
| 2020-03-18 | PCR@2004-01-02 | TPC | 0.00098 | 60.8% | 0.0595% | 2.3% |  |
| 2019-06-17 | BID@2004-01-02 | BID | -0.00101 | 58.6% | -0.0591% | -2.3% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00041 | 145.0% | 0.0591% | 2.3% |  |
| 2018-10-29 | RHAT@2004-01-02 | RHT | -0.00122 | 45.4% | -0.0552% | -2.2% |  |
| 2013-07-15 | LEAP@2005-06-29 | LEAP | 0.00048 | 112.4% | 0.0542% | 2.1% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.04 | 0.55 | -0.04 |

## Trials

Trials in this window, every evaluation counted: **26,042**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
