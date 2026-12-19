# r2_sh76_constraint_x_disagreement__xto_fails_n126_small_z

SH76: overpricing needs both a short-sale constraint and disagreement: DIS = xr(xz(ln M_63(V / sh)) + xz(sd of the abnormal short ratio a over 63 sessions)), FINRA files and bars through t-1; CI = SH77's constraint index known at t; raw = -max(xr(CI), 0) * max(DIS, 0); the pure turnover interaction on the fails-only index over 126 dates, fitted among the less liquid half, that half only (gated), z transform.

Family SH, catalogue idea SH76; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.41** |
| Sharpe, gross, unsmoothed | 0.41 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.33 / 0.33 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.53 / 0.53 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -204% / 15% / -58% |
| rank IC (1 session ahead), mean | 0.0004 |
| IC information ratio, annualised | 0.18 |
| IC t-stat (Newey-West, 10 lags) | 0.53 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0013 / 1.46 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.32 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.34 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.07 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.01 |
| Sharpe, net, traded one session later | 0.05 |
| Sharpe, net of the cost model ($100M) | -0.42 |
| annual return, net of 5 bps | 0.17% |
| daily turnover | 2.6% |
| cost-model cost a year | 1.44% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.55% / 0.23% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.95.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.41 | 0.45 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.41 | 0.45 |
| residual Sharpe after momentum and reversal | 0.33 | 0.47 |
| Sharpe, gross, returns clipped at ±30% | 0.53 | 0.58 |
| rank IC x 100 | 0.04 | 0.13 |
| IC t-stat | 0.53 | 2.07 |
| P&L t-stat, gross, unsmoothed | 1.32 | 1.41 |
| Sharpe, gross, best-net half-life | 0.34 | 0.39 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.07 | 0.17 |
| best-net half-life | 60 | 60 |
| style R² | 0.15 | 0.28 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.41 | **0.33** | 0.02 | 0.05 | 0.01 |
| unsmoothed (h0) | 0.41 | 0.33 | 0.02 | 0.05 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.01 | -0.02 | -0.23 | 0.06 | 0.10 | -0.26 | -0.03 | -0.04 | 0.10 | 0.13 | -0.03 | 0.05 | 0.16 | 0.02 | -0.04 | 0.15 | -0.11 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.01 | 0.41 | 0.03% | 0.69% | 5.5% |
| 2 | 0.04 | 0.37 | 0.09% | 0.52% | 4.2% |
| 5 | 0.03 | 0.34 | 0.07% | 0.46% | 3.6% |
| 10 | 0.02 | 0.31 | 0.05% | 0.41% | 3.3% |
| 20 | 0.02 | 0.30 | 0.05% | 0.37% | 3.0% |
| 40 | 0.05 | 0.31 | 0.10% | 0.35% | 2.7% |
| 60 | 0.07 | 0.34 | 0.17% | 0.33% | 2.6% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.04 | 0.03 | 0.04 | 0.04 | 0.04 | 0.04 | 0.03 | 0.02 | 0.03 | 0.04 | 0.04 | 0.04 | 0.03 | 0.03 | 0.03 | 0.04 | 0.04 | 0.04 | 0.07 | 0.06 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.39 | 2.50 | 2.01 | 2.50 | 2.01 | 2.14 | 1.84 |
| 2013 | -0.09 | -0.10 | -0.56 | -0.10 | -0.56 | -0.45 | -0.72 |
| 2014 | 0.22 | 2.26 | 1.83 | 2.26 | 1.83 | 2.24 | 1.98 |
| 2015 | -0.20 | 0.69 | 0.26 | 0.69 | 0.26 | 0.99 | 0.69 |
| 2016 | -0.09 | -0.88 | -1.28 | -0.88 | -1.28 | -0.92 | -1.19 |
| 2017 | 0.22 | 0.23 | -0.15 | 0.23 | -0.15 | 0.38 | 0.14 |
| 2018 | -0.19 | -0.38 | -0.84 | -0.38 | -0.84 | 0.45 | 0.16 |
| 2019 | -0.29 | -0.56 | -0.95 | -0.56 | -0.95 | -0.93 | -1.18 |
| 2020 | 0.05 | -0.69 | -1.04 | -0.69 | -1.04 | -1.33 | -1.61 |
| 2021 | 0.34 | 1.50 | 1.17 | 1.50 | 1.17 | 1.31 | 1.09 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.41

- Top 1% of name-days: -204% of the gross P&L (15% of the absolute contributions); top 10 names: -58%.
- Returns clipped at ±30%: gross Sharpe 0.53 (return a year 1.15% against 0.97%).
- Against the market: long side 0.74% a year (Sharpe 0.32), short side 0.25% (Sharpe 0.09; positive = its names lagged the market); long share 75%. Raw: long 8.60%, short -7.63%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 26% | 0.26% | 0.14 | 0.62 |
| mid | 71% | 0.69% | 0.39 | 0.38 |
| high | 3% | 0.02% | 0.48 | 0.00 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| STRP@2013-08-01 |  | -0.129% | -13.3% | 495 |
| PTCT@2013-06-20 | PTCT | -0.096% | -10.0% | 1203 |
| AXSM@2015-11-19 | AXSM | -0.091% | -9.4% | 477 |
| CWEI@2004-01-02 |  | -0.086% | -8.9% | 1181 |
| ICPT@2012-10-11 | ICPT | 0.085% | 8.8% | 302 |
| HA@2004-01-02 | HA | -0.083% | -8.6% | 1546 |
| MAXR@2017-10-10 | MAXR | -0.080% | -8.3% | 389 |
| GES@2004-01-02 | GES | -0.079% | -8.1% | 1789 |
| IMGN@2004-01-02 | IMGN | -0.075% | -7.7% | 1418 |
| ADPT@2014-06-25 | ADPT | 0.074% | 7.6% | 236 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2012-10-11 | ICPT | 0.00245 | 281.1% | 0.6876% | 7.1% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00348 | 171.6% | -0.5974% | -6.2% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | -0.00345 | 168.1% | -0.5807% | -6.0% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00248 | 193.5% | -0.4802% | -5.0% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | -0.00296 | 151.2% | -0.4480% | -4.6% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | -0.00332 | 130.0% | -0.4311% | -4.5% |  |
| 2013-07-15 | LEAP@2005-06-29 | LEAP | -0.00368 | 112.4% | -0.4131% | -4.3% |  |
| 2018-02-14 | FOSL@2004-01-02 | FOSL | -0.00435 | 87.7% | -0.3820% | -4.0% |  |
| 2018-09-18 | VKTX@2015-04-29 | VKTX | -0.00412 | 87.3% | -0.3594% | -3.7% |  |
| 2021-10-08 | CCXI@2012-02-08 | CCXI | -0.00371 | 96.0% | -0.3563% | -3.7% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.07 | 0.22 | 0.47 |

## Trials

Trials in this window, every evaluation counted: **80,166**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
