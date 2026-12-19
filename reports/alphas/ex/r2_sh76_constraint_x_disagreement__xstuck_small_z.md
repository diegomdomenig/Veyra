# r2_sh76_constraint_x_disagreement__xstuck_small_z

SH76: overpricing needs both a short-sale constraint and disagreement: DIS = xr(xz(ln M_63(V / sh)) + xz(sd of the abnormal short ratio a over 63 sessions)), FINRA files and bars through t-1; CI = SH77's constraint index known at t; raw = -max(xr(CI), 0) * max(DIS, 0); the stuck-borrow product's residual on xr(CI) and xr(sd_63(a)) among the less liquid half, that half only (gated), z transform.

Family SH, catalogue idea SH76; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=20)** | **0.66** |
| Sharpe, gross, unsmoothed | 0.47 |
| Sharpe, gross, after momentum and reversal (h=20 / h0) | 0.65 / 0.43 |
| Sharpe, gross, returns clipped at ±30% (h=20 / h0) | 0.72 / 0.53 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -9% / 19% / -10% |
| rank IC (1 session ahead), mean | -0.0001 |
| IC information ratio, annualised | -0.03 |
| IC t-stat (Newey-West, 10 lags) | -0.09 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0003 / 0.36 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.50 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.59 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.28 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.25 |
| Sharpe, net, traded one session later | 0.28 |
| Sharpe, net of the cost model ($100M) | -0.38 |
| annual return, net of 5 bps | 0.68% |
| daily turnover | 3.8% |
| cost-model cost a year | 2.07% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.72% / 0.71% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.95.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.66 | 0.65 |
| best-gross half-life | 20 | 20 |
| Sharpe, gross, unsmoothed | 0.47 | 0.53 |
| residual Sharpe after momentum and reversal | 0.65 | 0.70 |
| Sharpe, gross, returns clipped at ±30% | 0.72 | 0.73 |
| rank IC x 100 | -0.01 | 0.04 |
| IC t-stat | -0.09 | 0.72 |
| P&L t-stat, gross, unsmoothed | 1.50 | 1.67 |
| Sharpe, gross, best-net half-life | 0.59 | 0.57 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.28 | 0.31 |
| best-net half-life | 60 | 60 |
| style R² | 0.10 | 0.24 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=20) | 0.66 | **0.65** | 0.01 | 0.01 | 0.00 |
| unsmoothed (h0) | 0.47 | 0.43 | 0.02 | 0.02 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.05 | -0.06 | -0.21 | 0.06 | 0.07 | -0.23 | -0.03 | 0.01 | 0.05 | 0.12 | -0.02 | 0.04 | 0.12 | 0.03 | 0.00 | 0.10 | 0.21 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.71 | 0.47 | -1.47% | 2.20% | 17.5% |
| 2 | -0.20 | 0.52 | -0.41% | 1.25% | 9.9% |
| 5 | 0.01 | 0.58 | 0.01% | 0.95% | 7.5% |
| 10 | 0.14 | 0.63 | 0.30% | 0.77% | 6.1% |
| 20 | 0.25 | 0.66 | 0.55% | 0.63% | 5.0% |
| 40 | 0.27 | 0.61 | 0.62% | 0.53% | 4.2% |
| 60 | 0.28 | 0.59 | 0.68% | 0.48% | 3.8% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.01 | 0.01 | -0.01 | -0.01 | -0.04 | -0.04 | -0.03 | -0.02 | -0.02 | -0.04 | -0.03 | -0.05 | -0.01 | -0.03 | -0.01 | -0.01 | -0.02 | -0.01 | -0.00 | 0.02 |

## By year

Sharpe gross / net at the best-gross half-life (h=20), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.08 | 1.75 | 1.23 | 1.44 | -0.09 | 1.55 | 1.15 |
| 2013 | 0.05 | 1.31 | 0.73 | 0.12 | -1.48 | 1.51 | 1.11 |
| 2014 | 0.04 | 2.59 | 2.10 | 1.65 | 0.28 | 2.57 | 2.22 |
| 2015 | -0.16 | -1.04 | -1.46 | -0.78 | -2.11 | -0.98 | -1.30 |
| 2016 | 0.27 | 1.16 | 0.74 | 0.74 | -0.48 | 0.68 | 0.35 |
| 2017 | -0.02 | 0.26 | -0.09 | 1.20 | 0.03 | 0.18 | -0.05 |
| 2018 | 0.04 | 1.68 | 1.33 | 0.57 | -0.45 | 2.17 | 1.90 |
| 2019 | -0.18 | -0.71 | -1.11 | -0.39 | -1.49 | -1.01 | -1.30 |
| 2020 | -0.02 | -0.33 | -0.70 | -0.27 | -1.19 | -0.71 | -1.01 |
| 2021 | -0.16 | 0.86 | 0.52 | 0.86 | -0.16 | 0.83 | 0.57 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=20), gross Sharpe 0.66

- Top 1% of name-days: -9% of the gross P&L (19% of the absolute contributions); top 10 names: -10%.
- Returns clipped at ±30%: gross Sharpe 0.72 (return a year 1.45% against 1.43%).
- Against the market: long side 0.71% a year (Sharpe 0.34), short side 0.74% (Sharpe 0.28; positive = its names lagged the market); long share 49%. Raw: long 8.58%, short -7.14%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 42% | 0.60% | 0.34 | 0.63 |
| mid | 56% | 0.81% | 0.53 | 0.37 |
| high | 2% | 0.02% | 0.19 | 0.01 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| AXSM@2015-11-19 | AXSM | -0.155% | -10.8% | 694 |
| BE@2018-07-25 | BE | -0.125% | -8.7% | 545 |
| ZYNE@2015-08-05 | ZYNE | 0.103% | 7.2% | 630 |
| FLXN@2014-02-12 |  | -0.097% | -6.8% | 1236 |
| RUN@2015-08-05 | RUN | -0.097% | -6.8% | 1299 |
| CRC@2014-12-01 | CRC | 0.084% | 5.9% | 762 |
| GPAC@2015-10-29 | PRPL | -0.082% | -5.7% | 441 |
| YELL@2004-01-02 | YRCW | 0.080% | 5.6% | 1385 |
| DMN@2004-01-02 | PYX | 0.077% | 5.4% | 283 |
| ICPT@2012-10-11 | ICPT | 0.072% | 5.0% | 2013 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2017-12-27 | WATT@2014-03-28 | WATT | -0.00415 | 168.1% | -0.6969% | -4.9% |  |
| 2015-09-16 | ITCI@2014-01-31 | ITCI | -0.00556 | 86.9% | -0.4825% | -3.4% |  |
| 2019-12-16 | AXSM@2015-11-19 | AXSM | -0.00672 | 70.5% | -0.4742% | -3.3% |  |
| 2014-01-09 | ICPT@2012-10-11 | ICPT | 0.00152 | 281.1% | 0.4276% | 3.0% |  |
| 2021-01-27 | CVM@2004-01-02 | CVM | -0.00561 | 72.5% | -0.4069% | -2.8% |  |
| 2015-05-20 | AVII@2004-01-02 | SRPT | -0.00647 | 60.2% | -0.3895% | -2.7% |  |
| 2018-09-27 | GERN@2004-01-02 | GERN | -0.00618 | -62.9% | 0.3889% | 2.7% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00167 | 230.9% | 0.3850% | 2.7% |  |
| 2012-02-23 | VVUS@2004-01-02 | VVUS | -0.00484 | 77.5% | -0.3753% | -2.6% |  |
| 2018-12-27 | WATT@2014-03-28 | WATT | -0.00690 | 53.7% | -0.3708% | -2.6% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.47

- Top 1% of name-days: -94% of the gross P&L (16% of the absolute contributions); top 10 names: -43%.
- Returns clipped at ±30%: gross Sharpe 0.53 (return a year 1.01% against 0.98%).
- Against the market: long side 0.54% a year (Sharpe 0.25), short side 0.46% (Sharpe 0.18; positive = its names lagged the market); long share 54%. Raw: long 8.41%, short -7.43%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 32% | 0.32% | 0.19 | 0.64 |
| mid | 63% | 0.62% | 0.42 | 0.36 |
| high | 4% | 0.04% | 0.66 | 0.00 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ITCI@2014-01-31 | ITCI | -0.111% | -11.3% | 1410 |
| AXSM@2015-11-19 | AXSM | -0.106% | -10.8% | 477 |
| UNT@2004-01-02 | UNT | -0.095% | -9.7% | 1929 |
| SPWRA@2008-09-30 | SPWR | -0.094% | -9.6% | 819 |
| BE@2018-07-25 | BE | -0.090% | -9.2% | 181 |
| ZYNE@2015-08-05 | ZYNE | 0.083% | 8.5% | 621 |
| RUN@2015-08-05 | RUN | -0.081% | -8.3% | 795 |
| EVH@2015-06-05 | EVH | 0.078% | 8.0% | 1269 |
| LEAP@2005-06-29 |  | -0.077% | -7.8% | 490 |
| MCRB@2015-06-26 | MCRB | 0.071% | 7.3% | 702 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00455 | 193.5% | -0.8813% | -9.0% |  |
| 2013-07-15 | LEAP@2005-06-29 | LEAP | -0.00475 | 112.4% | -0.5336% | -5.5% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | -0.00241 | 168.1% | -0.4052% | -4.1% |  |
| 2016-11-11 | PTCT@2013-06-20 | PTCT | -0.00439 | 88.3% | -0.3882% | -4.0% |  |
| 2018-02-14 | FOSL@2004-01-02 | FOSL | -0.00418 | 87.7% | -0.3669% | -3.7% |  |
| 2013-01-31 | CLN@2004-01-02 | CLSN | -0.00433 | -81.2% | 0.3518% | 3.6% | yes |
| 2014-01-09 | ICPT@2012-10-11 | ICPT | 0.00125 | 281.1% | 0.3512% | 3.6% |  |
| 2016-01-20 | ZFGN@2014-06-19 | ZFGN | -0.00439 | 78.6% | -0.3455% | -3.5% |  |
| 2019-12-16 | AXSM@2015-11-19 | AXSM | -0.00477 | 70.5% | -0.3366% | -3.4% |  |
| 2021-01-26 | VIR@2019-10-11 | VIR | -0.00439 | 74.3% | -0.3260% | -3.3% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.03 | 0.13 | 0.18 |

## Trials

Trials in this window, every evaluation counted: **80,110**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
