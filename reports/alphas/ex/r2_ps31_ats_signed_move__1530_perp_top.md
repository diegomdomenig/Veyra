# r2_ps31_ats_signed_move__1530_perp_top

__1530_perp within the more liquid half.

Family PS, catalogue idea PS31; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=20)** | **0.30** |
| Sharpe, gross, unsmoothed | 0.27 |
| Sharpe, gross, after momentum and reversal (h=20 / h0) | -0.02 / 0.05 |
| Sharpe, gross, returns clipped at ±30% (h=20 / h0) | 0.35 / 0.28 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 65% / 15% / 26% |
| rank IC (1 session ahead), mean | 0.0005 |
| IC information ratio, annualised | 0.31 |
| IC t-stat (Newey-West, 10 lags) | 0.95 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0010 / 1.34 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.84 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.23 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.63 |
| Sharpe, net of 5 bps/side, best-gross half-life | -1.12 |
| Sharpe, net, traded one session later | -0.66 |
| Sharpe, net of the cost model ($100M) | -0.88 |
| annual return, net of 5 bps | -1.14% |
| daily turnover | 10.4% |
| cost-model cost a year | 1.76% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.29% / 0.13% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.84.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.30 | 0.16 |
| best-gross half-life | 20 | 0 |
| Sharpe, gross, unsmoothed | 0.27 | 0.16 |
| residual Sharpe after momentum and reversal | -0.02 | -0.01 |
| Sharpe, gross, returns clipped at ±30% | 0.35 | 0.16 |
| rank IC x 100 | 0.05 | 0.04 |
| IC t-stat | 0.95 | 0.64 |
| P&L t-stat, gross, unsmoothed | 0.84 | 0.50 |
| Sharpe, gross, best-net half-life | 0.23 | 0.13 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.63 | -0.40 |
| best-net half-life | 60 | 60 |
| style R² | 0.24 | 0.57 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=20) | 0.30 | **-0.02** | 0.07 | 0.15 | 0.13 |
| unsmoothed (h0) | 0.27 | 0.05 | 0.03 | 0.11 | 0.07 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.13 | 0.14 | 0.31 | -0.02 | -0.06 | 0.22 | 0.16 | -0.28 | 0.20 | -0.04 | -0.13 | -0.02 | -0.10 | -0.07 | 0.24 | 0.24 | -1.13 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -6.60 | 0.27 | -10.68% | 10.88% | 86.3% |
| 2 | -3.72 | 0.13 | -6.27% | 6.23% | 49.5% |
| 5 | -2.49 | 0.18 | -4.25% | 4.30% | 34.2% |
| 10 | -1.69 | 0.27 | -2.92% | 3.14% | 24.9% |
| 20 | -1.12 | 0.30 | -1.97% | 2.24% | 17.8% |
| 40 | -0.77 | 0.27 | -1.37% | 1.59% | 12.7% |
| 60 | -0.63 | 0.23 | -1.14% | 1.31% | 10.4% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.05 | -0.03 | -0.02 | 0.03 | -0.03 | 0.05 | 0.02 | 0.01 | -0.01 | -0.01 | 0.02 | 0.05 | 0.13 | 0.04 | -0.02 | -0.01 | 0.04 | 0.09 | 0.10 | 0.08 |

## By year

Sharpe gross / net at the best-gross half-life (h=20), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.06 | 0.32 | -1.62 | 0.04 | -8.56 | 0.82 | -0.33 |
| 2013 | 0.06 | 0.26 | -1.57 | -0.62 | -9.46 | 0.71 | -0.45 |
| 2014 | 0.19 | -1.38 | -2.56 | 0.13 | -6.72 | -1.44 | -2.21 |
| 2015 | -0.08 | -0.27 | -1.70 | 0.12 | -7.14 | -0.40 | -1.26 |
| 2016 | -0.18 | 0.09 | -1.70 | 0.44 | -7.09 | -0.07 | -1.20 |
| 2017 | 0.13 | 1.68 | -0.45 | 1.29 | -9.24 | 2.09 | 0.77 |
| 2018 | 0.28 | 0.64 | -1.27 | 1.43 | -6.43 | -0.03 | -1.21 |
| 2019 | -0.06 | -0.98 | -2.76 | -0.18 | -8.84 | -0.81 | -1.86 |
| 2020 | 0.30 | 2.08 | 1.08 | 0.73 | -3.81 | 1.74 | 1.14 |
| 2021 | -0.11 | 0.43 | -0.52 | -0.36 | -5.35 | 0.02 | -0.53 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=20), gross Sharpe 0.30

- Top 1% of name-days: 65% of the gross P&L (15% of the absolute contributions); top 10 names: 26%.
- Returns clipped at ±30%: gross Sharpe 0.35 (return a year 0.60% against 0.53%).
- Against the market: long side 0.37% a year (Sharpe 0.17), short side 0.15% (Sharpe 0.09; positive = its names lagged the market); long share 71%. Raw: long 8.23%, short -7.71%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 5% | 0.03% | 0.52 | 0.00 |
| mid | 1% | 0.01% | 0.01 | 0.35 |
| high | 94% | 0.49% | 0.34 | 0.64 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| SHOP@2015-05-21 | SHOP | 0.083% | 15.8% | 1358 |
| WIX@2013-11-06 | WIX | 0.054% | 10.3% | 1195 |
| FD@2004-01-02 | M | -0.053% | -10.1% | 2496 |
| TTD@2016-09-21 | TTD | 0.051% | 9.7% | 1034 |
| WLL@2004-01-02 | WLL | 0.049% | 9.3% | 1971 |
| OAS@2010-06-17 | OAS | -0.048% | -9.2% | 1907 |
| ENPH@2012-03-30 | ENPH | 0.048% | 9.1% | 653 |
| BCEI@2011-12-15 | BCEI | -0.046% | -8.7% | 702 |
| TDSC@2004-01-02 | DDD | -0.045% | -8.5% | 2398 |
| TSLA@2010-06-29 | TSLA | 0.043% | 8.2% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-01-27 | GME@2004-01-02 | GME | -0.00186 | 134.8% | -0.2507% | -4.8% |  |
| 2014-10-06 | SOLR@2008-07-24 | GTAT | 0.00222 | -92.8% | -0.2056% | -3.9% | yes |
| 2020-02-19 | ENPH@2012-03-30 | ENPH | 0.00410 | 42.4% | 0.1742% | 3.3% |  |
| 2012-07-18 | MVSN@2004-01-02 | ROVI | 0.00386 | -43.3% | -0.1671% | -3.2% |  |
| 2020-03-09 | SM@2004-01-02 | SM | 0.00264 | -61.3% | -0.1617% | -3.1% |  |
| 2021-01-29 | GME@2004-01-02 | GME | -0.00236 | 67.9% | -0.1601% | -3.1% |  |
| 2020-03-16 | MGG@2004-01-02 | MGM | 0.00462 | -33.6% | -0.1553% | -3.0% |  |
| 2020-03-24 | ERI@2014-09-22 | ERI | 0.00344 | 44.2% | 0.1519% | 2.9% |  |
| 2012-02-23 | VVUS@2004-01-02 | VVUS | 0.00195 | 77.5% | 0.1509% | 2.9% |  |
| 2021-01-26 | GME@2004-01-02 | GME | -0.00162 | 92.7% | -0.1506% | -2.9% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.27

- Top 1% of name-days: -9% of the gross P&L (12% of the absolute contributions); top 10 names: -19%.
- Returns clipped at ±30%: gross Sharpe 0.28 (return a year 0.43% against 0.44%).
- Against the market: long side -0.10% a year (Sharpe -0.05), short side 0.54% (Sharpe 0.29; positive = its names lagged the market); long share -22%. Raw: long 7.79%, short -7.34%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 0% | 0.00% | n/a | 0.00 |
| mid | 106% | 0.47% | 0.49 | 0.35 |
| high | -6% | -0.02% | -0.02 | 0.65 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| CRC@2014-12-01 | CRC | 0.053% | 11.9% | 576 |
| DK@2006-05-04 | DK | -0.048% | -10.8% | 1184 |
| RDC@2004-01-02 | RDC | -0.046% | -10.4% | 1785 |
| MTDR@2012-02-02 | MTDR | -0.042% | -9.5% | 1341 |
| AVII@2004-01-02 | SRPT | 0.041% | 9.3% | 2189 |
| NVAX@2004-01-02 | NVAX | -0.040% | -9.1% | 858 |
| SLB@2004-01-02 | SLB | 0.040% | 9.0% | 2517 |
| TRGP@2010-12-07 | TRGP | -0.039% | -8.8% | 1912 |
| THC@2004-01-02 | THC | -0.039% | -8.8% | 2404 |
| MRO@2004-01-02 | MRO | 0.038% | 8.5% | 2417 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00103 | 295.4% | 0.3047% | 6.9% |  |
| 2020-04-06 | IMMU@2004-01-02 | IMMU | 0.00238 | 99.8% | 0.2377% | 5.3% |  |
| 2021-01-27 | GME@2004-01-02 | GME | -0.00154 | 134.8% | -0.2082% | -4.7% |  |
| 2016-06-29 | TSRO@2012-06-28 | TSRO | 0.00187 | 108.0% | 0.2020% | 4.5% |  |
| 2016-12-12 | OPHT@2013-09-25 | OPHT | -0.00230 | -86.4% | 0.1983% | 4.5% | yes |
| 2020-02-20 | STMP@2004-01-02 | STMP | 0.00272 | 65.5% | 0.1779% | 4.0% |  |
| 2014-10-06 | SOLR@2008-07-24 | GTAT | -0.00173 | -92.8% | 0.1602% | 3.6% | yes |
| 2021-02-03 | NABI@2004-01-02 | VXRT | -0.00276 | -57.8% | 0.1596% | 3.6% |  |
| 2020-05-12 | NVAX@2004-01-02 | NVAX | -0.00249 | 62.5% | -0.1554% | -3.5% |  |
| 2021-01-29 | GME@2004-01-02 | GME | -0.00220 | 67.9% | -0.1490% | -3.4% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| nan | 0.09 | 0.07 |

## Trials

Trials in this window, every evaluation counted: **30,620**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
