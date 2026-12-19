# r2_pa57_ll_big_small_ind__mkt

PA57 (ON-t) neutralised to market + style: the industry-level bet that followers catch up with their leaders.

Family PX-A, catalogue idea PA57; neutralisation: market+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.40** |
| Sharpe, gross, unsmoothed | 0.17 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.34 / 0.26 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.47 / 0.18 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 7% / 16% / -42% |
| rank IC (1 session ahead), mean | 0.0006 |
| IC information ratio, annualised | 0.18 |
| IC t-stat (Newey-West, 10 lags) | 0.55 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0006 / 0.55 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.56 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.40 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.56 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.56 |
| Sharpe, net, traded one session later | -0.66 |
| Sharpe, net of the cost model ($100M) | -2.86 |
| annual return, net of 5 bps | -1.22% |
| daily turnover | 14.7% |
| cost-model cost a year | 6.94% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.99% / -0.12% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 57% |

## Two neutralisations

Headline: **market+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: market. Correlation of their daily gross P&L: 0.94.

| metric | **market+style** (headline) | market |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.40 | 0.40 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | 0.17 | 0.19 |
| residual Sharpe after momentum and reversal | 0.34 | 0.45 |
| Sharpe, gross, returns clipped at ±30% | 0.47 | 0.45 |
| rank IC x 100 | 0.06 | 0.09 |
| IC t-stat | 0.55 | 0.71 |
| P&L t-stat, gross, unsmoothed | 0.56 | 0.66 |
| Sharpe, gross, best-net half-life | 0.40 | 0.40 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.56 | -0.51 |
| best-net half-life | 60 | 60 |
| style R² | 0.11 | 0.11 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (market+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.40 | **0.34** | 0.12 | -0.05 | 0.10 |
| unsmoothed (h0) | 0.17 | 0.26 | -0.04 | -0.03 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.08 | -0.09 | 0.09 | 0.03 | -0.02 | -0.02 | 0.25 | 0.09 | 0.13 | 0.11 | -0.16 | -0.13 | -0.12 | -0.08 | 0.15 | 0.11 | -0.53 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -6.40 | 0.17 | -14.33% | 14.46% | 114.8% |
| 2 | -4.11 | -0.01 | -9.68% | 9.40% | 74.6% |
| 5 | -2.81 | -0.00 | -6.60% | 6.34% | 50.3% |
| 10 | -2.01 | 0.04 | -4.69% | 4.53% | 35.9% |
| 20 | -1.39 | 0.12 | -3.15% | 3.18% | 25.3% |
| 40 | -0.84 | 0.30 | -1.83% | 2.24% | 17.8% |
| 60 | -0.56 | 0.40 | -1.22% | 1.86% | 14.7% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.06 | -0.10 | 0.04 | 0.10 | -0.12 | -0.05 | -0.01 | 0.02 | 0.03 | 0.13 | 0.18 | -0.03 | -0.18 | 0.15 | 0.06 | 0.04 | -0.13 | -0.12 | -0.05 | -0.25 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.18 | 2.07 | 0.70 | -0.69 | -9.94 | 2.07 | 0.70 |
| 2013 | -0.31 | -0.24 | -1.77 | -1.54 | -14.38 | -0.24 | -1.77 |
| 2014 | 0.28 | 0.17 | -0.68 | 0.59 | -8.67 | 0.17 | -0.68 |
| 2015 | 0.05 | -0.58 | -1.73 | -0.06 | -8.04 | -0.58 | -1.73 |
| 2016 | -0.44 | 0.71 | -0.39 | -1.67 | -8.94 | 0.71 | -0.39 |
| 2017 | -0.16 | 0.44 | -0.61 | -0.97 | -9.79 | 0.44 | -0.61 |
| 2018 | -0.20 | 0.13 | -0.88 | -1.78 | -9.71 | 0.13 | -0.88 |
| 2019 | 0.35 | 0.71 | -0.12 | 1.14 | -6.21 | 0.71 | -0.12 |
| 2020 | 0.68 | 0.33 | -0.21 | 1.70 | -1.42 | 0.33 | -0.21 |
| 2021 | 0.51 | 0.27 | -0.81 | 1.89 | -5.38 | 0.27 | -0.81 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.40

- Top 1% of name-days: 7% of the gross P&L (16% of the absolute contributions); top 10 names: -42%.
- Returns clipped at ±30%: gross Sharpe 0.47 (return a year 0.99% against 0.88%).
- Against the market: long side 0.99% a year (Sharpe 0.61), short side -0.12% (Sharpe -0.07; positive = its names lagged the market); long share 113%. Raw: long 8.86%, short -7.97%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 80% | 0.70% | 0.56 | 0.41 |
| mid | -18% | -0.16% | -0.12 | 0.42 |
| high | 38% | 0.34% | 0.39 | 0.17 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| PBYI@2012-10-19 | PBYI | -0.130% | -14.8% | 1714 |
| FD@2004-01-02 | M | -0.100% | -11.4% | 1742 |
| CCw@2015-06-19 | CC | -0.097% | -11.0% | 665 |
| AAOI@2013-09-26 | AAOI | 0.079% | 9.0% | 1351 |
| XON@2013-08-08 |  | -0.068% | -7.8% | 885 |
| EXAS@2004-01-02 | EXAS | 0.067% | 7.7% | 1324 |
| WAL@2005-06-30 | WAL | -0.063% | -7.2% | 2155 |
| RRC@2004-01-02 | RRC | -0.061% | -7.0% | 944 |
| UTHR@2004-01-02 | UTHR | 0.058% | 6.6% | 2075 |
| STRA@2004-01-02 | STRA | -0.058% | -6.6% | 988 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00483 | 295.4% | -1.4268% | -16.2% |  |
| 2016-07-08 | JUNO@2014-12-19 | JUNO | -0.01367 | -31.9% | 0.4357% | 5.0% |  |
| 2018-02-02 | PI@2016-07-21 | PI | -0.00816 | -46.8% | 0.3822% | 4.3% |  |
| 2012-01-13 | TSLA@2010-06-29 | TSLA | -0.01859 | -19.3% | 0.3593% | 4.1% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | 0.00185 | 193.5% | 0.3573% | 4.1% |  |
| 2021-11-18 | FD@2004-01-02 | M | -0.01630 | 21.2% | -0.3451% | -3.9% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | 0.00192 | 170.8% | 0.3275% | 3.7% |  |
| 2021-10-18 | FD@2004-01-02 | M | -0.01754 | 17.5% | -0.3071% | -3.5% |  |
| 2012-01-17 | TSLA@2010-06-29 | TSLA | -0.01827 | 16.7% | -0.3055% | -3.5% |  |
| 2021-08-19 | FD@2004-01-02 | M | -0.01527 | 19.6% | -0.2992% | -3.4% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.17

- Top 1% of name-days: 99% of the gross P&L (11% of the absolute contributions); top 10 names: -3%.
- Returns clipped at ±30%: gross Sharpe 0.18 (return a year 0.40% against 0.38%).
- Against the market: long side 0.50% a year (Sharpe 0.29), short side -0.12% (Sharpe -0.07; positive = its names lagged the market); long share 132%. Raw: long 8.38%, short -8.00%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 105% | 0.40% | 0.28 | 0.48 |
| mid | -47% | -0.18% | -0.15 | 0.43 |
| high | 42% | 0.16% | 0.31 | 0.09 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| PBYI@2012-10-19 | PBYI | -0.047% | -12.5% | 1387 |
| HRTX@2014-01-23 | HRTX | -0.043% | -11.4% | 1489 |
| NTGR@2004-01-02 | NTGR | 0.041% | 10.9% | 2517 |
| NVRO@2014-11-06 | NVRO | -0.041% | -10.7% | 1425 |
| RRGB@2004-01-02 | RRGB | 0.040% | 10.7% | 2517 |
| ERI@2014-09-22 | CZR | 0.040% | 10.6% | 683 |
| RDUS@2014-06-06 | RDUS | -0.039% | -10.4% | 1487 |
| AVII@2004-01-02 | SRPT | 0.038% | 10.0% | 689 |
| KPTI@2013-11-06 | KPTI | -0.038% | -9.9% | 1570 |
| SGMO@2004-01-02 | SGMO | 0.037% | 9.8% | 1636 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00140 | 295.4% | -0.4143% | -10.9% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | 0.00165 | 193.5% | 0.3186% | 8.4% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | 0.00176 | 146.0% | 0.2565% | 6.8% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | -0.00154 | 130.4% | -0.2009% | -5.3% |  |
| 2013-07-15 | LEAP@2005-06-29 | LEAP | -0.00167 | 112.4% | -0.1877% | -5.0% |  |
| 2021-10-08 | CCXI@2012-02-08 | CCXI | -0.00177 | 96.0% | -0.1698% | -4.5% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | 0.00124 | 130.0% | 0.1616% | 4.3% |  |
| 2012-06-22 | HNR@2004-01-02 | HNR | -0.00184 | 86.9% | -0.1597% | -4.2% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | -0.00094 | 168.1% | -0.1579% | -4.2% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | -0.00130 | 119.6% | -0.1561% | -4.1% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.20 | -0.12 | 0.19 |

## Trials

Trials in this window, every evaluation counted: **85,374**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
