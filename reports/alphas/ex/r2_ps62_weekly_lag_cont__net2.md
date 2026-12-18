# r2_ps62_weekly_lag_cont__net2

Net of neighbours, M = 2 (weekly lags 5 and 10).

Family PS, catalogue idea PS62; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=20)** | **0.94** |
| Sharpe, gross, unsmoothed | 0.45 |
| Sharpe, gross, after momentum and reversal (h=20 / h0) | 0.97 / 0.49 |
| Sharpe, gross, returns clipped at ±30% (h=20 / h0) | 0.99 / 0.46 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 50% / 15% / 13% |
| rank IC (1 session ahead), mean | 0.0021 |
| IC information ratio, annualised | 0.67 |
| IC t-stat (Newey-West, 10 lags) | 1.98 |
| years with positive IC | 70% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0021 / 1.98 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.37 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.76 |
| Sharpe, net of 5 bps/side, best-net half-life | -1.86 |
| Sharpe, net of 5 bps/side, best-gross half-life | -3.68 |
| Sharpe, net, traded one session later | -1.62 |
| Sharpe, net of the cost model ($100M) | -7.72 |
| annual return, net of 5 bps | -4.06% |
| daily turnover | 43.5% |
| cost-model cost a year | 19.27% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.83% / 0.81% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.87.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.94 | 0.60 |
| best-gross half-life | 20 | 20 |
| Sharpe, gross, unsmoothed | 0.45 | 0.13 |
| residual Sharpe after momentum and reversal | 0.97 | 0.60 |
| Sharpe, gross, returns clipped at ±30% | 0.99 | 0.62 |
| rank IC x 100 | 0.21 | 0.12 |
| IC t-stat | 1.98 | 0.73 |
| P&L t-stat, gross, unsmoothed | 1.37 | 0.40 |
| Sharpe, gross, best-net half-life | 0.76 | 0.40 |
| Sharpe, net of 5 bps/side, best-net half-life | -1.86 | -1.85 |
| best-net half-life | 60 | 60 |
| style R² | 0.14 | 0.10 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=20) | 0.94 | **0.97** | -0.08 | 0.04 | 0.04 |
| unsmoothed (h0) | 0.45 | 0.49 | 0.02 | -0.03 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.10 | 0.10 | -0.06 | -0.06 | 0.06 | 0.03 | -0.31 | -0.03 | -0.12 | -0.10 | 0.20 | 0.15 | 0.13 | 0.06 | -0.07 | 0.14 | -2.08 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -9.24 | 0.45 | -18.43% | 19.08% | 151.4% |
| 2 | -7.50 | 0.66 | -15.84% | 16.98% | 134.8% |
| 5 | -6.41 | 0.77 | -13.08% | 14.40% | 114.3% |
| 10 | -5.14 | 0.90 | -10.02% | 11.52% | 91.4% |
| 20 | -3.68 | 0.94 | -7.09% | 8.66% | 68.7% |
| 40 | -2.43 | 0.86 | -4.93% | 6.43% | 51.0% |
| 60 | -1.86 | 0.76 | -4.06% | 5.48% | 43.5% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.21 | 0.15 | -0.11 | -0.05 | -0.15 | 0.19 | 0.18 | -0.12 | -0.05 | -0.05 | 0.07 | -0.00 | 0.14 | 0.06 | -0.09 | -0.08 | -0.06 | 0.28 | 0.06 | -0.19 |

## By year

Sharpe gross / net at the best-gross half-life (h=20), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.90 | 2.08 | -2.36 | 3.33 | -12.29 | 1.37 | -0.67 |
| 2013 | -0.05 | 0.35 | -7.09 | -0.16 | -18.63 | 0.34 | -3.74 |
| 2014 | 0.42 | 1.22 | -5.30 | 1.21 | -11.58 | 0.73 | -2.80 |
| 2015 | 0.02 | 1.10 | -3.92 | -0.03 | -9.08 | 0.94 | -2.09 |
| 2016 | 0.71 | 1.64 | -3.42 | 2.18 | -7.47 | 1.56 | -1.66 |
| 2017 | -0.03 | -0.52 | -7.20 | 0.61 | -11.88 | -0.56 | -4.02 |
| 2018 | 0.08 | 0.65 | -5.01 | 0.77 | -11.26 | 0.69 | -2.41 |
| 2019 | 0.11 | -0.40 | -4.38 | 0.18 | -10.58 | -0.30 | -2.43 |
| 2020 | -0.13 | 2.33 | -0.95 | -1.01 | -6.62 | 2.35 | 0.08 |
| 2021 | 0.05 | 0.36 | -3.37 | -0.01 | -7.89 | 0.21 | -1.87 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=20), gross Sharpe 0.94

- Top 1% of name-days: 50% of the gross P&L (15% of the absolute contributions); top 10 names: 13%.
- Returns clipped at ±30%: gross Sharpe 0.99 (return a year 1.78% against 1.82%).
- Against the market: long side 0.95% a year (Sharpe 0.74), short side 0.87% (Sharpe 0.81; positive = its names lagged the market); long share 52%. Raw: long 8.81%, short -6.99%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 22% | 0.39% | 0.39 | 0.34 |
| mid | 42% | 0.76% | 0.73 | 0.34 |
| high | 37% | 0.66% | 0.71 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| IFRX@2017-11-08 | IFRX | -0.101% | -5.6% | 20 |
| INHX@2004-06-04 |  | 0.101% | 5.6% | 40 |
| MARA@2014-07-28 | MARA | 0.093% | 5.1% | 251 |
| ALLK@2018-07-19 | ALLK | 0.058% | 3.2% | 610 |
| FUV@2017-09-21 | FUV | 0.046% | 2.6% | 232 |
| ENPH@2012-03-30 | ENPH | 0.043% | 2.4% | 989 |
| APA@2004-01-02 | APA | 0.040% | 2.2% | 2496 |
| FCEL@2004-01-02 | FCEL | 0.039% | 2.1% | 273 |
| WTW@2004-01-02 | WW | -0.038% | -2.1% | 2411 |
| MGNX@2013-10-10 | MGNX | -0.038% | -2.1% | 1742 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-06-05 | IFRX@2017-11-08 | IFRX | 0.01198 | -91.8% | -1.0994% | -6.1% | yes |
| 2012-01-09 | INHX@2004-06-04 | INHX | 0.00780 | 140.1% | 1.0926% | 6.0% |  |
| 2021-02-02 | AMC@2013-12-18 | AMC | 0.01111 | -41.2% | -0.4576% | -2.5% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00146 | 295.4% | 0.4320% | 2.4% |  |
| 2021-01-06 | MARA@2014-07-28 | MARA | 0.01739 | 24.8% | 0.4311% | 2.4% |  |
| 2021-03-02 | AMRS@2010-09-28 | AMRS | -0.01536 | 27.4% | -0.4208% | -2.3% |  |
| 2019-08-05 | ALLK@2018-07-19 | ALLK | 0.00314 | 110.5% | 0.3473% | 1.9% |  |
| 2020-03-04 | QPSA@2011-01-21 | MEET | 0.01435 | 23.1% | 0.3316% | 1.8% |  |
| 2020-12-02 | FCEL@2004-01-02 | FCEL | -0.01647 | -20.0% | 0.3293% | 1.8% |  |
| 2021-01-07 | MARA@2014-07-28 | MARA | 0.00984 | 31.8% | 0.3133% | 1.7% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.45

- Top 1% of name-days: 13% of the gross P&L (12% of the absolute contributions); top 10 names: -1%.
- Returns clipped at ±30%: gross Sharpe 0.46 (return a year 0.91% against 0.90%).
- Against the market: long side 0.50% a year (Sharpe 0.47), short side 0.40% (Sharpe 0.38; positive = its names lagged the market); long share 55%. Raw: long 8.37%, short -7.47%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 49% | 0.44% | 0.44 | 0.34 |
| mid | 35% | 0.32% | 0.32 | 0.34 |
| high | 16% | 0.14% | 0.15 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GES@2004-01-02 | GES | -0.036% | -3.9% | 2517 |
| ITCI@2014-01-31 | ITCI | 0.035% | 3.8% | 1595 |
| TGI@2004-01-02 | TGI | -0.031% | -3.4% | 2517 |
| CLW@2008-12-17 | CLW | -0.031% | -3.4% | 2517 |
| SNCR@2006-06-15 | SNCR | 0.029% | 3.3% | 1610 |
| APPN@2017-05-25 | APPN | -0.027% | -3.0% | 861 |
| WKHS@2016-01-07 | WKHS | 0.026% | 2.9% | 379 |
| ALGT@2006-12-08 | ALGT | 0.025% | 2.8% | 2517 |
| LL@2007-11-09 | LL | -0.025% | -2.8% | 2075 |
| PVAC@2016-12-28 | PVAC | 0.024% | 2.7% | 440 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00096 | 230.9% | -0.2223% | -2.5% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | 0.00107 | 193.5% | 0.2065% | 2.3% |  |
| 2021-01-27 | GME@2004-01-02 | GME | -0.00142 | 134.8% | -0.1916% | -2.1% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | 0.00106 | 170.8% | 0.1818% | 2.0% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | -0.00076 | 199.7% | -0.1508% | -1.7% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | 0.00087 | 172.2% | 0.1504% | 1.7% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | -0.00095 | 130.0% | -0.1236% | -1.4% |  |
| 2013-11-12 | VNDA@2006-04-12 | VNDA | -0.00121 | 95.9% | -0.1160% | -1.3% |  |
| 2020-04-06 | IMMU@2004-01-02 | IMMU | 0.00108 | 99.8% | 0.1081% | 1.2% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00063 | 171.6% | 0.1077% | 1.2% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.29 | 0.23 | 0.05 |

## Trials

Trials in this window, every evaluation counted: **72,550**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
