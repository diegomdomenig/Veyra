# r2_ps18_lowvol_move_rev__top_rank

PS18 main with the rank weight, more liquid half.

Family PS, catalogue idea PS18; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=2)** | **1.07** |
| Sharpe, gross, unsmoothed | 0.91 |
| Sharpe, gross, after momentum and reversal (h=2 / h0) | 0.85 / 0.50 |
| Sharpe, gross, returns clipped at ±30% (h=2 / h0) | 1.08 / 0.93 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 72% / 14% / 2% |
| rank IC (1 session ahead), mean | 0.0012 |
| IC information ratio, annualised | 0.42 |
| IC t-stat (Newey-West, 10 lags) | 1.20 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0013 / 0.86 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.42 |
| best-net smoothing half-life (sessions) | 10 |
| Sharpe, gross, best-net half-life | 0.84 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.05 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.73 |
| Sharpe, net, traded one session later | -0.22 |
| Sharpe, net of the cost model ($100M) | -0.41 |
| annual return, net of 5 bps | -0.18% |
| daily turnover | 22.9% |
| cost-model cost a year | 4.15% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.28% / 1.68% |
| beta to the equal-weighted market | 0.06 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.86.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.07 | 0.79 |
| best-gross half-life | 2 | 2 |
| Sharpe, gross, unsmoothed | 0.91 | 0.70 |
| residual Sharpe after momentum and reversal | 0.85 | 0.45 |
| Sharpe, gross, returns clipped at ±30% | 1.08 | 0.80 |
| rank IC x 100 | 0.12 | 0.21 |
| IC t-stat | 1.20 | 1.57 |
| P&L t-stat, gross, unsmoothed | 2.42 | 2.15 |
| Sharpe, gross, best-net half-life | 0.84 | 0.48 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.05 | -0.07 |
| best-net half-life | 10 | 10 |
| style R² | 0.54 | 0.55 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=2) | 1.07 | **0.85** | -0.05 | 0.78 | 0.77 |
| unsmoothed (h0) | 0.91 | 0.50 | -0.02 | 0.64 | 0.58 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.32 | 0.34 | 0.05 | -0.10 | 0.07 | 0.24 | -0.29 | -0.60 | -0.12 | -0.25 | 0.17 | 0.26 | 0.17 | 0.18 | -0.05 | 0.54 | -0.97 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -2.31 | 0.91 | -7.29% | 9.91% | 78.6% |
| 2 | -0.73 | 1.07 | -2.44% | 5.76% | 45.7% |
| 5 | -0.22 | 1.01 | -0.75% | 3.98% | 31.6% |
| 10 | -0.05 | 0.84 | -0.18% | 2.88% | 22.9% |
| 20 | -0.10 | 0.52 | -0.38% | 2.04% | 16.2% |
| 40 | -0.23 | 0.21 | -0.88% | 1.44% | 11.4% |
| 60 | -0.31 | 0.05 | -1.24% | 1.18% | 9.4% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.12 | 0.09 | 0.07 | -0.01 | 0.08 | 0.04 | -0.10 | -0.05 | -0.05 | 0.05 | 0.06 | -0.03 | -0.14 | -0.14 | -0.02 | 0.03 | 0.02 | -0.07 | -0.13 | -0.16 |

## By year

Sharpe gross / net at the best-gross half-life (h=2), unsmoothed (h0) and at the best-net half-life (h=10).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.49 | 1.87 | -1.30 | 2.79 | -3.05 | 1.75 | 0.39 |
| 2013 | 0.43 | 3.28 | -0.49 | 2.95 | -4.22 | 1.98 | 0.40 |
| 2014 | -0.01 | -0.30 | -2.89 | -0.63 | -5.49 | -0.90 | -2.02 |
| 2015 | 0.21 | 0.48 | -1.74 | 0.77 | -3.42 | -0.74 | -1.67 |
| 2016 | -0.05 | 0.51 | -1.85 | 0.45 | -3.78 | 1.47 | 0.25 |
| 2017 | 0.27 | 2.72 | -0.55 | 2.25 | -3.70 | 2.02 | 0.42 |
| 2018 | -0.14 | 0.27 | -2.33 | 0.16 | -4.49 | 0.22 | -0.99 |
| 2019 | -0.26 | 0.44 | -1.91 | -0.89 | -5.12 | 2.40 | 1.15 |
| 2020 | 0.74 | 2.12 | 1.24 | 2.42 | 0.87 | 1.01 | 0.56 |
| 2021 | -0.45 | 0.73 | -0.55 | -0.03 | -2.29 | 1.08 | 0.37 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=2), gross Sharpe 1.07

- Top 1% of name-days: 72% of the gross P&L (14% of the absolute contributions); top 10 names: 2%.
- Returns clipped at ±30%: gross Sharpe 1.08 (return a year 3.55% against 3.57%).
- Against the market: long side 1.83% a year (Sharpe 0.73), short side 1.76% (Sharpe 0.78; positive = its names lagged the market); long share 51%. Raw: long 9.69%, short -6.12%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 0% | 0.00% | 0.32 | 0.00 |
| mid | 39% | 1.38% | 1.00 | 0.34 |
| high | 61% | 2.19% | 0.92 | 0.66 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| NBL@2004-01-02 |  | 0.053% | 1.5% | 2224 |
| AVII@2004-01-02 | SRPT | -0.052% | -1.4% | 2327 |
| PTEN@2004-01-02 | PTEN | 0.045% | 1.3% | 2075 |
| SCTY@2012-12-13 |  | -0.044% | -1.2% | 755 |
| MPCw@2011-06-23 | MPC | -0.043% | -1.2% | 2390 |
| RH@2012-11-02 | RH | -0.043% | -1.2% | 2054 |
| VRX@2004-01-02 | BHC | 0.043% | 1.2% | 2517 |
| SLCA@2012-02-01 | SLCA | 0.042% | 1.2% | 1663 |
| WLL@2004-01-02 | WLL | 0.042% | 1.2% | 1968 |
| MOH@2004-01-02 | MOH | 0.040% | 1.1% | 2475 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00144 | 295.4% | 0.4262% | 1.2% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | -0.00131 | 199.7% | -0.2625% | -0.7% |  |
| 2012-04-19 | HGSI@2004-01-02 | HGSI | 0.00239 | 97.6% | 0.2335% | 0.7% |  |
| 2020-02-20 | STMP@2004-01-02 | STMP | -0.00311 | 65.5% | -0.2040% | -0.6% |  |
| 2016-06-29 | TSRO@2012-06-28 | TSRO | -0.00175 | 108.0% | -0.1890% | -0.5% |  |
| 2020-03-19 | CNK@2007-04-24 | CNK | 0.00256 | 73.1% | 0.1870% | 0.5% |  |
| 2019-11-01 | CRC@2014-12-01 | CRC | 0.00333 | 50.1% | 0.1666% | 0.5% |  |
| 2015-11-02 | HPQ@2004-01-02 | HPQ | 0.00336 | -48.7% | -0.1637% | -0.5% |  |
| 2020-12-07 | KODK@2013-11-01 | KODK | 0.00253 | 59.9% | 0.1514% | 0.4% |  |
| 2019-07-31 | TWOU@2014-03-28 | TWOU | 0.00229 | -64.9% | -0.1484% | -0.4% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.91

- Top 1% of name-days: 60% of the gross P&L (12% of the absolute contributions); top 10 names: 4%.
- Returns clipped at ±30%: gross Sharpe 0.93 (return a year 2.86% against 2.87%).
- Against the market: long side 1.39% a year (Sharpe 0.58), short side 1.49% (Sharpe 0.67; positive = its names lagged the market); long share 48%. Raw: long 9.26%, short -6.39%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 0% | 0.00% | n/a | 0.00 |
| mid | 35% | 0.99% | 0.74 | 0.34 |
| high | 65% | 1.87% | 0.85 | 0.66 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| CLVS@2011-11-16 | CLVS | 0.055% | 1.9% | 1619 |
| GME@2004-01-02 | GME | -0.052% | -1.8% | 2249 |
| PTEN@2004-01-02 | PTEN | 0.049% | 1.7% | 2062 |
| CAVM@2007-05-02 |  | 0.045% | 1.6% | 1564 |
| AEOS@2004-01-02 | AEO | 0.044% | 1.5% | 2517 |
| VRX@2004-01-02 | BHC | 0.044% | 1.5% | 2517 |
| NBR@2004-01-02 | NBR | 0.042% | 1.5% | 1746 |
| NUS@2004-01-02 | NUS | -0.041% | -1.4% | 1744 |
| TWTR@2013-11-07 | TWTR | -0.040% | -1.4% | 1802 |
| ARWR@2004-09-03 | ARWR | -0.040% | -1.4% | 836 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00221 | 295.4% | 0.6530% | 2.3% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | -0.00126 | 199.7% | -0.2510% | -0.9% |  |
| 2021-02-24 | GME@2004-01-02 | GME | -0.00197 | 103.9% | -0.2051% | -0.7% |  |
| 2016-12-12 | OPHT@2013-09-25 | OPHT | 0.00215 | -86.4% | -0.1853% | -0.6% | yes |
| 2014-10-13 | SOLR@2008-07-24 | GTAT | -0.00319 | -51.9% | 0.1654% | 0.6% |  |
| 2019-01-24 | PCG@2004-01-02 | PCG | -0.00218 | 74.6% | -0.1622% | -0.6% |  |
| 2020-12-07 | KODK@2013-11-01 | KODK | 0.00244 | 59.9% | 0.1464% | 0.5% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | -0.00152 | 95.2% | -0.1444% | -0.5% |  |
| 2018-11-02 | PBYI@2012-10-19 | PBYI | 0.00296 | -48.0% | -0.1420% | -0.5% |  |
| 2020-03-19 | CNK@2007-04-24 | CNK | 0.00187 | 73.1% | 0.1367% | 0.5% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| nan | 0.10 | 0.13 |

## Trials

Trials in this window, every evaluation counted: **19,182**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
