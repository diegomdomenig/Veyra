# r2_sh13_long_seller_selloff_rebound__vol15

SH13: a fall that short sellers did not join reverses; raw = dn * max(-A, 0), dn = max(-RR_w / (sigma_63 sqrt w), 0) with RR_w the industry-relative (leave-one-out SIC2) log return over w sessions, A = mean over the same w sessions of the abnormal FINRA short ratio a = Z_63(q*) (as SH12); 0 where RR_w >= 0 or A >= 0; FINRA files and bars through t-1; w = 3, only where the mean log volume over the 3 sessions is at least ln 1.5 above its mean over the 63 sessions before (a liquidation needs volume); 0 elsewhere.

Family SH, catalogue idea SH13; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.59** |
| Sharpe, gross, unsmoothed | 0.59 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.24 / 0.24 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.61 / 0.61 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 283% / 38% / 12% |
| rank IC (1 session ahead), mean | 0.0011 |
| IC information ratio, annualised | 0.20 |
| IC t-stat (Newey-West, 10 lags) | 0.62 |
| years with positive IC | 70% |
| share of names scored exactly 0 (sparse above 50%) | 96% |
| event IC (scored names only), mean / t-stat | 0.0035 / 1.30 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.67 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.40 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.06 |
| Sharpe, net of 5 bps/side, best-gross half-life | -2.28 |
| Sharpe, net, traded one session later | -0.24 |
| Sharpe, net of the cost model ($100M) | -0.53 |
| annual return, net of 5 bps | 0.17% |
| daily turnover | 5.9% |
| cost-model cost a year | 2.45% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.04% / 0.13% |
| beta to the equal-weighted market | 0.02 |
| universe coverage | 99% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.89.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.59 | 0.64 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.59 | 0.64 |
| residual Sharpe after momentum and reversal | 0.24 | 0.36 |
| Sharpe, gross, returns clipped at ±30% | 0.61 | 0.66 |
| rank IC x 100 | 0.11 | 0.04 |
| IC t-stat | 0.62 | 0.26 |
| P&L t-stat, gross, unsmoothed | 1.67 | 1.89 |
| Sharpe, gross, best-net half-life | 0.40 | 0.40 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.06 | 0.14 |
| best-net half-life | 60 | 60 |
| style R² | 0.27 | 0.42 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.59 | **0.24** | 0.02 | 0.50 | 0.22 |
| unsmoothed (h0) | 0.59 | 0.24 | 0.02 | 0.50 | 0.22 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.14 | 0.15 | -0.10 | -0.02 | 0.02 | 0.12 | -0.31 | -0.33 | -0.04 | 0.05 | 0.13 | 0.19 | 0.19 | 0.19 | -0.01 | 0.27 | -0.57 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -2.28 | 0.59 | -9.20% | 11.33% | 89.9% |
| 2 | -1.02 | 0.55 | -3.10% | 4.51% | 35.8% |
| 5 | -0.49 | 0.51 | -1.34% | 2.50% | 19.8% |
| 10 | -0.19 | 0.51 | -0.50% | 1.61% | 12.8% |
| 20 | -0.01 | 0.49 | -0.03% | 1.11% | 8.8% |
| 40 | 0.06 | 0.44 | 0.16% | 0.84% | 6.6% |
| 60 | 0.06 | 0.40 | 0.17% | 0.74% | 5.9% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.11 | 0.07 | 0.15 | 0.23 | 0.32 | 0.27 | 0.24 | 0.28 | 0.31 | 0.30 | 0.26 | 0.23 | 0.23 | 0.63 | 0.60 | 0.36 | 0.28 | 0.08 | 0.18 | 0.20 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.16 | 2.32 | -0.75 | 2.32 | -0.75 | 1.68 | 1.50 |
| 2013 | 0.28 | 2.19 | -2.52 | 2.19 | -2.52 | -1.61 | -2.26 |
| 2014 | 0.39 | 0.75 | -3.03 | 0.75 | -3.03 | -0.77 | -1.21 |
| 2015 | -0.01 | 1.40 | -1.21 | 1.40 | -1.21 | -0.83 | -1.23 |
| 2016 | -0.86 | -0.71 | -4.00 | -0.71 | -4.00 | 1.81 | 1.32 |
| 2017 | -0.68 | 1.65 | -1.84 | 1.65 | -1.84 | 0.25 | -0.38 |
| 2018 | 0.03 | 0.35 | -3.24 | 0.35 | -3.24 | -0.26 | -0.88 |
| 2019 | 0.73 | -0.97 | -4.77 | -0.97 | -4.77 | 3.12 | 2.53 |
| 2020 | 0.22 | 0.37 | -1.31 | 0.37 | -1.31 | -0.16 | -0.38 |
| 2021 | 0.83 | -0.47 | -2.94 | -0.47 | -2.94 | 0.26 | -0.11 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.59

- Top 1% of name-days: 283% of the gross P&L (38% of the absolute contributions); top 10 names: 12%.
- Returns clipped at ±30%: gross Sharpe 0.61 (return a year 2.34% against 2.38%).
- Against the market: long side 2.34% a year (Sharpe 0.54), short side 0.06% (Sharpe 0.04; positive = its names lagged the market); long share 98%. Raw: long 10.20%, short -7.82%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 8% | 0.20% | 0.09 | 0.34 |
| mid | 58% | 1.39% | 0.58 | 0.34 |
| high | 33% | 0.79% | 0.41 | 0.32 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| CAND@2004-01-02 | ICON | 0.314% | 13.2% | 1469 |
| INHX@2004-06-04 |  | 0.154% | 6.5% | 28 |
| ACAT@2004-01-02 |  | 0.145% | 6.1% | 1238 |
| CCXI@2012-02-08 | CCXI | -0.115% | -4.8% | 477 |
| AVII@2004-01-02 | SRPT | -0.106% | -4.5% | 2322 |
| BTE@2006-03-27 | BTE | -0.103% | -4.3% | 978 |
| ZFGN@2014-06-19 | ZFGN | -0.102% | -4.3% | 248 |
| SGMO@2004-01-02 | SGMO | 0.099% | 4.2% | 1884 |
| ERF@2004-01-02 | ERF | -0.093% | -3.9% | 1883 |
| DECK@2004-01-02 | DECK | 0.093% | 3.9% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2015-12-31 | CAND@2004-01-02 | ICON | 0.21491 | 10.5% | 2.2604% | 9.5% |  |
| 2012-01-09 | INHX@2004-06-04 | INHX | 0.01095 | 140.1% | 1.5342% | 6.5% |  |
| 2015-10-16 | ZFGN@2014-06-19 | ZFGN | 0.02241 | -50.7% | -1.1367% | -4.8% |  |
| 2021-05-07 | CCXI@2012-02-08 | CCXI | 0.01829 | -61.9% | -1.1330% | -4.8% |  |
| 2017-01-25 | ACAT@2004-01-02 | ACAT | 0.02349 | 41.7% | 0.9800% | 4.1% |  |
| 2016-04-21 | AVII@2004-01-02 | SRPT | 0.02110 | -44.1% | -0.9303% | -3.9% |  |
| 2012-02-23 | VVUS@2004-01-02 | VVUS | 0.01069 | 77.5% | 0.8286% | 3.5% |  |
| 2020-01-28 | DLPH@2017-12-05 | DLPH | 0.01358 | 59.8% | 0.8121% | 3.4% |  |
| 2015-12-01 | BLOX@2012-04-20 | BLOX | 0.03636 | 22.0% | 0.8003% | 3.4% |  |
| 2018-05-25 | ZOES@2014-04-11 | ZOES | 0.01856 | -40.2% | -0.7465% | -3.1% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.18 | 0.06 | -0.02 |

## Trials

Trials in this window, every evaluation counted: **41,638**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
