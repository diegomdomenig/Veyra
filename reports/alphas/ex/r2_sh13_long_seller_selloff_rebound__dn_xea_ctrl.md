# r2_sh13_long_seller_selloff_rebound__dn_xea_ctrl

SH13: a fall that short sellers did not join reverses; raw = dn * max(-A, 0), dn = max(-RR_w / (sigma_63 sqrt w), 0) with RR_w the industry-relative (leave-one-out SIC2) log return over w sessions, A = mean over the same w sessions of the abnormal FINRA short ratio a = Z_63(q*) (as SH12); 0 where RR_w >= 0 or A >= 0; FINRA files and bars through t-1; Control: __dn_ctrl with earnings windows (t-4 .. t) out.

Family SH, catalogue idea SH13; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=2)** | **0.87** |
| Sharpe, gross, unsmoothed | 0.87 |
| Sharpe, gross, after momentum and reversal (h=2 / h0) | 0.39 / 0.39 |
| Sharpe, gross, returns clipped at ±30% (h=2 / h0) | 0.90 / 0.90 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 106% / 15% / -7% |
| rank IC (1 session ahead), mean | 0.0006 |
| IC information ratio, annualised | 0.16 |
| IC t-stat (Newey-West, 10 lags) | 0.43 |
| years with positive IC | 60% |
| share of names scored exactly 0 (sparse above 50%) | 50% |
| event IC (scored names only), mean / t-stat | -0.0006 / -0.51 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.26 |
| best-net smoothing half-life (sessions) | 10 |
| Sharpe, gross, best-net half-life | 0.73 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.02 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.70 |
| Sharpe, net, traded one session later | -0.13 |
| Sharpe, net of the cost model ($100M) | -1.02 |
| annual return, net of 5 bps | 0.07% |
| daily turnover | 19.2% |
| cost-model cost a year | 6.32% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.68% / 1.08% |
| beta to the equal-weighted market | 0.07 |
| universe coverage | 92% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.89.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.87 | 0.73 |
| best-gross half-life | 2 | 2 |
| Sharpe, gross, unsmoothed | 0.87 | 0.71 |
| residual Sharpe after momentum and reversal | 0.39 | 0.30 |
| Sharpe, gross, returns clipped at ±30% | 0.90 | 0.76 |
| rank IC x 100 | 0.06 | 0.35 |
| IC t-stat | 0.43 | 1.88 |
| P&L t-stat, gross, unsmoothed | 2.26 | 2.11 |
| Sharpe, gross, best-net half-life | 0.73 | 0.54 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.02 | 0.01 |
| best-net half-life | 10 | 10 |
| style R² | 0.62 | 0.54 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=2) | 0.87 | **0.39** | -0.01 | 0.93 | 0.85 |
| unsmoothed (h0) | 0.87 | 0.39 | -0.00 | 0.81 | 0.68 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.36 | 0.38 | 0.20 | -0.13 | 0.04 | 0.35 | -0.20 | -0.66 | -0.07 | -0.24 | 0.10 | 0.25 | 0.11 | 0.15 | 0.05 | 0.62 | -1.10 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -2.03 | 0.87 | -7.43% | 10.34% | 82.1% |
| 2 | -0.70 | 0.87 | -2.62% | 5.64% | 44.8% |
| 5 | -0.15 | 0.82 | -0.56% | 3.41% | 27.0% |
| 10 | 0.02 | 0.73 | 0.07% | 2.42% | 19.2% |
| 20 | -0.02 | 0.50 | -0.09% | 1.72% | 13.6% |
| 40 | -0.17 | 0.22 | -0.65% | 1.25% | 9.9% |
| 60 | -0.28 | 0.07 | -1.04% | 1.06% | 8.4% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.06 | -0.07 | -0.13 | -0.11 | 0.01 | 0.04 | -0.13 | -0.09 | -0.04 | 0.13 | 0.19 | 0.01 | -0.10 | -0.07 | -0.02 | -0.01 | -0.02 | -0.04 | -0.15 | -0.12 |

## By year

Sharpe gross / net at the best-gross half-life (h=2), unsmoothed (h0) and at the best-net half-life (h=10).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.62 | 1.96 | -1.16 | 3.54 | -2.11 | 1.88 | 0.67 |
| 2013 | 0.08 | 1.98 | -1.75 | 2.15 | -4.51 | 0.56 | -0.90 |
| 2014 | -0.20 | -0.57 | -2.65 | -0.26 | -4.53 | -1.07 | -1.87 |
| 2015 | 0.13 | 0.02 | -2.00 | 0.66 | -3.18 | -1.02 | -1.74 |
| 2016 | -0.36 | -0.47 | -2.68 | -0.38 | -4.42 | 0.91 | -0.06 |
| 2017 | -0.02 | 1.11 | -1.62 | 0.48 | -4.51 | 1.43 | 0.26 |
| 2018 | 0.15 | 1.17 | -1.66 | 1.06 | -3.92 | 0.27 | -0.91 |
| 2019 | -0.72 | -0.17 | -2.53 | -1.14 | -5.37 | 1.48 | 0.44 |
| 2020 | 0.89 | 2.29 | 1.57 | 2.42 | 1.10 | 1.74 | 1.39 |
| 2021 | 0.02 | 0.98 | -0.24 | 0.24 | -2.04 | 1.17 | 0.57 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=2), gross Sharpe 0.87

- Top 1% of name-days: 106% of the gross P&L (15% of the absolute contributions); top 10 names: -7%.
- Returns clipped at ±30%: gross Sharpe 0.90 (return a year 3.22% against 3.27%).
- Against the market: long side 2.13% a year (Sharpe 0.78), short side 1.15% (Sharpe 0.85; positive = its names lagged the market); long share 65%. Raw: long 10.00%, short -6.73%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 12% | 0.41% | 0.27 | 0.34 |
| mid | 46% | 1.51% | 0.99 | 0.34 |
| high | 41% | 1.35% | 0.89 | 0.32 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| MXWL@2004-01-02 | MXWL | -0.041% | -1.3% | 891 |
| OSG@2004-01-02 | OSG | -0.040% | -1.2% | 210 |
| GME@2004-01-02 | GME | -0.038% | -1.2% | 2246 |
| PCR@2004-01-02 | TPC | 0.036% | 1.1% | 2479 |
| UNFI@2004-01-02 | UNFI | -0.036% | -1.1% | 2477 |
| BTE@2006-03-27 | BTE | -0.033% | -1.0% | 978 |
| ICPT@2012-10-11 | ICPT | -0.032% | -1.0% | 1979 |
| SRNE@2013-10-25 | SRNE | -0.030% | -0.9% | 861 |
| MOH@2004-01-02 | MOH | 0.029% | 0.9% | 2478 |
| ZONA@2004-01-02 | RPRX | -0.029% | -0.9% | 660 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-01-09 | INHX@2004-06-04 | INHX | 0.00194 | 140.1% | 0.2714% | 0.8% |  |
| 2021-11-29 | KRYS@2017-09-20 | KRYS | 0.00209 | 121.7% | 0.2544% | 0.8% |  |
| 2012-10-22 | OSG@2004-01-02 | OSG | 0.00385 | -62.2% | -0.2391% | -0.7% |  |
| 2019-03-18 | DERM@2014-10-03 | DERM | 0.00260 | 84.4% | 0.2195% | 0.7% |  |
| 2021-01-27 | GME@2004-01-02 | GME | -0.00159 | 134.8% | -0.2139% | -0.7% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00138 | 145.0% | 0.2007% | 0.6% |  |
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00070 | 281.1% | -0.1963% | -0.6% |  |
| 2018-03-05 | DERM@2014-10-03 | DERM | 0.00293 | -65.9% | -0.1927% | -0.6% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00112 | 171.6% | 0.1916% | 0.6% |  |
| 2015-10-29 | ZONA@2004-01-02 | RPRX | 0.00301 | -55.6% | -0.1675% | -0.5% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.87

- Top 1% of name-days: 97% of the gross P&L (15% of the absolute contributions); top 10 names: -5%.
- Returns clipped at ±30%: gross Sharpe 0.90 (return a year 3.11% against 3.17%).
- Against the market: long side 1.87% a year (Sharpe 0.65), short side 1.31% (Sharpe 1.04; positive = its names lagged the market); long share 59%. Raw: long 9.74%, short -6.58%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 21% | 0.68% | 0.46 | 0.34 |
| mid | 46% | 1.46% | 0.94 | 0.34 |
| high | 33% | 1.03% | 0.70 | 0.32 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | -0.065% | -2.1% | 2114 |
| SLCA@2012-02-01 | SLCA | 0.047% | 1.5% | 1592 |
| PCR@2004-01-02 | TPC | 0.040% | 1.2% | 2327 |
| OMER@2009-10-08 | OMER | -0.037% | -1.2% | 1599 |
| MXWL@2004-01-02 | MXWL | -0.035% | -1.1% | 850 |
| BTE@2006-03-27 | BTE | -0.034% | -1.1% | 978 |
| AVII@2004-01-02 | SRPT | -0.034% | -1.1% | 2137 |
| OSG@2004-01-02 | OSG | -0.034% | -1.1% | 210 |
| SCTY@2012-12-13 |  | -0.034% | -1.1% | 693 |
| PBYI@2012-10-19 | PBYI | 0.033% | 1.0% | 1793 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00145 | 295.4% | 0.4292% | 1.4% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00135 | 230.9% | -0.3111% | -1.0% |  |
| 2021-11-29 | KRYS@2017-09-20 | KRYS | 0.00227 | 121.7% | 0.2763% | 0.9% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00161 | 145.0% | 0.2340% | 0.7% |  |
| 2017-08-10 | BW@2015-07-01 | BW | 0.00308 | -72.3% | -0.2228% | -0.7% |  |
| 2012-02-23 | VVUS@2004-01-02 | VVUS | 0.00274 | 77.5% | 0.2125% | 0.7% |  |
| 2015-01-20 | FXCM@2010-12-02 | FXCM | 0.00240 | -87.3% | -0.2098% | -0.7% | yes |
| 2020-04-06 | IMMU@2004-01-02 | IMMU | 0.00210 | 99.8% | 0.2098% | 0.7% |  |
| 2012-10-22 | OSG@2004-01-02 | OSG | 0.00294 | -62.2% | -0.1828% | -0.6% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | 0.00123 | 146.0% | 0.1791% | 0.6% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.15 | 0.09 | 0.12 |

## Trials

Trials in this window, every evaluation counted: **43,556**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
