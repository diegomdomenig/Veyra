# r2_pa20_midspectrum_pc_flow__k2_15_1530_n3

__k2_15_1530 over 3 days: 2 full sessions and the partial day t (window plateau).

Family PX-A, catalogue idea PA20; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.49** |
| Sharpe, gross, unsmoothed | 0.33 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.65 / 0.65 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.52 / 0.32 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -5% / 16% / -10% |
| rank IC (1 session ahead), mean | -0.0003 |
| IC information ratio, annualised | -0.05 |
| IC t-stat (Newey-West, 10 lags) | -0.18 |
| years with positive IC | 40% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | -0.0003 / -0.18 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.04 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.49 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.05 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.05 |
| Sharpe, net, traded one session later | -0.03 |
| Sharpe, net of the cost model ($100M) | -0.76 |
| annual return, net of 5 bps | 0.17% |
| daily turnover | 10.3% |
| cost-model cost a year | 4.14% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.88% / 0.84% |
| beta to the equal-weighted market | -0.03 |
| universe coverage | 99% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.86.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.49 | 0.48 |
| best-gross half-life | 60 | 0 |
| Sharpe, gross, unsmoothed | 0.33 | 0.48 |
| residual Sharpe after momentum and reversal | 0.65 | 0.79 |
| Sharpe, gross, returns clipped at ±30% | 0.52 | 0.45 |
| rank IC x 100 | -0.03 | -0.01 |
| IC t-stat | -0.18 | -0.07 |
| P&L t-stat, gross, unsmoothed | 1.04 | 1.47 |
| Sharpe, gross, best-net half-life | 0.49 | 0.28 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.05 | -0.03 |
| best-net half-life | 60 | 60 |
| style R² | 0.42 | 0.55 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.49 | **0.65** | 0.43 | -0.27 | 0.40 |
| unsmoothed (h0) | 0.33 | 0.65 | -0.01 | -0.31 | 0.12 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.15 | -0.24 | 0.02 | 0.12 | -0.05 | -0.05 | 0.49 | 0.27 | 0.28 | 0.18 | -0.30 | -0.32 | -0.24 | -0.23 | 0.19 | 0.42 | 0.13 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -2.69 | 0.33 | -9.27% | 10.17% | 80.7% |
| 2 | -1.51 | 0.25 | -5.15% | 5.76% | 45.7% |
| 5 | -0.97 | 0.25 | -3.33% | 3.96% | 31.4% |
| 10 | -0.61 | 0.30 | -2.09% | 2.88% | 22.8% |
| 20 | -0.30 | 0.38 | -1.03% | 2.08% | 16.5% |
| 40 | -0.08 | 0.43 | -0.27% | 1.52% | 12.1% |
| 60 | 0.05 | 0.49 | 0.17% | 1.30% | 10.3% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.03 | -0.10 | -0.09 | 0.01 | 0.20 | 0.02 | 0.06 | 0.21 | 0.14 | 0.10 | 0.04 | -0.05 | 0.08 | 0.22 | 0.20 | 0.10 | -0.17 | -0.19 | -0.21 | 0.00 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.11 | -0.34 | -1.09 | 0.64 | -4.11 | -0.34 | -1.09 |
| 2013 | -0.15 | 0.71 | -0.19 | 0.11 | -6.04 | 0.71 | -0.19 |
| 2014 | -0.15 | 1.87 | 1.36 | 0.76 | -3.41 | 1.87 | 1.36 |
| 2015 | -0.21 | 1.64 | 1.34 | 0.01 | -3.13 | 1.64 | 1.34 |
| 2016 | -0.01 | 0.10 | -0.45 | 0.31 | -2.89 | 0.10 | -0.45 |
| 2017 | 0.24 | 0.36 | -0.19 | 0.30 | -3.49 | 0.36 | -0.19 |
| 2018 | 0.07 | -0.10 | -0.69 | 0.39 | -3.44 | -0.10 | -0.69 |
| 2019 | 0.71 | -0.39 | -0.92 | 1.63 | -1.53 | -0.39 | -0.92 |
| 2020 | -0.86 | 0.81 | 0.57 | -0.29 | -1.92 | 0.81 | 0.57 |
| 2021 | -0.01 | -0.27 | -0.69 | 0.44 | -2.17 | -0.27 | -0.69 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.49

- Top 1% of name-days: -5% of the gross P&L (16% of the absolute contributions); top 10 names: -10%.
- Returns clipped at ±30%: gross Sharpe 0.52 (return a year 1.78% against 1.72%).
- Against the market: long side 0.88% a year (Sharpe 0.42), short side 0.84% (Sharpe 0.43; positive = its names lagged the market); long share 51%. Raw: long 8.75%, short -7.03%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 27% | 0.46% | 0.31 | 0.35 |
| mid | 41% | 0.70% | 0.45 | 0.34 |
| high | 32% | 0.56% | 0.39 | 0.31 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ICPT@2012-10-11 | ICPT | -0.118% | -6.9% | 2013 |
| BODY@2010-10-15 | BODY | -0.069% | -4.0% | 398 |
| NVAX@2004-01-02 | NVAX | 0.065% | 3.8% | 958 |
| BLNK@2018-02-14 | BLNK | -0.051% | -3.0% | 333 |
| MWK@2019-06-12 | ATER | -0.049% | -2.8% | 165 |
| BTAI@2018-03-08 | BTAI | 0.047% | 2.7% | 438 |
| TROX@2012-06-18 | TROX | 0.044% | 2.6% | 1650 |
| FLGT@2016-09-29 | FLGT | -0.041% | -2.4% | 438 |
| NABI@2004-01-02 | VXRT | 0.041% | 2.4% | 313 |
| ARRY@2004-01-02 |  | -0.038% | -2.2% | 1000 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00400 | 281.1% | -1.1241% | -6.5% |  |
| 2012-05-04 | BODY@2010-10-15 | BODY | 0.01072 | -48.6% | -0.5204% | -3.0% |  |
| 2017-11-06 | TACX@2004-01-27 | HMNY | 0.01071 | 47.2% | 0.5050% | 2.9% |  |
| 2020-03-17 | NVAX@2004-01-02 | NVAX | 0.01071 | 37.5% | 0.4014% | 2.3% |  |
| 2013-12-05 | METH@2004-01-09 | MEI | -0.00862 | 43.1% | -0.3711% | -2.2% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00212 | 145.0% | 0.3071% | 1.8% |  |
| 2020-09-14 | NABI@2004-01-02 | VXRT | 0.00625 | 46.8% | 0.2924% | 1.7% |  |
| 2012-03-05 | BVSN@2004-01-02 | BVSN | 0.02026 | 12.9% | 0.2610% | 1.5% |  |
| 2016-11-14 | CRBP@2015-04-16 | CRBP | -0.00490 | 51.3% | -0.2514% | -1.5% |  |
| 2020-11-05 | ACTY@2004-02-05 | PEIX | 0.00888 | 26.4% | 0.2346% | 1.4% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.33

- Top 1% of name-days: 69% of the gross P&L (13% of the absolute contributions); top 10 names: 19%.
- Returns clipped at ±30%: gross Sharpe 0.32 (return a year 1.08% against 1.15%).
- Against the market: long side 0.58% a year (Sharpe 0.31), short side 0.57% (Sharpe 0.30; positive = its names lagged the market); long share 50%. Raw: long 8.46%, short -7.31%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -3% | -0.03% | -0.02 | 0.35 |
| mid | 60% | 0.69% | 0.48 | 0.34 |
| high | 43% | 0.49% | 0.34 | 0.31 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| W@2014-10-02 | W | 0.042% | 3.6% | 1572 |
| CVNA@2017-04-28 | CVNA | 0.039% | 3.4% | 900 |
| Z@2011-07-20 | Z | 0.037% | 3.2% | 2318 |
| EVH@2015-06-05 | EVH | 0.036% | 3.2% | 1299 |
| ENPH@2012-03-30 | ENPH | 0.031% | 2.7% | 957 |
| SRNE@2013-10-25 | SRNE | 0.031% | 2.7% | 875 |
| OYOG@2004-01-02 | GEOS | -0.031% | -2.7% | 1298 |
| MTW@2004-01-02 | MTW | 0.030% | 2.6% | 2408 |
| ACOR@2006-02-10 | ACOR | 0.030% | 2.6% | 1929 |
| EROS@2013-11-13 | EROS | -0.029% | -2.6% | 961 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00095 | 281.1% | -0.2665% | -2.3% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00081 | 230.9% | 0.1861% | 1.6% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | -0.00092 | 172.2% | -0.1581% | -1.4% |  |
| 2020-03-19 | PCR@2004-01-02 | TPC | 0.00203 | 65.2% | 0.1324% | 1.2% |  |
| 2020-03-13 | EXTN@2015-11-04 | EXTN | 0.00219 | 55.7% | 0.1218% | 1.1% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | -0.00080 | 151.2% | -0.1210% | -1.1% |  |
| 2021-11-05 | DCPH@2017-09-28 | DCPH | -0.00157 | -75.5% | 0.1182% | 1.0% |  |
| 2018-10-30 | ESIO@2004-01-02 | ESIO | 0.00126 | 91.1% | 0.1151% | 1.0% |  |
| 2016-01-29 | GGC@2004-01-02 | AXLL | 0.00139 | 83.0% | 0.1149% | 1.0% |  |
| 2020-03-18 | PCR@2004-01-02 | TPC | 0.00189 | 60.8% | 0.1149% | 1.0% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.05 | 0.14 | -0.14 |

## Trials

Trials in this window, every evaluation counted: **38,292**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
