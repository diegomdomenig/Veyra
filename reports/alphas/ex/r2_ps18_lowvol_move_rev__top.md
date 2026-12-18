# r2_ps18_lowvol_move_rev__top

PS18 main within the more liquid half.

Family PS, catalogue idea PS18; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=2)** | **1.10** |
| Sharpe, gross, unsmoothed | 0.96 |
| Sharpe, gross, after momentum and reversal (h=2 / h0) | 0.94 / 0.58 |
| Sharpe, gross, returns clipped at ±30% (h=2 / h0) | 1.11 / 0.98 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 70% / 14% / 2% |
| rank IC (1 session ahead), mean | 0.0012 |
| IC information ratio, annualised | 0.40 |
| IC t-stat (Newey-West, 10 lags) | 1.14 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 1% |
| event IC (scored names only), mean / t-stat | 0.0019 / 1.14 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.55 |
| best-net smoothing half-life (sessions) | 10 |
| Sharpe, gross, best-net half-life | 0.86 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.01 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.60 |
| Sharpe, net, traded one session later | -0.17 |
| Sharpe, net of the cost model ($100M) | -0.33 |
| annual return, net of 5 bps | 0.03% |
| daily turnover | 23.0% |
| cost-model cost a year | 4.16% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.42% / 1.78% |
| beta to the equal-weighted market | 0.06 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.86.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.10 | 0.81 |
| best-gross half-life | 2 | 2 |
| Sharpe, gross, unsmoothed | 0.96 | 0.72 |
| residual Sharpe after momentum and reversal | 0.94 | 0.50 |
| Sharpe, gross, returns clipped at ±30% | 1.11 | 0.82 |
| rank IC x 100 | 0.12 | 0.22 |
| IC t-stat | 1.14 | 1.58 |
| P&L t-stat, gross, unsmoothed | 2.55 | 2.21 |
| Sharpe, gross, best-net half-life | 0.86 | 0.49 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.01 | -0.04 |
| best-net half-life | 10 | 10 |
| style R² | 0.54 | 0.55 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=2) | 1.10 | **0.94** | -0.04 | 0.83 | 0.79 |
| unsmoothed (h0) | 0.96 | 0.58 | -0.02 | 0.69 | 0.60 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.33 | 0.34 | 0.05 | -0.10 | 0.07 | 0.25 | -0.28 | -0.61 | -0.11 | -0.25 | 0.16 | 0.25 | 0.18 | 0.17 | -0.05 | 0.54 | -0.92 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -2.10 | 0.96 | -6.99% | 9.94% | 78.9% |
| 2 | -0.60 | 1.10 | -2.12% | 5.75% | 45.6% |
| 5 | -0.14 | 1.03 | -0.49% | 3.98% | 31.6% |
| 10 | 0.01 | 0.86 | 0.03% | 2.90% | 23.0% |
| 20 | -0.05 | 0.55 | -0.20% | 2.07% | 16.4% |
| 40 | -0.18 | 0.23 | -0.76% | 1.46% | 11.6% |
| 60 | -0.27 | 0.07 | -1.14% | 1.20% | 9.5% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.12 | 0.13 | 0.08 | 0.03 | 0.10 | 0.05 | -0.08 | -0.06 | -0.05 | 0.07 | 0.07 | -0.01 | -0.14 | -0.13 | -0.03 | 0.05 | -0.00 | -0.07 | -0.14 | -0.13 |

## By year

Sharpe gross / net at the best-gross half-life (h=2), unsmoothed (h0) and at the best-net half-life (h=10).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.49 | 1.82 | -1.27 | 2.91 | -2.81 | 1.79 | 0.46 |
| 2013 | 0.41 | 3.18 | -0.48 | 2.92 | -4.05 | 1.93 | 0.38 |
| 2014 | -0.05 | -0.20 | -2.65 | -0.53 | -5.22 | -0.89 | -1.96 |
| 2015 | 0.21 | 0.60 | -1.54 | 0.85 | -3.18 | -0.60 | -1.51 |
| 2016 | -0.04 | 0.50 | -1.77 | 0.56 | -3.48 | 1.54 | 0.36 |
| 2017 | 0.30 | 2.50 | -0.56 | 2.04 | -3.62 | 1.90 | 0.39 |
| 2018 | -0.13 | 0.45 | -2.06 | 0.26 | -4.21 | 0.35 | -0.83 |
| 2019 | -0.29 | 0.58 | -1.67 | -0.65 | -4.74 | 2.42 | 1.23 |
| 2020 | 0.65 | 2.07 | 1.25 | 2.39 | 0.95 | 0.95 | 0.54 |
| 2021 | -0.32 | 0.92 | -0.31 | 0.10 | -2.06 | 1.14 | 0.46 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=2), gross Sharpe 1.10

- Top 1% of name-days: 70% of the gross P&L (14% of the absolute contributions); top 10 names: 2%.
- Returns clipped at ±30%: gross Sharpe 1.11 (return a year 3.86% against 3.88%).
- Against the market: long side 2.02% a year (Sharpe 0.79), short side 1.88% (Sharpe 0.80; positive = its names lagged the market); long share 52%. Raw: long 9.88%, short -6.00%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 0% | 0.00% | 0.34 | 0.00 |
| mid | 38% | 1.48% | 1.04 | 0.34 |
| high | 62% | 2.40% | 0.95 | 0.66 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| NBL@2004-01-02 |  | 0.049% | 1.3% | 2224 |
| SCTY@2012-12-13 |  | -0.048% | -1.2% | 755 |
| AVII@2004-01-02 | SRPT | -0.047% | -1.2% | 2327 |
| PTEN@2004-01-02 | PTEN | 0.045% | 1.1% | 2075 |
| MOH@2004-01-02 | MOH | 0.043% | 1.1% | 2475 |
| DXC@2017-04-03 | DXC | -0.042% | -1.1% | 945 |
| RH@2012-11-02 | RH | -0.042% | -1.1% | 2054 |
| SLCA@2012-02-01 | SLCA | 0.041% | 1.0% | 1663 |
| VRX@2004-01-02 | BHC | 0.040% | 1.0% | 2517 |
| HZNP@2011-07-28 | HZNP | 0.039% | 1.0% | 1959 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00137 | 295.4% | 0.4052% | 1.0% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | -0.00119 | 199.7% | -0.2367% | -0.6% |  |
| 2016-06-29 | TSRO@2012-06-28 | TSRO | -0.00219 | 108.0% | -0.2363% | -0.6% |  |
| 2020-02-20 | STMP@2004-01-02 | STMP | -0.00335 | 65.5% | -0.2196% | -0.6% |  |
| 2012-04-19 | HGSI@2004-01-02 | HGSI | 0.00222 | 97.6% | 0.2166% | 0.6% |  |
| 2016-09-16 | NVAX@2004-01-02 | NVAX | -0.00214 | -84.5% | 0.1810% | 0.5% | yes |
| 2020-03-19 | CNK@2007-04-24 | CNK | 0.00246 | 73.1% | 0.1795% | 0.5% |  |
| 2019-11-01 | CRC@2014-12-01 | CRC | 0.00328 | 50.1% | 0.1644% | 0.4% |  |
| 2015-11-02 | HPQ@2004-01-02 | HPQ | 0.00329 | -48.7% | -0.1603% | -0.4% |  |
| 2020-12-07 | KODK@2013-11-01 | KODK | 0.00265 | 59.9% | 0.1588% | 0.4% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.96

- Top 1% of name-days: 58% of the gross P&L (12% of the absolute contributions); top 10 names: 8%.
- Returns clipped at ±30%: gross Sharpe 0.98 (return a year 3.20% against 3.20%).
- Against the market: long side 1.51% a year (Sharpe 0.62), short side 1.71% (Sharpe 0.74; positive = its names lagged the market); long share 47%. Raw: long 9.38%, short -6.18%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 0% | 0.00% | n/a | 0.00 |
| mid | 37% | 1.18% | 0.85 | 0.34 |
| high | 63% | 2.03% | 0.86 | 0.66 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | -0.059% | -1.9% | 2249 |
| CLVS@2011-11-16 | CLVS | 0.052% | 1.6% | 1619 |
| PTEN@2004-01-02 | PTEN | 0.049% | 1.5% | 2062 |
| AEOS@2004-01-02 | AEO | 0.046% | 1.4% | 2517 |
| NBR@2004-01-02 | NBR | 0.044% | 1.4% | 1746 |
| VRX@2004-01-02 | BHC | 0.043% | 1.4% | 2517 |
| FB@2012-05-18 | FB | 0.041% | 1.3% | 2161 |
| CAVM@2007-05-02 |  | 0.041% | 1.3% | 1564 |
| SODA@2010-11-03 |  | 0.040% | 1.3% | 808 |
| SCTY@2012-12-13 |  | -0.039% | -1.2% | 750 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00208 | 295.4% | 0.6143% | 1.9% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | -0.00115 | 199.7% | -0.2296% | -0.7% |  |
| 2021-02-24 | GME@2004-01-02 | GME | -0.00192 | 103.9% | -0.1991% | -0.6% |  |
| 2019-01-24 | PCG@2004-01-02 | PCG | -0.00267 | 74.6% | -0.1989% | -0.6% |  |
| 2016-12-12 | OPHT@2013-09-25 | OPHT | 0.00220 | -86.4% | -0.1904% | -0.6% | yes |
| 2016-06-29 | TSRO@2012-06-28 | TSRO | -0.00162 | 108.0% | -0.1745% | -0.5% |  |
| 2020-02-20 | STMP@2004-01-02 | STMP | -0.00256 | 65.5% | -0.1678% | -0.5% |  |
| 2014-10-13 | SOLR@2008-07-24 | GTAT | -0.00322 | -51.9% | 0.1668% | 0.5% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | -0.00163 | 95.2% | -0.1556% | -0.5% |  |
| 2016-09-16 | NVAX@2004-01-02 | NVAX | -0.00176 | -84.5% | 0.1488% | 0.5% | yes |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| nan | 0.13 | 0.16 |

## Trials

Trials in this window, every evaluation counted: **17,726**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
