# r2_pm33_hi52_recency__w126

Recency of the 126-session closing high, as of t-6.

Family PM, catalogue idea PM33; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.33** |
| Sharpe, gross, unsmoothed | 0.11 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | -0.05 / -0.24 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.33 / 0.11 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -114% / 13% / 27% |
| rank IC (1 session ahead), mean | 0.0052 |
| IC information ratio, annualised | 1.08 |
| IC t-stat (Newey-West, 10 lags) | 3.30 |
| years with positive IC | 100% |
| share of names scored exactly 0 (sparse above 50%) | 3% |
| event IC (scored names only), mean / t-stat | 0.0049 / 3.18 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.34 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.33 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.17 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.17 |
| Sharpe, net, traded one session later | 0.18 |
| Sharpe, net of the cost model ($100M) | 0.02 |
| annual return, net of 5 bps | 0.68% |
| daily turnover | 2.9% |
| cost-model cost a year | 0.96% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.99% / 0.33% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.90.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.33 | 0.22 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | 0.11 | 0.07 |
| residual Sharpe after momentum and reversal | -0.05 | 0.37 |
| Sharpe, gross, returns clipped at ±30% | 0.33 | 0.26 |
| rank IC x 100 | 0.52 | 0.73 |
| IC t-stat | 3.30 | 3.61 |
| P&L t-stat, gross, unsmoothed | 0.34 | 0.20 |
| Sharpe, gross, best-net half-life | 0.33 | 0.22 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.17 | 0.09 |
| best-net half-life | 60 | 60 |
| style R² | 0.87 | 0.86 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.33 | **-0.05** | 0.82 | -0.02 | 0.92 |
| unsmoothed (h0) | 0.11 | -0.24 | 0.52 | -0.07 | 0.69 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.04 | -0.15 | 0.12 | 0.03 | -0.05 | -0.05 | 0.89 | -0.00 | 0.36 | 0.25 | -0.36 | -0.35 | -0.27 | -0.25 | 0.27 | 0.87 | -0.32 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.48 | 0.11 | -1.39% | 1.45% | 11.5% |
| 2 | -0.26 | 0.12 | -0.75% | 0.87% | 6.9% |
| 5 | -0.12 | 0.18 | -0.37% | 0.67% | 5.3% |
| 10 | -0.01 | 0.25 | -0.02% | 0.55% | 4.4% |
| 20 | 0.08 | 0.29 | 0.28% | 0.46% | 3.7% |
| 40 | 0.14 | 0.31 | 0.51% | 0.40% | 3.2% |
| 60 | 0.17 | 0.33 | 0.68% | 0.37% | 2.9% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.52 | 0.53 | 0.53 | 0.54 | 0.54 | 0.55 | 0.57 | 0.58 | 0.58 | 0.57 | 0.58 | 0.60 | 0.64 | 0.65 | 0.66 | 0.66 | 0.67 | 0.66 | 0.69 | 0.69 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.13 | 0.29 | 0.07 | -0.71 | -1.50 | 0.29 | 0.07 |
| 2013 | 0.54 | 0.23 | -0.02 | 0.63 | -0.59 | 0.23 | -0.02 |
| 2014 | 0.24 | -0.51 | -0.78 | 0.13 | -0.72 | -0.51 | -0.78 |
| 2015 | 1.47 | 1.50 | 1.35 | 1.32 | 0.84 | 1.50 | 1.35 |
| 2016 | 0.02 | -1.17 | -1.35 | -0.67 | -1.45 | -1.17 | -1.35 |
| 2017 | 0.56 | 0.70 | 0.51 | 0.07 | -0.65 | 0.70 | 0.51 |
| 2018 | 0.73 | 0.84 | 0.66 | 1.08 | 0.49 | 0.84 | 0.66 |
| 2019 | 0.22 | -0.06 | -0.21 | -0.68 | -1.26 | -0.06 | -0.21 |
| 2020 | 0.62 | 0.46 | 0.35 | 0.23 | -0.13 | 0.46 | 0.35 |
| 2021 | 0.68 | 0.71 | 0.56 | -0.36 | -0.92 | 0.71 | 0.56 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.33

- Top 1% of name-days: -114% of the gross P&L (13% of the absolute contributions); top 10 names: 27%.
- Returns clipped at ±30%: gross Sharpe 0.33 (return a year 1.28% against 1.30%).
- Against the market: long side 0.99% a year (Sharpe 0.46), short side 0.33% (Sharpe 0.18; positive = its names lagged the market); long share 75%. Raw: long 8.84%, short -7.55%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 14% | 0.18% | 0.14 | 0.33 |
| mid | 69% | 0.89% | 0.54 | 0.34 |
| high | 18% | 0.23% | 0.13 | 0.32 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | 0.073% | 5.6% | 2285 |
| AXSM@2015-11-19 | AXSM | 0.052% | 4.0% | 695 |
| CCw@2015-06-19 | CC | 0.041% | 3.2% | 1385 |
| AEGR@2010-10-22 | AEGR | 0.040% | 3.1% | 817 |
| GPAC@2015-10-29 | PRPL | 0.038% | 2.9% | 442 |
| ENPH@2012-03-30 | ENPH | 0.038% | 2.9% | 989 |
| NVAX@2004-01-02 | NVAX | 0.035% | 2.7% | 985 |
| IMMU@2004-01-02 |  | 0.033% | 2.6% | 926 |
| SODA@2010-11-03 |  | 0.033% | 2.5% | 1761 |
| MOXC@2016-11-15 | MOXC | -0.032% | -2.5% | 85 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00154 | 199.7% | 0.3075% | 2.4% |  |
| 2021-01-27 | GME@2004-01-02 | GME | 0.00163 | 134.8% | 0.2193% | 1.7% |  |
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00078 | 281.1% | -0.2192% | -1.7% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00086 | 230.9% | -0.1993% | -1.5% |  |
| 2012-01-09 | INHX@2004-06-04 | INHX | 0.00128 | 140.1% | 0.1792% | 1.4% |  |
| 2019-08-05 | ALLK@2018-07-19 | ALLK | -0.00161 | 110.5% | -0.1784% | -1.4% |  |
| 2014-09-15 | AVN@2004-01-02 | AVNR | 0.00193 | 85.3% | 0.1646% | 1.3% |  |
| 2013-01-31 | CLN@2004-01-02 | CLSN | 0.00191 | -81.2% | -0.1550% | -1.2% | yes |
| 2012-04-19 | HGSI@2004-01-02 | HGSI | -0.00156 | 97.6% | -0.1520% | -1.2% |  |
| 2021-01-26 | GME@2004-01-02 | GME | 0.00163 | 92.7% | 0.1511% | 1.2% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.11

- Top 1% of name-days: -311% of the gross P&L (12% of the absolute contributions); top 10 names: -2%.
- Returns clipped at ±30%: gross Sharpe 0.11 (return a year 0.32% against 0.32%).
- Against the market: long side 0.18% a year (Sharpe 0.11), short side 0.15% (Sharpe 0.10; positive = its names lagged the market); long share 54%. Raw: long 8.04%, short -7.73%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 71% | 0.22% | 0.22 | 0.34 |
| mid | 85% | 0.27% | 0.21 | 0.34 |
| high | -56% | -0.18% | -0.13 | 0.32 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ITCI@2014-01-31 | ITCI | -0.047% | -14.8% | 1595 |
| AXSM@2015-11-19 | AXSM | 0.033% | 10.3% | 695 |
| GPRO@2014-06-26 | GPRO | -0.030% | -9.5% | 1244 |
| AEGR@2010-10-22 | AEGR | 0.030% | 9.4% | 817 |
| GME@2004-01-02 | GME | 0.028% | 8.9% | 2285 |
| BLUE@2013-06-19 | BLUE | 0.028% | 8.9% | 1868 |
| MBI@2004-01-02 | MBI | -0.025% | -8.0% | 2517 |
| RIG@2004-01-02 | RIG | -0.024% | -7.6% | 1950 |
| TCK@2006-06-29 | TECK | 0.023% | 7.3% | 2434 |
| PLCE@2004-01-02 | PLCE | -0.023% | -7.1% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00095 | 199.7% | 0.1895% | 6.0% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00090 | 193.5% | -0.1734% | -5.5% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00051 | 295.4% | -0.1498% | -4.7% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | 0.00077 | 172.2% | 0.1320% | 4.2% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | -0.00094 | 130.0% | -0.1218% | -3.9% |  |
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00042 | 281.1% | -0.1182% | -3.7% |  |
| 2017-03-20 | ESPR@2013-06-26 | ESPR | 0.00147 | 74.1% | 0.1091% | 3.5% |  |
| 2013-07-15 | LEAP@2005-06-29 | LEAP | 0.00097 | 112.4% | 0.1090% | 3.4% |  |
| 2017-08-30 | OTIC@2014-08-13 | OTIC | 0.00130 | -82.8% | -0.1075% | -3.4% | yes |
| 2012-01-09 | INHX@2004-06-04 | INHX | 0.00070 | 140.1% | 0.0978% | 3.1% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.52 | 0.55 | 0.54 |

## Trials

Trials in this window, every evaluation counted: **27,120**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
