# r2_xs51_insider_vs_short__bear_flow_k1

Insiders vs short sellers: INET = IB - IABS over 63 sessions (IB distinct officer / director buyers, IABS sellers above their seasonal norm, IN25's baseline); SHT = rank of short interest / shares (2018 on) or SH2's pseudo short interest PSI; short build = short-interest surprise u or M_21 of the abnormal short ratio a; flow agree-bearish leg -1[IABS >= k, M_w(a) > 0] (1 + max(rk(PSI), 0)) on every name; k = 1, w = 21.

Family XS, catalogue idea XS51; neutralisation: industry+style; window cf (2022-01-03 to 2023-12-29); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.94** |
| Sharpe, gross, unsmoothed | 0.53 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 1.23 / 0.70 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.71 / 0.36 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 3% / 15% / 2% |
| rank IC (1 session ahead), mean | -0.0004 |
| IC information ratio, annualised | -0.08 |
| IC t-stat (Newey-West, 10 lags) | -0.11 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 93% |
| event IC (scored names only), mean / t-stat | 0.0135 / 2.15 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.74 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.94 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.55 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.55 |
| Sharpe, net, traded one session later | 0.50 |
| Sharpe, net of the cost model ($100M) | 0.17 |
| annual return, net of 5 bps | 0.90% |
| daily turnover | 3.2% |
| cost-model cost a year | 1.02% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.36% / 1.20% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.91.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.94 | 0.75 |
| best-gross half-life | 60 | 0 |
| Sharpe, gross, unsmoothed | 0.53 | 0.75 |
| residual Sharpe after momentum and reversal | 1.23 | 1.18 |
| Sharpe, gross, returns clipped at ±30% | 0.71 | 0.58 |
| rank IC x 100 | -0.04 | 0.02 |
| IC t-stat | -0.11 | 0.09 |
| P&L t-stat, gross, unsmoothed | 0.74 | 1.08 |
| Sharpe, gross, best-net half-life | 0.94 | 0.73 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.55 | 0.38 |
| best-net half-life | 60 | 60 |
| style R² | 0.33 | 0.38 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.94 | **1.23** | -0.16 | -0.02 | 0.25 |
| unsmoothed (h0) | 0.53 | 0.70 | -0.16 | -0.02 | 0.17 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.06 | 0.03 | -0.12 | 0.04 | -0.01 | 0.08 | -0.49 | -0.04 | -0.13 | -0.09 | 0.15 | 0.15 | 0.07 | 0.07 | -0.20 | 0.33 | 0.43 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.59 | 0.53 | -1.18% | 1.99% | 15.8% |
| 2 | -0.40 | 0.33 | -0.78% | 1.18% | 9.3% |
| 5 | -0.27 | 0.34 | -0.50% | 0.88% | 7.0% |
| 10 | -0.04 | 0.48 | -0.08% | 0.70% | 5.5% |
| 20 | 0.22 | 0.68 | 0.39% | 0.54% | 4.3% |
| 40 | 0.44 | 0.85 | 0.73% | 0.44% | 3.5% |
| 60 | 0.55 | 0.94 | 0.90% | 0.40% | 3.2% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.04 | 0.01 | -0.05 | -0.04 | -0.24 | -0.38 | -0.47 | -0.36 | -0.23 | -0.19 | -0.11 | 0.05 | 0.13 | 0.14 | 0.22 | 0.17 | 0.12 | 0.17 | 0.23 | 0.35 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2022 | -0.24 | 1.57 | 1.18 | 1.31 | 0.30 | 1.57 | 1.18 |
| 2023 | 0.16 | 0.25 | -0.16 | -0.51 | -1.82 | 0.25 | -0.16 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.94

- Top 1% of name-days: 3% of the gross P&L (15% of the absolute contributions); top 10 names: 2%.
- Returns clipped at ±30%: gross Sharpe 0.71 (return a year 1.13% against 1.55%).
- Against the market: long side 0.36% a year (Sharpe 0.42), short side 1.20% (Sharpe 0.74; positive = its names lagged the market); long share 23%. Raw: long 1.26%, short 0.29%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 94% | 1.46% | 1.46 | 0.30 |
| mid | -1% | -0.01% | -0.01 | 0.33 |
| high | 7% | 0.10% | 0.11 | 0.36 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| HSAC@2019-06-21 | IMVT | -0.200% | -12.9% | 249 |
| REV@2004-01-02 |  | 0.184% | 11.9% | 42 |
| EGHT@2004-01-02 | EGHT | 0.159% | 10.2% | 145 |
| MYOV@2016-10-27 |  | -0.145% | -9.3% | 314 |
| OM@2020-09-15 | OM | 0.142% | 9.2% | 147 |
| LOB@2015-07-23 | LOB | 0.141% | 9.1% | 500 |
| FLGT@2016-09-29 | FLGT | 0.140% | 9.0% | 501 |
| MARA@2014-07-28 | MARA | -0.137% | -8.9% | 481 |
| ACLS@2004-01-02 | ACLS | -0.133% | -8.6% | 501 |
| UPST@2020-12-16 | UPST | -0.122% | -7.9% | 501 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2023-09-26 | HSAC@2019-06-21 | IMVT | -0.00342 | 97.0% | -0.3315% | -10.8% |  |
| 2023-06-26 | FGEN@2014-11-14 | FGEN | -0.00215 | -83.1% | 0.1788% | 5.8% | yes |
| 2023-01-05 | NVCR@2015-10-02 | NVCR | -0.00256 | 68.5% | -0.1752% | -5.7% |  |
| 2023-11-09 | CDLX@2018-02-09 | CDLX | -0.00295 | -54.4% | 0.1606% | 5.2% |  |
| 2022-12-06 | GOSS@2019-02-08 | GOSS | -0.00210 | -74.6% | 0.1568% | 5.1% |  |
| 2023-04-18 | RLAY@2020-07-16 | RLAY | -0.00406 | -36.2% | 0.1471% | 4.8% |  |
| 2022-03-14 | NKTR@2004-01-02 | NKTR | -0.00241 | -60.9% | 0.1466% | 4.8% |  |
| 2022-10-21 | REV@2004-01-02 |  | -0.00466 | -30.0% | 0.1398% | 4.5% |  |
| 2023-01-23 | CPRX@2006-11-08 | CPRX | -0.00468 | -29.0% | 0.1360% | 4.4% |  |
| 2022-11-10 | RUN@2015-08-05 | RUN | -0.00479 | 27.4% | -0.1314% | -4.3% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.53

- Top 1% of name-days: 30% of the gross P&L (22% of the absolute contributions); top 10 names: 59%.
- Returns clipped at ±30%: gross Sharpe 0.36 (return a year 0.69% against 1.07%).
- Against the market: long side -0.31% a year (Sharpe -0.27), short side 1.39% (Sharpe 0.61; positive = its names lagged the market); long share -28%. Raw: long 0.59%, short 0.47%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 183% | 1.95% | 1.60 | 0.29 |
| mid | -42% | -0.45% | -0.36 | 0.33 |
| high | -41% | -0.44% | -0.41 | 0.37 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| UPST@2020-12-16 | UPST | -0.339% | -31.8% | 501 |
| ESTC@2018-10-05 | ESTC | 0.253% | 23.7% | 501 |
| HSAC@2019-06-21 | IMVT | -0.230% | -21.6% | 249 |
| FLGT@2016-09-29 | FLGT | 0.215% | 20.2% | 501 |
| OM@2020-09-15 | OM | 0.208% | 19.5% | 147 |
| TDSC@2004-01-02 | DDD | 0.205% | 19.2% | 458 |
| LYFT@2019-03-29 | LYFT | -0.194% | -18.2% | 501 |
| AEHR@2004-01-02 | AEHR | 0.175% | 16.4% | 501 |
| TUP@2004-01-02 | TUP | 0.172% | 16.1% | 231 |
| SILK@2019-04-04 | SILK | 0.162% | 15.1% | 501 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2023-09-26 | HSAC@2019-06-21 | IMVT | -0.00359 | 97.0% | -0.3485% | -16.4% |  |
| 2022-12-06 | GOSS@2019-02-08 | GOSS | -0.00448 | -74.6% | 0.3339% | 15.7% |  |
| 2023-06-26 | FGEN@2014-11-14 | FGEN | -0.00308 | -83.1% | 0.2557% | 12.1% | yes |
| 2022-03-14 | NKTR@2004-01-02 | NKTR | -0.00397 | -60.9% | 0.2414% | 11.4% |  |
| 2023-07-28 | RETA@2016-05-26 | RETA | -0.00399 | 54.0% | -0.2153% | -10.2% |  |
| 2022-07-13 | GOSS@2019-02-08 | GOSS | -0.00591 | 31.9% | -0.1885% | -8.9% |  |
| 2022-11-02 | ROG@2004-01-02 | ROG | -0.00415 | -44.3% | 0.1840% | 8.7% |  |
| 2023-07-31 | SVFC@2021-03-09 | SYM | -0.00348 | 50.6% | -0.1763% | -8.3% |  |
| 2022-11-02 | BAND@2017-11-10 | BAND | -0.00411 | 41.6% | -0.1711% | -8.1% |  |
| 2023-10-13 | OM@2020-09-15 | OM | -0.00339 | -49.9% | 0.1691% | 8.0% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.18 | -0.31 | 0.11 |

## Trials

Trials in this window, every evaluation counted: **4,852**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
