# r2_sh13_long_seller_selloff_rebound__1530_vollowa_ctrl

SH13: a fall that short sellers did not join reverses; raw = dn * max(-A, 0), dn = max(-RR_w / (sigma_63 sqrt w), 0) with RR_w the industry-relative (leave-one-out SIC2) log return over w sessions, A = mean over the same w sessions of the abnormal FINRA short ratio a = Z_63(q*) (as SH12); 0 where RR_w >= 0 or A >= 0; FINRA files and bars through t-1; Control: max(-a of d, 0) alone where today's volume is at least 1.5 times normal, whatever today's move (is it the fall or the volume?).

Family SH, catalogue idea SH13; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **2.42** |
| Sharpe, gross, unsmoothed | 2.42 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 2.35 / 2.35 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 2.49 / 2.49 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 131% / 26% / 2% |
| rank IC (1 session ahead), mean | 0.0028 |
| IC information ratio, annualised | 0.64 |
| IC t-stat (Newey-West, 10 lags) | 2.07 |
| years with positive IC | 80% |
| share of names scored exactly 0 (sparse above 50%) | 90% |
| event IC (scored names only), mean / t-stat | 0.0081 / 4.55 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 6.62 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.58 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.01 |
| Sharpe, net of 5 bps/side, best-gross half-life | -3.50 |
| Sharpe, net, traded one session later | -0.20 |
| Sharpe, net of the cost model ($100M) | -0.80 |
| annual return, net of 5 bps | -0.02% |
| daily turnover | 7.0% |
| cost-model cost a year | 2.39% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.75% / 0.40% |
| beta to the equal-weighted market | -0.02 |
| universe coverage | 97% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.87.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 2.42 | 2.32 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 2.42 | 2.32 |
| residual Sharpe after momentum and reversal | 2.35 | 2.28 |
| Sharpe, gross, returns clipped at ±30% | 2.49 | 2.37 |
| rank IC x 100 | 0.28 | 0.18 |
| IC t-stat | 2.07 | 1.45 |
| P&L t-stat, gross, unsmoothed | 6.62 | 6.54 |
| Sharpe, gross, best-net half-life | 0.58 | 0.45 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.01 | -0.07 |
| best-net half-life | 60 | 60 |
| style R² | 0.40 | 0.40 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 2.42 | **2.35** | -0.00 | 0.07 | 0.01 |
| unsmoothed (h0) | 2.42 | 2.35 | -0.00 | 0.07 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.16 | -0.12 | -0.39 | 0.09 | -0.02 | -0.15 | -0.37 | -0.16 | -0.05 | 0.35 | 0.10 | 0.16 | 0.28 | 0.24 | -0.11 | 0.40 | -0.49 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -3.50 | 2.42 | -8.19% | 13.61% | 108.0% |
| 2 | -1.29 | 1.68 | -2.37% | 5.20% | 41.2% |
| 5 | -0.74 | 1.11 | -1.29% | 2.99% | 23.7% |
| 10 | -0.50 | 0.79 | -0.87% | 2.01% | 16.0% |
| 20 | -0.30 | 0.62 | -0.54% | 1.41% | 11.2% |
| 40 | -0.12 | 0.58 | -0.21% | 1.04% | 8.2% |
| 60 | -0.01 | 0.58 | -0.02% | 0.88% | 7.0% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.28 | 0.06 | 0.08 | -0.03 | 0.02 | 0.21 | 0.16 | 0.28 | 0.02 | 0.04 | 0.17 | -0.01 | 0.34 | 0.01 | 0.25 | 0.28 | 0.26 | 0.10 | 0.19 | 0.21 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.57 | 5.11 | -1.92 | 5.11 | -1.92 | 2.47 | 1.72 |
| 2013 | 0.54 | 3.46 | -4.40 | 3.46 | -4.40 | -0.44 | -1.27 |
| 2014 | 1.11 | 2.13 | -4.58 | 2.13 | -4.58 | 0.92 | 0.26 |
| 2015 | 1.04 | 4.15 | -2.27 | 4.15 | -2.27 | 0.35 | -0.23 |
| 2016 | -0.68 | 2.22 | -3.79 | 2.22 | -3.79 | 1.47 | 0.80 |
| 2017 | -0.70 | 2.05 | -5.04 | 2.05 | -5.04 | 0.61 | -0.24 |
| 2018 | 0.07 | 2.55 | -4.09 | 2.55 | -4.09 | 1.30 | 0.51 |
| 2019 | 0.51 | 4.72 | -1.91 | 4.72 | -1.91 | 1.42 | 0.72 |
| 2020 | 0.30 | 0.29 | -3.51 | 0.29 | -3.51 | -0.98 | -1.35 |
| 2021 | 0.04 | 0.62 | -4.40 | 0.62 | -4.40 | 0.65 | 0.19 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 2.42

- Top 1% of name-days: 131% of the gross P&L (26% of the absolute contributions); top 10 names: 2%.
- Returns clipped at ±30%: gross Sharpe 2.49 (return a year 5.66% against 5.67%).
- Against the market: long side 5.35% a year (Sharpe 2.17), short side 0.33% (Sharpe 0.35; positive = its names lagged the market); long share 94%. Raw: long 13.23%, short -7.56%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 37% | 2.11% | 1.51 | 0.36 |
| mid | 40% | 2.27% | 1.60 | 0.35 |
| high | 23% | 1.29% | 1.12 | 0.30 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| OSTK@2004-01-02 | OSTK | -0.123% | -2.2% | 2175 |
| MSTR@2004-01-02 | MSTR | 0.087% | 1.5% | 2478 |
| MLNX@2007-02-08 |  | 0.080% | 1.4% | 2092 |
| TGI@2004-01-02 | TGI | -0.070% | -1.2% | 2517 |
| CVM@2004-01-02 | CVM | -0.070% | -1.2% | 469 |
| IMMU@2004-01-02 |  | 0.067% | 1.2% | 920 |
| GME@2004-01-02 | GME | 0.062% | 1.1% | 2285 |
| NCLH@2013-01-18 | NCLH | 0.061% | 1.1% | 2014 |
| HIIQ@2013-02-08 |  | 0.057% | 1.0% | 747 |
| AIR@2004-01-02 | AIR | -0.056% | -1.0% | 2513 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2018-11-26 | OSTK@2004-01-02 | OSTK | 0.04891 | -16.1% | -0.7875% | -1.4% |  |
| 2020-11-30 | MSTR@2004-01-02 | MSTR | 0.02133 | 26.4% | 0.5624% | 1.0% |  |
| 2017-12-28 | WATT@2014-03-28 | WATT | 0.01443 | 33.2% | 0.4793% | 0.8% |  |
| 2020-04-06 | IMMU@2004-01-02 | IMMU | 0.00458 | 99.8% | 0.4572% | 0.8% |  |
| 2020-11-30 | ARCT@2017-11-16 | ARCT | 0.02003 | 20.7% | 0.4154% | 0.7% |  |
| 2014-09-15 | AVN@2004-01-02 | AVNR | 0.00480 | 85.3% | 0.4098% | 0.7% |  |
| 2019-12-02 | ARWR@2004-09-03 | ARWR | 0.03065 | -13.3% | -0.4064% | -0.7% |  |
| 2017-11-27 | BPA@2004-01-02 | ANIP | 0.03589 | -10.6% | -0.3794% | -0.7% |  |
| 2012-04-19 | MLNX@2007-02-08 | MLNX | 0.00714 | 52.1% | 0.3722% | 0.7% |  |
| 2020-07-13 | HIIQ@2013-02-08 | BFYT | 0.00960 | 37.7% | 0.3618% | 0.6% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.30 | 0.26 | 0.17 |

## Trials

Trials in this window, every evaluation counted: **43,332**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
