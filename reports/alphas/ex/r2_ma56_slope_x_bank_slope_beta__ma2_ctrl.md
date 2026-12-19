# r2_ma56_slope_x_bank_slope_beta__ma2_ctrl

Slope x bank slope beta: within financials (SIC2 60-67), the stock's joint exposure to daily changes of the ten-year minus three-month Treasury slope (with the ten-year level; both purged of SPY, 700 sessions, through t-6) times the slope's state (its 126-session change over the deviation of such changes plus half its z-score, over 720 sessions, from yields known by t): control: MA2's main (IMP_orth(SLP; 10) over the universe), built here because MA2 has no run on this panel.

Family MA, catalogue idea MA56; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.24** |
| Sharpe, gross, unsmoothed | -0.26 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.36 / -0.25 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.19 / -0.23 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 103% / 12% / 21% |
| rank IC (1 session ahead), mean | -0.0005 |
| IC information ratio, annualised | -0.23 |
| IC t-stat (Newey-West, 10 lags) | -0.72 |
| years with positive IC | 30% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | -0.0005 / -0.60 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.82 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.24 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.39 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.39 |
| Sharpe, net, traded one session later | -0.38 |
| Sharpe, net of the cost model ($100M) | -1.01 |
| annual return, net of 5 bps | -0.58% |
| daily turnover | 5.4% |
| cost-model cost a year | 1.60% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.84% / -0.49% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.76.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.24 | 0.19 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | -0.26 | -0.39 |
| residual Sharpe after momentum and reversal | 0.36 | 0.23 |
| Sharpe, gross, returns clipped at ±30% | 0.19 | 0.15 |
| rank IC x 100 | -0.05 | -0.14 |
| IC t-stat | -0.72 | -1.51 |
| P&L t-stat, gross, unsmoothed | -0.82 | -1.15 |
| Sharpe, gross, best-net half-life | 0.24 | 0.19 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.39 | -0.27 |
| best-net half-life | 60 | 60 |
| style R² | 0.09 | 0.08 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.24 | **0.36** | -0.07 | -0.02 | 0.04 |
| unsmoothed (h0) | -0.26 | -0.25 | 0.00 | -0.01 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.15 | 0.13 | -0.05 | -0.00 | -0.01 | -0.05 | -0.18 | 0.06 | -0.12 | -0.03 | 0.08 | 0.07 | 0.07 | 0.07 | -0.16 | 0.09 | -0.37 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -3.19 | -0.26 | -4.83% | 4.22% | 33.5% |
| 2 | -2.29 | -0.34 | -3.88% | 3.08% | 24.4% |
| 5 | -2.32 | -0.62 | -3.42% | 2.28% | 18.1% |
| 10 | -1.83 | -0.41 | -2.75% | 1.89% | 15.0% |
| 20 | -0.98 | 0.04 | -1.46% | 1.27% | 10.1% |
| 40 | -0.54 | 0.19 | -0.80% | 0.83% | 6.6% |
| 60 | -0.39 | 0.24 | -0.58% | 0.68% | 5.4% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.05 | -0.10 | -0.13 | -0.04 | -0.01 | -0.04 | 0.03 | -0.05 | -0.07 | 0.01 | 0.02 | -0.06 | 0.11 | 0.02 | 0.11 | -0.00 | 0.03 | 0.08 | -0.02 | 0.01 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.16 | 0.96 | 0.44 | 0.19 | -2.76 | 0.96 | 0.44 |
| 2013 | -0.07 | -0.61 | -1.74 | -0.73 | -4.67 | -0.61 | -1.74 |
| 2014 | -0.27 | -0.33 | -1.28 | -1.77 | -5.08 | -0.33 | -1.28 |
| 2015 | 0.09 | 0.71 | -0.24 | -0.05 | -4.32 | 0.71 | -0.24 |
| 2016 | -0.02 | -0.65 | -1.30 | -0.21 | -4.00 | -0.65 | -1.30 |
| 2017 | 0.38 | 1.13 | 0.40 | 1.18 | -2.54 | 1.13 | 0.40 |
| 2018 | -0.09 | -0.14 | -0.73 | -0.36 | -2.98 | -0.14 | -0.73 |
| 2019 | -0.21 | -0.21 | -1.50 | -0.80 | -5.17 | -0.21 | -1.50 |
| 2020 | -0.40 | 0.53 | 0.06 | -0.94 | -3.16 | 0.53 | 0.06 |
| 2021 | 0.25 | 0.48 | -0.01 | 0.79 | -1.70 | 0.48 | -0.01 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.24

- Top 1% of name-days: 103% of the gross P&L (12% of the absolute contributions); top 10 names: 21%.
- Returns clipped at ±30%: gross Sharpe 0.19 (return a year 0.28% against 0.35%).
- Against the market: long side 0.84% a year (Sharpe 0.64), short side -0.49% (Sharpe -0.45; positive = its names lagged the market); long share 243%. Raw: long 8.71%, short -8.36%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 71% | 0.25% | 0.30 | 0.31 |
| mid | -60% | -0.21% | -0.28 | 0.33 |
| high | 89% | 0.31% | 0.40 | 0.37 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| NVAX@2004-01-02 | NVAX | 0.061% | 17.3% | 985 |
| PTIE@2004-01-02 | SAVA | -0.053% | -15.1% | 212 |
| NBR@2004-01-02 | NBR | 0.034% | 9.7% | 2078 |
| FD@2004-01-02 | M | 0.030% | 8.7% | 2496 |
| CRR@2004-01-02 | CRR | 0.030% | 8.7% | 1721 |
| EHTH@2006-10-13 | EHTH | -0.029% | -8.3% | 1824 |
| RH@2012-11-02 | RH | -0.029% | -8.2% | 1719 |
| PGNX@2004-01-02 | PGNX | -0.029% | -8.2% | 690 |
| KSS@2004-01-02 | KSS | 0.028% | 8.1% | 2517 |
| HSC@2004-01-02 | HSC | 0.028% | 8.0% | 1863 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-03-13 | PTIE@2004-01-02 | SAVA | 0.01608 | 26.7% | 0.4293% | 12.3% |  |
| 2020-03-17 | NVAX@2004-01-02 | NVAX | 0.01109 | 37.5% | 0.4156% | 11.9% |  |
| 2020-03-12 | PTIE@2004-01-02 | SAVA | 0.01691 | -23.1% | -0.3909% | -11.2% |  |
| 2020-03-11 | PTIE@2004-01-02 | SAVA | 0.01601 | -14.9% | -0.2379% | -6.8% |  |
| 2020-03-16 | NVAX@2004-01-02 | NVAX | 0.01194 | -17.8% | -0.2130% | -6.1% |  |
| 2020-03-09 | PTIE@2004-01-02 | SAVA | 0.01058 | -19.5% | -0.2066% | -5.9% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00114 | 171.6% | 0.1951% | 5.6% |  |
| 2013-11-12 | VNDA@2006-04-12 | VNDA | -0.00192 | 95.9% | -0.1842% | -5.3% |  |
| 2020-04-06 | CMCO@2004-01-02 | CMCO | -0.01004 | 17.0% | -0.1709% | -4.9% |  |
| 2020-04-06 | AGYS@2004-01-02 | AGYS | 0.01014 | 15.7% | 0.1593% | 4.6% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.26

- Top 1% of name-days: 1% of the gross P&L (10% of the absolute contributions); top 10 names: 6%.
- Returns clipped at ±30%: gross Sharpe -0.23 (return a year -0.33% against -0.36%).
- Against the market: long side 0.39% a year (Sharpe 0.32), short side -0.75% (Sharpe -0.64; positive = its names lagged the market); long share -106%. Raw: long 8.27%, short -8.63%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 23% | -0.08% | -0.10 | 0.30 |
| mid | 92% | -0.33% | -0.46 | 0.33 |
| high | -15% | 0.05% | 0.07 | 0.37 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| PRTA@2012-12-21 | PRTA | -0.029% | 7.9% | 1572 |
| EHTH@2006-10-13 | EHTH | -0.026% | 7.1% | 1824 |
| MMR@2004-01-02 |  | 0.023% | -6.3% | 358 |
| MDCO@2004-01-02 |  | -0.023% | 6.2% | 1997 |
| TDSC@2004-01-02 | DDD | -0.020% | 5.6% | 2266 |
| AAON@2004-01-02 | AAON | 0.020% | -5.4% | 2517 |
| NBIX@2004-01-02 | NBIX | -0.019% | 5.3% | 2454 |
| ANF@2004-01-02 | ANF | 0.019% | -5.3% | 2517 |
| GEB@2004-01-02 | INO | 0.017% | -4.8% | 966 |
| RUBI@2014-04-02 | MGNI | 0.017% | -4.7% | 606 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00101 | 171.6% | -0.1728% | 4.7% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00056 | 230.9% | -0.1294% | 3.6% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | 0.00090 | 130.0% | 0.1169% | -3.2% |  |
| 2012-12-05 | MMR@2004-01-02 | MMR | 0.00133 | 87.0% | 0.1157% | -3.2% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | 0.00060 | 172.2% | 0.1032% | -2.8% |  |
| 2019-08-01 | TCB@2004-01-02 | TCF | 0.00111 | 92.6% | 0.1024% | -2.8% |  |
| 2019-03-18 | DERM@2014-10-03 | DERM | 0.00114 | 84.4% | 0.0959% | -2.6% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | 0.00065 | 146.0% | 0.0955% | -2.6% |  |
| 2018-10-30 | ESIO@2004-01-02 | ESIO | 0.00095 | 91.1% | 0.0862% | -2.4% |  |
| 2016-12-20 | FRED@2004-01-02 | FRED | -0.00096 | 81.1% | -0.0782% | 2.1% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.11 | -0.23 | 0.01 |

## Trials

Trials in this window, every evaluation counted: **74,433**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
