# r2_ps18_lowvol_move_rev__1530_ctrl_top

Plain control at 15:30, more liquid half.

Family PS, catalogue idea PS18; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=5)** | **0.92** |
| Sharpe, gross, unsmoothed | 0.43 |
| Sharpe, gross, after momentum and reversal (h=5 / h0) | 0.60 / -0.12 |
| Sharpe, gross, returns clipped at ±30% (h=5 / h0) | 0.97 / 0.47 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 55% / 15% / -4% |
| rank IC (1 session ahead), mean | 0.0027 |
| IC information ratio, annualised | 0.84 |
| IC t-stat (Newey-West, 10 lags) | 2.49 |
| years with positive IC | 70% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0040 / 2.34 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.29 |
| best-net smoothing half-life (sessions) | 10 |
| Sharpe, gross, best-net half-life | 0.85 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.10 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.09 |
| Sharpe, net, traded one session later | 0.03 |
| Sharpe, net of the cost model ($100M) | -0.21 |
| annual return, net of 5 bps | 0.40% |
| daily turnover | 23.2% |
| cost-model cost a year | 4.21% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.97% / 1.61% |
| beta to the equal-weighted market | 0.08 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.88.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.92 | 0.58 |
| best-gross half-life | 5 | 2 |
| Sharpe, gross, unsmoothed | 0.43 | 0.11 |
| residual Sharpe after momentum and reversal | 0.60 | -0.02 |
| Sharpe, gross, returns clipped at ±30% | 0.97 | 0.61 |
| rank IC x 100 | 0.27 | 0.33 |
| IC t-stat | 2.49 | 2.36 |
| P&L t-stat, gross, unsmoothed | 1.29 | 0.36 |
| Sharpe, gross, best-net half-life | 0.85 | 0.36 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.10 | -0.02 |
| best-net half-life | 10 | 20 |
| style R² | 0.64 | 0.61 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=5) | 0.92 | **0.60** | -0.12 | 0.96 | 0.74 |
| unsmoothed (h0) | 0.43 | -0.12 | 0.01 | 0.68 | 0.43 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.36 | 0.36 | 0.03 | -0.07 | 0.08 | 0.22 | -0.23 | -0.70 | -0.04 | -0.26 | 0.14 | 0.25 | 0.17 | 0.17 | -0.02 | 0.64 | -1.08 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -2.17 | 0.43 | -8.39% | 9.79% | 77.7% |
| 2 | -0.59 | 0.86 | -2.44% | 5.73% | 45.4% |
| 5 | -0.09 | 0.92 | -0.36% | 3.98% | 31.6% |
| 10 | 0.10 | 0.85 | 0.40% | 2.92% | 23.2% |
| 20 | 0.08 | 0.62 | 0.33% | 2.11% | 16.8% |
| 40 | -0.05 | 0.34 | -0.24% | 1.52% | 12.1% |
| 60 | -0.16 | 0.16 | -0.75% | 1.27% | 10.1% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.27 | 0.17 | 0.16 | 0.10 | 0.08 | 0.14 | 0.10 | -0.01 | -0.08 | -0.03 | 0.09 | 0.08 | -0.02 | -0.11 | -0.10 | -0.05 | 0.06 | 0.01 | -0.01 | -0.13 |

## By year

Sharpe gross / net at the best-gross half-life (h=5), unsmoothed (h0) and at the best-net half-life (h=10).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.39 | 2.28 | 0.34 | 1.34 | -4.51 | 2.47 | 1.20 |
| 2013 | 0.19 | 2.08 | -0.05 | -0.14 | -6.30 | 1.64 | 0.20 |
| 2014 | 0.35 | -0.22 | -1.64 | -0.33 | -4.18 | -0.64 | -1.60 |
| 2015 | 0.65 | 0.18 | -1.11 | 1.18 | -2.64 | -0.35 | -1.23 |
| 2016 | -0.01 | 1.15 | -0.31 | 0.63 | -2.67 | 1.53 | 0.43 |
| 2017 | 0.30 | 1.78 | -0.20 | 0.88 | -3.94 | 1.51 | 0.10 |
| 2018 | 0.24 | 0.92 | -0.70 | 0.94 | -3.38 | 0.62 | -0.54 |
| 2019 | -0.01 | 0.94 | -0.50 | -0.39 | -3.96 | 1.72 | 0.61 |
| 2020 | 0.70 | 1.52 | 1.05 | 1.42 | 0.22 | 1.14 | 0.79 |
| 2021 | -0.06 | 0.57 | -0.14 | -0.87 | -2.70 | 0.77 | 0.20 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=5), gross Sharpe 0.92

- Top 1% of name-days: 55% of the gross P&L (15% of the absolute contributions); top 10 names: -4%.
- Returns clipped at ±30%: gross Sharpe 0.97 (return a year 3.97% against 3.88%).
- Against the market: long side 2.12% a year (Sharpe 0.77), short side 1.76% (Sharpe 0.65; positive = its names lagged the market); long share 55%. Raw: long 9.99%, short -6.12%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 0% | 0.00% | 0.01 | 0.00 |
| mid | 43% | 1.68% | 1.09 | 0.34 |
| high | 57% | 2.19% | 0.71 | 0.66 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | -0.088% | -2.3% | 2283 |
| AMC@2013-12-18 | AMC | -0.076% | -2.0% | 1007 |
| IPOA@2017-09-29 | SPCE | -0.053% | -1.4% | 518 |
| SPN@2004-01-02 | SPN | 0.047% | 1.2% | 1761 |
| TDSC@2004-01-02 | DDD | -0.045% | -1.2% | 2433 |
| SIG@2004-11-16 | SIG | 0.043% | 1.1% | 2517 |
| SCTY@2012-12-13 |  | -0.040% | -1.0% | 755 |
| UAUA@2006-02-02 | UAL | 0.040% | 1.0% | 2517 |
| INHX@2004-06-04 |  | 0.039% | 1.0% | 39 |
| DXC@2017-04-03 | DXC | -0.039% | -1.0% | 945 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-01-27 | GME@2004-01-02 | GME | -0.00352 | 134.8% | -0.4748% | -1.2% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | -0.00443 | 95.2% | -0.4217% | -1.1% |  |
| 2012-01-09 | INHX@2004-06-04 | INHX | 0.00266 | 140.1% | 0.3727% | 1.0% |  |
| 2021-01-29 | GME@2004-01-02 | GME | -0.00444 | 67.9% | -0.3015% | -0.8% |  |
| 2021-01-26 | GME@2004-01-02 | GME | -0.00312 | 92.7% | -0.2892% | -0.7% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00095 | 295.4% | 0.2815% | 0.7% |  |
| 2021-02-02 | GME@2004-01-02 | GME | -0.00451 | -60.0% | 0.2708% | 0.7% |  |
| 2021-06-08 | IPOC@2020-06-12 | CLOV | -0.00300 | 85.8% | -0.2571% | -0.7% |  |
| 2016-09-16 | NVAX@2004-01-02 | NVAX | -0.00284 | -84.5% | 0.2398% | 0.6% | yes |
| 2015-12-01 | TERP@2014-07-18 | TERP | 0.00579 | 32.6% | 0.1889% | 0.5% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.43

- Top 1% of name-days: 5% of the gross P&L (12% of the absolute contributions); top 10 names: -3%.
- Returns clipped at ±30%: gross Sharpe 0.47 (return a year 1.79% against 1.65%).
- Against the market: long side 0.38% a year (Sharpe 0.15), short side 1.26% (Sharpe 0.49; positive = its names lagged the market); long share 23%. Raw: long 8.27%, short -6.62%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 0% | 0.00% | n/a | 0.00 |
| mid | 61% | 1.00% | 0.64 | 0.34 |
| high | 39% | 0.65% | 0.24 | 0.66 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | -0.156% | -9.4% | 2249 |
| AMC@2013-12-18 | AMC | -0.059% | -3.6% | 559 |
| IPOA@2017-09-29 | SPCE | -0.051% | -3.1% | 518 |
| CAKE@2004-01-02 | CAKE | 0.046% | 2.8% | 2445 |
| AVAN@2008-04-07 | CLDX | -0.044% | -2.7% | 659 |
| PBCT@2007-05-14 | PBCT | 0.043% | 2.6% | 2517 |
| GBT@2015-08-12 | GBT | 0.042% | 2.6% | 941 |
| CRUS@2004-01-02 | CRUS | 0.042% | 2.5% | 2214 |
| AVZ@2004-01-02 | IVZ | 0.041% | 2.5% | 2517 |
| XRX@2004-01-02 | XRX | 0.041% | 2.5% | 2510 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00173 | 295.4% | 0.5104% | 3.1% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | -0.00389 | 95.2% | -0.3705% | -2.3% |  |
| 2021-01-27 | GME@2004-01-02 | GME | -0.00261 | 134.8% | -0.3522% | -2.1% |  |
| 2021-02-24 | GME@2004-01-02 | GME | -0.00239 | 103.9% | -0.2487% | -1.5% |  |
| 2021-06-02 | KOSS@2004-01-02 | KOSS | -0.00341 | 68.6% | -0.2341% | -1.4% |  |
| 2021-01-26 | GME@2004-01-02 | GME | -0.00229 | 92.7% | -0.2121% | -1.3% |  |
| 2021-01-29 | GME@2004-01-02 | GME | -0.00304 | 67.9% | -0.2067% | -1.3% |  |
| 2019-01-24 | PCG@2004-01-02 | PCG | -0.00258 | 74.6% | -0.1924% | -1.2% |  |
| 2012-08-03 | NITE@2004-01-02 | KCG | 0.00324 | 57.0% | 0.1843% | 1.1% |  |
| 2015-05-06 | GEVA@2011-11-04 | GEVA | -0.00163 | 112.2% | -0.1825% | -1.1% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| nan | 0.22 | 0.47 |

## Trials

Trials in this window, every evaluation counted: **19,448**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
