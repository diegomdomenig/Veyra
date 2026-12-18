# r2_ps18_lowvol_move_rev__top_nt

PS18 main with the trade-count weight, more liquid half.

Family PS, catalogue idea PS18; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=2)** | **1.11** |
| Sharpe, gross, unsmoothed | 0.98 |
| Sharpe, gross, after momentum and reversal (h=2 / h0) | 0.97 / 0.62 |
| Sharpe, gross, returns clipped at ±30% (h=2 / h0) | 1.12 / 1.00 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 65% / 14% / 2% |
| rank IC (1 session ahead), mean | 0.0014 |
| IC information ratio, annualised | 0.44 |
| IC t-stat (Newey-West, 10 lags) | 1.28 |
| years with positive IC | 70% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0020 / 1.22 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.66 |
| best-net smoothing half-life (sessions) | 10 |
| Sharpe, gross, best-net half-life | 0.85 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.02 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.58 |
| Sharpe, net, traded one session later | -0.16 |
| Sharpe, net of the cost model ($100M) | -0.32 |
| annual return, net of 5 bps | 0.06% |
| daily turnover | 23.0% |
| cost-model cost a year | 4.15% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.41% / 1.80% |
| beta to the equal-weighted market | 0.06 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.87.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.11 | 0.81 |
| best-gross half-life | 2 | 2 |
| Sharpe, gross, unsmoothed | 0.98 | 0.73 |
| residual Sharpe after momentum and reversal | 0.97 | 0.51 |
| Sharpe, gross, returns clipped at ±30% | 1.12 | 0.82 |
| rank IC x 100 | 0.14 | 0.23 |
| IC t-stat | 1.28 | 1.66 |
| P&L t-stat, gross, unsmoothed | 2.66 | 2.27 |
| Sharpe, gross, best-net half-life | 0.85 | 0.49 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.02 | -0.04 |
| best-net half-life | 10 | 10 |
| style R² | 0.55 | 0.55 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=2) | 1.11 | **0.97** | -0.05 | 0.84 | 0.79 |
| unsmoothed (h0) | 0.98 | 0.62 | -0.03 | 0.70 | 0.60 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.32 | 0.34 | 0.03 | -0.10 | 0.08 | 0.23 | -0.30 | -0.60 | -0.12 | -0.26 | 0.18 | 0.26 | 0.19 | 0.18 | -0.06 | 0.55 | -0.89 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -2.05 | 0.98 | -6.91% | 9.97% | 79.1% |
| 2 | -0.58 | 1.11 | -2.05% | 5.74% | 45.6% |
| 5 | -0.12 | 1.02 | -0.46% | 3.98% | 31.6% |
| 10 | 0.02 | 0.85 | 0.06% | 2.90% | 23.0% |
| 20 | -0.04 | 0.54 | -0.17% | 2.06% | 16.4% |
| 40 | -0.17 | 0.24 | -0.71% | 1.46% | 11.6% |
| 60 | -0.25 | 0.08 | -1.10% | 1.20% | 9.5% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.14 | 0.13 | 0.09 | 0.04 | 0.10 | 0.08 | -0.07 | -0.08 | -0.05 | 0.06 | 0.07 | -0.02 | -0.15 | -0.14 | -0.03 | 0.05 | 0.00 | -0.06 | -0.16 | -0.14 |

## By year

Sharpe gross / net at the best-gross half-life (h=2), unsmoothed (h0) and at the best-net half-life (h=10).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.47 | 1.87 | -1.17 | 3.01 | -2.72 | 1.86 | 0.55 |
| 2013 | 0.43 | 3.39 | -0.27 | 3.21 | -3.70 | 2.03 | 0.50 |
| 2014 | 0.03 | -0.21 | -2.71 | -0.53 | -5.32 | -0.85 | -1.93 |
| 2015 | 0.22 | 0.61 | -1.50 | 0.89 | -3.13 | -0.63 | -1.54 |
| 2016 | 0.00 | 0.58 | -1.67 | 0.57 | -3.43 | 1.62 | 0.46 |
| 2017 | 0.27 | 2.32 | -0.68 | 1.81 | -3.81 | 1.66 | 0.21 |
| 2018 | -0.12 | 0.50 | -1.97 | 0.27 | -4.21 | 0.32 | -0.81 |
| 2019 | -0.26 | 0.75 | -1.45 | -0.41 | -4.48 | 2.39 | 1.25 |
| 2020 | 0.62 | 1.92 | 1.11 | 2.29 | 0.86 | 0.80 | 0.40 |
| 2021 | -0.27 | 1.01 | -0.20 | 0.20 | -1.95 | 1.26 | 0.60 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=2), gross Sharpe 1.11

- Top 1% of name-days: 65% of the gross P&L (14% of the absolute contributions); top 10 names: 2%.
- Returns clipped at ±30%: gross Sharpe 1.12 (return a year 3.93% against 3.95%).
- Against the market: long side 1.95% a year (Sharpe 0.79), short side 2.00% (Sharpe 0.82; positive = its names lagged the market); long share 49%. Raw: long 9.82%, short -5.87%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 0% | 0.00% | 0.27 | 0.00 |
| mid | 38% | 1.52% | 1.06 | 0.34 |
| high | 61% | 2.43% | 0.95 | 0.66 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| NBL@2004-01-02 |  | 0.049% | 1.3% | 2224 |
| SCTY@2012-12-13 |  | -0.049% | -1.2% | 755 |
| AVII@2004-01-02 | SRPT | -0.048% | -1.2% | 2327 |
| RH@2012-11-02 | RH | -0.045% | -1.1% | 2054 |
| PTEN@2004-01-02 | PTEN | 0.045% | 1.1% | 2075 |
| MOH@2004-01-02 | MOH | 0.044% | 1.1% | 2475 |
| SLCA@2012-02-01 | SLCA | 0.041% | 1.0% | 1663 |
| DXC@2017-04-03 | DXC | -0.041% | -1.0% | 945 |
| CLVS@2011-11-16 | CLVS | 0.041% | 1.0% | 1909 |
| CAKE@2004-01-02 | CAKE | 0.040% | 1.0% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00114 | 295.4% | 0.3363% | 0.9% |  |
| 2016-09-16 | NVAX@2004-01-02 | NVAX | -0.00286 | -84.5% | 0.2419% | 0.6% | yes |
| 2012-10-03 | AVII@2004-01-02 | SRPT | -0.00119 | 199.7% | -0.2368% | -0.6% |  |
| 2020-02-20 | STMP@2004-01-02 | STMP | -0.00330 | 65.5% | -0.2160% | -0.5% |  |
| 2016-06-29 | TSRO@2012-06-28 | TSRO | -0.00197 | 108.0% | -0.2132% | -0.5% |  |
| 2012-01-09 | INHX@2004-06-04 | INHX | 0.00152 | 140.1% | 0.2126% | 0.5% |  |
| 2012-04-19 | HGSI@2004-01-02 | HGSI | 0.00210 | 97.6% | 0.2051% | 0.5% |  |
| 2015-11-02 | HPQ@2004-01-02 | HPQ | 0.00327 | -48.7% | -0.1595% | -0.4% |  |
| 2020-12-07 | KODK@2013-11-01 | KODK | 0.00263 | 59.9% | 0.1578% | 0.4% |  |
| 2019-11-01 | CRC@2014-12-01 | CRC | 0.00312 | 50.1% | 0.1561% | 0.4% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.98

- Top 1% of name-days: 56% of the gross P&L (12% of the absolute contributions); top 10 names: 6%.
- Returns clipped at ±30%: gross Sharpe 1.00 (return a year 3.31% against 3.30%).
- Against the market: long side 1.48% a year (Sharpe 0.63), short side 1.83% (Sharpe 0.77; positive = its names lagged the market); long share 45%. Raw: long 9.36%, short -6.05%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 0% | 0.00% | n/a | 0.00 |
| mid | 37% | 1.24% | 0.88 | 0.34 |
| high | 63% | 2.07% | 0.88 | 0.66 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| CLVS@2011-11-16 | CLVS | 0.059% | 1.8% | 1619 |
| GME@2004-01-02 | GME | -0.054% | -1.6% | 2249 |
| PTEN@2004-01-02 | PTEN | 0.051% | 1.5% | 2062 |
| AEOS@2004-01-02 | AEO | 0.046% | 1.4% | 2517 |
| NBR@2004-01-02 | NBR | 0.045% | 1.4% | 1746 |
| SCTY@2012-12-13 |  | -0.042% | -1.3% | 750 |
| ARWR@2004-09-03 | ARWR | -0.040% | -1.2% | 836 |
| CVNA@2017-04-28 | CVNA | 0.040% | 1.2% | 889 |
| FB@2012-05-18 | FB | 0.039% | 1.2% | 2161 |
| SLCA@2012-02-01 | SLCA | 0.039% | 1.2% | 1472 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00186 | 295.4% | 0.5485% | 1.7% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | -0.00117 | 199.7% | -0.2333% | -0.7% |  |
| 2016-09-16 | NVAX@2004-01-02 | NVAX | -0.00230 | -84.5% | 0.1941% | 0.6% | yes |
| 2016-12-12 | OPHT@2013-09-25 | OPHT | 0.00223 | -86.4% | -0.1926% | -0.6% | yes |
| 2021-02-24 | GME@2004-01-02 | GME | -0.00184 | 103.9% | -0.1910% | -0.6% |  |
| 2020-02-20 | STMP@2004-01-02 | STMP | -0.00266 | 65.5% | -0.1742% | -0.5% |  |
| 2016-06-29 | TSRO@2012-06-28 | TSRO | -0.00157 | 108.0% | -0.1696% | -0.5% |  |
| 2012-01-09 | INHX@2004-06-04 | INHX | 0.00109 | 140.1% | 0.1523% | 0.5% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | -0.00153 | 95.2% | -0.1459% | -0.4% |  |
| 2018-11-02 | PBYI@2012-10-19 | PBYI | 0.00298 | -48.0% | -0.1432% | -0.4% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| nan | 0.15 | 0.19 |

## Trials

Trials in this window, every evaluation counted: **19,070**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
