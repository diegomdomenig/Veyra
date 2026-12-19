# r2_fc32_cash_confirmation

e = clip(eps_sue, +-3) / 3 (the release), c = clip(SUR(cfo_q / assets[1]), +-3) / 3 (the 10-Q), conf = sign(e) x c; score e x (0.5 + 0.5 conf), held 60 sessions from the 10-Q; other names neutral; no position on sessions with fewer than 50 live names (FC32 a).

Family FU-C, catalogue idea FC32; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.13** |
| Sharpe, gross, unsmoothed | 0.09 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | -0.18 / -0.23 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.15 / 0.11 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -497% / 13% / -30% |
| rank IC (1 session ahead), mean | 0.0049 |
| IC information ratio, annualised | 2.05 |
| IC t-stat (Newey-West, 10 lags) | 6.15 |
| years with positive IC | 90% |
| share of names scored exactly 0 (sparse above 50%) | 3% |
| event IC (scored names only), mean / t-stat | 0.0061 / 6.16 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.28 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.13 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.18 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.18 |
| Sharpe, net, traded one session later | -0.18 |
| Sharpe, net of the cost model ($100M) | -0.41 |
| annual return, net of 5 bps | -0.33% |
| daily turnover | 2.5% |
| cost-model cost a year | 0.75% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.27% / -0.04% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.89.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.13 | 0.04 |
| best-gross half-life | 60 | 20 |
| Sharpe, gross, unsmoothed | 0.09 | 0.02 |
| residual Sharpe after momentum and reversal | -0.18 | 0.04 |
| Sharpe, gross, returns clipped at ±30% | 0.15 | 0.09 |
| rank IC x 100 | 0.49 | 0.57 |
| IC t-stat | 6.15 | 5.98 |
| P&L t-stat, gross, unsmoothed | 0.28 | 0.07 |
| Sharpe, gross, best-net half-life | 0.13 | 0.03 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.18 | -0.21 |
| best-net half-life | 60 | 40 |
| style R² | 0.50 | 0.65 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.13 | **-0.18** | 0.28 | 0.00 | 0.45 |
| unsmoothed (h0) | 0.09 | -0.23 | 0.27 | 0.00 | 0.46 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.06 | -0.18 | -0.04 | 0.03 | -0.01 | -0.06 | 0.59 | -0.02 | 0.20 | 0.20 | -0.21 | -0.25 | 0.03 | -0.12 | 0.32 | 0.50 | -0.73 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.63 | 0.09 | -1.12% | 1.03% | 8.2% |
| 2 | -0.52 | 0.02 | -0.92% | 0.70% | 5.5% |
| 5 | -0.45 | -0.00 | -0.80% | 0.54% | 4.3% |
| 10 | -0.37 | 0.01 | -0.67% | 0.45% | 3.5% |
| 20 | -0.27 | 0.08 | -0.49% | 0.38% | 3.0% |
| 40 | -0.20 | 0.12 | -0.37% | 0.34% | 2.7% |
| 60 | -0.18 | 0.13 | -0.33% | 0.32% | 2.5% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.49 | 0.45 | 0.42 | 0.42 | 0.40 | 0.38 | 0.36 | 0.36 | 0.34 | 0.34 | 0.34 | 0.34 | 0.34 | 0.34 | 0.33 | 0.34 | 0.34 | 0.33 | 0.34 | 0.34 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.51 | 1.47 | 1.13 | 0.87 | 0.05 | 1.47 | 1.13 |
| 2013 | 0.29 | -0.84 | -1.29 | -1.45 | -2.67 | -0.84 | -1.29 |
| 2014 | 0.62 | 0.97 | 0.44 | 0.48 | -0.75 | 0.97 | 0.44 |
| 2015 | 1.20 | 1.27 | 0.97 | 1.58 | 0.81 | 1.27 | 0.97 |
| 2016 | 0.50 | -1.18 | -1.48 | -0.35 | -1.19 | -1.18 | -1.48 |
| 2017 | 1.01 | 0.11 | -0.23 | 1.29 | 0.39 | 0.11 | -0.23 |
| 2018 | 0.14 | 0.01 | -0.35 | -0.72 | -1.64 | 0.01 | -0.35 |
| 2019 | -0.25 | -1.99 | -2.37 | -1.87 | -2.77 | -1.99 | -2.37 |
| 2020 | 0.09 | -0.57 | -0.78 | -0.96 | -1.34 | -0.57 | -0.78 |
| 2021 | 0.80 | 2.07 | 1.81 | 2.28 | 1.60 | 2.07 | 1.81 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.13

- Top 1% of name-days: -497% of the gross P&L (13% of the absolute contributions); top 10 names: -30%.
- Returns clipped at ±30%: gross Sharpe 0.15 (return a year 0.28% against 0.24%).
- Against the market: long side 0.27% a year (Sharpe 0.21), short side -0.04% (Sharpe -0.03; positive = its names lagged the market); long share 116%. Raw: long 8.14%, short -7.91%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -6% | -0.02% | -0.02 | 0.29 |
| mid | 90% | 0.21% | 0.24 | 0.32 |
| high | 17% | 0.04% | 0.04 | 0.40 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| AMZN@2004-01-02 | AMZN | -0.057% | -24.0% | 2517 |
| CRM@2004-06-23 | CRM | -0.052% | -21.9% | 2517 |
| GPS@2004-01-02 | GPS | -0.049% | -21.0% | 2517 |
| W@2014-10-02 | W | -0.043% | -18.3% | 1294 |
| STRP@2013-08-01 |  | -0.039% | -16.6% | 565 |
| NFLX@2004-01-02 | NFLX | 0.038% | 15.9% | 2517 |
| NIHD@2004-01-02 | NIHD | 0.037% | 15.6% | 420 |
| EDMC@2009-10-02 | EDMC | 0.032% | 13.6% | 109 |
| SGY@2004-01-02 | SGY | 0.032% | 13.5% | 625 |
| HD@2004-01-02 | HD | 0.032% | 13.5% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00174 | 171.6% | -0.2985% | -12.7% |  |
| 2021-11-29 | KRYS@2017-09-20 | KRYS | -0.00135 | 121.7% | -0.1638% | -7.0% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | 0.00126 | 130.0% | 0.1633% | 6.9% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | -0.00107 | 151.2% | -0.1622% | -6.9% |  |
| 2013-11-12 | VNDA@2006-04-12 | VNDA | 0.00168 | 95.9% | 0.1608% | 6.8% |  |
| 2012-11-01 | CMVT@2004-01-02 | CMVT | 0.00324 | -48.4% | -0.1570% | -6.7% |  |
| 2012-04-27 | AMZN@2004-01-02 | AMZN | -0.00926 | 15.7% | -0.1458% | -6.2% |  |
| 2021-10-11 | FLXN@2014-02-12 | FLXN | 0.00239 | 58.7% | 0.1399% | 5.9% |  |
| 2018-10-30 | ESIO@2004-01-02 | ESIO | 0.00153 | 91.1% | 0.1395% | 5.9% |  |
| 2012-01-31 | RSH@2004-01-02 | RSH | -0.00461 | -29.8% | 0.1375% | 5.8% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.09

- Top 1% of name-days: -788% of the gross P&L (12% of the absolute contributions); top 10 names: 23%.
- Returns clipped at ±30%: gross Sharpe 0.11 (return a year 0.19% against 0.16%).
- Against the market: long side 0.48% a year (Sharpe 0.38), short side -0.33% (Sharpe -0.29; positive = its names lagged the market); long share 311%. Raw: long 8.35%, short -8.19%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 78% | 0.13% | 0.16 | 0.29 |
| mid | -81% | -0.13% | -0.15 | 0.32 |
| high | 103% | 0.17% | 0.16 | 0.39 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| DDS@2004-01-02 | DDS | 0.058% | 35.6% | 2284 |
| FSLR@2006-11-17 | FSLR | 0.053% | 32.5% | 2270 |
| NVAX@2004-01-02 | NVAX | -0.049% | -30.1% | 878 |
| NFLX@2004-01-02 | NFLX | 0.045% | 27.8% | 2321 |
| UNFI@2004-01-02 | UNFI | 0.038% | 23.8% | 956 |
| W@2014-10-02 | W | -0.036% | -22.3% | 1175 |
| GPS@2004-01-02 | GPS | -0.036% | -22.2% | 2332 |
| CSC@2004-01-02 |  | -0.036% | -22.2% | 994 |
| CRM@2004-06-23 | CRM | -0.035% | -21.9% | 2348 |
| EDMC@2009-10-02 | EDMC | 0.035% | 21.8% | 106 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-02-08 | CSC@2004-01-02 | CSC | -0.01400 | 18.5% | -0.2596% | -16.1% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00059 | 295.4% | -0.1736% | -10.7% |  |
| 2012-02-23 | DDS@2004-01-02 | DDS | 0.01384 | 10.8% | 0.1493% | 9.2% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | 0.00077 | 193.5% | 0.1483% | 9.2% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | -0.00098 | 151.2% | -0.1482% | -9.2% |  |
| 2019-06-06 | LJPC@2004-01-02 | LJPC | 0.00157 | 92.5% | 0.1453% | 9.0% |  |
| 2012-01-26 | JCP@2004-01-02 | JCP | -0.00730 | 18.8% | -0.1371% | -8.5% |  |
| 2015-05-06 | GEVA@2011-11-04 | GEVA | -0.00119 | 112.2% | -0.1340% | -8.3% |  |
| 2020-03-02 | KPTI@2013-11-06 | KPTI | 0.00185 | 69.6% | 0.1291% | 8.0% |  |
| 2012-02-02 | GPS@2004-01-02 | GPS | -0.01202 | 10.6% | -0.1279% | -7.9% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.42 | 0.43 | 0.64 |

## Trials

Trials in this window, every evaluation counted: **77,212**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
