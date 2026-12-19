# r2_pa57_ll_big_small_ind__z_mkt

PA57 (ON-t), market + style, with the z transform (the size of the leaders' move sizes the bet across industries).

Family PX-A, catalogue idea PA57; neutralisation: market+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.28** |
| Sharpe, gross, unsmoothed | 0.24 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.22 / 0.34 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.34 / 0.27 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 2% / 17% / -39% |
| rank IC (1 session ahead), mean | 0.0004 |
| IC information ratio, annualised | 0.12 |
| IC t-stat (Newey-West, 10 lags) | 0.37 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0004 / 0.37 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.78 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.28 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.57 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.57 |
| Sharpe, net, traded one session later | -0.68 |
| Sharpe, net of the cost model ($100M) | -2.71 |
| annual return, net of 5 bps | -1.33% |
| daily turnover | 13.8% |
| cost-model cost a year | 6.79% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.91% / -0.25% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 57% |

## Two neutralisations

Headline: **market+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: market. Correlation of their daily gross P&L: 0.93.

| metric | **market+style** (headline) | market |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.28 | 0.31 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | 0.24 | 0.27 |
| residual Sharpe after momentum and reversal | 0.22 | 0.35 |
| Sharpe, gross, returns clipped at ±30% | 0.34 | 0.34 |
| rank IC x 100 | 0.04 | 0.09 |
| IC t-stat | 0.37 | 0.71 |
| P&L t-stat, gross, unsmoothed | 0.78 | 0.94 |
| Sharpe, gross, best-net half-life | 0.28 | 0.31 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.57 | -0.49 |
| best-net half-life | 60 | 60 |
| style R² | 0.10 | 0.10 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (market+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.28 | **0.22** | 0.12 | -0.04 | 0.09 |
| unsmoothed (h0) | 0.24 | 0.34 | -0.05 | -0.04 | 0.02 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.07 | -0.07 | 0.11 | 0.02 | -0.02 | -0.00 | 0.24 | 0.08 | 0.13 | 0.10 | -0.16 | -0.13 | -0.12 | -0.09 | 0.14 | 0.10 | -0.54 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -5.74 | 0.24 | -15.45% | 15.83% | 125.7% |
| 2 | -3.61 | -0.03 | -9.38% | 9.04% | 71.7% |
| 5 | -2.44 | -0.04 | -6.32% | 5.96% | 47.3% |
| 10 | -1.75 | 0.00 | -4.47% | 4.22% | 33.5% |
| 20 | -1.23 | 0.07 | -3.05% | 2.97% | 23.6% |
| 40 | -0.81 | 0.18 | -1.91% | 2.10% | 16.6% |
| 60 | -0.57 | 0.28 | -1.33% | 1.74% | 13.8% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.04 | -0.08 | 0.03 | 0.10 | -0.11 | -0.06 | -0.03 | 0.05 | 0.02 | 0.11 | 0.16 | -0.05 | -0.20 | 0.17 | 0.06 | 0.05 | -0.13 | -0.12 | -0.02 | -0.26 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.20 | 1.86 | 0.65 | -0.47 | -8.76 | 1.86 | 0.65 |
| 2013 | -0.33 | -0.03 | -1.31 | -1.67 | -13.86 | -0.03 | -1.31 |
| 2014 | 0.28 | 0.13 | -0.61 | 0.56 | -7.97 | 0.13 | -0.61 |
| 2015 | 0.03 | -0.62 | -1.65 | -0.05 | -7.32 | -0.62 | -1.65 |
| 2016 | -0.36 | 0.43 | -0.54 | -1.67 | -8.04 | 0.43 | -0.54 |
| 2017 | -0.17 | 0.51 | -0.38 | -0.52 | -8.88 | 0.51 | -0.38 |
| 2018 | -0.22 | -0.23 | -1.12 | -1.08 | -8.56 | -0.23 | -1.12 |
| 2019 | 0.33 | 0.33 | -0.43 | 1.16 | -5.88 | 0.33 | -0.43 |
| 2020 | 0.68 | 0.33 | -0.16 | 1.69 | -1.08 | 0.33 | -0.16 |
| 2021 | 0.36 | 0.12 | -0.82 | 1.60 | -5.17 | 0.12 | -0.82 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.28

- Top 1% of name-days: 2% of the gross P&L (17% of the absolute contributions); top 10 names: -39%.
- Returns clipped at ±30%: gross Sharpe 0.34 (return a year 0.77% against 0.66%).
- Against the market: long side 0.91% a year (Sharpe 0.53), short side -0.25% (Sharpe -0.15; positive = its names lagged the market); long share 139%. Raw: long 8.78%, short -8.11%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 95% | 0.63% | 0.47 | 0.41 |
| mid | -54% | -0.36% | -0.25 | 0.42 |
| high | 59% | 0.39% | 0.43 | 0.17 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| PBYI@2012-10-19 | PBYI | -0.138% | -20.7% | 1714 |
| FD@2004-01-02 | M | -0.130% | -19.6% | 1742 |
| CCw@2015-06-19 | CC | -0.096% | -14.5% | 665 |
| AAOI@2013-09-26 | AAOI | 0.092% | 13.8% | 1351 |
| AAVL@2014-07-31 | ADVM | 0.076% | 11.5% | 396 |
| UTHR@2004-01-02 | UTHR | 0.070% | 10.6% | 2075 |
| XON@2013-08-08 |  | -0.066% | -10.0% | 885 |
| STRA@2004-01-02 | STRA | -0.066% | -10.0% | 988 |
| WAL@2005-06-30 | WAL | -0.062% | -9.4% | 2155 |
| EXAS@2004-01-02 | EXAS | 0.060% | 9.1% | 1324 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00508 | 295.4% | -1.5013% | -22.7% |  |
| 2016-07-08 | JUNO@2014-12-19 | JUNO | -0.01864 | -31.9% | 0.5940% | 9.0% |  |
| 2012-01-13 | TSLA@2010-06-29 | TSLA | -0.02252 | -19.3% | 0.4353% | 6.6% |  |
| 2021-11-18 | FD@2004-01-02 | M | -0.01969 | 21.2% | -0.4168% | -6.3% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | 0.00243 | 170.8% | 0.4150% | 6.3% |  |
| 2013-10-25 | DECK@2004-01-02 | DECK | 0.01975 | 20.5% | 0.4041% | 6.1% |  |
| 2021-10-18 | FD@2004-01-02 | M | -0.02121 | 17.5% | -0.3714% | -5.6% |  |
| 2012-01-17 | TSLA@2010-06-29 | TSLA | -0.02207 | 16.7% | -0.3690% | -5.6% |  |
| 2021-08-19 | FD@2004-01-02 | M | -0.01844 | 19.6% | -0.3613% | -5.5% |  |
| 2018-07-17 | APPY@2007-08-28 | RIOT | -0.00906 | 37.6% | -0.3412% | -5.2% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.24

- Top 1% of name-days: 96% of the gross P&L (14% of the absolute contributions); top 10 names: 31%.
- Returns clipped at ±30%: gross Sharpe 0.27 (return a year 0.70% against 0.64%).
- Against the market: long side 0.56% a year (Sharpe 0.27), short side 0.08% (Sharpe 0.04; positive = its names lagged the market); long share 88%. Raw: long 8.44%, short -7.80%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 75% | 0.48% | 0.28 | 0.48 |
| mid | -15% | -0.09% | -0.06 | 0.43 |
| high | 40% | 0.25% | 0.41 | 0.09 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ERI@2014-09-22 | CZR | 0.062% | 9.7% | 683 |
| ITCI@2014-01-31 | ITCI | 0.051% | 8.0% | 1347 |
| RRGB@2004-01-02 | RRGB | 0.049% | 7.6% | 2517 |
| NTGR@2004-01-02 | NTGR | 0.046% | 7.1% | 2517 |
| NVRO@2014-11-06 | NVRO | -0.044% | -6.9% | 1425 |
| RDUS@2014-06-06 | RDUS | -0.043% | -6.7% | 1487 |
| HRTX@2014-01-23 | HRTX | -0.042% | -6.5% | 1489 |
| HGVw@2016-12-14 | HGV | 0.041% | 6.5% | 900 |
| FOLD@2007-05-31 | FOLD | 0.040% | 6.3% | 1652 |
| GES@2004-01-02 | GES | 0.039% | 6.1% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-12-23 | ITCI@2014-01-31 | ITCI | 0.00222 | 193.5% | 0.4304% | 6.7% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00121 | 295.4% | -0.3578% | -5.6% |  |
| 2021-10-08 | CCXI@2012-02-08 | CCXI | -0.00277 | 96.0% | -0.2656% | -4.2% |  |
| 2015-12-10 | BLT@2004-01-02 | BLT | -0.00282 | 84.2% | -0.2377% | -3.7% |  |
| 2018-10-30 | ESIO@2004-01-02 | ESIO | 0.00254 | 91.1% | 0.2317% | 3.6% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | -0.00177 | 130.4% | -0.2313% | -3.6% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | 0.00157 | 146.0% | 0.2289% | 3.6% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | -0.00135 | 168.1% | -0.2268% | -3.5% |  |
| 2013-07-15 | LEAP@2005-06-29 | LEAP | -0.00197 | 112.4% | -0.2217% | -3.5% |  |
| 2012-06-22 | HNR@2004-01-02 | HNR | -0.00235 | 86.9% | -0.2043% | -3.2% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.18 | -0.13 | 0.14 |

## Trials

Trials in this window, every evaluation counted: **86,018**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
