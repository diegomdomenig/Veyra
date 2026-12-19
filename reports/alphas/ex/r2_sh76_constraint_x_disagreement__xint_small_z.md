# r2_sh76_constraint_x_disagreement__xint_small_z

SH76: overpricing needs both a short-sale constraint and disagreement: DIS = xr(xz(ln M_63(V / sh)) + xz(sd of the abnormal short ratio a over 63 sessions)), FINRA files and bars through t-1; CI = SH77's constraint index known at t; raw = -max(xr(CI), 0) * max(DIS, 0); the catalogue's product (DIS from turnover and swing) as a pure interaction: its residual on xr(CI) and DIS among the less liquid half, that half only (gated), z transform.

Family SH, catalogue idea SH76; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.14** |
| Sharpe, gross, unsmoothed | 0.07 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.09 / -0.00 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.27 / 0.06 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -466% / 17% / -176% |
| rank IC (1 session ahead), mean | -0.0002 |
| IC information ratio, annualised | -0.09 |
| IC t-stat (Newey-West, 10 lags) | -0.27 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | -0.0000 / -0.03 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.20 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.14 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.15 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.15 |
| Sharpe, net, traded one session later | -0.16 |
| Sharpe, net of the cost model ($100M) | -0.71 |
| annual return, net of 5 bps | -0.32% |
| daily turnover | 3.0% |
| cost-model cost a year | 1.60% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.55% / -0.22% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.96.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.14 | 0.22 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | 0.07 | 0.11 |
| residual Sharpe after momentum and reversal | 0.09 | 0.26 |
| Sharpe, gross, returns clipped at ±30% | 0.27 | 0.37 |
| rank IC x 100 | -0.02 | 0.01 |
| IC t-stat | -0.27 | 0.21 |
| P&L t-stat, gross, unsmoothed | 0.20 | 0.34 |
| Sharpe, gross, best-net half-life | 0.14 | 0.22 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.15 | -0.04 |
| best-net half-life | 60 | 60 |
| style R² | 0.11 | 0.20 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.14 | **0.09** | 0.06 | 0.01 | 0.02 |
| unsmoothed (h0) | 0.07 | -0.00 | 0.04 | 0.02 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.02 | -0.01 | -0.13 | 0.00 | 0.09 | -0.24 | 0.11 | -0.02 | 0.13 | 0.08 | -0.08 | -0.03 | 0.07 | -0.03 | -0.03 | 0.11 | -0.26 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.85 | 0.07 | -1.74% | 1.62% | 12.9% |
| 2 | -0.60 | -0.01 | -1.23% | 0.96% | 7.6% |
| 5 | -0.53 | -0.04 | -1.08% | 0.74% | 5.8% |
| 10 | -0.45 | -0.04 | -0.93% | 0.60% | 4.8% |
| 20 | -0.36 | -0.00 | -0.75% | 0.49% | 3.9% |
| 40 | -0.22 | 0.09 | -0.48% | 0.41% | 3.3% |
| 60 | -0.15 | 0.14 | -0.32% | 0.38% | 3.0% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.02 | 0.01 | 0.01 | 0.00 | -0.02 | -0.01 | -0.03 | -0.02 | -0.02 | 0.00 | -0.00 | 0.00 | -0.02 | -0.03 | -0.02 | -0.03 | -0.02 | -0.04 | -0.06 | -0.05 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.20 | 1.42 | 1.11 | 2.69 | 1.64 | 1.42 | 1.11 |
| 2013 | -0.15 | -0.36 | -0.64 | 0.08 | -0.97 | -0.36 | -0.64 |
| 2014 | -0.02 | 1.54 | 1.25 | 1.14 | 0.17 | 1.54 | 1.25 |
| 2015 | -0.23 | 1.92 | 1.61 | 0.60 | -0.37 | 1.92 | 1.61 |
| 2016 | -0.36 | -1.71 | -2.01 | -2.44 | -3.34 | -1.71 | -2.01 |
| 2017 | 0.02 | -0.35 | -0.64 | -0.05 | -0.95 | -0.35 | -0.64 |
| 2018 | -0.03 | -0.67 | -1.00 | -1.10 | -2.11 | -0.67 | -1.00 |
| 2019 | 0.05 | 0.01 | -0.27 | 0.39 | -0.45 | 0.01 | -0.27 |
| 2020 | 0.30 | -1.21 | -1.50 | -0.64 | -1.44 | -1.21 | -1.50 |
| 2021 | 0.06 | 1.17 | 0.91 | 0.42 | -0.41 | 1.17 | 0.91 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.14

- Top 1% of name-days: -466% of the gross P&L (17% of the absolute contributions); top 10 names: -176%.
- Returns clipped at ±30%: gross Sharpe 0.27 (return a year 0.54% against 0.31%).
- Against the market: long side 0.55% a year (Sharpe 0.27), short side -0.22% (Sharpe -0.09; positive = its names lagged the market); long share 168%. Raw: long 8.40%, short -8.09%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 84% | 0.26% | 0.15 | 0.63 |
| mid | 14% | 0.04% | 0.03 | 0.36 |
| high | 2% | 0.01% | 0.03 | 0.01 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| STRP@2013-08-01 |  | -0.154% | -49.6% | 564 |
| PTCT@2013-06-20 | PTCT | -0.113% | -36.4% | 1825 |
| ESPR@2013-06-26 | ESPR | 0.099% | 32.0% | 1761 |
| ADPT@2014-06-25 | ADPT | 0.086% | 27.8% | 441 |
| RUBI@2014-04-02 | MGNI | -0.080% | -25.9% | 942 |
| BOOT@2014-10-30 | BOOT | -0.078% | -25.3% | 1470 |
| NBR@2004-01-02 | NBR | -0.078% | -25.1% | 331 |
| HA@2004-01-02 | HA | -0.077% | -25.0% | 2369 |
| ACAD@2004-05-27 | ACAD | -0.075% | -24.2% | 2244 |
| SEDG@2015-03-26 | SEDG | -0.075% | -24.2% | 1424 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00317 | 171.6% | -0.5444% | -17.6% |  |
| 2013-11-12 | VNDA@2006-04-12 | VNDA | -0.00521 | 95.9% | -0.5002% | -16.2% |  |
| 2013-07-15 | LEAP@2005-06-29 | LEAP | -0.00439 | 112.4% | -0.4939% | -16.0% |  |
| 2013-01-31 | CLN@2004-01-02 | CLSN | -0.00601 | -81.2% | 0.4876% | 15.8% | yes |
| 2014-01-09 | ICPT@2012-10-11 | ICPT | 0.00173 | 281.1% | 0.4869% | 15.7% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | -0.00313 | 151.2% | -0.4729% | -15.3% |  |
| 2013-03-28 | ZONA@2004-01-02 | RPRX | -0.00555 | 76.3% | -0.4241% | -13.7% |  |
| 2013-04-11 | ACAD@2004-05-27 | ACAD | -0.00634 | 64.4% | -0.4083% | -13.2% |  |
| 2018-02-14 | FOSL@2004-01-02 | FOSL | -0.00446 | 87.7% | -0.3910% | -12.6% |  |
| 2016-11-11 | PTCT@2013-06-20 | PTCT | -0.00400 | 88.3% | -0.3533% | -11.4% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.07

- Top 1% of name-days: -1036% of the gross P&L (15% of the absolute contributions); top 10 names: -431%.
- Returns clipped at ±30%: gross Sharpe 0.06 (return a year 0.12% against 0.13%).
- Against the market: long side 0.31% a year (Sharpe 0.14), short side -0.18% (Sharpe -0.07; positive = its names lagged the market); long share 238%. Raw: long 8.19%, short -8.05%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 218% | 0.29% | 0.17 | 0.63 |
| mid | -100% | -0.13% | -0.10 | 0.37 |
| high | -17% | -0.02% | -0.48 | 0.00 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| STRP@2013-08-01 |  | -0.140% | -104.2% | 495 |
| CWEI@2004-01-02 |  | -0.128% | -95.3% | 1197 |
| PTCT@2013-06-20 | PTCT | -0.104% | -77.6% | 1203 |
| ESPR@2013-06-26 | ESPR | 0.100% | 74.7% | 1204 |
| HA@2004-01-02 | HA | -0.081% | -60.0% | 1546 |
| BOOT@2014-10-30 | BOOT | -0.078% | -58.1% | 1413 |
| CWH@2016-10-07 | CWH | -0.077% | -57.5% | 641 |
| MWK@2019-06-12 | ATER | 0.076% | 56.9% | 115 |
| TGTX@2013-05-30 | TGTX | -0.075% | -55.8% | 1254 |
| ZYNE@2015-08-05 | ZYNE | -0.073% | -54.3% | 621 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00375 | 171.6% | -0.6441% | -48.0% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | -0.00342 | 130.0% | -0.4442% | -33.1% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | 0.00222 | 193.5% | 0.4291% | 32.0% |  |
| 2014-01-09 | ICPT@2012-10-11 | ICPT | 0.00140 | 281.1% | 0.3929% | 29.3% |  |
| 2018-02-14 | FOSL@2004-01-02 | FOSL | -0.00433 | 87.7% | -0.3800% | -28.3% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00162 | 230.9% | 0.3735% | 27.8% |  |
| 2018-09-18 | VKTX@2015-04-29 | VKTX | -0.00425 | 87.3% | -0.3712% | -27.7% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | -0.00245 | 151.2% | -0.3709% | -27.7% |  |
| 2012-06-22 | HNR@2004-01-02 | HNR | -0.00390 | 86.9% | -0.3386% | -25.2% |  |
| 2013-01-31 | CLN@2004-01-02 | CLSN | -0.00414 | -81.2% | 0.3357% | 25.0% | yes |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.12 | 0.13 | -0.02 |

## Trials

Trials in this window, every evaluation counted: **80,124**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
