# r2_sh13_long_seller_selloff_rebound__1530_hv_ctrl

SH13: a fall that short sellers did not join reverses; raw = dn * max(-A, 0), dn = max(-RR_w / (sigma_63 sqrt w), 0) with RR_w the industry-relative (leave-one-out SIC2) log return over w sessions, A = mean over the same w sessions of the abnormal FINRA short ratio a = Z_63(q*) (as SH12); 0 where RR_w >= 0 or A >= 0; FINRA files and bars through t-1; Control: 1 where today's 09:30-15:30 volume is at least 1.5 times normal, 0 elsewhere (the high-volume flag alone), on the names of __1530_vollowa_ctrl.

Family SH, catalogue idea SH13; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.46** |
| Sharpe, gross, unsmoothed | 0.46 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.38 / 0.38 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.41 / 0.41 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 390% / 17% / -6% |
| rank IC (1 session ahead), mean | 0.0019 |
| IC information ratio, annualised | 0.48 |
| IC t-stat (Newey-West, 10 lags) | 1.52 |
| years with positive IC | 60% |
| share of names scored exactly 0 (sparse above 50%) | 81% |
| event IC (scored names only), mean / t-stat | 0.0001 / 0.06 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.31 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.19 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.39 |
| Sharpe, net of 5 bps/side, best-gross half-life | -5.60 |
| Sharpe, net, traded one session later | -0.41 |
| Sharpe, net of the cost model ($100M) | -1.17 |
| annual return, net of 5 bps | -0.86% |
| daily turnover | 8.1% |
| cost-model cost a year | 2.74% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.27% / 0.20% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 97% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.79.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.46 | 0.46 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.46 | 0.46 |
| residual Sharpe after momentum and reversal | 0.38 | 0.48 |
| Sharpe, gross, returns clipped at ±30% | 0.41 | 0.41 |
| rank IC x 100 | 0.19 | -0.05 |
| IC t-stat | 1.52 | -0.45 |
| P&L t-stat, gross, unsmoothed | 1.31 | 1.32 |
| Sharpe, gross, best-net half-life | 0.19 | -0.02 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.39 | -0.51 |
| best-net half-life | 60 | 60 |
| style R² | 0.38 | 0.36 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.46 | **0.38** | 0.01 | 0.05 | 0.01 |
| unsmoothed (h0) | 0.46 | 0.38 | 0.01 | 0.05 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.11 | -0.04 | -0.37 | 0.10 | -0.04 | -0.10 | -0.41 | -0.05 | -0.06 | 0.35 | 0.15 | 0.17 | 0.28 | 0.24 | -0.11 | 0.38 | -0.88 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -5.60 | 0.46 | -10.70% | 11.34% | 90.0% |
| 2 | -2.58 | 0.28 | -4.93% | 5.21% | 41.4% |
| 5 | -1.66 | 0.14 | -3.21% | 3.24% | 25.7% |
| 10 | -1.17 | 0.10 | -2.31% | 2.26% | 18.0% |
| 20 | -0.79 | 0.13 | -1.62% | 1.63% | 12.9% |
| 40 | -0.52 | 0.16 | -1.12% | 1.21% | 9.6% |
| 60 | -0.39 | 0.19 | -0.86% | 1.02% | 8.1% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.19 | -0.03 | -0.11 | -0.18 | -0.02 | 0.15 | 0.10 | 0.20 | 0.08 | 0.03 | 0.16 | 0.09 | 0.20 | 0.02 | 0.29 | 0.28 | 0.31 | 0.09 | 0.19 | 0.25 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 1.00 | 2.41 | -5.32 | 2.41 | -5.32 | 1.29 | 0.56 |
| 2013 | 0.48 | 0.98 | -7.86 | 0.98 | -7.86 | -1.17 | -2.07 |
| 2014 | 0.95 | -0.31 | -7.65 | -0.31 | -7.65 | -0.65 | -1.23 |
| 2015 | 0.62 | 0.76 | -5.46 | 0.76 | -5.46 | -0.20 | -0.79 |
| 2016 | -0.74 | -0.65 | -7.39 | -0.65 | -7.39 | 0.73 | 0.03 |
| 2017 | -1.23 | -1.75 | -9.50 | -1.75 | -9.50 | 0.37 | -0.43 |
| 2018 | -0.02 | 0.89 | -6.32 | 0.89 | -6.32 | 1.10 | 0.30 |
| 2019 | 0.94 | 3.57 | -3.14 | 3.57 | -3.14 | 1.73 | 0.93 |
| 2020 | -0.70 | -1.71 | -5.37 | -1.71 | -5.37 | -1.21 | -1.54 |
| 2021 | 0.62 | 1.96 | -3.00 | 1.96 | -3.00 | 1.48 | 1.00 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.46

- Top 1% of name-days: 390% of the gross P&L (17% of the absolute contributions); top 10 names: -6%.
- Returns clipped at ±30%: gross Sharpe 0.41 (return a year 0.75% against 0.89%).
- Against the market: long side 0.76% a year (Sharpe 0.42), short side 0.12% (Sharpe 0.14; positive = its names lagged the market); long share 86%. Raw: long 8.65%, short -7.76%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 120% | 1.06% | 0.99 | 0.36 |
| mid | -2% | -0.01% | -0.01 | 0.35 |
| high | -18% | -0.16% | -0.18 | 0.30 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| AIMT@2015-08-06 |  | 0.069% | 7.8% | 929 |
| OSTK@2004-01-02 | OSTK | -0.057% | -6.4% | 2175 |
| MSTR@2004-01-02 | MSTR | 0.053% | 6.0% | 2478 |
| ARCT@2017-11-16 | ARCT | 0.048% | 5.5% | 357 |
| GEB@2004-01-02 | INO | -0.046% | -5.2% | 1305 |
| WVE@2015-11-11 | WVE | -0.045% | -5.0% | 632 |
| LE@2014-04-07 | LE | -0.040% | -4.6% | 1700 |
| TCMD@2016-07-28 | TCMD | -0.038% | -4.3% | 861 |
| AMC@2013-12-18 | AMC | 0.037% | 4.2% | 1491 |
| BPA@2004-01-02 | ANIP | -0.035% | -4.0% | 1528 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00345 | 171.6% | 0.5925% | 6.7% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | 0.00248 | 151.2% | 0.3749% | 4.2% |  |
| 2017-11-27 | SQ@2015-11-19 | SQ | 0.02183 | -16.0% | -0.3503% | -4.0% |  |
| 2018-11-26 | OSTK@2004-01-02 | OSTK | 0.02094 | -16.1% | -0.3372% | -3.8% |  |
| 2021-11-29 | KRYS@2017-09-20 | KRYS | 0.00248 | 121.7% | 0.3020% | 3.4% |  |
| 2019-12-26 | RAD@2004-01-02 | RAD | 0.01554 | 18.9% | 0.2937% | 3.3% |  |
| 2019-12-30 | WVE@2015-11-11 | WVE | 0.00560 | -49.5% | -0.2769% | -3.1% |  |
| 2020-11-30 | APPN@2017-05-25 | APPN | 0.00957 | -27.8% | -0.2658% | -3.0% |  |
| 2015-12-28 | MVSN@2004-01-02 | ROVI | 0.02251 | 11.7% | 0.2625% | 3.0% |  |
| 2020-11-30 | MSTR@2004-01-02 | MSTR | 0.00965 | 26.4% | 0.2544% | 2.9% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.36 | 0.02 | 0.03 |

## Trials

Trials in this window, every evaluation counted: **43,892**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
