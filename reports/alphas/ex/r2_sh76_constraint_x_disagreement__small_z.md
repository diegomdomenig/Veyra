# r2_sh76_constraint_x_disagreement__small_z

SH76: overpricing needs both a short-sale constraint and disagreement: DIS = xr(xz(ln M_63(V / sh)) + xz(sd of the abnormal short ratio a over 63 sessions)), FINRA files and bars through t-1; CI = SH77's constraint index known at t; raw = -max(xr(CI), 0) * max(DIS, 0); the catalogue's product, the less liquid half only (63-session dollar volume through t-1; gated), z transform.

Family SH, catalogue idea SH76; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.39** |
| Sharpe, gross, unsmoothed | 0.21 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.47 / 0.23 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.48 / 0.25 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -138% / 18% / -34% |
| rank IC (1 session ahead), mean | 0.0003 |
| IC information ratio, annualised | 0.08 |
| IC t-stat (Newey-West, 10 lags) | 0.27 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 69% |
| event IC (scored names only), mean / t-stat | 0.0025 / 1.83 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.65 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.39 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.18 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.18 |
| Sharpe, net, traded one session later | 0.16 |
| Sharpe, net of the cost model ($100M) | -0.28 |
| annual return, net of 5 bps | 0.53% |
| daily turnover | 3.2% |
| cost-model cost a year | 1.78% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.96% / 0.22% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.79.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.39 | 0.27 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | 0.21 | 0.14 |
| residual Sharpe after momentum and reversal | 0.47 | 0.43 |
| Sharpe, gross, returns clipped at ±30% | 0.48 | 0.39 |
| rank IC x 100 | 0.03 | 0.22 |
| IC t-stat | 0.27 | 1.56 |
| P&L t-stat, gross, unsmoothed | 0.65 | 0.41 |
| Sharpe, gross, best-net half-life | 0.39 | 0.27 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.18 | 0.15 |
| best-net half-life | 60 | 60 |
| style R² | 0.45 | 0.68 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.39 | **0.47** | -0.02 | -0.07 | 0.01 |
| unsmoothed (h0) | 0.21 | 0.23 | -0.03 | -0.01 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.05 | -0.02 | -0.30 | -0.07 | 0.14 | -0.62 | -0.02 | 0.06 | -0.00 | 0.11 | 0.09 | 0.10 | 0.19 | 0.07 | -0.20 | 0.45 | 0.40 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.34 | 0.21 | -1.02% | 1.39% | 11.1% |
| 2 | -0.19 | 0.18 | -0.58% | 0.87% | 6.9% |
| 5 | -0.10 | 0.21 | -0.30% | 0.69% | 5.5% |
| 10 | -0.03 | 0.25 | -0.08% | 0.58% | 4.6% |
| 20 | 0.05 | 0.29 | 0.14% | 0.49% | 3.9% |
| 40 | 0.13 | 0.35 | 0.39% | 0.43% | 3.4% |
| 60 | 0.18 | 0.39 | 0.53% | 0.41% | 3.2% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.03 | 0.01 | 0.01 | 0.01 | -0.01 | 0.02 | 0.02 | 0.03 | 0.03 | 0.05 | 0.01 | 0.02 | -0.00 | 0.00 | -0.01 | 0.01 | 0.01 | 0.03 | 0.02 | -0.01 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.36 | 1.75 | 1.51 | 2.70 | 2.07 | 1.75 | 1.51 |
| 2013 | 0.43 | 0.29 | 0.06 | 0.13 | -0.48 | 0.29 | 0.06 |
| 2014 | -0.42 | 1.31 | 1.08 | 1.00 | 0.39 | 1.31 | 1.08 |
| 2015 | -0.20 | 2.10 | 1.86 | 0.43 | -0.17 | 2.10 | 1.86 |
| 2016 | 0.47 | 0.76 | 0.51 | 0.23 | -0.38 | 0.76 | 0.51 |
| 2017 | -0.18 | -0.29 | -0.53 | 0.09 | -0.50 | -0.29 | -0.53 |
| 2018 | -0.08 | -0.41 | -0.69 | -0.77 | -1.42 | -0.41 | -0.69 |
| 2019 | 0.01 | 0.89 | 0.64 | 0.68 | 0.06 | 0.89 | 0.64 |
| 2020 | -0.25 | -2.21 | -2.39 | -2.02 | -2.42 | -2.21 | -2.39 |
| 2021 | 0.18 | 1.18 | 1.01 | 0.69 | 0.26 | 1.18 | 1.01 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.39

- Top 1% of name-days: -138% of the gross P&L (18% of the absolute contributions); top 10 names: -34%.
- Returns clipped at ±30%: gross Sharpe 0.48 (return a year 1.39% against 1.19%).
- Against the market: long side 0.96% a year (Sharpe 0.38), short side 0.22% (Sharpe 0.07; positive = its names lagged the market); long share 82%. Raw: long 8.83%, short -7.64%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 318% | 3.77% | 0.91 | 0.62 |
| mid | -218% | -2.58% | -0.71 | 0.36 |
| high | -1% | -0.01% | -0.03 | 0.01 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| STRP@2013-08-01 |  | -0.128% | -10.8% | 564 |
| PTCT@2013-06-20 | PTCT | -0.115% | -9.7% | 1825 |
| ESPR@2013-06-26 | ESPR | 0.109% | 9.2% | 1761 |
| SEDG@2015-03-26 | SEDG | -0.098% | -8.3% | 1424 |
| PRTA@2012-12-21 | PRTA | 0.097% | 8.2% | 1910 |
| ACMR@2017-11-03 | ACMR | -0.090% | -7.6% | 463 |
| RUBI@2014-04-02 | MGNI | -0.088% | -7.5% | 942 |
| HA@2004-01-02 | HA | -0.087% | -7.3% | 2369 |
| CTRN@2005-05-18 | CTRN | 0.085% | 7.1% | 2517 |
| LGIH@2013-11-07 | LGIH | -0.084% | -7.1% | 1573 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00418 | 171.6% | -0.7168% | -6.1% |  |
| 2014-01-09 | ICPT@2012-10-11 | ICPT | 0.00232 | 281.1% | 0.6529% | 5.5% |  |
| 2013-07-15 | LEAP@2005-06-29 | LEAP | -0.00514 | 112.4% | -0.5783% | -4.9% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | -0.00290 | 151.2% | -0.4383% | -3.7% |  |
| 2016-06-27 | HTWR@2009-02-25 | HTWR | -0.00460 | 92.8% | -0.4265% | -3.6% |  |
| 2013-01-31 | CLN@2004-01-02 | CLSN | -0.00501 | -81.2% | 0.4063% | 3.4% | yes |
| 2013-11-12 | VNDA@2006-04-12 | VNDA | -0.00388 | 95.9% | -0.3725% | -3.1% |  |
| 2013-04-11 | ACAD@2004-05-27 | ACAD | -0.00567 | 64.4% | -0.3650% | -3.1% |  |
| 2013-09-25 | MAKO@2008-02-14 | MAKO | -0.00405 | 82.2% | -0.3332% | -2.8% |  |
| 2018-02-14 | FOSL@2004-01-02 | FOSL | -0.00373 | 87.7% | -0.3271% | -2.8% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.21

- Top 1% of name-days: -407% of the gross P&L (16% of the absolute contributions); top 10 names: -99%.
- Returns clipped at ±30%: gross Sharpe 0.25 (return a year 0.71% against 0.62%).
- Against the market: long side 0.38% a year (Sharpe 0.14), short side 0.22% (Sharpe 0.07; positive = its names lagged the market); long share 63%. Raw: long 8.25%, short -7.63%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 497% | 3.09% | 0.73 | 0.63 |
| mid | -392% | -2.44% | -0.68 | 0.37 |
| high | -4% | -0.03% | -0.48 | 0.00 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| STRP@2013-08-01 |  | -0.154% | -24.8% | 495 |
| PTCT@2013-06-20 | PTCT | -0.120% | -19.2% | 1203 |
| ESPR@2013-06-26 | ESPR | 0.113% | 18.2% | 1204 |
| HA@2004-01-02 | HA | -0.104% | -16.7% | 1546 |
| CWEI@2004-01-02 |  | -0.101% | -16.2% | 1197 |
| BOOT@2014-10-30 | BOOT | -0.100% | -16.0% | 1413 |
| MWK@2019-06-12 | ATER | 0.090% | 14.5% | 115 |
| ZYNE@2015-08-05 | ZYNE | -0.084% | -13.6% | 621 |
| AIMT@2015-08-06 | AIMT | -0.080% | -12.8% | 817 |
| SEDG@2015-03-26 | SEDG | -0.076% | -12.2% | 580 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00522 | 171.6% | -0.8959% | -14.4% |  |
| 2014-01-09 | ICPT@2012-10-11 | ICPT | 0.00202 | 281.1% | 0.5690% | 9.1% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | -0.00432 | 130.0% | -0.5622% | -9.0% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | -0.00331 | 151.2% | -0.5002% | -8.0% |  |
| 2019-02-25 | ONCE@2015-01-30 | ONCE | -0.00371 | 120.1% | -0.4459% | -7.2% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00180 | 230.9% | 0.4159% | 6.7% |  |
| 2018-09-18 | VKTX@2015-04-29 | VKTX | -0.00456 | 87.3% | -0.3982% | -6.4% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | 0.00196 | 193.5% | 0.3784% | 6.1% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | -0.00254 | 145.0% | -0.3686% | -5.9% |  |
| 2020-09-08 | CRBP@2015-04-16 | CRBP | -0.00486 | -75.9% | 0.3685% | 5.9% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.06 | 0.19 | -0.14 |

## Trials

Trials in this window, every evaluation counted: **79,599**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
