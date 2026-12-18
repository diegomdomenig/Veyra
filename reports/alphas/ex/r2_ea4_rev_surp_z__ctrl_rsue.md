# r2_ea4_rev_surp_z__ctrl_rsue

EA4 consensus-free pair (decision 2): SEC seasonal revenue surprise revenue_sue, from the session it changes, linear decay over 42 sessions.

Family EA, catalogue idea EA4; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=40)** | **0.48** |
| Sharpe, gross, unsmoothed | 0.22 |
| Sharpe, gross, after momentum and reversal (h=40 / h0) | 0.22 / -0.13 |
| Sharpe, gross, returns clipped at ±30% (h=40 / h0) | 0.56 / 0.34 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -96% / 12% / -6% |
| rank IC (1 session ahead), mean | 0.0052 |
| IC information ratio, annualised | 1.55 |
| IC t-stat (Newey-West, 10 lags) | 4.60 |
| years with positive IC | 90% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0068 / 4.44 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.69 |
| best-net smoothing half-life (sessions) | 40 |
| Sharpe, gross, best-net half-life | 0.48 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.29 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.29 |
| Sharpe, net, traded one session later | 0.29 |
| Sharpe, net of the cost model ($100M) | 0.12 |
| annual return, net of 5 bps | 0.86% |
| daily turnover | 2.6% |
| cost-model cost a year | 0.82% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.41% / 0.01% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.95.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.48 | 0.33 |
| best-gross half-life | 40 | 20 |
| Sharpe, gross, unsmoothed | 0.22 | 0.18 |
| residual Sharpe after momentum and reversal | 0.22 | 0.29 |
| Sharpe, gross, returns clipped at ±30% | 0.56 | 0.38 |
| rank IC x 100 | 0.52 | 0.53 |
| IC t-stat | 4.60 | 4.28 |
| P&L t-stat, gross, unsmoothed | 0.69 | 0.57 |
| Sharpe, gross, best-net half-life | 0.48 | 0.32 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.29 | 0.18 |
| best-net half-life | 40 | 60 |
| style R² | 0.78 | 0.77 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=40) | 0.48 | **0.22** | 0.50 | 0.06 | 0.57 |
| unsmoothed (h0) | 0.22 | -0.13 | 0.49 | 0.03 | 0.52 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.06 | -0.15 | 0.22 | 0.04 | -0.04 | 0.09 | 0.68 | -0.09 | 0.52 | 0.08 | -0.44 | -0.43 | -0.29 | -0.33 | 0.59 | 0.78 | -0.15 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.52 | 0.22 | -1.59% | 2.00% | 15.9% |
| 2 | -0.24 | 0.28 | -0.71% | 1.29% | 10.3% |
| 5 | 0.02 | 0.40 | 0.04% | 0.86% | 6.9% |
| 10 | 0.18 | 0.46 | 0.52% | 0.57% | 4.5% |
| 20 | 0.26 | 0.48 | 0.75% | 0.40% | 3.2% |
| 40 | 0.29 | 0.48 | 0.86% | 0.33% | 2.6% |
| 60 | 0.29 | 0.47 | 0.86% | 0.30% | 2.4% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.52 | 0.54 | 0.53 | 0.54 | 0.54 | 0.55 | 0.56 | 0.58 | 0.56 | 0.54 | 0.52 | 0.51 | 0.50 | 0.50 | 0.49 | 0.50 | 0.50 | 0.49 | 0.51 | 0.52 |

## By year

Sharpe gross / net at the best-gross half-life (h=40), unsmoothed (h0) and at the best-net half-life (h=40).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.06 | 0.48 | 0.16 | 0.20 | -1.05 | 0.48 | 0.16 |
| 2013 | 0.13 | -0.55 | -0.96 | -0.84 | -2.36 | -0.55 | -0.96 |
| 2014 | 0.37 | 1.47 | 1.09 | 0.31 | -1.12 | 1.47 | 1.09 |
| 2015 | 0.98 | 1.67 | 1.45 | 1.16 | 0.33 | 1.67 | 1.45 |
| 2016 | -0.19 | -1.67 | -1.86 | -1.95 | -2.68 | -1.67 | -1.86 |
| 2017 | 0.90 | 2.57 | 2.33 | 2.17 | 1.12 | 2.57 | 2.33 |
| 2018 | 0.91 | 1.67 | 1.41 | 0.97 | -0.18 | 1.67 | 1.41 |
| 2019 | 0.66 | -0.32 | -0.56 | 0.38 | -0.46 | -0.32 | -0.56 |
| 2020 | 0.70 | 0.61 | 0.50 | 0.49 | 0.12 | 0.61 | 0.50 |
| 2021 | 0.66 | 0.12 | -0.04 | -0.28 | -0.89 | 0.12 | -0.04 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=40), gross Sharpe 0.48

- Top 1% of name-days: -96% of the gross P&L (12% of the absolute contributions); top 10 names: -6%.
- Returns clipped at ±30%: gross Sharpe 0.56 (return a year 1.66% against 1.43%).
- Against the market: long side 1.41% a year (Sharpe 0.74), short side 0.01% (Sharpe 0.01; positive = its names lagged the market); long share 99%. Raw: long 9.28%, short -7.85%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 8% | 0.12% | 0.11 | 0.31 |
| mid | 75% | 1.07% | 0.80 | 0.34 |
| high | 17% | 0.24% | 0.17 | 0.35 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | -0.123% | -8.6% | 2285 |
| SGMS@2004-01-02 | SGMS | -0.053% | -3.7% | 2517 |
| FTNT@2009-11-18 | FTNT | 0.048% | 3.3% | 2374 |
| STRP@2013-08-01 |  | -0.046% | -3.2% | 565 |
| DXCM@2005-04-14 | DXCM | 0.042% | 2.9% | 2432 |
| TASR@2004-01-02 | AXON | 0.042% | 2.9% | 2232 |
| W@2014-10-02 | W | 0.038% | 2.7% | 1546 |
| AMC@2013-12-18 | AMC | -0.038% | -2.7% | 1444 |
| CSC@2004-01-02 |  | -0.037% | -2.6% | 1340 |
| MPWR@2004-11-19 | MPWR | 0.036% | 2.5% | 2371 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-01-27 | GME@2004-01-02 | GME | -0.00266 | 134.8% | -0.3593% | -2.5% |  |
| 2021-06-02 | KOSS@2004-01-02 | KOSS | -0.00368 | 68.6% | -0.2525% | -1.8% |  |
| 2021-02-24 | GME@2004-01-02 | GME | -0.00240 | 103.9% | -0.2496% | -1.7% |  |
| 2021-01-26 | GME@2004-01-02 | GME | -0.00263 | 92.7% | -0.2441% | -1.7% |  |
| 2021-01-29 | GME@2004-01-02 | GME | -0.00273 | 67.9% | -0.1850% | -1.3% |  |
| 2021-09-22 | MRIN@2013-03-22 | MRIN | -0.00296 | 61.9% | -0.1833% | -1.3% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | -0.00189 | 95.2% | -0.1804% | -1.3% |  |
| 2021-02-02 | GME@2004-01-02 | GME | -0.00280 | -60.0% | 0.1678% | 1.2% |  |
| 2014-10-06 | SOLR@2008-07-24 | GTAT | -0.00175 | -92.8% | 0.1620% | 1.1% | yes |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | -0.00089 | 170.8% | -0.1527% | -1.1% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.22

- Top 1% of name-days: -204% of the gross P&L (14% of the absolute contributions); top 10 names: -58%.
- Returns clipped at ±30%: gross Sharpe 0.34 (return a year 1.02% against 0.66%).
- Against the market: long side 1.11% a year (Sharpe 0.54), short side -0.45% (Sharpe -0.24; positive = its names lagged the market); long share 169%. Raw: long 8.98%, short -8.31%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 33% | 0.22% | 0.20 | 0.31 |
| mid | 88% | 0.59% | 0.43 | 0.33 |
| high | -22% | -0.14% | -0.08 | 0.36 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | -0.385% | -58.0% | 1389 |
| BBBY@2004-01-02 | BBBY | -0.103% | -15.5% | 1541 |
| JCP@2004-01-02 | JCP | 0.073% | 10.9% | 920 |
| CMTL@2004-01-02 | CMTL | -0.057% | -8.6% | 1680 |
| CONN@2004-01-02 | CONN | -0.052% | -7.9% | 1260 |
| LE@2014-04-07 | LE | 0.048% | 7.3% | 986 |
| GPAC@2015-10-29 | PRPL | 0.047% | 7.1% | 313 |
| OLLI@2015-07-16 | OLLI | 0.045% | 6.8% | 922 |
| ZS@2018-03-16 | ZS | -0.044% | -6.7% | 441 |
| PTCT@2013-06-20 | PTCT | 0.043% | 6.5% | 1216 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-01-27 | GME@2004-01-02 | GME | -0.00901 | 134.8% | -1.2145% | -18.3% |  |
| 2021-01-26 | GME@2004-01-02 | GME | -0.01108 | 92.7% | -1.0273% | -15.5% |  |
| 2021-01-13 | GME@2004-01-02 | GME | -0.01142 | 57.4% | -0.6555% | -9.9% |  |
| 2021-01-22 | GME@2004-01-02 | GME | -0.01188 | 51.1% | -0.6070% | -9.1% |  |
| 2021-01-29 | GME@2004-01-02 | GME | -0.00591 | 67.9% | -0.4010% | -6.0% |  |
| 2021-01-28 | GME@2004-01-02 | GME | -0.00768 | -44.3% | 0.3401% | 5.1% |  |
| 2021-01-14 | GME@2004-01-02 | GME | -0.01234 | 27.1% | -0.3344% | -5.0% |  |
| 2021-10-08 | CCXI@2012-02-08 | CCXI | -0.00336 | 96.0% | -0.3221% | -4.9% |  |
| 2021-01-14 | ACIA@2016-05-13 | ACIA | 0.00930 | 31.5% | 0.2926% | 4.4% |  |
| 2021-02-02 | GME@2004-01-02 | GME | -0.00455 | -60.0% | 0.2728% | 4.1% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.52 | 0.52 | 0.51 |

## Trials

Trials in this window, every evaluation counted: **30,690**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
