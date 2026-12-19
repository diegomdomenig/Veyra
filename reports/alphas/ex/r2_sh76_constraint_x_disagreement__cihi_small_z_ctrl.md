# r2_sh76_constraint_x_disagreement__cihi_small_z_ctrl

SH76: overpricing needs both a short-sale constraint and disagreement: DIS = xr(xz(ln M_63(V / sh)) + xz(sd of the abnormal short ratio a over 63 sessions)), FINRA files and bars through t-1; CI = SH77's constraint index known at t; raw = -max(xr(CI), 0) * max(DIS, 0); Control: -max(xr(CI), 0) alone, the less liquid half only (gated), z transform (the constraint hinge in the form of the third batch).

Family SH, catalogue idea SH76; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=40)** | **0.75** |
| Sharpe, gross, unsmoothed | 0.64 |
| Sharpe, gross, after momentum and reversal (h=40 / h0) | 0.83 / 0.67 |
| Sharpe, gross, returns clipped at ±30% (h=40 / h0) | 0.78 / 0.68 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -19% / 15% / -9% |
| rank IC (1 session ahead), mean | 0.0020 |
| IC information ratio, annualised | 0.56 |
| IC t-stat (Newey-West, 10 lags) | 1.79 |
| years with positive IC | 70% |
| share of names scored exactly 0 (sparse above 50%) | 49% |
| event IC (scored names only), mean / t-stat | 0.0006 / 0.58 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.88 |
| best-net smoothing half-life (sessions) | 40 |
| Sharpe, gross, best-net half-life | 0.75 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.52 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.52 |
| Sharpe, net, traded one session later | 0.51 |
| Sharpe, net of the cost model ($100M) | 0.13 |
| annual return, net of 5 bps | 1.41% |
| daily turnover | 2.9% |
| cost-model cost a year | 1.42% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.25% / 0.77% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.81.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.75 | 0.52 |
| best-gross half-life | 40 | 40 |
| Sharpe, gross, unsmoothed | 0.64 | 0.43 |
| residual Sharpe after momentum and reversal | 0.83 | 0.65 |
| Sharpe, gross, returns clipped at ±30% | 0.78 | 0.60 |
| rank IC x 100 | 0.20 | 0.36 |
| IC t-stat | 1.79 | 2.87 |
| P&L t-stat, gross, unsmoothed | 1.88 | 1.24 |
| Sharpe, gross, best-net half-life | 0.75 | 0.52 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.52 | 0.39 |
| best-net half-life | 40 | 60 |
| style R² | 0.51 | 0.70 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=40) | 0.75 | **0.83** | -0.07 | -0.03 | 0.01 |
| unsmoothed (h0) | 0.64 | 0.67 | -0.07 | 0.02 | 0.02 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.09 | 0.01 | -0.40 | -0.05 | 0.15 | -0.58 | -0.09 | -0.01 | -0.06 | 0.13 | 0.15 | 0.20 | 0.31 | 0.14 | -0.26 | 0.51 | 0.61 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.20 | 0.64 | 0.54% | 0.91% | 7.2% |
| 2 | 0.29 | 0.62 | 0.77% | 0.63% | 5.0% |
| 5 | 0.36 | 0.65 | 0.95% | 0.53% | 4.2% |
| 10 | 0.43 | 0.69 | 1.14% | 0.45% | 3.6% |
| 20 | 0.49 | 0.74 | 1.32% | 0.40% | 3.2% |
| 40 | 0.52 | 0.75 | 1.41% | 0.37% | 2.9% |
| 60 | 0.52 | 0.75 | 1.42% | 0.36% | 2.8% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.20 | 0.19 | 0.20 | 0.19 | 0.18 | 0.18 | 0.18 | 0.20 | 0.21 | 0.21 | 0.22 | 0.21 | 0.20 | 0.20 | 0.21 | 0.22 | 0.21 | 0.20 | 0.22 | 0.22 |

## By year

Sharpe gross / net at the best-gross half-life (h=40), unsmoothed (h0) and at the best-net half-life (h=40).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.68 | 2.81 | 2.51 | 2.93 | 2.36 | 2.81 | 2.51 |
| 2013 | 0.46 | 0.65 | 0.36 | 0.36 | -0.27 | 0.65 | 0.36 |
| 2014 | 0.00 | 1.48 | 1.20 | 1.81 | 1.23 | 1.48 | 1.20 |
| 2015 | 0.16 | 1.34 | 1.07 | 0.52 | 0.01 | 1.34 | 1.07 |
| 2016 | 0.96 | 3.01 | 2.76 | 3.11 | 2.62 | 3.01 | 2.76 |
| 2017 | -0.08 | 0.07 | -0.19 | 0.18 | -0.29 | 0.07 | -0.19 |
| 2018 | -0.01 | 0.13 | -0.14 | 0.21 | -0.30 | 0.13 | -0.14 |
| 2019 | 0.08 | 1.31 | 1.01 | 1.58 | 1.05 | 1.31 | 1.01 |
| 2020 | -0.78 | -1.97 | -2.15 | -2.41 | -2.71 | -1.97 | -2.15 |
| 2021 | 0.54 | 1.37 | 1.21 | 1.11 | 0.80 | 1.37 | 1.21 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=40), gross Sharpe 0.75

- Top 1% of name-days: -19% of the gross P&L (15% of the absolute contributions); top 10 names: -9%.
- Returns clipped at ±30%: gross Sharpe 0.78 (return a year 2.04% against 2.03%).
- Against the market: long side 1.25% a year (Sharpe 0.54), short side 0.77% (Sharpe 0.34; positive = its names lagged the market); long share 62%. Raw: long 9.12%, short -7.09%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 170% | 3.44% | 1.03 | 0.65 |
| mid | -71% | -1.44% | -0.55 | 0.34 |
| high | 1% | 0.02% | 0.12 | 0.01 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| PRTA@2012-12-21 | PRTA | 0.114% | 5.6% | 1910 |
| PTC@2004-01-02 | PAR | -0.066% | -3.2% | 441 |
| TRUP@2014-07-18 | TRUP | -0.064% | -3.2% | 945 |
| CTRN@2005-05-18 | CTRN | 0.064% | 3.2% | 2517 |
| MGNX@2013-10-10 | MGNX | 0.063% | 3.1% | 1741 |
| STRP@2013-08-01 |  | -0.062% | -3.1% | 564 |
| USNA@2004-01-02 | USNA | -0.062% | -3.1% | 2517 |
| EBIX@2004-01-02 | EBIX | -0.060% | -3.0% | 2517 |
| SEDG@2015-03-26 | SEDG | -0.059% | -2.9% | 1424 |
| ITCI@2014-01-31 | ITCI | -0.059% | -2.9% | 1594 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00261 | 171.6% | -0.4484% | -2.2% |  |
| 2014-01-09 | ICPT@2012-10-11 | ICPT | 0.00153 | 281.1% | 0.4310% | 2.1% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00170 | 230.9% | 0.3923% | 1.9% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.00246 | 130.4% | 0.3210% | 1.6% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | -0.00186 | 168.1% | -0.3126% | -1.5% |  |
| 2013-07-15 | LEAP@2005-06-29 | LEAP | -0.00261 | 112.4% | -0.2934% | -1.5% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | -0.00181 | 151.2% | -0.2729% | -1.3% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | 0.00226 | 119.6% | 0.2707% | 1.3% |  |
| 2019-10-10 | RARX@2016-10-26 | RARX | 0.00259 | 101.1% | 0.2616% | 1.3% |  |
| 2015-01-20 | FXCM@2010-12-02 | FXCM | -0.00283 | -87.3% | 0.2470% | 1.2% | yes |

### Book at the unsmoothed (h=0), gross Sharpe 0.64

- Top 1% of name-days: -67% of the gross P&L (13% of the absolute contributions); top 10 names: -21%.
- Returns clipped at ±30%: gross Sharpe 0.68 (return a year 1.75% against 1.70%).
- Against the market: long side 1.11% a year (Sharpe 0.46), short side 0.58% (Sharpe 0.25; positive = its names lagged the market); long share 66%. Raw: long 8.98%, short -7.28%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 199% | 3.39% | 1.01 | 0.66 |
| mid | -100% | -1.70% | -0.65 | 0.34 |
| high | 1% | 0.01% | 0.44 | 0.00 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| PRTA@2012-12-21 | PRTA | 0.079% | 4.7% | 1907 |
| GHQ@2008-03-20 | IRDM | -0.075% | -4.4% | 2458 |
| MGNX@2013-10-10 | MGNX | 0.072% | 4.3% | 1658 |
| ALLK@2018-07-19 | ALLK | -0.069% | -4.1% | 485 |
| STRP@2013-08-01 |  | -0.068% | -4.0% | 495 |
| PTC@2004-01-02 | PAR | -0.063% | -3.7% | 441 |
| RUN@2015-08-05 | RUN | -0.061% | -3.6% | 795 |
| USNA@2004-01-02 | USNA | -0.060% | -3.5% | 2517 |
| ITCI@2014-01-31 | ITCI | -0.058% | -3.4% | 1410 |
| EBIX@2004-01-02 | EBIX | -0.057% | -3.4% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00235 | 230.9% | 0.5425% | 3.2% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00247 | 171.6% | -0.4239% | -2.5% |  |
| 2014-01-09 | ICPT@2012-10-11 | ICPT | 0.00147 | 281.1% | 0.4146% | 2.4% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.00265 | 130.4% | 0.3455% | 2.0% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00168 | 193.5% | -0.3249% | -1.9% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | 0.00214 | 146.0% | 0.3129% | 1.8% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | -0.00174 | 168.1% | -0.2926% | -1.7% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | 0.00238 | 119.6% | 0.2844% | 1.7% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | -0.00183 | 151.2% | -0.2763% | -1.6% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | -0.00211 | 130.0% | -0.2741% | -1.6% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.45 | 0.28 | 0.43 |

## Trials

Trials in this window, every evaluation counted: **80,096**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
