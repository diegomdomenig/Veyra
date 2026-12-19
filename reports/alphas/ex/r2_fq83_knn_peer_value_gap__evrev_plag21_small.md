# r2_fq83_knn_peer_value_gap__evrev_plag21_small

Doubt test: __evrev_small with market cap 21 sessions old.

Family FU-Q, catalogue idea FQ83; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=40)** | **0.30** |
| Sharpe, gross, unsmoothed | 0.25 |
| Sharpe, gross, after momentum and reversal (h=40 / h0) | 0.66 / 0.67 |
| Sharpe, gross, returns clipped at ±30% (h=40 / h0) | 0.23 / 0.22 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 125% / 14% / 13% |
| rank IC (1 session ahead), mean | -0.0009 |
| IC information ratio, annualised | -0.34 |
| IC t-stat (Newey-West, 10 lags) | -1.00 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | -0.0010 / -0.66 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.73 |
| best-net smoothing half-life (sessions) | 40 |
| Sharpe, gross, best-net half-life | 0.30 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.13 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.13 |
| Sharpe, net, traded one session later | 0.13 |
| Sharpe, net of the cost model ($100M) | -0.18 |
| annual return, net of 5 bps | 0.41% |
| daily turnover | 2.6% |
| cost-model cost a year | 1.34% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.02% / -0.03% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.92.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.30 | 0.35 |
| best-gross half-life | 40 | 0 |
| Sharpe, gross, unsmoothed | 0.25 | 0.35 |
| residual Sharpe after momentum and reversal | 0.66 | 0.64 |
| Sharpe, gross, returns clipped at ±30% | 0.23 | 0.29 |
| rank IC x 100 | -0.09 | -0.15 |
| IC t-stat | -1.00 | -1.58 |
| P&L t-stat, gross, unsmoothed | 0.73 | 1.07 |
| Sharpe, gross, best-net half-life | 0.30 | 0.29 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.13 | 0.14 |
| best-net half-life | 40 | 20 |
| style R² | 0.54 | 0.60 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=40) | 0.30 | **0.66** | -0.41 | -0.03 | 0.33 |
| unsmoothed (h0) | 0.25 | 0.67 | -0.44 | -0.09 | 0.35 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.06 | 0.08 | -0.30 | 0.04 | -0.01 | -0.10 | -0.55 | 0.04 | -0.45 | 0.05 | 0.30 | 0.44 | 0.43 | 0.42 | -0.32 | 0.54 | 0.21 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.12 | 0.25 | -0.41% | 1.00% | 8.0% |
| 2 | -0.00 | 0.24 | -0.01% | 0.57% | 4.5% |
| 5 | 0.05 | 0.26 | 0.16% | 0.45% | 3.6% |
| 10 | 0.08 | 0.27 | 0.26% | 0.39% | 3.1% |
| 20 | 0.11 | 0.30 | 0.38% | 0.35% | 2.8% |
| 40 | 0.13 | 0.30 | 0.41% | 0.32% | 2.6% |
| 60 | 0.10 | 0.28 | 0.33% | 0.32% | 2.5% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.09 | -0.09 | -0.13 | -0.12 | -0.10 | -0.12 | -0.11 | -0.11 | -0.12 | -0.11 | -0.11 | -0.11 | -0.09 | -0.11 | -0.09 | -0.10 | -0.10 | -0.11 | -0.10 | -0.08 |

## By year

Sharpe gross / net at the best-gross half-life (h=40), unsmoothed (h0) and at the best-net half-life (h=40).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.13 | 1.31 | 1.07 | 1.39 | 0.85 | 1.31 | 1.07 |
| 2013 | 0.25 | 0.87 | 0.61 | 0.71 | 0.15 | 0.87 | 0.61 |
| 2014 | 0.17 | 2.01 | 1.78 | 1.13 | 0.67 | 2.01 | 1.78 |
| 2015 | -0.37 | -0.57 | -0.76 | -0.52 | -0.88 | -0.57 | -0.76 |
| 2016 | 0.36 | 1.60 | 1.43 | 1.43 | 1.07 | 1.60 | 1.43 |
| 2017 | -0.11 | -0.50 | -0.70 | 0.22 | -0.20 | -0.50 | -0.70 |
| 2018 | -0.42 | -0.35 | -0.55 | -0.45 | -0.86 | -0.35 | -0.55 |
| 2019 | -0.55 | -0.82 | -0.97 | -0.66 | -0.97 | -0.82 | -0.97 |
| 2020 | -0.56 | -0.60 | -0.75 | -0.93 | -1.25 | -0.60 | -0.75 |
| 2021 | 0.23 | 1.24 | 1.10 | 1.19 | 0.90 | 1.24 | 1.10 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=40), gross Sharpe 0.30

- Top 1% of name-days: 125% of the gross P&L (14% of the absolute contributions); top 10 names: 13%.
- Returns clipped at ±30%: gross Sharpe 0.23 (return a year 0.74% against 0.99%).
- Against the market: long side 1.02% a year (Sharpe 0.35), short side -0.03% (Sharpe -0.01; positive = its names lagged the market); long share 103%. Raw: long 8.89%, short -7.90%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 9% | 0.09% | 0.05 | 0.62 |
| mid | 42% | 0.41% | 0.21 | 0.34 |
| high | 48% | 0.48% | 0.68 | 0.04 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| STRP@2013-08-01 |  | -0.137% | -13.9% | 544 |
| NUVA@2004-05-13 | NUVA | 0.099% | 10.1% | 2517 |
| KBH@2004-01-02 | KBH | 0.097% | 9.9% | 2517 |
| AAON@2004-01-02 | AAON | -0.088% | -8.9% | 2455 |
| IBP@2014-02-13 | IBP | -0.082% | -8.3% | 1322 |
| KLIC@2004-01-02 | KLIC | 0.080% | 8.1% | 2517 |
| CWEI@2004-01-02 |  | -0.080% | -8.1% | 1278 |
| REGI@2012-01-19 | REGI | 0.080% | 8.1% | 2079 |
| MSTR@2004-01-02 | MSTR | 0.078% | 7.9% | 2477 |
| MGNX@2013-10-10 | MGNX | 0.078% | 7.9% | 1724 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00257 | 230.9% | 0.5941% | 6.0% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | -0.00385 | 151.2% | -0.5823% | -5.9% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.00297 | 130.4% | 0.3875% | 3.9% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | 0.00223 | 170.8% | 0.3804% | 3.9% |  |
| 2012-04-30 | BKS@2004-01-02 | BKS | 0.00690 | 51.7% | 0.3567% | 3.6% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | -0.00189 | 172.2% | -0.3260% | -3.3% |  |
| 2018-02-14 | FOSL@2004-01-02 | FOSL | 0.00369 | 87.7% | 0.3235% | 3.3% |  |
| 2012-02-03 | ZOLT@2004-01-02 | ZOLT | -0.00809 | 38.4% | -0.3111% | -3.2% |  |
| 2016-01-29 | GGC@2004-01-02 | AXLL | 0.00371 | 83.0% | 0.3077% | 3.1% |  |
| 2016-11-11 | PTCT@2013-06-20 | PTCT | 0.00326 | 88.3% | 0.2876% | 2.9% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.25

- Top 1% of name-days: 24% of the gross P&L (12% of the absolute contributions); top 10 names: -3%.
- Returns clipped at ±30%: gross Sharpe 0.22 (return a year 0.72% against 0.84%).
- Against the market: long side 1.25% a year (Sharpe 0.41), short side -0.39% (Sharpe -0.12; positive = its names lagged the market); long share 144%. Raw: long 9.09%, short -8.25%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -24% | -0.20% | -0.10 | 0.63 |
| mid | 50% | 0.42% | 0.21 | 0.34 |
| high | 74% | 0.62% | 0.72 | 0.03 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| STRP@2013-08-01 |  | -0.142% | -17.0% | 541 |
| NUVA@2004-05-13 | NUVA | 0.103% | 12.3% | 1580 |
| ZOLT@2004-01-02 |  | -0.098% | -11.7% | 543 |
| WATT@2014-03-28 | WATT | 0.094% | 11.1% | 649 |
| KLIC@2004-01-02 | KLIC | 0.090% | 10.8% | 2507 |
| KBH@2004-01-02 | KBH | 0.089% | 10.6% | 2274 |
| SGMS@2004-01-02 | SGMS | -0.086% | -10.2% | 1975 |
| MGNX@2013-10-10 | MGNX | 0.082% | 9.8% | 1724 |
| AAON@2004-01-02 | AAON | -0.082% | -9.8% | 2280 |
| NSI@2004-05-11 |  | -0.076% | -9.0% | 1760 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00297 | 230.9% | 0.6852% | 8.2% |  |
| 2012-02-03 | ZOLT@2004-01-02 | ZOLT | -0.01711 | 38.4% | -0.6577% | -7.8% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | -0.00386 | 151.2% | -0.5833% | -7.0% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | 0.00328 | 130.0% | 0.4261% | 5.1% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.00288 | 130.4% | 0.3750% | 4.5% |  |
| 2018-02-14 | FOSL@2004-01-02 | FOSL | 0.00338 | 87.7% | 0.2962% | 3.5% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | 0.00175 | 168.1% | 0.2937% | 3.5% |  |
| 2018-12-27 | WATT@2014-03-28 | WATT | -0.00534 | 53.7% | -0.2870% | -3.4% |  |
| 2020-09-08 | CRBP@2015-04-16 | CRBP | 0.00370 | -75.9% | -0.2808% | -3.4% |  |
| 2015-10-29 | ZONA@2004-01-02 | RPRX | -0.00486 | -55.6% | 0.2699% | 3.2% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.14 | -0.15 | 0.19 |

## Trials

Trials in this window, every evaluation counted: **81,937**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
