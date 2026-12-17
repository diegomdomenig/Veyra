# r2_pa3_voltime_resid_s__vclock

Minus an exponential memory of the daily PCA residual whose clock runs in volume: each session decays it by 0.5^(r / 10), r = dv / Vbar10 clipped to [1/3, 3] (heavy trading absorbs the pressure faster); over the residual sd.

Family PX-A, catalogue idea PA3; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=10)** | **1.32** |
| Sharpe, gross, unsmoothed | 1.17 |
| Sharpe, gross, after momentum and reversal (h=10 / h0) | 1.07 / 0.88 |
| Sharpe, gross, returns clipped at ±30% (h=10 / h0) | 1.38 / 1.24 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 65% / 12% / 1% |
| rank IC (1 session ahead), mean | 0.0015 |
| IC information ratio, annualised | 0.55 |
| IC t-stat (Newey-West, 10 lags) | 1.45 |
| years with positive IC | 80% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0015 / 1.45 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.71 |
| best-net smoothing half-life (sessions) | 20 |
| Sharpe, gross, best-net half-life | 1.27 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.61 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.56 |
| Sharpe, net, traded one session later | 0.57 |
| Sharpe, net of the cost model ($100M) | -0.06 |
| annual return, net of 5 bps | 1.07% |
| daily turnover | 7.2% |
| cost-model cost a year | 2.08% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.06% / 1.17% |
| beta to the equal-weighted market | 0.02 |
| universe coverage | 98% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.95.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.32 | 1.24 |
| best-gross half-life | 10 | 20 |
| Sharpe, gross, unsmoothed | 1.17 | 1.02 |
| residual Sharpe after momentum and reversal | 1.07 | 1.11 |
| Sharpe, gross, returns clipped at ±30% | 1.38 | 1.28 |
| rank IC x 100 | 0.15 | 0.15 |
| IC t-stat | 1.45 | 1.40 |
| P&L t-stat, gross, unsmoothed | 2.71 | 2.54 |
| Sharpe, gross, best-net half-life | 1.27 | 1.24 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.61 | 0.68 |
| best-net half-life | 20 | 20 |
| style R² | 0.29 | 0.34 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=10) | 1.32 | **1.07** | 0.01 | 0.25 | 0.28 |
| unsmoothed (h0) | 1.17 | 0.88 | 0.06 | 0.49 | 0.62 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.28 | 0.30 | 0.08 | -0.10 | 0.03 | 0.22 | -0.00 | -0.44 | 0.05 | -0.19 | 0.06 | 0.14 | 0.08 | 0.00 | 0.05 | 0.29 | 0.03 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.75 | 1.17 | -1.76% | 4.26% | 33.8% |
| 2 | 0.18 | 1.25 | 0.38% | 1.96% | 15.5% |
| 5 | 0.45 | 1.32 | 0.85% | 1.37% | 10.9% |
| 10 | 0.56 | 1.32 | 1.00% | 1.09% | 8.7% |
| 20 | 0.61 | 1.27 | 1.07% | 0.90% | 7.2% |
| 40 | 0.57 | 1.15 | 1.02% | 0.77% | 6.1% |
| 60 | 0.51 | 1.04 | 0.92% | 0.71% | 5.6% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.15 | 0.16 | 0.17 | 0.14 | 0.14 | 0.16 | 0.15 | 0.16 | 0.15 | 0.17 | 0.18 | 0.15 | 0.16 | 0.10 | 0.11 | 0.10 | 0.07 | 0.04 | 0.04 | 0.03 |

## By year

Sharpe gross / net at the best-gross half-life (h=10), unsmoothed (h0) and at the best-net half-life (h=20).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.28 | 2.02 | 0.98 | 2.38 | -1.53 | 2.25 | 1.41 |
| 2013 | 0.15 | 0.40 | -0.93 | 0.54 | -3.98 | 0.35 | -0.77 |
| 2014 | 0.09 | 0.14 | -0.76 | 0.20 | -2.73 | -0.02 | -0.78 |
| 2015 | 0.09 | -0.43 | -1.44 | 1.32 | -1.94 | -1.00 | -1.82 |
| 2016 | -0.08 | 1.17 | 0.26 | -0.02 | -3.07 | 1.44 | 0.65 |
| 2017 | 0.33 | 2.15 | 1.02 | 1.61 | -2.37 | 2.30 | 1.38 |
| 2018 | 0.19 | 0.36 | -0.64 | 2.32 | -0.92 | -0.16 | -1.00 |
| 2019 | -0.26 | 2.10 | 1.05 | -0.17 | -3.59 | 2.74 | 1.88 |
| 2020 | 0.50 | 2.31 | 1.92 | 2.12 | 1.30 | 2.20 | 1.84 |
| 2021 | 0.21 | 2.30 | 1.66 | 1.88 | 0.11 | 2.06 | 1.51 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=10), gross Sharpe 1.32

- Top 1% of name-days: 65% of the gross P&L (12% of the absolute contributions); top 10 names: 1%.
- Returns clipped at ±30%: gross Sharpe 1.38 (return a year 2.40% against 2.35%).
- Against the market: long side 1.06% a year (Sharpe 1.06), short side 1.30% (Sharpe 1.42; positive = its names lagged the market); long share 45%. Raw: long 8.90%, short -6.55%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 34% | 0.79% | 0.95 | 0.33 |
| mid | 39% | 0.90% | 1.01 | 0.33 |
| high | 28% | 0.65% | 0.72 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| INSM@2004-01-02 | INSM | 0.033% | 1.4% | 2016 |
| TGI@2004-01-02 | TGI | 0.032% | 1.4% | 2517 |
| IDIX@2004-07-22 | IDIX | -0.031% | -1.3% | 190 |
| NVAX@2004-01-02 | NVAX | 0.027% | 1.1% | 868 |
| PTCT@2013-06-20 | PTCT | 0.024% | 1.0% | 1787 |
| PTLA@2013-05-22 | PTLA | -0.024% | -1.0% | 1377 |
| CLVS@2011-11-16 | CLVS | -0.023% | -1.0% | 1796 |
| WWE@2004-01-02 | WWE | -0.022% | -1.0% | 2517 |
| TRUP@2014-07-18 | TRUP | -0.022% | -0.9% | 907 |
| OCN@2004-01-02 | OCN | 0.022% | 0.9% | 1086 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-06-09 | IDIX@2004-07-22 | IDIX | -0.00100 | 229.0% | -0.2292% | -1.0% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00082 | 230.9% | -0.1882% | -0.8% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00109 | 171.6% | 0.1865% | 0.8% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00090 | 193.5% | -0.1746% | -0.7% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00050 | 295.4% | -0.1488% | -0.6% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | 0.00103 | 119.6% | 0.1231% | 0.5% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.00092 | 130.4% | 0.1198% | 0.5% |  |
| 2020-05-12 | NVAX@2004-01-02 | NVAX | 0.00183 | 62.5% | 0.1145% | 0.5% |  |
| 2020-12-07 | KODK@2013-11-01 | KODK | 0.00179 | 59.9% | 0.1074% | 0.5% |  |
| 2017-09-07 | NLNK@2011-11-11 | NLNK | -0.00134 | 74.6% | -0.1001% | -0.4% |  |

### Book at the unsmoothed (h=0), gross Sharpe 1.17

- Top 1% of name-days: 63% of the gross P&L (11% of the absolute contributions); top 10 names: 4%.
- Returns clipped at ±30%: gross Sharpe 1.24 (return a year 2.79% against 2.75%).
- Against the market: long side 1.43% a year (Sharpe 1.13), short side 1.32% (Sharpe 1.12; positive = its names lagged the market); long share 52%. Raw: long 9.28%, short -6.54%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 32% | 0.88% | 0.95 | 0.33 |
| mid | 37% | 1.02% | 0.93 | 0.33 |
| high | 31% | 0.84% | 0.83 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| INSM@2004-01-02 | INSM | 0.044% | 1.6% | 2011 |
| VECO@2004-01-02 | VECO | 0.032% | 1.2% | 2517 |
| SPWRA@2008-09-30 | SPWR | 0.027% | 1.0% | 2253 |
| W@2014-10-02 | W | -0.027% | -1.0% | 1535 |
| TK@2004-01-02 | TK | -0.026% | -1.0% | 1742 |
| LL@2007-11-09 | LL | 0.025% | 0.9% | 2075 |
| GLNG@2004-01-02 | GLNG | 0.024% | 0.9% | 2517 |
| DSW@2005-06-29 | DBI | 0.024% | 0.9% | 2075 |
| HA@2004-01-02 | HA | -0.024% | -0.9% | 2331 |
| TEX@2004-01-02 | TEX | 0.024% | 0.9% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00066 | 230.9% | -0.1519% | -0.6% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | 0.00089 | 170.8% | 0.1519% | 0.6% |  |
| 2014-06-09 | IDIX@2004-07-22 | IDIX | -0.00060 | 229.0% | -0.1375% | -0.5% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | 0.00107 | 119.6% | 0.1275% | 0.5% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | -0.00092 | 130.0% | -0.1197% | -0.4% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00057 | 193.5% | -0.1104% | -0.4% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.00083 | 130.4% | 0.1076% | 0.4% |  |
| 2020-12-14 | ARVN@2018-09-27 | ARVN | -0.00109 | 95.1% | -0.1041% | -0.4% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | 0.00069 | 146.0% | 0.1007% | 0.4% |  |
| 2019-06-06 | LJPC@2004-01-02 | LJPC | 0.00104 | 92.5% | 0.0959% | 0.3% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.12 | 0.07 | 0.22 |

## Trials

Trials in this window, every evaluation counted: **2,900**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
