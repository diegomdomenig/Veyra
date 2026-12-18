# r2_ps18_lowvol_move_rev__mirror_top

Mirror within the more liquid half.

Family PS, catalogue idea PS18; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=2)** | **0.99** |
| Sharpe, gross, unsmoothed | 0.86 |
| Sharpe, gross, after momentum and reversal (h=2 / h0) | 0.69 / 0.39 |
| Sharpe, gross, returns clipped at ±30% (h=2 / h0) | 1.02 / 0.89 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 53% / 14% / -6% |
| rank IC (1 session ahead), mean | 0.0021 |
| IC information ratio, annualised | 0.68 |
| IC t-stat (Newey-West, 10 lags) | 1.97 |
| years with positive IC | 80% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0028 / 1.77 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.30 |
| best-net smoothing half-life (sessions) | 20 |
| Sharpe, gross, best-net half-life | 0.64 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.06 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.63 |
| Sharpe, net, traded one session later | -0.03 |
| Sharpe, net of the cost model ($100M) | -0.15 |
| annual return, net of 5 bps | 0.26% |
| daily turnover | 16.9% |
| cost-model cost a year | 3.02% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.45% / 1.20% |
| beta to the equal-weighted market | 0.06 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.89.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.99 | 0.75 |
| best-gross half-life | 2 | 2 |
| Sharpe, gross, unsmoothed | 0.86 | 0.65 |
| residual Sharpe after momentum and reversal | 0.69 | 0.36 |
| Sharpe, gross, returns clipped at ±30% | 1.02 | 0.78 |
| rank IC x 100 | 0.21 | 0.29 |
| IC t-stat | 1.97 | 2.19 |
| P&L t-stat, gross, unsmoothed | 2.30 | 2.01 |
| Sharpe, gross, best-net half-life | 0.64 | 0.40 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.06 | -0.00 |
| best-net half-life | 20 | 20 |
| style R² | 0.58 | 0.57 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=2) | 0.99 | **0.69** | -0.04 | 0.88 | 0.80 |
| unsmoothed (h0) | 0.86 | 0.39 | -0.01 | 0.73 | 0.65 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.31 | 0.34 | -0.04 | -0.09 | 0.08 | 0.19 | -0.46 | -0.48 | -0.15 | -0.29 | 0.24 | 0.32 | 0.26 | 0.23 | -0.11 | 0.58 | -0.67 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -2.00 | 0.86 | -6.79% | 9.44% | 75.0% |
| 2 | -0.63 | 0.99 | -2.32% | 5.69% | 45.1% |
| 5 | -0.15 | 0.96 | -0.56% | 3.98% | 31.6% |
| 10 | 0.05 | 0.87 | 0.21% | 2.94% | 23.3% |
| 20 | 0.06 | 0.64 | 0.26% | 2.13% | 16.9% |
| 40 | -0.04 | 0.37 | -0.19% | 1.55% | 12.3% |
| 60 | -0.13 | 0.20 | -0.60% | 1.29% | 10.3% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.21 | 0.20 | 0.12 | 0.10 | 0.16 | 0.13 | -0.00 | -0.03 | -0.02 | 0.08 | 0.09 | 0.00 | -0.09 | -0.06 | -0.03 | 0.07 | 0.02 | 0.01 | -0.09 | -0.08 |

## By year

Sharpe gross / net at the best-gross half-life (h=2), unsmoothed (h0) and at the best-net half-life (h=20).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.60 | 2.09 | -0.92 | 2.73 | -2.70 | 2.36 | 1.58 |
| 2013 | 0.43 | 2.78 | -0.74 | 2.32 | -4.16 | 0.97 | -0.01 |
| 2014 | 0.20 | 0.29 | -2.04 | -0.17 | -4.68 | -0.72 | -1.43 |
| 2015 | 0.23 | 0.51 | -1.59 | 1.07 | -2.90 | -0.81 | -1.41 |
| 2016 | -0.07 | 0.33 | -1.96 | 0.41 | -3.47 | 1.54 | 0.68 |
| 2017 | 0.25 | 1.78 | -1.15 | 1.17 | -4.07 | 0.59 | -0.32 |
| 2018 | 0.10 | 1.10 | -1.48 | 0.98 | -3.46 | 0.07 | -0.74 |
| 2019 | -0.24 | 0.27 | -1.90 | -0.47 | -4.59 | 1.83 | 1.05 |
| 2020 | 0.49 | 1.59 | 0.82 | 1.92 | 0.59 | 0.58 | 0.29 |
| 2021 | 0.09 | 0.95 | -0.19 | -0.00 | -2.04 | 1.16 | 0.66 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=2), gross Sharpe 0.99

- Top 1% of name-days: 53% of the gross P&L (14% of the absolute contributions); top 10 names: -6%.
- Returns clipped at ±30%: gross Sharpe 1.02 (return a year 3.68% against 3.62%).
- Against the market: long side 1.85% a year (Sharpe 0.73), short side 1.76% (Sharpe 0.69; positive = its names lagged the market); long share 51%. Raw: long 9.73%, short -6.11%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 0% | 0.00% | 0.33 | 0.00 |
| mid | 41% | 1.47% | 1.05 | 0.34 |
| high | 59% | 2.15% | 0.79 | 0.66 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | -0.092% | -2.5% | 2283 |
| PLNT@2015-08-06 | PLNT | 0.062% | 1.7% | 1158 |
| IPOA@2017-09-29 | SPCE | -0.056% | -1.5% | 518 |
| TDSC@2004-01-02 | DDD | -0.052% | -1.4% | 2266 |
| INHX@2004-06-04 |  | 0.049% | 1.4% | 39 |
| DXC@2017-04-03 | DXC | -0.045% | -1.2% | 945 |
| AVII@2004-01-02 | SRPT | -0.043% | -1.2% | 2327 |
| NXPI@2010-08-06 | NXPI | 0.043% | 1.2% | 2517 |
| SCTY@2012-12-13 |  | -0.041% | -1.1% | 755 |
| X@2004-01-02 | X | -0.041% | -1.1% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-01-09 | INHX@2004-06-04 | INHX | 0.00337 | 140.1% | 0.4723% | 1.3% |  |
| 2021-01-27 | GME@2004-01-02 | GME | -0.00283 | 134.8% | -0.3814% | -1.1% |  |
| 2016-09-16 | NVAX@2004-01-02 | NVAX | -0.00378 | -84.5% | 0.3197% | 0.9% | yes |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00106 | 295.4% | 0.3135% | 0.9% |  |
| 2016-06-29 | TSRO@2012-06-28 | TSRO | -0.00260 | 108.0% | -0.2806% | -0.8% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | -0.00286 | 95.2% | -0.2725% | -0.8% |  |
| 2021-02-02 | GME@2004-01-02 | GME | -0.00448 | -60.0% | 0.2685% | 0.7% |  |
| 2021-01-26 | GME@2004-01-02 | GME | -0.00262 | 92.7% | -0.2431% | -0.7% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | -0.00121 | 199.7% | -0.2416% | -0.7% |  |
| 2012-02-23 | VVUS@2004-01-02 | VVUS | 0.00304 | 77.5% | 0.2358% | 0.7% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.86

- Top 1% of name-days: 43% of the gross P&L (12% of the absolute contributions); top 10 names: -2%.
- Returns clipped at ±30%: gross Sharpe 0.89 (return a year 2.96% against 2.91%).
- Against the market: long side 1.39% a year (Sharpe 0.59), short side 1.51% (Sharpe 0.61; positive = its names lagged the market); long share 48%. Raw: long 9.27%, short -6.36%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 0% | 0.00% | n/a | 0.00 |
| mid | 49% | 1.43% | 1.04 | 0.34 |
| high | 51% | 1.47% | 0.60 | 0.66 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | -0.119% | -4.1% | 2249 |
| ACAD@2004-05-27 | ACAD | 0.058% | 2.0% | 2006 |
| AVII@2004-01-02 | SRPT | -0.056% | -1.9% | 2224 |
| VRX@2004-01-02 | BHC | 0.053% | 1.8% | 2517 |
| PBCT@2007-05-14 | PBCT | 0.051% | 1.8% | 2517 |
| CAKE@2004-01-02 | CAKE | 0.050% | 1.7% | 2445 |
| CRZO@2004-01-02 |  | 0.048% | 1.6% | 2008 |
| TDSC@2004-01-02 | DDD | -0.045% | -1.5% | 1798 |
| HLF@2004-12-16 | HLF | -0.045% | -1.5% | 2483 |
| SCTY@2012-12-13 |  | -0.042% | -1.5% | 750 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00162 | 295.4% | 0.4788% | 1.7% |  |
| 2012-01-09 | INHX@2004-06-04 | INHX | 0.00229 | 140.1% | 0.3210% | 1.1% |  |
| 2021-01-27 | GME@2004-01-02 | GME | -0.00208 | 134.8% | -0.2805% | -1.0% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | -0.00252 | 95.2% | -0.2399% | -0.8% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | -0.00119 | 199.7% | -0.2383% | -0.8% |  |
| 2016-09-16 | NVAX@2004-01-02 | NVAX | -0.00258 | -84.5% | 0.2185% | 0.8% | yes |
| 2016-06-29 | TSRO@2012-06-28 | TSRO | -0.00193 | 108.0% | -0.2089% | -0.7% |  |
| 2021-01-26 | GME@2004-01-02 | GME | -0.00207 | 92.7% | -0.1917% | -0.7% |  |
| 2014-10-06 | SOLR@2008-07-24 | GTAT | -0.00202 | -92.8% | 0.1877% | 0.6% | yes |
| 2016-12-12 | OPHT@2013-09-25 | OPHT | 0.00210 | -86.4% | -0.1812% | -0.6% | yes |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| nan | 0.25 | 0.21 |

## Trials

Trials in this window, every evaluation counted: **17,796**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
