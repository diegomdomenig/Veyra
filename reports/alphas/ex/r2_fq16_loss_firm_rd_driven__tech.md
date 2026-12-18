# r2_fq16_loss_firm_rd_driven__tech

Main score among loss firms in 2-digit SIC 28, 35, 36, 38, 73 (names outside at 0).

Family FU-Q, catalogue idea FQ16; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.80** |
| Sharpe, gross, unsmoothed | 0.72 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.81 / 0.72 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 1.03 / 0.91 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 14% / 16% / 52% |
| rank IC (1 session ahead), mean | 0.0025 |
| IC information ratio, annualised | 1.40 |
| IC t-stat (Newey-West, 10 lags) | 4.15 |
| years with positive IC | 70% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0087 / 4.22 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.22 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.80 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.68 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.68 |
| Sharpe, net, traded one session later | 0.67 |
| Sharpe, net of the cost model ($100M) | 0.27 |
| annual return, net of 5 bps | 3.95% |
| daily turnover | 3.5% |
| cost-model cost a year | 2.81% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 4.17% / 0.38% |
| beta to the equal-weighted market | -0.02 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.92.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.80 | 0.70 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | 0.72 | 0.66 |
| residual Sharpe after momentum and reversal | 0.81 | 0.79 |
| Sharpe, gross, returns clipped at ±30% | 1.03 | 0.92 |
| rank IC x 100 | 0.25 | 0.35 |
| IC t-stat | 4.15 | 5.03 |
| P&L t-stat, gross, unsmoothed | 2.22 | 2.04 |
| Sharpe, gross, best-net half-life | 0.80 | 0.70 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.68 | 0.60 |
| best-net half-life | 60 | 60 |
| style R² | 0.05 | 0.16 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.80 | **0.81** | 0.15 | -0.09 | 0.02 |
| unsmoothed (h0) | 0.72 | 0.72 | 0.13 | -0.08 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.06 | -0.06 | -0.05 | -0.01 | 0.04 | -0.09 | 0.09 | 0.06 | 0.08 | 0.06 | -0.09 | -0.12 | 0.02 | -0.05 | 0.08 | 0.05 | 0.74 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.58 | 0.72 | 3.46% | 0.59% | 4.7% |
| 2 | 0.61 | 0.73 | 3.60% | 0.51% | 4.0% |
| 5 | 0.57 | 0.70 | 3.38% | 0.49% | 3.9% |
| 10 | 0.54 | 0.67 | 3.18% | 0.47% | 3.7% |
| 20 | 0.55 | 0.68 | 3.22% | 0.46% | 3.6% |
| 40 | 0.64 | 0.76 | 3.68% | 0.45% | 3.5% |
| 60 | 0.68 | 0.80 | 3.95% | 0.44% | 3.5% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.25 | 0.26 | 0.26 | 0.26 | 0.26 | 0.27 | 0.25 | 0.24 | 0.24 | 0.24 | 0.24 | 0.24 | 0.24 | 0.24 | 0.23 | 0.23 | 0.24 | 0.25 | 0.26 | 0.26 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.17 | 2.37 | 2.27 | 1.60 | 1.48 | 2.37 | 2.27 |
| 2013 | -0.13 | 0.32 | 0.21 | 0.59 | 0.46 | 0.32 | 0.21 |
| 2014 | 0.14 | 0.15 | 0.03 | 0.37 | 0.24 | 0.15 | 0.03 |
| 2015 | -0.06 | 0.26 | 0.13 | 0.16 | 0.01 | 0.26 | 0.13 |
| 2016 | 0.15 | -1.60 | -1.74 | -0.91 | -1.06 | -1.60 | -1.74 |
| 2017 | -0.03 | -1.05 | -1.17 | -1.09 | -1.23 | -1.05 | -1.17 |
| 2018 | 0.85 | 3.22 | 3.08 | 2.81 | 2.65 | 3.22 | 3.08 |
| 2019 | 0.20 | 0.00 | -0.14 | 0.12 | -0.04 | 0.00 | -0.14 |
| 2020 | 0.45 | 1.72 | 1.58 | 1.39 | 1.22 | 1.72 | 1.58 |
| 2021 | 0.81 | 1.87 | 1.75 | 1.68 | 1.54 | 1.87 | 1.75 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.80

- Top 1% of name-days: 14% of the gross P&L (16% of the absolute contributions); top 10 names: 52%.
- Returns clipped at ±30%: gross Sharpe 1.03 (return a year 5.18% against 4.64%).
- Against the market: long side 4.17% a year (Sharpe 0.48), short side 0.38% (Sharpe 0.05; positive = its names lagged the market); long share 92%. Raw: long 12.04%, short -7.40%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 43% | 2.00% | 0.51 | 0.41 |
| mid | 3% | 0.16% | 0.04 | 0.38 |
| high | 54% | 2.49% | 0.90 | 0.21 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| REGN@2004-01-02 | REGN | 1.001% | 21.6% | 2517 |
| ISIS@2004-01-02 | IONS | 0.652% | 14.0% | 2517 |
| HTI@2004-11-01 | HALO | 0.440% | 9.5% | 2429 |
| ITMN@2004-01-02 |  | -0.373% | -8.0% | 630 |
| SGEN@2004-01-02 | SGEN | 0.364% | 7.8% | 2476 |
| AXSM@2015-11-19 | AXSM | 0.357% | 7.7% | 695 |
| VRTX@2004-01-02 | VRTX | 0.266% | 5.7% | 2517 |
| TSRO@2012-06-28 |  | -0.265% | -5.7% | 1407 |
| PCRX@2011-02-03 | PCRX | -0.262% | -5.7% | 2347 |
| TGTX@2013-05-30 | TGTX | 0.256% | 5.5% | 1579 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.02087 | 199.7% | 4.1691% | 9.0% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | -0.01295 | 170.8% | -2.2110% | -4.8% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | -0.01286 | 168.1% | -2.1620% | -4.7% |  |
| 2012-04-19 | HGSI@2004-01-02 | HGSI | -0.01912 | 97.6% | -1.8670% | -4.0% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.01426 | 130.4% | 1.8599% | 4.0% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00776 | 230.9% | 1.7919% | 3.9% |  |
| 2012-05-07 | VRTX@2004-01-02 | VRTX | 0.03177 | 55.4% | 1.7589% | 3.8% |  |
| 2013-11-12 | VNDA@2006-04-12 | VNDA | 0.01823 | 95.9% | 1.7488% | 3.8% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00585 | 295.4% | -1.7279% | -3.7% |  |
| 2012-01-10 | REGN@2004-01-02 | REGN | 0.12020 | 13.7% | 1.6447% | 3.5% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.72

- Top 1% of name-days: -4% of the gross P&L (13% of the absolute contributions); top 10 names: 51%.
- Returns clipped at ±30%: gross Sharpe 0.91 (return a year 4.82% against 4.30%).
- Against the market: long side 4.05% a year (Sharpe 0.47), short side 0.15% (Sharpe 0.02; positive = its names lagged the market); long share 96%. Raw: long 11.92%, short -7.62%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 32% | 1.36% | 0.33 | 0.42 |
| mid | 16% | 0.68% | 0.18 | 0.37 |
| high | 52% | 2.25% | 0.78 | 0.20 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| REGN@2004-01-02 | REGN | 0.832% | 19.4% | 137 |
| ISIS@2004-01-02 | IONS | 0.417% | 9.7% | 1798 |
| HTI@2004-11-01 | HALO | 0.410% | 9.5% | 1748 |
| VRTX@2004-01-02 | VRTX | 0.399% | 9.3% | 1109 |
| SGEN@2004-01-02 | SGEN | 0.370% | 8.6% | 2412 |
| AXSM@2015-11-19 | AXSM | 0.295% | 6.9% | 695 |
| ITMN@2004-01-02 |  | -0.284% | -6.6% | 630 |
| CIEN@2004-01-02 | CIEN | 0.273% | 6.4% | 548 |
| ZOLT@2004-01-02 | ZOLT | -0.257% | -6.0% | 86 |
| TSRO@2012-06-28 |  | -0.256% | -6.0% | 1407 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.01895 | 199.7% | 3.7855% | 8.8% |  |
| 2012-04-19 | HGSI@2004-01-02 | HGSI | -0.02473 | 97.6% | -2.4146% | -5.6% |  |
| 2012-02-03 | ZOLT@2004-01-02 | ZOLT | -0.06267 | 38.4% | -2.4090% | -5.6% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | -0.01265 | 170.8% | -2.1611% | -5.0% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.01644 | 130.4% | 2.1436% | 5.0% |  |
| 2012-03-28 | AMLN@2004-01-02 | AMLN | -0.03912 | 54.5% | -2.1302% | -5.0% |  |
| 2012-02-15 | ALNY@2004-05-28 | ALNY | 0.14807 | 14.3% | 2.1172% | 4.9% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | -0.01194 | 168.1% | -2.0072% | -4.7% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00758 | 230.9% | 1.7501% | 4.1% |  |
| 2013-11-12 | VNDA@2006-04-12 | VNDA | 0.01766 | 95.9% | 1.6945% | 3.9% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.31 | 0.18 | 0.35 |

## Trials

Trials in this window, every evaluation counted: **51,452**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
