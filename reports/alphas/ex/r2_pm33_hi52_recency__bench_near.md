# r2_pm33_hi52_recency__bench_near

Benchmark: nearness to the 252-session closing high as of t-6 (George & Hwang).

Family PM, catalogue idea PM33; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.39** |
| Sharpe, gross, unsmoothed | 0.07 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.23 / -0.18 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.38 / 0.07 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -80% / 13% / 25% |
| rank IC (1 session ahead), mean | 0.0069 |
| IC information ratio, annualised | 1.12 |
| IC t-stat (Newey-West, 10 lags) | 3.37 |
| years with positive IC | 90% |
| share of names scored exactly 0 (sparse above 50%) | 6% |
| event IC (scored names only), mean / t-stat | 0.0064 / 3.32 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.23 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.39 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.25 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.25 |
| Sharpe, net, traded one session later | 0.25 |
| Sharpe, net of the cost model ($100M) | 0.11 |
| annual return, net of 5 bps | 1.06% |
| daily turnover | 2.8% |
| cost-model cost a year | 0.94% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.28% / 0.41% |
| beta to the equal-weighted market | -0.02 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.69.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.39 | 0.08 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | 0.07 | -0.06 |
| residual Sharpe after momentum and reversal | 0.23 | 0.21 |
| Sharpe, gross, returns clipped at ±30% | 0.38 | 0.15 |
| rank IC x 100 | 0.69 | 1.11 |
| IC t-stat | 3.37 | 3.58 |
| P&L t-stat, gross, unsmoothed | 0.23 | -0.19 |
| Sharpe, gross, best-net half-life | 0.39 | 0.08 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.25 | -0.01 |
| best-net half-life | 60 | 60 |
| style R² | 0.91 | 0.92 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.39 | **0.23** | 0.92 | -0.04 | 0.95 |
| unsmoothed (h0) | 0.07 | -0.18 | 0.73 | -0.20 | 0.72 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.09 | -0.20 | 0.10 | 0.03 | -0.04 | -0.09 | 0.90 | 0.02 | 0.37 | 0.28 | -0.36 | -0.36 | -0.26 | -0.27 | 0.26 | 0.91 | 0.01 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.54 | 0.07 | -2.17% | 2.21% | 17.5% |
| 2 | -0.20 | 0.10 | -0.79% | 0.96% | 7.6% |
| 5 | -0.08 | 0.14 | -0.32% | 0.65% | 5.1% |
| 10 | 0.03 | 0.21 | 0.11% | 0.51% | 4.0% |
| 20 | 0.12 | 0.28 | 0.51% | 0.42% | 3.3% |
| 40 | 0.20 | 0.34 | 0.84% | 0.37% | 2.9% |
| 60 | 0.25 | 0.39 | 1.06% | 0.35% | 2.8% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.69 | 0.71 | 0.71 | 0.74 | 0.73 | 0.73 | 0.77 | 0.79 | 0.79 | 0.78 | 0.77 | 0.80 | 0.82 | 0.85 | 0.86 | 0.89 | 0.87 | 0.87 | 0.90 | 0.90 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.35 | 0.13 | -0.05 | -0.57 | -1.22 | 0.13 | -0.05 |
| 2013 | 0.76 | 0.43 | 0.20 | 1.17 | -0.49 | 0.43 | 0.20 |
| 2014 | 0.59 | 0.50 | 0.26 | 1.12 | -0.00 | 0.50 | 0.26 |
| 2015 | 2.02 | 1.59 | 1.46 | 1.48 | 0.90 | 1.59 | 1.46 |
| 2016 | -0.19 | -1.13 | -1.29 | -1.19 | -1.86 | -1.13 | -1.29 |
| 2017 | 0.46 | 0.91 | 0.73 | -0.06 | -1.05 | 0.91 | 0.73 |
| 2018 | 1.10 | 1.19 | 1.03 | 1.24 | 0.49 | 1.19 | 1.03 |
| 2019 | 0.07 | -0.09 | -0.21 | -0.43 | -0.92 | -0.09 | -0.21 |
| 2020 | 0.77 | 0.09 | 0.00 | -0.46 | -0.76 | 0.09 | 0.00 |
| 2021 | 1.01 | 0.81 | 0.67 | -0.01 | -0.78 | 0.81 | 0.67 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.39

- Top 1% of name-days: -80% of the gross P&L (13% of the absolute contributions); top 10 names: 25%.
- Returns clipped at ±30%: gross Sharpe 0.38 (return a year 1.61% against 1.66%).
- Against the market: long side 1.28% a year (Sharpe 0.52), short side 0.41% (Sharpe 0.20; positive = its names lagged the market); long share 76%. Raw: long 9.13%, short -7.47%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 4% | 0.07% | 0.05 | 0.34 |
| mid | 66% | 1.10% | 0.60 | 0.34 |
| high | 30% | 0.50% | 0.25 | 0.32 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| AXSM@2015-11-19 | AXSM | 0.059% | 3.5% | 695 |
| IMMU@2004-01-02 |  | 0.046% | 2.8% | 926 |
| NVAX@2004-01-02 | NVAX | 0.043% | 2.6% | 985 |
| AEGR@2010-10-22 | AEGR | 0.042% | 2.5% | 817 |
| BLUE@2013-06-19 | BLUE | 0.040% | 2.4% | 1868 |
| CCw@2015-06-19 | CC | 0.039% | 2.4% | 1385 |
| GME@2004-01-02 | GME | 0.036% | 2.2% | 2285 |
| ENPH@2012-03-30 | ENPH | 0.036% | 2.2% | 989 |
| FATE@2013-10-01 | FATE | 0.035% | 2.1% | 775 |
| TWST@2018-10-31 | TWST | 0.035% | 2.1% | 464 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00144 | 199.7% | 0.2868% | 1.7% |  |
| 2012-01-09 | INHX@2004-06-04 | INHX | 0.00142 | 140.1% | 0.1987% | 1.2% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00083 | 230.9% | -0.1917% | -1.2% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00111 | 171.6% | -0.1907% | -1.2% |  |
| 2019-12-16 | AXSM@2015-11-19 | AXSM | 0.00240 | 70.5% | 0.1695% | 1.0% |  |
| 2020-09-14 | IMMU@2004-01-02 | IMMU | 0.00162 | 98.0% | 0.1591% | 1.0% |  |
| 2014-09-15 | AVN@2004-01-02 | AVNR | 0.00173 | 85.3% | 0.1473% | 0.9% |  |
| 2020-03-02 | FTSV@2018-06-28 | FTSV | 0.00221 | 61.9% | 0.1369% | 0.8% |  |
| 2013-01-31 | CLN@2004-01-02 | CLSN | 0.00165 | -81.2% | -0.1335% | -0.8% | yes |
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00046 | 281.1% | -0.1281% | -0.8% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.07

- Top 1% of name-days: -392% of the gross P&L (13% of the absolute contributions); top 10 names: 62%.
- Returns clipped at ±30%: gross Sharpe 0.07 (return a year 0.29% against 0.29%).
- Against the market: long side 0.53% a year (Sharpe 0.22), short side -0.22% (Sharpe -0.12; positive = its names lagged the market); long share 173%. Raw: long 8.39%, short -8.10%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -12% | -0.04% | -0.03 | 0.34 |
| mid | 117% | 0.34% | 0.22 | 0.34 |
| high | -5% | -0.01% | -0.01 | 0.32 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| IMMU@2004-01-02 |  | 0.042% | 14.6% | 926 |
| BLUE@2013-06-19 | BLUE | 0.032% | 10.9% | 1868 |
| CCw@2015-06-19 | CC | 0.031% | 10.5% | 1385 |
| AVII@2004-01-02 | SRPT | -0.031% | -10.5% | 2327 |
| CARA@2014-01-31 | CARA | -0.029% | -9.8% | 1382 |
| PENN@2004-01-02 | PENN | 0.028% | 9.5% | 2517 |
| SDRL@2010-04-15 | SDRL | 0.027% | 9.3% | 1151 |
| AXSM@2015-11-19 | AXSM | 0.027% | 9.3% | 695 |
| PCYC@2004-01-02 |  | 0.027% | 9.1% | 857 |
| HZNP@2011-07-28 | HZNP | 0.026% | 9.1% | 2015 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-05-05 | PTLA@2013-05-22 | PTLA | -0.00158 | 130.0% | -0.2049% | -7.0% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00096 | 199.7% | 0.1926% | 6.6% |  |
| 2017-08-30 | OTIC@2014-08-13 | OTIC | 0.00229 | -82.8% | -0.1898% | -6.5% | yes |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00110 | 171.6% | -0.1890% | -6.5% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00076 | 230.9% | -0.1745% | -6.0% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | 0.00116 | 146.0% | 0.1687% | 5.8% |  |
| 2020-09-08 | CRBP@2015-04-16 | CRBP | 0.00179 | -75.9% | -0.1357% | -4.7% |  |
| 2020-03-02 | FTSV@2018-06-28 | FTSV | 0.00219 | 61.9% | 0.1355% | 4.7% |  |
| 2017-03-20 | ESPR@2013-06-26 | ESPR | 0.00175 | 74.1% | 0.1300% | 4.5% |  |
| 2014-09-15 | AVN@2004-01-02 | AVNR | 0.00152 | 85.3% | 0.1299% | 4.5% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.55 | 0.63 | 1.01 |

## Trials

Trials in this window, every evaluation counted: **26,784**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
