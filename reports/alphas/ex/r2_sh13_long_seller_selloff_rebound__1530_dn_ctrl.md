# r2_sh13_long_seller_selloff_rebound__1530_dn_ctrl

SH13: a fall that short sellers did not join reverses; raw = dn * max(-A, 0), dn = max(-RR_w / (sigma_63 sqrt w), 0) with RR_w the industry-relative (leave-one-out SIC2) log return over w sessions, A = mean over the same w sessions of the abnormal FINRA short ratio a = Z_63(q*) (as SH12); 0 where RR_w >= 0 or A >= 0; FINRA files and bars through t-1; Control: max(-z1530, 0) alone (today's fall to 15:30, no short flow), on the same names as __1530, z transform.

Family SH, catalogue idea SH13; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=5)** | **0.44** |
| Sharpe, gross, unsmoothed | 0.08 |
| Sharpe, gross, after momentum and reversal (h=5 / h0) | -0.28 / -0.22 |
| Sharpe, gross, returns clipped at ±30% (h=5 / h0) | 0.44 / 0.09 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 148% / 14% / -7% |
| rank IC (1 session ahead), mean | 0.0031 |
| IC information ratio, annualised | 0.82 |
| IC t-stat (Newey-West, 10 lags) | 2.07 |
| years with positive IC | 90% |
| share of names scored exactly 0 (sparse above 50%) | 50% |
| event IC (scored names only), mean / t-stat | -0.0009 / -0.68 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.24 |
| best-net smoothing half-life (sessions) | 20 |
| Sharpe, gross, best-net half-life | 0.23 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.49 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.97 |
| Sharpe, net, traded one session later | -0.55 |
| Sharpe, net of the cost model ($100M) | -1.61 |
| annual return, net of 5 bps | -1.89% |
| daily turnover | 19.9% |
| cost-model cost a year | 6.76% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.54% / 0.38% |
| beta to the equal-weighted market | 0.07 |
| universe coverage | 97% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.85.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.44 | 0.25 |
| best-gross half-life | 5 | 5 |
| Sharpe, gross, unsmoothed | 0.08 | -0.16 |
| residual Sharpe after momentum and reversal | -0.28 | -0.49 |
| Sharpe, gross, returns clipped at ±30% | 0.44 | 0.27 |
| rank IC x 100 | 0.31 | 0.49 |
| IC t-stat | 2.07 | 2.61 |
| P&L t-stat, gross, unsmoothed | 0.24 | -0.52 |
| Sharpe, gross, best-net half-life | 0.23 | 0.06 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.49 | -0.55 |
| best-net half-life | 20 | 20 |
| style R² | 0.69 | 0.56 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=5) | 0.44 | **-0.28** | -0.04 | 0.86 | 0.63 |
| unsmoothed (h0) | 0.08 | -0.22 | 0.05 | 0.33 | 0.12 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.36 | 0.40 | 0.31 | -0.14 | 0.04 | 0.37 | -0.23 | -0.66 | -0.08 | -0.26 | 0.11 | 0.25 | 0.07 | 0.13 | 0.05 | 0.69 | -1.96 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -4.67 | 0.08 | -16.52% | 16.56% | 131.4% |
| 2 | -1.83 | 0.37 | -7.34% | 8.59% | 68.2% |
| 5 | -0.97 | 0.44 | -3.92% | 5.43% | 43.1% |
| 10 | -0.61 | 0.39 | -2.42% | 3.71% | 29.5% |
| 20 | -0.49 | 0.23 | -1.89% | 2.51% | 19.9% |
| 40 | -0.54 | 0.00 | -1.96% | 1.72% | 13.7% |
| 60 | -0.61 | -0.13 | -2.11% | 1.41% | 11.2% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.31 | -0.16 | -0.15 | -0.07 | -0.24 | -0.13 | -0.02 | -0.11 | -0.12 | -0.29 | -0.06 | 0.04 | 0.03 | -0.01 | -0.15 | -0.04 | -0.10 | 0.00 | -0.12 | -0.12 |

## By year

Sharpe gross / net at the best-gross half-life (h=5), unsmoothed (h0) and at the best-net half-life (h=20).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.34 | 0.20 | -2.67 | -2.46 | -11.21 | 0.90 | -0.30 |
| 2013 | 0.02 | -0.49 | -3.60 | -1.14 | -10.41 | -0.66 | -1.99 |
| 2014 | 0.30 | -1.70 | -3.48 | -1.67 | -8.51 | -1.77 | -2.55 |
| 2015 | 0.67 | -0.96 | -2.68 | -0.45 | -6.41 | -1.79 | -2.46 |
| 2016 | 0.99 | 1.18 | -0.76 | 1.44 | -3.95 | 1.40 | 0.49 |
| 2017 | 0.16 | 0.11 | -2.57 | -0.46 | -8.26 | 0.06 | -1.15 |
| 2018 | 0.15 | 1.71 | -0.86 | 1.65 | -5.68 | 0.15 | -1.06 |
| 2019 | 0.11 | 0.04 | -2.18 | -0.33 | -7.01 | 1.07 | -0.08 |
| 2020 | 0.47 | 1.80 | 1.13 | 0.46 | -1.74 | 1.71 | 1.34 |
| 2021 | 0.56 | 0.57 | -0.48 | 1.12 | -2.75 | 0.20 | -0.37 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=5), gross Sharpe 0.44

- Top 1% of name-days: 148% of the gross P&L (14% of the absolute contributions); top 10 names: -7%.
- Returns clipped at ±30%: gross Sharpe 0.44 (return a year 1.69% against 1.76%).
- Against the market: long side 0.85% a year (Sharpe 0.33), short side 0.92% (Sharpe 0.57; positive = its names lagged the market); long share 48%. Raw: long 8.70%, short -6.94%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 38% | 0.67% | 0.46 | 0.32 |
| mid | 33% | 0.57% | 0.36 | 0.34 |
| high | 29% | 0.52% | 0.31 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | -0.063% | -3.6% | 2285 |
| ICPT@2012-10-11 | ICPT | -0.046% | -2.6% | 2014 |
| BTE@2006-03-27 | BTE | -0.042% | -2.4% | 984 |
| AVII@2004-01-02 | SRPT | 0.039% | 2.2% | 2328 |
| SDRL@2010-04-15 | SDRL | -0.038% | -2.2% | 1151 |
| AMC@2013-12-18 | AMC | -0.037% | -2.1% | 1491 |
| PCR@2004-01-02 | TPC | 0.035% | 2.0% | 2517 |
| OSG@2004-01-02 | OSG | -0.034% | -1.9% | 210 |
| GES@2004-01-02 | GES | 0.032% | 1.8% | 2517 |
| NAV@2004-01-02 |  | 0.031% | 1.8% | 2400 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00132 | 281.1% | -0.3711% | -2.1% |  |
| 2021-01-27 | GME@2004-01-02 | GME | -0.00247 | 134.8% | -0.3328% | -1.9% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00136 | 199.7% | 0.2713% | 1.5% |  |
| 2019-08-05 | ALLK@2018-07-19 | ALLK | 0.00227 | 110.5% | 0.2507% | 1.4% |  |
| 2012-11-05 | NTE@2004-01-02 | NTE | 0.00497 | 41.2% | 0.2046% | 1.2% |  |
| 2020-03-19 | GES@2004-01-02 | GES | 0.00163 | 124.5% | 0.2024% | 1.2% |  |
| 2015-12-17 | TK@2004-01-02 | TK | 0.00328 | -58.4% | -0.1914% | -1.1% |  |
| 2012-10-22 | OSG@2004-01-02 | OSG | 0.00301 | -62.2% | -0.1868% | -1.1% |  |
| 2021-01-26 | GME@2004-01-02 | GME | -0.00198 | 92.7% | -0.1832% | -1.0% |  |
| 2018-12-27 | WATT@2014-03-28 | WATT | 0.00328 | 53.7% | 0.1759% | 1.0% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.08

- Top 1% of name-days: -40% of the gross P&L (16% of the absolute contributions); top 10 names: -19%.
- Returns clipped at ±30%: gross Sharpe 0.09 (return a year 0.29% against 0.29%).
- Against the market: long side -0.53% a year (Sharpe -0.19), short side 0.83% (Sharpe 0.73; positive = its names lagged the market); long share -183%. Raw: long 7.35%, short -7.06%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 440% | 1.28% | 0.87 | 0.33 |
| mid | -135% | -0.39% | -0.25 | 0.34 |
| high | -205% | -0.60% | -0.43 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GES@2004-01-02 | GES | 0.062% | 21.2% | 2517 |
| ASPS@2009-08-10 | ASPS | -0.049% | -16.7% | 2153 |
| AVII@2004-01-02 | SRPT | 0.042% | 14.5% | 2326 |
| BAS@2005-12-09 | BAS | -0.041% | -14.0% | 1383 |
| Z@2011-07-20 | Z | -0.038% | -13.0% | 2391 |
| HIBB@2004-01-02 | HIBB | 0.035% | 12.2% | 2517 |
| ICPT@2012-10-11 | ICPT | -0.035% | -12.0% | 2012 |
| IVC@2004-01-02 | IVC | -0.034% | -11.6% | 1757 |
| SLCA@2012-02-01 | SLCA | -0.032% | -11.1% | 1740 |
| PAAS@2004-01-02 | PAAS | 0.032% | 11.1% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2016-06-29 | TSRO@2012-06-28 | TSRO | 0.00287 | 108.0% | 0.3105% | 10.7% |  |
| 2020-03-19 | GES@2004-01-02 | GES | 0.00204 | 124.5% | 0.2537% | 8.7% |  |
| 2021-01-27 | GME@2004-01-02 | GME | -0.00183 | 134.8% | -0.2465% | -8.5% |  |
| 2020-04-06 | IMMU@2004-01-02 | IMMU | 0.00236 | 99.8% | 0.2354% | 8.1% |  |
| 2012-08-02 | NITE@2004-01-02 | KCG | 0.00354 | -62.8% | -0.2225% | -7.7% |  |
| 2012-08-03 | NITE@2004-01-02 | KCG | 0.00389 | 57.0% | 0.2217% | 7.6% |  |
| 2018-12-27 | WATT@2014-03-28 | WATT | 0.00397 | 53.7% | 0.2132% | 7.3% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00104 | 199.7% | 0.2076% | 7.2% |  |
| 2021-12-13 | ARNA@2004-01-02 | ARNA | 0.00246 | 80.4% | 0.1981% | 6.8% |  |
| 2019-08-01 | TCB@2004-01-02 | TCF | 0.00213 | 92.6% | 0.1969% | 6.8% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.45 | 0.10 | 0.45 |

## Trials

Trials in this window, every evaluation counted: **42,296**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
