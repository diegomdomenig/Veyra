# r2_sh76_constraint_x_disagreement__stuck_z

SH76: overpricing needs both a short-sale constraint and disagreement: DIS = xr(xz(ln M_63(V / sh)) + xz(sd of the abnormal short ratio a over 63 sessions)), FINRA files and bars through t-1; CI = SH77's constraint index known at t; raw = -max(xr(CI), 0) * max(DIS, 0); the stuck-borrow product, all names, z transform.

Family SH, catalogue idea SH76; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.48** |
| Sharpe, gross, unsmoothed | 0.48 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.50 / 0.50 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.49 / 0.49 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -185% / 18% / -50% |
| rank IC (1 session ahead), mean | -0.0014 |
| IC information ratio, annualised | -0.33 |
| IC t-stat (Newey-West, 10 lags) | -1.09 |
| years with positive IC | 30% |
| share of names scored exactly 0 (sparse above 50%) | 75% |
| event IC (scored names only), mean / t-stat | 0.0045 / 3.76 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.41 |
| best-net smoothing half-life (sessions) | 40 |
| Sharpe, gross, best-net half-life | 0.44 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.19 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.23 |
| Sharpe, net, traded one session later | 0.17 |
| Sharpe, net of the cost model ($100M) | -0.12 |
| annual return, net of 5 bps | 0.55% |
| daily turnover | 3.5% |
| cost-model cost a year | 1.35% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.52% / 0.73% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 93% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.78.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.48 | 0.24 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.48 | 0.24 |
| residual Sharpe after momentum and reversal | 0.50 | 0.38 |
| Sharpe, gross, returns clipped at ±30% | 0.49 | 0.30 |
| rank IC x 100 | -0.14 | 0.13 |
| IC t-stat | -1.09 | 1.31 |
| P&L t-stat, gross, unsmoothed | 1.41 | 0.67 |
| Sharpe, gross, best-net half-life | 0.44 | 0.14 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.19 | 0.02 |
| best-net half-life | 40 | 40 |
| style R² | 0.56 | 0.81 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.48 | **0.50** | -0.07 | 0.03 | 0.02 |
| unsmoothed (h0) | 0.48 | 0.50 | -0.07 | 0.03 | 0.02 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.01 | -0.08 | -0.46 | 0.01 | 0.15 | -0.62 | -0.19 | -0.03 | -0.04 | 0.19 | 0.10 | 0.15 | 0.32 | 0.14 | -0.20 | 0.56 | 0.21 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.23 | 0.48 | -0.58% | 1.50% | 11.9% |
| 2 | -0.02 | 0.43 | -0.06% | 0.90% | 7.2% |
| 5 | 0.07 | 0.44 | 0.17% | 0.71% | 5.6% |
| 10 | 0.11 | 0.43 | 0.28% | 0.59% | 4.7% |
| 20 | 0.16 | 0.43 | 0.44% | 0.50% | 4.0% |
| 40 | 0.19 | 0.44 | 0.55% | 0.44% | 3.5% |
| 60 | 0.19 | 0.42 | 0.56% | 0.42% | 3.3% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.14 | -0.15 | -0.14 | -0.13 | -0.14 | -0.15 | -0.13 | -0.13 | -0.14 | -0.13 | -0.14 | -0.16 | -0.16 | -0.16 | -0.16 | -0.15 | -0.15 | -0.13 | -0.12 | -0.13 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=40).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.37 | 0.51 | -0.33 | 0.51 | -0.33 | 0.81 | 0.53 |
| 2013 | -0.21 | -0.54 | -1.53 | -0.54 | -1.53 | -0.14 | -0.47 |
| 2014 | -0.02 | 2.33 | 1.31 | 2.33 | 1.31 | 2.69 | 2.37 |
| 2015 | -0.80 | 1.29 | 0.37 | 1.29 | 0.37 | 0.95 | 0.64 |
| 2016 | 0.37 | 1.54 | 0.72 | 1.54 | 0.72 | 2.16 | 1.88 |
| 2017 | 0.11 | 1.36 | 0.49 | 1.36 | 0.49 | 1.19 | 0.90 |
| 2018 | -0.30 | 0.39 | -0.40 | 0.39 | -0.40 | 0.48 | 0.21 |
| 2019 | -0.26 | 0.73 | -0.08 | 0.73 | -0.08 | 0.16 | -0.13 |
| 2020 | -0.07 | -2.13 | -2.64 | -2.13 | -2.64 | -2.38 | -2.57 |
| 2021 | 0.16 | 1.21 | 0.78 | 1.21 | 0.78 | 0.92 | 0.77 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.48

- Top 1% of name-days: -185% of the gross P&L (18% of the absolute contributions); top 10 names: -50%.
- Returns clipped at ±30%: gross Sharpe 0.49 (return a year 1.19% against 1.17%).
- Against the market: long side 0.41% a year (Sharpe 0.23), short side 0.77% (Sharpe 0.24; positive = its names lagged the market); long share 35%. Raw: long 8.27%, short -7.10%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 140% | 1.64% | 0.76 | 0.29 |
| mid | 33% | 0.39% | 0.29 | 0.35 |
| high | -73% | -0.86% | -0.38 | 0.36 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| TSLA@2010-06-29 | TSLA | -0.157% | -13.4% | 2517 |
| AVII@2004-01-02 | SRPT | -0.124% | -10.6% | 2328 |
| GME@2004-01-02 | GME | 0.115% | 9.8% | 2252 |
| ENPH@2012-03-30 | ENPH | -0.095% | -8.1% | 989 |
| GPRO@2014-06-26 | GPRO | 0.087% | 7.4% | 1244 |
| NVAX@2004-01-02 | NVAX | -0.083% | -7.1% | 985 |
| LCC@2005-09-27 | AAL | -0.083% | -7.1% | 2516 |
| W@2014-10-02 | W | -0.082% | -6.9% | 1574 |
| AXSM@2015-11-19 | AXSM | -0.081% | -6.9% | 695 |
| ITCI@2014-01-31 | ITCI | -0.080% | -6.8% | 1595 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00290 | 193.5% | -0.5610% | -4.8% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | -0.00251 | 199.7% | -0.5017% | -4.3% |  |
| 2013-07-15 | LEAP@2005-06-29 | LEAP | -0.00296 | 112.4% | -0.3323% | -2.8% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00112 | 295.4% | 0.3321% | 2.8% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | -0.00188 | 168.1% | -0.3156% | -2.7% |  |
| 2021-01-27 | GME@2004-01-02 | GME | 0.00217 | 134.8% | 0.2931% | 2.5% |  |
| 2012-04-19 | HGSI@2004-01-02 | HGSI | -0.00268 | 97.6% | -0.2617% | -2.2% |  |
| 2021-01-26 | GME@2004-01-02 | GME | 0.00236 | 92.7% | 0.2188% | 1.9% |  |
| 2020-02-20 | STMP@2004-01-02 | STMP | -0.00324 | 65.5% | -0.2125% | -1.8% |  |
| 2018-02-14 | FOSL@2004-01-02 | FOSL | -0.00235 | 87.7% | -0.2063% | -1.8% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.29 | -0.08 | 0.05 |

## Trials

Trials in this window, every evaluation counted: **80,334**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
