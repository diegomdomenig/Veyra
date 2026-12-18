# r2_sh13_long_seller_selloff_rebound__1530_vol_xea

SH13: a fall that short sellers did not join reverses; raw = dn * max(-A, 0), dn = max(-RR_w / (sigma_63 sqrt w), 0) with RR_w the industry-relative (leave-one-out SIC2) log return over w sessions, A = mean over the same w sessions of the abnormal FINRA short ratio a = Z_63(q*) (as SH12); 0 where RR_w >= 0 or A >= 0; FINRA files and bars through t-1; __1530_vol with names with an earnings release on t-4 .. t out.

Family SH, catalogue idea SH13; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **1.29** |
| Sharpe, gross, unsmoothed | 1.29 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 1.10 / 1.10 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 1.41 / 1.41 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 168% / 41% / -5% |
| rank IC (1 session ahead), mean | 0.0013 |
| IC information ratio, annualised | 0.25 |
| IC t-stat (Newey-West, 10 lags) | 0.77 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 96% |
| event IC (scored names only), mean / t-stat | 0.0022 / 0.76 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 3.81 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.46 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.01 |
| Sharpe, net of 5 bps/side, best-gross half-life | -2.67 |
| Sharpe, net, traded one session later | -0.11 |
| Sharpe, net of the cost model ($100M) | -0.68 |
| annual return, net of 5 bps | -0.02% |
| daily turnover | 6.3% |
| cost-model cost a year | 2.27% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.59% / 0.45% |
| beta to the equal-weighted market | 0.02 |
| universe coverage | 90% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.93.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.29 | 1.15 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 1.29 | 1.15 |
| residual Sharpe after momentum and reversal | 1.10 | 1.01 |
| Sharpe, gross, returns clipped at ±30% | 1.41 | 1.25 |
| rank IC x 100 | 0.13 | 0.21 |
| IC t-stat | 0.77 | 1.42 |
| P&L t-stat, gross, unsmoothed | 3.81 | 3.56 |
| Sharpe, gross, best-net half-life | 0.46 | 0.41 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.01 | 0.05 |
| best-net half-life | 60 | 60 |
| style R² | 0.46 | 0.50 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 1.29 | **1.10** | 0.05 | 0.32 | 0.07 |
| unsmoothed (h0) | 1.29 | 1.10 | 0.05 | 0.32 | 0.07 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.14 | 0.19 | -0.10 | -0.00 | -0.01 | 0.12 | -0.46 | -0.42 | -0.09 | 0.04 | 0.16 | 0.26 | 0.23 | 0.24 | -0.04 | 0.46 | -0.75 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -2.67 | 1.29 | -11.84% | 17.31% | 137.4% |
| 2 | -1.03 | 1.17 | -2.90% | 5.95% | 47.3% |
| 5 | -0.31 | 0.99 | -0.74% | 2.81% | 22.3% |
| 10 | -0.09 | 0.84 | -0.20% | 1.81% | 14.4% |
| 20 | -0.02 | 0.66 | -0.05% | 1.24% | 9.9% |
| 40 | -0.01 | 0.52 | -0.03% | 0.92% | 7.3% |
| 60 | -0.01 | 0.46 | -0.02% | 0.79% | 6.3% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.13 | -0.07 | -0.07 | -0.09 | 0.08 | 0.33 | 0.24 | 0.24 | 0.25 | 0.40 | 0.17 | 0.10 | 0.36 | 0.12 | 0.26 | 0.27 | 0.29 | 0.17 | 0.11 | 0.10 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.67 | 2.00 | -2.66 | 2.00 | -2.66 | 3.09 | 2.29 |
| 2013 | 0.71 | 2.01 | -3.56 | 2.01 | -3.56 | -0.58 | -1.35 |
| 2014 | 0.92 | 0.53 | -4.48 | 0.53 | -4.48 | -0.86 | -1.32 |
| 2015 | 0.94 | 2.46 | -1.57 | 2.46 | -1.57 | -0.64 | -1.07 |
| 2016 | -1.08 | 1.83 | -2.05 | 1.83 | -2.05 | 1.39 | 0.76 |
| 2017 | -0.05 | 1.83 | -2.33 | 1.83 | -2.33 | 0.65 | -0.12 |
| 2018 | -0.65 | 3.08 | -1.34 | 3.08 | -1.34 | 1.51 | 0.75 |
| 2019 | -0.11 | 0.48 | -3.71 | 0.48 | -3.71 | 1.30 | 0.60 |
| 2020 | 0.44 | -0.22 | -2.69 | -0.22 | -2.69 | 0.31 | 0.06 |
| 2021 | -0.47 | 0.44 | -3.55 | 0.44 | -3.55 | 0.89 | 0.40 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 1.29

- Top 1% of name-days: 168% of the gross P&L (41% of the absolute contributions); top 10 names: -5%.
- Returns clipped at ±30%: gross Sharpe 1.41 (return a year 6.00% against 5.72%).
- Against the market: long side 5.07% a year (Sharpe 1.08), short side 0.65% (Sharpe 0.44; positive = its names lagged the market); long share 89%. Raw: long 12.96%, short -7.23%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 28% | 1.60% | 0.61 | 0.35 |
| mid | 45% | 2.60% | 1.00 | 0.34 |
| high | 27% | 1.53% | 0.74 | 0.31 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| VRAY@2016-03-31 | VRAY | -0.150% | -2.6% | 253 |
| HAE@2004-01-02 | HAE | -0.114% | -2.0% | 2311 |
| COMM@2013-10-25 | COMM | -0.114% | -2.0% | 1663 |
| AVID@2004-01-02 | AVID | 0.112% | 2.0% | 344 |
| TRIP@2011-12-21 | TRIP | 0.111% | 1.9% | 2091 |
| CAND@2004-01-02 | ICON | -0.109% | -1.9% | 1354 |
| NITE@2004-01-02 | KCG | 0.108% | 1.9% | 155 |
| BAS@2005-12-09 | BAS | -0.103% | -1.8% | 1298 |
| X@2004-01-02 | X | -0.101% | -1.8% | 2317 |
| DDS@2004-01-02 | DDS | 0.098% | 1.7% | 2317 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-08-09 | VRAY@2016-03-31 | VRAY | 0.02509 | -54.0% | -1.3553% | -2.4% |  |
| 2012-08-03 | NITE@2004-01-02 | KCG | 0.01785 | 57.0% | 1.0170% | 1.8% |  |
| 2019-02-22 | KPTI@2013-11-06 | KPTI | 0.02093 | -43.5% | -0.9100% | -1.6% |  |
| 2016-06-29 | TSRO@2012-06-28 | TSRO | 0.00790 | 108.0% | 0.8532% | 1.5% |  |
| 2016-03-01 | OCN@2004-01-02 | OCN | 0.01920 | -44.3% | -0.8510% | -1.5% |  |
| 2020-04-06 | IMMU@2004-01-02 | IMMU | 0.00835 | 99.8% | 0.8335% | 1.5% |  |
| 2020-05-26 | CFCO@2016-07-20 | FG | 0.03259 | -25.1% | -0.8170% | -1.4% |  |
| 2015-11-20 | NMBL@2013-12-13 | NMBL | 0.01510 | -50.7% | -0.7657% | -1.3% |  |
| 2021-12-28 | BBIO@2019-06-27 | BBIO | 0.04170 | 18.0% | 0.7512% | 1.3% |  |
| 2017-10-30 | CAND@2004-01-02 | ICON | 0.01182 | -62.3% | -0.7368% | -1.3% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.23 | 0.13 | 0.07 |

## Trials

Trials in this window, every evaluation counted: **43,388**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
