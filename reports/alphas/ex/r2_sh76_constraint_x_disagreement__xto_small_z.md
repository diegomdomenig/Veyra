# r2_sh76_constraint_x_disagreement__xto_small_z

SH76: overpricing needs both a short-sale constraint and disagreement: DIS = xr(xz(ln M_63(V / sh)) + xz(sd of the abnormal short ratio a over 63 sessions)), FINRA files and bars through t-1; CI = SH77's constraint index known at t; raw = -max(xr(CI), 0) * max(DIS, 0); the pure turnover interaction fitted among the less liquid half, that half only (gated), z transform.

Family SH, catalogue idea SH76; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.40** |
| Sharpe, gross, unsmoothed | 0.34 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.35 / 0.23 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.53 / 0.43 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -210% / 17% / -61% |
| rank IC (1 session ahead), mean | 0.0005 |
| IC information ratio, annualised | 0.24 |
| IC t-stat (Newey-West, 10 lags) | 0.70 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0015 / 1.57 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.04 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.40 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.13 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.13 |
| Sharpe, net, traded one session later | 0.12 |
| Sharpe, net of the cost model ($100M) | -0.37 |
| annual return, net of 5 bps | 0.29% |
| daily turnover | 2.7% |
| cost-model cost a year | 1.45% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.69% / 0.21% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.95.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.40 | 0.47 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | 0.34 | 0.40 |
| residual Sharpe after momentum and reversal | 0.35 | 0.50 |
| Sharpe, gross, returns clipped at ±30% | 0.53 | 0.62 |
| rank IC x 100 | 0.05 | 0.13 |
| IC t-stat | 0.70 | 2.01 |
| P&L t-stat, gross, unsmoothed | 1.04 | 1.21 |
| Sharpe, gross, best-net half-life | 0.40 | 0.47 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.13 | 0.25 |
| best-net half-life | 60 | 60 |
| style R² | 0.15 | 0.27 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.40 | **0.35** | 0.02 | 0.03 | 0.00 |
| unsmoothed (h0) | 0.34 | 0.23 | 0.03 | 0.07 | 0.02 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.01 | -0.01 | -0.21 | 0.05 | 0.11 | -0.25 | 0.01 | -0.07 | 0.11 | 0.12 | -0.05 | 0.03 | 0.14 | 0.01 | -0.03 | 0.15 | -0.08 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.12 | 0.34 | -0.27% | 0.81% | 6.5% |
| 2 | -0.06 | 0.30 | -0.14% | 0.58% | 4.6% |
| 5 | -0.03 | 0.29 | -0.06% | 0.49% | 3.9% |
| 10 | 0.02 | 0.32 | 0.05% | 0.44% | 3.5% |
| 20 | 0.07 | 0.36 | 0.16% | 0.38% | 3.1% |
| 40 | 0.11 | 0.38 | 0.25% | 0.35% | 2.8% |
| 60 | 0.13 | 0.40 | 0.29% | 0.33% | 2.7% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.05 | 0.05 | 0.04 | 0.05 | 0.04 | 0.05 | 0.05 | 0.05 | 0.05 | 0.06 | 0.06 | 0.06 | 0.04 | 0.04 | 0.04 | 0.05 | 0.06 | 0.05 | 0.06 | 0.05 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.46 | 2.24 | 1.92 | 2.90 | 2.34 | 2.24 | 1.92 |
| 2013 | -0.09 | -0.42 | -0.69 | 0.11 | -0.45 | -0.42 | -0.69 |
| 2014 | 0.13 | 2.34 | 2.08 | 2.00 | 1.49 | 2.34 | 2.08 |
| 2015 | -0.24 | 1.15 | 0.85 | 0.58 | 0.07 | 1.15 | 0.85 |
| 2016 | -0.12 | -1.12 | -1.39 | -1.42 | -1.87 | -1.12 | -1.39 |
| 2017 | 0.22 | 0.34 | 0.09 | 0.38 | -0.05 | 0.34 | 0.09 |
| 2018 | -0.04 | 0.82 | 0.52 | -0.15 | -0.67 | 0.82 | 0.52 |
| 2019 | -0.13 | -0.38 | -0.63 | -0.03 | -0.46 | -0.38 | -0.63 |
| 2020 | 0.07 | -1.63 | -1.90 | -1.19 | -1.56 | -1.63 | -1.90 |
| 2021 | 0.21 | 1.37 | 1.15 | 1.24 | 0.87 | 1.37 | 1.15 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.40

- Top 1% of name-days: -210% of the gross P&L (17% of the absolute contributions); top 10 names: -61%.
- Returns clipped at ±30%: gross Sharpe 0.53 (return a year 1.08% against 0.88%).
- Against the market: long side 0.69% a year (Sharpe 0.33), short side 0.21% (Sharpe 0.08; positive = its names lagged the market); long share 77%. Raw: long 8.54%, short -7.67%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 51% | 0.45% | 0.25 | 0.62 |
| mid | 51% | 0.45% | 0.31 | 0.37 |
| high | -2% | -0.02% | -0.09 | 0.01 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| STRP@2013-08-01 |  | -0.131% | -14.9% | 564 |
| AXSM@2015-11-19 | AXSM | -0.092% | -10.4% | 694 |
| PTCT@2013-06-20 | PTCT | -0.082% | -9.3% | 1825 |
| ICPT@2012-10-11 | ICPT | 0.080% | 9.1% | 2013 |
| HA@2004-01-02 | HA | -0.080% | -9.1% | 2369 |
| CWEI@2004-01-02 |  | -0.078% | -8.9% | 1340 |
| CWH@2016-10-07 | CWH | -0.077% | -8.8% | 1069 |
| RUBI@2014-04-02 | MGNI | -0.076% | -8.6% | 942 |
| MAXR@2017-10-10 | MAXR | -0.076% | -8.6% | 631 |
| ADPT@2014-06-25 | ADPT | 0.075% | 8.5% | 441 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2017-12-27 | WATT@2014-03-28 | WATT | -0.00401 | 168.1% | -0.6746% | -7.7% |  |
| 2014-01-09 | ICPT@2012-10-11 | ICPT | 0.00220 | 281.1% | 0.6183% | 7.0% |  |
| 2013-07-15 | LEAP@2005-06-29 | LEAP | -0.00441 | 112.4% | -0.4952% | -5.6% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00262 | 171.6% | -0.4494% | -5.1% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | -0.00261 | 151.2% | -0.3945% | -4.5% |  |
| 2013-01-31 | CLN@2004-01-02 | CLSN | -0.00478 | -81.2% | 0.3876% | 4.4% | yes |
| 2018-02-14 | FOSL@2004-01-02 | FOSL | -0.00424 | 87.7% | -0.3720% | -4.2% |  |
| 2013-11-12 | VNDA@2006-04-12 | VNDA | -0.00384 | 95.9% | -0.3680% | -4.2% |  |
| 2013-09-25 | MAKO@2008-02-14 | MAKO | -0.00439 | 82.2% | -0.3610% | -4.1% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | 0.00203 | 172.2% | 0.3488% | 4.0% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.34

- Top 1% of name-days: -273% of the gross P&L (15% of the absolute contributions); top 10 names: -96%.
- Returns clipped at ±30%: gross Sharpe 0.43 (return a year 0.94% against 0.79%).
- Against the market: long side 0.68% a year (Sharpe 0.30), short side 0.12% (Sharpe 0.05; positive = its names lagged the market); long share 85%. Raw: long 8.55%, short -7.76%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 41% | 0.32% | 0.17 | 0.62 |
| mid | 56% | 0.45% | 0.26 | 0.38 |
| high | 3% | 0.02% | 0.46 | 0.00 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| STRP@2013-08-01 |  | -0.131% | -16.6% | 495 |
| PTCT@2013-06-20 | PTCT | -0.120% | -15.2% | 1203 |
| AXSM@2015-11-19 | AXSM | -0.092% | -11.7% | 477 |
| PLT@2004-01-02 | POLY | -0.087% | -11.0% | 2470 |
| BOOT@2014-10-30 | BOOT | -0.086% | -10.9% | 1413 |
| CWEI@2004-01-02 |  | -0.083% | -10.6% | 1197 |
| HA@2004-01-02 | HA | -0.083% | -10.6% | 1546 |
| LXU@2004-01-02 | LXU | -0.077% | -9.7% | 1592 |
| IMGN@2004-01-02 | IMGN | -0.077% | -9.7% | 1469 |
| ICPT@2012-10-11 | ICPT | 0.076% | 9.6% | 302 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2012-10-11 | ICPT | 0.00232 | 281.1% | 0.6509% | 8.3% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | -0.00349 | 168.1% | -0.5869% | -7.4% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00307 | 171.6% | -0.5265% | -6.7% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00252 | 193.5% | -0.4869% | -6.2% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | -0.00297 | 151.2% | -0.4498% | -5.7% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | -0.00339 | 130.0% | -0.4404% | -5.6% |  |
| 2018-02-14 | FOSL@2004-01-02 | FOSL | -0.00428 | 87.7% | -0.3757% | -4.8% |  |
| 2018-09-18 | VKTX@2015-04-29 | VKTX | -0.00429 | 87.3% | -0.3747% | -4.8% |  |
| 2013-09-25 | MAKO@2008-02-14 | MAKO | -0.00442 | 82.2% | -0.3635% | -4.6% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | 0.00248 | 146.0% | 0.3620% | 4.6% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.05 | 0.22 | 0.41 |

## Trials

Trials in this window, every evaluation counted: **80,068**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
