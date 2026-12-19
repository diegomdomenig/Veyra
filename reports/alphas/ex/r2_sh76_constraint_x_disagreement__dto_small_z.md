# r2_sh76_constraint_x_disagreement__dto_small_z

SH76: overpricing needs both a short-sale constraint and disagreement: DIS = xr(xz(ln M_63(V / sh)) + xz(sd of the abnormal short ratio a over 63 sessions)), FINRA files and bars through t-1; CI = SH77's constraint index known at t; raw = -max(xr(CI), 0) * max(DIS, 0); DIS from turnover only, the less liquid half only (gated), z transform.

Family SH, catalogue idea SH76; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.39** |
| Sharpe, gross, unsmoothed | 0.34 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.48 / 0.35 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.48 / 0.44 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -185% / 18% / -60% |
| rank IC (1 session ahead), mean | 0.0007 |
| IC information ratio, annualised | 0.20 |
| IC t-stat (Newey-West, 10 lags) | 0.65 |
| years with positive IC | 60% |
| share of names scored exactly 0 (sparse above 50%) | 69% |
| event IC (scored names only), mean / t-stat | 0.0047 / 3.31 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.04 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.39 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.19 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.19 |
| Sharpe, net, traded one session later | 0.17 |
| Sharpe, net of the cost model ($100M) | -0.23 |
| annual return, net of 5 bps | 0.62% |
| daily turnover | 3.1% |
| cost-model cost a year | 1.73% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.81% / 0.43% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.78.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.39 | 0.26 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | 0.34 | 0.19 |
| residual Sharpe after momentum and reversal | 0.48 | 0.41 |
| Sharpe, gross, returns clipped at ±30% | 0.48 | 0.37 |
| rank IC x 100 | 0.07 | 0.28 |
| IC t-stat | 0.65 | 1.88 |
| P&L t-stat, gross, unsmoothed | 1.04 | 0.57 |
| Sharpe, gross, best-net half-life | 0.39 | 0.26 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.19 | 0.15 |
| best-net half-life | 60 | 60 |
| style R² | 0.51 | 0.71 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.39 | **0.48** | -0.07 | -0.05 | 0.01 |
| unsmoothed (h0) | 0.34 | 0.35 | -0.06 | 0.02 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.02 | -0.04 | -0.34 | -0.04 | 0.16 | -0.65 | -0.10 | 0.03 | -0.01 | 0.12 | 0.10 | 0.12 | 0.23 | 0.07 | -0.19 | 0.51 | 0.43 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.00 | 0.34 | 0.00% | 0.89% | 7.1% |
| 2 | 0.04 | 0.29 | 0.12% | 0.62% | 4.9% |
| 5 | 0.08 | 0.31 | 0.25% | 0.53% | 4.2% |
| 10 | 0.12 | 0.34 | 0.40% | 0.47% | 3.7% |
| 20 | 0.16 | 0.37 | 0.53% | 0.42% | 3.3% |
| 40 | 0.18 | 0.38 | 0.58% | 0.39% | 3.1% |
| 60 | 0.19 | 0.39 | 0.62% | 0.38% | 3.1% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.07 | 0.05 | 0.04 | 0.05 | 0.04 | 0.04 | 0.05 | 0.06 | 0.06 | 0.07 | 0.07 | 0.05 | 0.03 | 0.03 | 0.03 | 0.03 | 0.04 | 0.01 | 0.02 | 0.02 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.31 | 1.58 | 1.36 | 2.08 | 1.69 | 1.58 | 1.36 |
| 2013 | 0.35 | 0.20 | -0.01 | 0.46 | 0.08 | 0.20 | -0.01 |
| 2014 | -0.28 | 1.70 | 1.49 | 1.53 | 1.13 | 1.70 | 1.49 |
| 2015 | -0.22 | 1.31 | 1.09 | 0.49 | 0.12 | 1.31 | 1.09 |
| 2016 | 0.72 | 0.82 | 0.60 | 0.82 | 0.45 | 0.82 | 0.60 |
| 2017 | -0.16 | 0.18 | -0.03 | 0.03 | -0.32 | 0.18 | -0.03 |
| 2018 | 0.01 | 0.71 | 0.47 | -0.19 | -0.56 | 0.71 | 0.47 |
| 2019 | 0.15 | 0.47 | 0.24 | 0.92 | 0.53 | 0.47 | 0.24 |
| 2020 | -0.37 | -2.38 | -2.54 | -2.29 | -2.54 | -2.38 | -2.54 |
| 2021 | 0.23 | 1.03 | 0.88 | 1.06 | 0.81 | 1.03 | 0.88 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.39

- Top 1% of name-days: -185% of the gross P&L (18% of the absolute contributions); top 10 names: -60%.
- Returns clipped at ±30%: gross Sharpe 0.48 (return a year 1.47% against 1.25%).
- Against the market: long side 0.81% a year (Sharpe 0.31), short side 0.43% (Sharpe 0.13; positive = its names lagged the market); long share 65%. Raw: long 8.68%, short -7.43%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 326% | 4.08% | 0.90 | 0.62 |
| mid | -222% | -2.77% | -0.68 | 0.36 |
| high | -4% | -0.05% | -0.22 | 0.02 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| STRP@2013-08-01 |  | -0.113% | -9.1% | 564 |
| PTC@2004-01-02 | PAR | -0.107% | -8.6% | 441 |
| PRTA@2012-12-21 | PRTA | 0.094% | 7.5% | 1910 |
| SEDG@2015-03-26 | SEDG | -0.093% | -7.4% | 1424 |
| LGIH@2013-11-07 | LGIH | -0.090% | -7.2% | 1573 |
| PTCT@2013-06-20 | PTCT | -0.090% | -7.2% | 1825 |
| HA@2004-01-02 | HA | -0.090% | -7.2% | 2369 |
| RUBI@2014-04-02 | MGNI | -0.089% | -7.1% | 942 |
| AXSM@2015-11-19 | AXSM | -0.086% | -6.9% | 694 |
| MAXR@2017-10-10 | MAXR | -0.081% | -6.5% | 631 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00401 | 171.6% | -0.6878% | -5.5% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | -0.00398 | 168.1% | -0.6697% | -5.4% |  |
| 2013-07-15 | LEAP@2005-06-29 | LEAP | -0.00559 | 112.4% | -0.6282% | -5.0% |  |
| 2014-01-09 | ICPT@2012-10-11 | ICPT | 0.00211 | 281.1% | 0.5931% | 4.8% |  |
| 2012-02-23 | VVUS@2004-01-02 | VVUS | -0.00587 | 77.5% | -0.4554% | -3.6% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | -0.00261 | 151.2% | -0.3942% | -3.2% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | 0.00224 | 172.2% | 0.3867% | 3.1% |  |
| 2013-09-25 | MAKO@2008-02-14 | MAKO | -0.00465 | 82.2% | -0.3819% | -3.1% |  |
| 2013-01-31 | CLN@2004-01-02 | CLSN | -0.00435 | -81.2% | 0.3530% | 2.8% | yes |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | -0.00267 | 130.0% | -0.3476% | -2.8% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.34

- Top 1% of name-days: -253% of the gross P&L (16% of the absolute contributions); top 10 names: -89%.
- Returns clipped at ±30%: gross Sharpe 0.44 (return a year 1.42% against 1.14%).
- Against the market: long side 0.80% a year (Sharpe 0.28), short side 0.33% (Sharpe 0.09; positive = its names lagged the market); long share 71%. Raw: long 8.67%, short -7.53%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 364% | 4.15% | 0.81 | 0.62 |
| mid | -265% | -3.03% | -0.65 | 0.38 |
| high | 2% | 0.02% | 0.46 | 0.00 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| PTCT@2013-06-20 | PTCT | -0.130% | -11.4% | 1203 |
| STRP@2013-08-01 |  | -0.129% | -11.3% | 495 |
| BOOT@2014-10-30 | BOOT | -0.104% | -9.1% | 1413 |
| LXU@2004-01-02 | LXU | -0.101% | -8.9% | 1592 |
| PTC@2004-01-02 | PAR | -0.097% | -8.5% | 441 |
| HA@2004-01-02 | HA | -0.092% | -8.1% | 1546 |
| GES@2004-01-02 | GES | -0.092% | -8.0% | 1789 |
| AXSM@2015-11-19 | AXSM | -0.091% | -8.0% | 477 |
| BOFI@2005-03-15 | AX | -0.089% | -7.8% | 1971 |
| SCSS@2004-01-02 | SNBR | -0.087% | -7.6% | 1722 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00457 | 171.6% | -0.7837% | -6.9% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00346 | 193.5% | -0.6699% | -5.9% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | -0.00394 | 168.1% | -0.6625% | -5.8% |  |
| 2014-01-09 | ICPT@2012-10-11 | ICPT | 0.00208 | 281.1% | 0.5835% | 5.1% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | -0.00429 | 130.0% | -0.5577% | -4.9% |  |
| 2013-07-15 | LEAP@2005-06-29 | LEAP | -0.00473 | 112.4% | -0.5320% | -4.7% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | -0.00346 | 151.2% | -0.5239% | -4.6% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00199 | 230.9% | 0.4594% | 4.0% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | 0.00296 | 146.0% | 0.4315% | 3.8% |  |
| 2016-06-27 | HTWR@2009-02-25 | HTWR | -0.00456 | 92.8% | -0.4232% | -3.7% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.09 | 0.26 | 0.40 |

## Trials

Trials in this window, every evaluation counted: **79,977**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
