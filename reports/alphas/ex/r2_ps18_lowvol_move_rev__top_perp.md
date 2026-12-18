# r2_ps18_lowvol_move_rev__top_perp

PS18 main with the move-size-neutral weight, more liquid half.

Family PS, catalogue idea PS18; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=2)** | **1.03** |
| Sharpe, gross, unsmoothed | 0.86 |
| Sharpe, gross, after momentum and reversal (h=2 / h0) | 0.80 / 0.41 |
| Sharpe, gross, returns clipped at ±30% (h=2 / h0) | 1.04 / 0.87 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 69% / 14% / -0% |
| rank IC (1 session ahead), mean | 0.0011 |
| IC information ratio, annualised | 0.36 |
| IC t-stat (Newey-West, 10 lags) | 1.04 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0017 / 1.00 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.27 |
| best-net smoothing half-life (sessions) | 10 |
| Sharpe, gross, best-net half-life | 0.84 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.01 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.64 |
| Sharpe, net, traded one session later | -0.14 |
| Sharpe, net of the cost model ($100M) | -0.31 |
| annual return, net of 5 bps | 0.05% |
| daily turnover | 23.2% |
| cost-model cost a year | 4.16% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.55% / 1.68% |
| beta to the equal-weighted market | 0.06 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.87.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.03 | 0.76 |
| best-gross half-life | 2 | 2 |
| Sharpe, gross, unsmoothed | 0.86 | 0.65 |
| residual Sharpe after momentum and reversal | 0.80 | 0.39 |
| Sharpe, gross, returns clipped at ±30% | 1.04 | 0.77 |
| rank IC x 100 | 0.11 | 0.21 |
| IC t-stat | 1.04 | 1.54 |
| P&L t-stat, gross, unsmoothed | 2.27 | 2.00 |
| Sharpe, gross, best-net half-life | 0.84 | 0.47 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.01 | -0.06 |
| best-net half-life | 10 | 10 |
| style R² | 0.55 | 0.56 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=2) | 1.03 | **0.80** | -0.05 | 0.86 | 0.80 |
| unsmoothed (h0) | 0.86 | 0.41 | -0.02 | 0.71 | 0.62 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.33 | 0.34 | 0.04 | -0.11 | 0.08 | 0.25 | -0.29 | -0.61 | -0.11 | -0.25 | 0.17 | 0.26 | 0.19 | 0.18 | -0.05 | 0.55 | -0.95 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -2.10 | 0.86 | -7.09% | 9.74% | 77.3% |
| 2 | -0.64 | 1.03 | -2.29% | 5.74% | 45.6% |
| 5 | -0.15 | 0.98 | -0.57% | 3.99% | 31.7% |
| 10 | 0.01 | 0.84 | 0.05% | 2.92% | 23.2% |
| 20 | -0.03 | 0.55 | -0.11% | 2.09% | 16.6% |
| 40 | -0.15 | 0.25 | -0.66% | 1.49% | 11.8% |
| 60 | -0.24 | 0.09 | -1.08% | 1.23% | 9.8% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.11 | 0.13 | 0.10 | 0.06 | 0.08 | 0.08 | -0.06 | -0.07 | -0.06 | 0.04 | 0.07 | -0.05 | -0.13 | -0.12 | -0.06 | 0.04 | -0.02 | -0.02 | -0.11 | -0.13 |

## By year

Sharpe gross / net at the best-gross half-life (h=2), unsmoothed (h0) and at the best-net half-life (h=10).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.51 | 1.83 | -1.23 | 2.68 | -2.90 | 2.02 | 0.72 |
| 2013 | 0.38 | 2.96 | -0.64 | 2.48 | -4.28 | 1.77 | 0.29 |
| 2014 | -0.07 | -0.14 | -2.52 | -0.67 | -5.19 | -0.83 | -1.86 |
| 2015 | 0.16 | 0.52 | -1.57 | 0.87 | -3.09 | -0.66 | -1.55 |
| 2016 | -0.08 | 0.51 | -1.75 | 0.44 | -3.41 | 1.57 | 0.39 |
| 2017 | 0.31 | 2.12 | -0.84 | 1.70 | -3.70 | 1.45 | 0.00 |
| 2018 | -0.09 | 0.53 | -1.97 | 0.36 | -3.96 | 0.32 | -0.84 |
| 2019 | -0.32 | 0.23 | -1.95 | -0.83 | -4.85 | 2.05 | 0.91 |
| 2020 | 0.66 | 1.93 | 1.12 | 2.23 | 0.83 | 0.97 | 0.57 |
| 2021 | -0.32 | 1.00 | -0.20 | 0.11 | -1.99 | 1.31 | 0.66 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=2), gross Sharpe 1.03

- Top 1% of name-days: 69% of the gross P&L (14% of the absolute contributions); top 10 names: -0%.
- Returns clipped at ±30%: gross Sharpe 1.04 (return a year 3.68% against 3.70%).
- Against the market: long side 1.93% a year (Sharpe 0.75), short side 1.78% (Sharpe 0.75; positive = its names lagged the market); long share 52%. Raw: long 9.80%, short -6.10%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 0% | 0.00% | 0.33 | 0.00 |
| mid | 40% | 1.47% | 1.03 | 0.34 |
| high | 60% | 2.23% | 0.86 | 0.66 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| SCTY@2012-12-13 |  | -0.045% | -1.2% | 755 |
| DXC@2017-04-03 | DXC | -0.043% | -1.2% | 945 |
| AVII@2004-01-02 | SRPT | -0.041% | -1.1% | 2327 |
| SLCA@2012-02-01 | SLCA | 0.041% | 1.1% | 1663 |
| PTEN@2004-01-02 | PTEN | 0.041% | 1.1% | 2075 |
| RH@2012-11-02 | RH | -0.040% | -1.1% | 2054 |
| NBL@2004-01-02 |  | 0.039% | 1.0% | 2224 |
| MOH@2004-01-02 | MOH | 0.037% | 1.0% | 2475 |
| UNFI@2004-01-02 | UNFI | -0.037% | -1.0% | 2305 |
| UAUA@2006-02-02 | UAL | 0.037% | 1.0% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00123 | 295.4% | 0.3639% | 1.0% |  |
| 2016-06-29 | TSRO@2012-06-28 | TSRO | -0.00242 | 108.0% | -0.2615% | -0.7% |  |
| 2016-09-16 | NVAX@2004-01-02 | NVAX | -0.00287 | -84.5% | 0.2424% | 0.7% | yes |
| 2020-02-20 | STMP@2004-01-02 | STMP | -0.00315 | 65.5% | -0.2061% | -0.6% |  |
| 2012-04-19 | HGSI@2004-01-02 | HGSI | 0.00208 | 97.6% | 0.2028% | 0.5% |  |
| 2014-10-13 | SOLR@2008-07-24 | GTAT | -0.00367 | -51.9% | 0.1902% | 0.5% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | -0.00093 | 199.7% | -0.1856% | -0.5% |  |
| 2020-03-19 | CNK@2007-04-24 | CNK | 0.00235 | 73.1% | 0.1716% | 0.5% |  |
| 2021-01-27 | GME@2004-01-02 | GME | -0.00121 | 134.8% | -0.1625% | -0.4% |  |
| 2020-12-07 | KODK@2013-11-01 | KODK | 0.00253 | 59.9% | 0.1515% | 0.4% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.86

- Top 1% of name-days: 59% of the gross P&L (12% of the absolute contributions); top 10 names: 9%.
- Returns clipped at ±30%: gross Sharpe 0.87 (return a year 2.89% against 2.90%).
- Against the market: long side 1.42% a year (Sharpe 0.58), short side 1.49% (Sharpe 0.64; positive = its names lagged the market); long share 49%. Raw: long 9.29%, short -6.39%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 0% | 0.00% | n/a | 0.00 |
| mid | 41% | 1.19% | 0.85 | 0.34 |
| high | 59% | 1.71% | 0.72 | 0.66 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | -0.068% | -2.4% | 2249 |
| AEOS@2004-01-02 | AEO | 0.053% | 1.8% | 2517 |
| PTEN@2004-01-02 | PTEN | 0.050% | 1.7% | 2062 |
| CLVS@2011-11-16 | CLVS | 0.049% | 1.7% | 1619 |
| VRX@2004-01-02 | BHC | 0.047% | 1.6% | 2517 |
| PBCT@2007-05-14 | PBCT | 0.042% | 1.4% | 2517 |
| FB@2012-05-18 | FB | 0.041% | 1.4% | 2161 |
| CRZO@2004-01-02 |  | 0.039% | 1.3% | 2008 |
| NUS@2004-01-02 | NUS | -0.037% | -1.3% | 1744 |
| NBR@2004-01-02 | NBR | 0.037% | 1.3% | 1746 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00194 | 295.4% | 0.5723% | 2.0% |  |
| 2019-01-24 | PCG@2004-01-02 | PCG | -0.00268 | 74.6% | -0.2000% | -0.7% |  |
| 2016-06-29 | TSRO@2012-06-28 | TSRO | -0.00180 | 108.0% | -0.1940% | -0.7% |  |
| 2016-12-12 | OPHT@2013-09-25 | OPHT | 0.00217 | -86.4% | -0.1871% | -0.6% | yes |
| 2021-02-24 | GME@2004-01-02 | GME | -0.00176 | 103.9% | -0.1827% | -0.6% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | -0.00091 | 199.7% | -0.1816% | -0.6% |  |
| 2020-02-20 | STMP@2004-01-02 | STMP | -0.00265 | 65.5% | -0.1735% | -0.6% |  |
| 2014-10-13 | SOLR@2008-07-24 | GTAT | -0.00332 | -51.9% | 0.1722% | 0.6% |  |
| 2016-09-16 | NVAX@2004-01-02 | NVAX | -0.00198 | -84.5% | 0.1672% | 0.6% | yes |
| 2021-06-02 | AMC@2013-12-18 | AMC | -0.00174 | 95.2% | -0.1660% | -0.6% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| nan | 0.11 | 0.13 |

## Trials

Trials in this window, every evaluation counted: **19,112**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
