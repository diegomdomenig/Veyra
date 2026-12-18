# r2_sh13_long_seller_selloff_rebound__1530_xa

SH13: a fall that short sellers did not join reverses; raw = dn * max(-A, 0), dn = max(-RR_w / (sigma_63 sqrt w), 0) with RR_w the industry-relative (leave-one-out SIC2) log return over w sessions, A = mean over the same w sessions of the abnormal FINRA short ratio a = Z_63(q*) (as SH12); 0 where RR_w >= 0 or A >= 0; FINRA files and bars through t-1; 15:30 form, the pure interaction: raw residual (cross-sectional OLS among members, inputs winsorised) on a of d, max(-a of d, 0), max(-z1530, 0), z1530, RR_5 / sigma and RR_21 / sigma (through t-1).

Family SH, catalogue idea SH13; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=40)** | **0.09** |
| Sharpe, gross, unsmoothed | -0.07 |
| Sharpe, gross, after momentum and reversal (h=40 / h0) | 0.13 / -0.07 |
| Sharpe, gross, returns clipped at ±30% (h=40 / h0) | 0.04 / -0.06 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 9% / 15% / 138% |
| rank IC (1 session ahead), mean | -0.0021 |
| IC information ratio, annualised | -1.20 |
| IC t-stat (Newey-West, 10 lags) | -3.59 |
| years with positive IC | 10% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | -0.0021 / -3.59 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.21 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.09 |
| Sharpe, net of 5 bps/side, best-net half-life | -1.52 |
| Sharpe, net of 5 bps/side, best-gross half-life | -1.87 |
| Sharpe, net, traded one session later | -1.69 |
| Sharpe, net of the cost model ($100M) | -4.35 |
| annual return, net of 5 bps | -2.02% |
| daily turnover | 15.0% |
| cost-model cost a year | 5.81% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -0.17% / 0.26% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 96% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.95.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.09 | 0.28 |
| best-gross half-life | 40 | 40 |
| Sharpe, gross, unsmoothed | -0.07 | -0.03 |
| residual Sharpe after momentum and reversal | 0.13 | 0.34 |
| Sharpe, gross, returns clipped at ±30% | 0.04 | 0.24 |
| rank IC x 100 | -0.21 | -0.22 |
| IC t-stat | -3.59 | -3.70 |
| P&L t-stat, gross, unsmoothed | -0.21 | -0.10 |
| Sharpe, gross, best-net half-life | 0.09 | 0.26 |
| Sharpe, net of 5 bps/side, best-net half-life | -1.52 | -1.27 |
| best-net half-life | 60 | 60 |
| style R² | 0.04 | 0.07 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=40) | 0.09 | **0.13** | 0.02 | -0.03 | 0.02 |
| unsmoothed (h0) | -0.07 | -0.07 | -0.01 | 0.01 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.03 | 0.00 | 0.02 | -0.04 | 0.05 | -0.09 | 0.09 | 0.07 | 0.06 | -0.00 | -0.07 | -0.05 | -0.12 | -0.07 | 0.00 | 0.04 | -1.48 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -14.89 | -0.07 | -18.35% | 18.01% | 143.0% |
| 2 | -8.10 | -0.16 | -9.47% | 9.03% | 71.6% |
| 5 | -5.50 | -0.22 | -6.27% | 5.77% | 45.8% |
| 10 | -3.99 | -0.18 | -4.55% | 4.10% | 32.5% |
| 20 | -2.75 | -0.00 | -3.21% | 2.95% | 23.4% |
| 40 | -1.87 | 0.09 | -2.33% | 2.19% | 17.4% |
| 60 | -1.52 | 0.09 | -2.02% | 1.89% | 15.0% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.21 | 0.03 | -0.05 | 0.04 | 0.03 | -0.02 | 0.05 | 0.08 | -0.01 | 0.05 | -0.03 | 0.04 | -0.00 | -0.04 | 0.02 | 0.12 | 0.02 | 0.01 | -0.00 | -0.01 |

## By year

Sharpe gross / net at the best-gross half-life (h=40), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.18 | -0.06 | -2.56 | -0.84 | -16.87 | -0.20 | -2.27 |
| 2013 | -0.23 | 0.52 | -1.32 | 0.25 | -17.13 | 0.69 | -0.73 |
| 2014 | -0.34 | -0.32 | -2.40 | -0.88 | -16.34 | -0.55 | -2.30 |
| 2015 | 0.02 | 0.35 | -1.67 | 0.87 | -14.48 | 0.21 | -1.46 |
| 2016 | -0.04 | -0.93 | -3.28 | 1.03 | -13.68 | -1.29 | -3.29 |
| 2017 | -0.29 | 0.70 | -1.48 | 1.29 | -14.64 | 0.55 | -1.32 |
| 2018 | -0.21 | 0.35 | -1.62 | 1.35 | -14.15 | 0.37 | -1.23 |
| 2019 | -0.40 | 1.31 | -0.61 | -1.55 | -15.87 | 1.57 | -0.00 |
| 2020 | -0.11 | -0.27 | -1.81 | -0.91 | -12.44 | -0.08 | -1.38 |
| 2021 | -0.30 | -0.72 | -2.45 | -0.89 | -15.39 | -0.61 | -1.99 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=40), gross Sharpe 0.09

- Top 1% of name-days: 9% of the gross P&L (15% of the absolute contributions); top 10 names: 138%.
- Returns clipped at ±30%: gross Sharpe 0.04 (return a year 0.05% against 0.11%).
- Against the market: long side -0.13% a year (Sharpe -0.15), short side 0.22% (Sharpe 0.23; positive = its names lagged the market); long share -157%. Raw: long 7.74%, short -7.63%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 17% | 0.02% | 0.02 | 0.33 |
| mid | 129% | 0.14% | 0.15 | 0.34 |
| high | -46% | -0.05% | -0.08 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ET@2012-03-22 |  | 0.067% | 61.2% | 43 |
| GME@2004-01-02 | GME | 0.053% | 48.6% | 2264 |
| PVTL@2018-04-20 |  | 0.053% | 48.3% | 149 |
| UNXLD@2010-12-10 | UNXL | 0.051% | 46.5% | 402 |
| RUBI@2014-04-02 | MGNI | 0.050% | 45.4% | 803 |
| SKY@2004-01-02 | SKY | -0.047% | -43.0% | 775 |
| AKS@2004-01-02 | AKS | -0.043% | -39.4% | 836 |
| CLVS@2011-11-16 | CLVS | 0.040% | 36.4% | 1871 |
| APPY@2007-08-28 | RIOT | -0.037% | -33.5% | 397 |
| MPET@2004-01-02 | TELL | -0.036% | -32.7% | 501 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2013-06-04 | ET@2012-03-22 | ET | 0.01311 | 52.4% | 0.6874% | 62.6% |  |
| 2019-06-05 | PVTL@2018-04-20 | PVTL | -0.01060 | -41.3% | 0.4375% | 39.9% |  |
| 2013-12-05 | METH@2004-01-09 | MEI | -0.00994 | 43.1% | -0.4279% | -39.0% |  |
| 2013-04-03 | UNXLD@2010-12-10 | UNXL | 0.01876 | 19.1% | 0.3587% | 32.7% |  |
| 2020-04-01 | SWAV@2019-03-07 | SWAV | 0.01963 | -17.9% | -0.3508% | -32.0% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00106 | 295.4% | -0.3130% | -28.5% |  |
| 2018-09-18 | VKTX@2015-04-29 | VKTX | 0.00356 | 87.3% | 0.3106% | 28.3% |  |
| 2018-12-04 | SKY@2004-01-02 | SKY | 0.01712 | -16.4% | -0.2801% | -25.5% |  |
| 2015-09-29 | QURE@2014-02-05 | QURE | 0.01728 | -13.5% | -0.2336% | -21.3% |  |
| 2020-08-04 | SRNE@2013-10-25 | SRNE | -0.00734 | 31.4% | -0.2308% | -21.0% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.07

- Top 1% of name-days: -494% of the gross P&L (16% of the absolute contributions); top 10 names: -158%.
- Returns clipped at ±30%: gross Sharpe -0.06 (return a year -0.07% against -0.09%).
- Against the market: long side -0.13% a year (Sharpe -0.11), short side 0.04% (Sharpe 0.04; positive = its names lagged the market); long share 148%. Raw: long 7.76%, short -7.84%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 929% | -0.81% | -0.95 | 0.32 |
| mid | -329% | 0.29% | 0.34 | 0.34 |
| high | -500% | 0.44% | 0.65 | 0.34 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ESPR@2013-06-26 | ESPR | 0.045% | -51.8% | 1741 |
| UIS@2004-01-02 | UIS | -0.043% | 48.9% | 2517 |
| MAXR@2017-10-10 | MAXR | 0.037% | -41.8% | 714 |
| NVRO@2014-11-06 | NVRO | 0.033% | -38.2% | 1531 |
| NITE@2004-01-02 | KCG | 0.033% | -37.9% | 170 |
| PLAY@2014-10-10 | PLAY | 0.032% | -36.9% | 1553 |
| GCI@2004-01-02 | TGNA | 0.032% | -36.5% | 2267 |
| ACV@2004-01-02 | SBH | -0.031% | 35.8% | 2517 |
| KRA@2009-12-17 | KRA | -0.031% | 35.2% | 2516 |
| TCK@2006-06-29 | TECK | 0.030% | -34.3% | 2393 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-04-06 | IMMU@2004-01-02 | IMMU | 0.00270 | 99.8% | 0.2693% | -30.8% |  |
| 2016-06-29 | TSRO@2012-06-28 | TSRO | 0.00212 | 108.0% | 0.2294% | -26.3% |  |
| 2017-03-20 | ESPR@2013-06-26 | ESPR | 0.00245 | 74.1% | 0.1815% | -20.8% |  |
| 2020-12-09 | ITEK@2015-02-18 | RCKT | -0.00209 | 83.4% | -0.1744% | 20.0% |  |
| 2019-08-13 | DCPH@2017-09-28 | DCPH | -0.00210 | 79.9% | -0.1681% | 19.3% |  |
| 2020-03-19 | ANK@2004-01-02 | ATNI | 0.00265 | 62.9% | 0.1667% | -19.1% |  |
| 2020-03-09 | MTDR@2012-02-02 | MTDR | 0.00253 | -64.1% | -0.1620% | 18.6% |  |
| 2019-02-22 | DPLO@2014-10-10 | DPLO | 0.00284 | -56.4% | -0.1600% | 18.3% |  |
| 2021-12-13 | ARNA@2004-01-02 | ARNA | -0.00196 | 80.4% | -0.1573% | 18.0% |  |
| 2020-03-09 | SM@2004-01-02 | SM | 0.00255 | -61.3% | -0.1560% | 17.9% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.45 | -0.11 | -0.08 |

## Trials

Trials in this window, every evaluation counted: **42,240**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
