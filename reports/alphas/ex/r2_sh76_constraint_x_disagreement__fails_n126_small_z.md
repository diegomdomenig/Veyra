# r2_sh76_constraint_x_disagreement__fails_n126_small_z

SH76: overpricing needs both a short-sale constraint and disagreement: DIS = xr(xz(ln M_63(V / sh)) + xz(sd of the abnormal short ratio a over 63 sessions)), FINRA files and bars through t-1; CI = SH77's constraint index known at t; raw = -max(xr(CI), 0) * max(DIS, 0); CI = fails-only index over 126 dates, the less liquid half only (gated), z transform.

Family SH, catalogue idea SH76; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.34** |
| Sharpe, gross, unsmoothed | 0.32 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.44 / 0.34 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.43 / 0.38 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -171% / 18% / -42% |
| rank IC (1 session ahead), mean | 0.0003 |
| IC information ratio, annualised | 0.08 |
| IC t-stat (Newey-West, 10 lags) | 0.28 |
| years with positive IC | 40% |
| share of names scored exactly 0 (sparse above 50%) | 70% |
| event IC (scored names only), mean / t-stat | 0.0031 / 2.28 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.00 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.34 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.12 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.12 |
| Sharpe, net, traded one session later | 0.10 |
| Sharpe, net of the cost model ($100M) | -0.33 |
| annual return, net of 5 bps | 0.38% |
| daily turnover | 3.2% |
| cost-model cost a year | 1.78% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.89% / 0.13% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.79.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.34 | 0.23 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | 0.32 | 0.20 |
| residual Sharpe after momentum and reversal | 0.44 | 0.39 |
| Sharpe, gross, returns clipped at ±30% | 0.43 | 0.35 |
| rank IC x 100 | 0.03 | 0.23 |
| IC t-stat | 0.28 | 1.66 |
| P&L t-stat, gross, unsmoothed | 1.00 | 0.59 |
| Sharpe, gross, best-net half-life | 0.34 | 0.23 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.12 | 0.11 |
| best-net half-life | 60 | 60 |
| style R² | 0.44 | 0.67 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.34 | **0.44** | -0.04 | -0.07 | 0.01 |
| unsmoothed (h0) | 0.32 | 0.34 | -0.04 | 0.00 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.04 | -0.03 | -0.31 | -0.06 | 0.14 | -0.61 | -0.05 | 0.07 | -0.01 | 0.12 | 0.09 | 0.11 | 0.21 | 0.08 | -0.21 | 0.44 | 0.32 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.19 | 0.32 | -0.57% | 1.29% | 10.3% |
| 2 | -0.03 | 0.32 | -0.09% | 0.81% | 6.5% |
| 5 | 0.02 | 0.32 | 0.07% | 0.65% | 5.2% |
| 10 | 0.04 | 0.31 | 0.13% | 0.56% | 4.4% |
| 20 | 0.06 | 0.29 | 0.17% | 0.48% | 3.8% |
| 40 | 0.09 | 0.32 | 0.29% | 0.42% | 3.4% |
| 60 | 0.12 | 0.34 | 0.38% | 0.40% | 3.2% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.03 | 0.02 | 0.04 | 0.02 | 0.00 | 0.02 | 0.01 | 0.03 | 0.03 | 0.03 | 0.01 | -0.01 | 0.00 | 0.00 | 0.00 | 0.02 | 0.04 | 0.04 | 0.02 | 0.01 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.35 | 1.57 | 1.32 | 2.35 | 1.74 | 1.57 | 1.32 |
| 2013 | 0.42 | 0.39 | 0.17 | 0.37 | -0.20 | 0.39 | 0.17 |
| 2014 | -0.44 | 1.08 | 0.86 | 1.03 | 0.48 | 1.08 | 0.86 |
| 2015 | -0.17 | 2.00 | 1.76 | 0.57 | 0.03 | 2.00 | 1.76 |
| 2016 | 0.57 | 0.83 | 0.58 | 0.67 | 0.12 | 0.83 | 0.58 |
| 2017 | -0.17 | -0.32 | -0.56 | 0.02 | -0.54 | -0.32 | -0.56 |
| 2018 | -0.09 | -0.66 | -0.94 | -1.16 | -1.76 | -0.66 | -0.94 |
| 2019 | -0.07 | 0.32 | 0.08 | 0.09 | -0.46 | 0.32 | 0.08 |
| 2020 | -0.25 | -1.90 | -2.07 | -1.33 | -1.70 | -1.90 | -2.07 |
| 2021 | 0.18 | 1.21 | 1.03 | 1.06 | 0.67 | 1.21 | 1.03 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.34

- Top 1% of name-days: -171% of the gross P&L (18% of the absolute contributions); top 10 names: -42%.
- Returns clipped at ±30%: gross Sharpe 0.43 (return a year 1.26% against 1.03%).
- Against the market: long side 0.89% a year (Sharpe 0.35), short side 0.13% (Sharpe 0.04; positive = its names lagged the market); long share 87%. Raw: long 8.76%, short -7.73%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 343% | 3.54% | 0.88 | 0.62 |
| mid | -243% | -2.50% | -0.70 | 0.37 |
| high | -1% | -0.01% | -0.03 | 0.01 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| STRP@2013-08-01 |  | -0.127% | -12.4% | 564 |
| PTCT@2013-06-20 | PTCT | -0.119% | -11.6% | 1825 |
| ESPR@2013-06-26 | ESPR | 0.109% | 10.6% | 1761 |
| SEDG@2015-03-26 | SEDG | -0.099% | -9.6% | 1424 |
| ACMR@2017-11-03 | ACMR | -0.095% | -9.2% | 463 |
| UCO@2004-01-02 | AROC | -0.094% | -9.1% | 2011 |
| HA@2004-01-02 | HA | -0.093% | -9.0% | 2369 |
| PRTA@2012-12-21 | PRTA | 0.093% | 9.0% | 1910 |
| RUBI@2014-04-02 | MGNI | -0.090% | -8.8% | 942 |
| CTRN@2005-05-18 | CTRN | 0.086% | 8.3% | 2490 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00442 | 171.6% | -0.7591% | -7.4% |  |
| 2014-01-09 | ICPT@2012-10-11 | ICPT | 0.00232 | 281.1% | 0.6523% | 6.3% |  |
| 2013-07-15 | LEAP@2005-06-29 | LEAP | -0.00494 | 112.4% | -0.5558% | -5.4% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | -0.00297 | 151.2% | -0.4485% | -4.4% |  |
| 2016-06-27 | HTWR@2009-02-25 | HTWR | -0.00481 | 92.8% | -0.4460% | -4.3% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | -0.00248 | 170.8% | -0.4234% | -4.1% |  |
| 2019-02-25 | ONCE@2015-01-30 | ONCE | -0.00351 | 120.1% | -0.4214% | -4.1% |  |
| 2013-01-31 | CLN@2004-01-02 | CLSN | -0.00485 | -81.2% | 0.3936% | 3.8% | yes |
| 2013-11-12 | VNDA@2006-04-12 | VNDA | -0.00366 | 95.9% | -0.3512% | -3.4% |  |
| 2013-04-11 | ACAD@2004-05-27 | ACAD | -0.00532 | 64.4% | -0.3425% | -3.3% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.32

- Top 1% of name-days: -283% of the gross P&L (17% of the absolute contributions); top 10 names: -65%.
- Returns clipped at ±30%: gross Sharpe 0.38 (return a year 1.09% against 0.97%).
- Against the market: long side 0.55% a year (Sharpe 0.20), short side 0.39% (Sharpe 0.11; positive = its names lagged the market); long share 59%. Raw: long 8.43%, short -7.46%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 306% | 2.97% | 0.71 | 0.62 |
| mid | -204% | -1.98% | -0.56 | 0.38 |
| high | -2% | -0.02% | -0.41 | 0.00 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| STRP@2013-08-01 |  | -0.153% | -15.8% | 495 |
| ESPR@2013-06-26 | ESPR | 0.120% | 12.4% | 1204 |
| PTCT@2013-06-20 | PTCT | -0.116% | -11.9% | 1203 |
| CWEI@2004-01-02 |  | -0.107% | -11.0% | 1181 |
| HA@2004-01-02 | HA | -0.106% | -10.9% | 1546 |
| CCXI@2012-02-08 | CCXI | -0.095% | -9.7% | 283 |
| BOOT@2014-10-30 | BOOT | -0.090% | -9.3% | 1413 |
| MWK@2019-06-12 | ATER | 0.088% | 9.1% | 115 |
| ZYNE@2015-08-05 | ZYNE | -0.085% | -8.8% | 621 |
| ARVN@2018-09-27 | ARVN | -0.083% | -8.6% | 437 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00540 | 171.6% | -0.9263% | -9.6% |  |
| 2014-01-09 | ICPT@2012-10-11 | ICPT | 0.00209 | 281.1% | 0.5862% | 6.0% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | -0.00447 | 130.0% | -0.5817% | -6.0% |  |
| 2019-02-25 | ONCE@2015-01-30 | ONCE | -0.00467 | 120.1% | -0.5605% | -5.8% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | -0.00336 | 151.2% | -0.5086% | -5.2% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | 0.00317 | 146.0% | 0.4632% | 4.8% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00178 | 230.9% | 0.4107% | 4.2% |  |
| 2013-02-25 | AFFY@2006-12-15 | AFFY | -0.00478 | -85.4% | 0.4078% | 4.2% | yes |
| 2018-09-18 | VKTX@2015-04-29 | VKTX | -0.00456 | 87.3% | -0.3978% | -4.1% |  |
| 2020-09-08 | CRBP@2015-04-16 | CRBP | -0.00504 | -75.9% | 0.3826% | 3.9% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.06 | 0.19 | -0.03 |

## Trials

Trials in this window, every evaluation counted: **79,655**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
