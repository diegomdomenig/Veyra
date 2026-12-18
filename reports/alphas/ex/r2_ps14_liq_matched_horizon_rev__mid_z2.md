# r2_ps14_liq_matched_horizon_rev__mid_z2

-Z_2 to t-1 only in the middle third of slow.

Family PS, catalogue idea PS14; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=2)** | **0.84** |
| Sharpe, gross, unsmoothed | 0.68 |
| Sharpe, gross, after momentum and reversal (h=2 / h0) | 0.38 / 0.19 |
| Sharpe, gross, returns clipped at ±30% (h=2 / h0) | 0.88 / 0.71 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 75% / 18% / 7% |
| rank IC (1 session ahead), mean | 0.0005 |
| IC information ratio, annualised | 0.22 |
| IC t-stat (Newey-West, 10 lags) | 0.60 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0005 / 0.29 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.76 |
| best-net smoothing half-life (sessions) | 20 |
| Sharpe, gross, best-net half-life | 0.63 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.17 |
| Sharpe, net of 5 bps/side, best-gross half-life | -1.28 |
| Sharpe, net, traded one session later | -0.30 |
| Sharpe, net of the cost model ($100M) | -1.49 |
| annual return, net of 5 bps | -0.55% |
| daily turnover | 18.5% |
| cost-model cost a year | 6.60% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.88% / 1.16% |
| beta to the equal-weighted market | 0.05 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.93.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.84 | 0.79 |
| best-gross half-life | 2 | 2 |
| Sharpe, gross, unsmoothed | 0.68 | 0.57 |
| residual Sharpe after momentum and reversal | 0.38 | 0.44 |
| Sharpe, gross, returns clipped at ±30% | 0.88 | 0.82 |
| rank IC x 100 | 0.05 | 0.13 |
| IC t-stat | 0.60 | 1.20 |
| P&L t-stat, gross, unsmoothed | 1.76 | 1.64 |
| Sharpe, gross, best-net half-life | 0.63 | 0.61 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.17 | -0.03 |
| best-net half-life | 20 | 20 |
| style R² | 0.58 | 0.58 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=2) | 0.84 | **0.38** | -0.05 | 0.81 | 0.75 |
| unsmoothed (h0) | 0.68 | 0.19 | -0.02 | 0.61 | 0.51 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.32 | 0.33 | -0.05 | -0.10 | 0.08 | 0.14 | -0.45 | -0.52 | -0.17 | -0.26 | 0.24 | 0.33 | 0.28 | 0.23 | -0.12 | 0.58 | -1.07 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -3.26 | 0.68 | -10.43% | 12.36% | 98.1% |
| 2 | -1.28 | 0.84 | -4.47% | 7.14% | 56.7% |
| 5 | -0.65 | 0.82 | -2.21% | 4.76% | 37.8% |
| 10 | -0.31 | 0.78 | -1.03% | 3.36% | 26.6% |
| 20 | -0.17 | 0.63 | -0.55% | 2.33% | 18.5% |
| 40 | -0.17 | 0.41 | -0.56% | 1.65% | 13.1% |
| 60 | -0.21 | 0.28 | -0.70% | 1.37% | 10.9% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.05 | 0.11 | 0.04 | -0.11 | -0.02 | 0.01 | 0.02 | -0.06 | -0.17 | -0.05 | 0.11 | 0.16 | -0.01 | -0.10 | -0.04 | 0.03 | 0.09 | -0.03 | 0.01 | -0.06 |

## By year

Sharpe gross / net at the best-gross half-life (h=2), unsmoothed (h0) and at the best-net half-life (h=20).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.31 | 1.43 | -2.54 | 3.11 | -4.59 | 1.44 | 0.27 |
| 2013 | 0.05 | 0.96 | -3.68 | 0.85 | -7.02 | 0.98 | -0.54 |
| 2014 | -0.05 | -0.49 | -3.84 | -0.25 | -6.85 | -0.55 | -1.54 |
| 2015 | 0.42 | 1.51 | -1.71 | 1.82 | -3.99 | -0.56 | -1.49 |
| 2016 | -0.33 | -0.54 | -3.84 | -0.04 | -5.94 | 1.15 | -0.07 |
| 2017 | 0.00 | 0.41 | -3.00 | -0.32 | -7.02 | 0.35 | -0.78 |
| 2018 | -0.08 | 0.02 | -3.20 | -0.40 | -5.93 | -0.21 | -1.18 |
| 2019 | -0.19 | -0.47 | -3.46 | -1.53 | -6.79 | 1.74 | 0.69 |
| 2020 | 0.70 | 2.36 | 1.42 | 2.36 | 0.61 | 0.97 | 0.59 |
| 2021 | -0.30 | 1.19 | -0.60 | -0.06 | -3.36 | 1.41 | 0.63 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=2), gross Sharpe 0.84

- Top 1% of name-days: 75% of the gross P&L (18% of the absolute contributions); top 10 names: 7%.
- Returns clipped at ±30%: gross Sharpe 0.88 (return a year 3.02% against 2.93%).
- Against the market: long side 1.26% a year (Sharpe 0.64), short side 1.66% (Sharpe 0.78; positive = its names lagged the market); long share 43%. Raw: long 9.14%, short -6.21%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 10% | 0.29% | 0.19 | 0.35 |
| mid | 46% | 1.34% | 0.90 | 0.33 |
| high | 44% | 1.30% | 0.96 | 0.32 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| CSTM@2013-05-23 | CSTM | 0.054% | 1.8% | 1702 |
| HYH@2014-11-03 | AVNS | 0.050% | 1.7% | 1524 |
| FB@2012-05-18 | FB | 0.049% | 1.7% | 1817 |
| SWIR@2004-01-02 | SWIR | -0.048% | -1.6% | 1809 |
| HOLI@2008-08-01 | HOLI | 0.047% | 1.6% | 2390 |
| NX@2008-04-24 | NX | 0.047% | 1.6% | 2517 |
| NPO@2004-01-02 | NPO | 0.044% | 1.5% | 2364 |
| SA@2004-04-20 | SA | -0.043% | -1.5% | 2392 |
| BETR@2015-08-05 |  | -0.040% | -1.4% | 306 |
| MDSO@2009-06-25 |  | 0.038% | 1.3% | 1898 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-03-19 | NMRK@2017-12-15 | NMRK | 0.00391 | 66.0% | 0.2579% | 0.9% |  |
| 2017-12-18 | BETR@2015-08-05 | BETR | -0.00349 | 71.6% | -0.2501% | -0.9% |  |
| 2018-11-27 | GSM@2009-07-30 | GSM | 0.00378 | -62.3% | -0.2351% | -0.8% |  |
| 2015-11-02 | HPQ@2004-01-02 | HPQ | 0.00449 | -48.7% | -0.2187% | -0.7% |  |
| 2018-08-09 | MHLD@2008-05-06 | MHLD | 0.00488 | -41.3% | -0.2017% | -0.7% |  |
| 2019-01-07 | LXFT@2013-06-26 | LXFT | 0.00235 | 82.0% | 0.1924% | 0.7% |  |
| 2015-12-17 | TK@2004-01-02 | TK | 0.00328 | -58.4% | -0.1919% | -0.7% |  |
| 2017-04-04 | GNCMA@2004-01-02 | GNCMA | 0.00298 | 62.4% | 0.1858% | 0.6% |  |
| 2014-11-03 | SAPE@2004-01-02 | SAPE | -0.00434 | 42.0% | -0.1826% | -0.6% |  |
| 2021-01-27 | FIZ@2004-01-02 | FIZZ | -0.00440 | 40.2% | -0.1768% | -0.6% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.68

- Top 1% of name-days: 62% of the gross P&L (11% of the absolute contributions); top 10 names: 11%.
- Returns clipped at ±30%: gross Sharpe 0.71 (return a year 2.24% against 2.19%).
- Against the market: long side 0.82% a year (Sharpe 0.44), short side 1.36% (Sharpe 0.67; positive = its names lagged the market); long share 38%. Raw: long 8.70%, short -6.52%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 23% | 0.50% | 0.35 | 0.35 |
| mid | 35% | 0.76% | 0.51 | 0.33 |
| high | 42% | 0.92% | 0.72 | 0.32 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| CSTM@2013-05-23 | CSTM | 0.069% | 3.2% | 1527 |
| PBCT@2007-05-14 | PBCT | 0.062% | 2.8% | 1184 |
| HOLI@2008-08-01 | HOLI | 0.056% | 2.6% | 1847 |
| VNE@2018-07-02 | VNE | 0.050% | 2.3% | 548 |
| AIR@2004-01-02 | AIR | -0.047% | -2.1% | 1703 |
| MFC@2004-01-02 | MFC | 0.047% | 2.1% | 1925 |
| HYH@2014-11-03 | AVNS | 0.047% | 2.1% | 1125 |
| FB@2012-05-18 | FB | 0.044% | 2.0% | 1054 |
| CTRN@2005-05-18 | CTRN | -0.043% | -2.0% | 1503 |
| BETR@2015-08-05 | BETR | -0.043% | -2.0% | 91 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-07-23 | VNE@2018-07-02 | VNE | 0.00510 | 56.4% | 0.2876% | 1.3% |  |
| 2017-12-18 | BETR@2015-08-05 | BETR | -0.00378 | 71.6% | -0.2705% | -1.2% |  |
| 2020-12-09 | ITEK@2015-02-18 | RCKT | 0.00313 | 83.4% | 0.2613% | 1.2% |  |
| 2018-11-27 | GSM@2009-07-30 | GSM | 0.00372 | -62.3% | -0.2319% | -1.1% |  |
| 2020-03-19 | NMRK@2017-12-15 | NMRK | 0.00347 | 66.0% | 0.2288% | 1.0% |  |
| 2017-04-04 | GNCMA@2004-01-02 | GNCMA | 0.00361 | 62.4% | 0.2253% | 1.0% |  |
| 2017-09-26 | AXON@2015-06-11 | AXON | 0.00285 | -73.9% | -0.2107% | -1.0% |  |
| 2015-12-17 | TK@2004-01-02 | TK | 0.00353 | -58.4% | -0.2063% | -0.9% |  |
| 2013-04-05 | RIGL@2004-01-02 | RIGL | -0.00455 | -40.2% | 0.1831% | 0.8% |  |
| 2018-08-09 | MHLD@2008-05-06 | MHLD | 0.00441 | -41.3% | -0.1822% | -0.8% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.21 | 0.08 | 0.23 |

## Trials

Trials in this window, every evaluation counted: **11,776**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
