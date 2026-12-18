# r2_pa3_voltime_resid_s__sqrt_disp

__sqrt traded only after sessions of above-norm residual dispersion (PA83, as PA1 __disp); flat otherwise.

Family PX-A, catalogue idea PA3; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=2)** | **1.46** |
| Sharpe, gross, unsmoothed | 1.27 |
| Sharpe, gross, after momentum and reversal (h=2 / h0) | 1.25 / 1.02 |
| Sharpe, gross, returns clipped at ±30% (h=2 / h0) | 1.47 / 1.31 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 51% / 12% / 7% |
| rank IC (1 session ahead), mean | 0.0023 |
| IC information ratio, annualised | 1.02 |
| IC t-stat (Newey-West, 10 lags) | 1.81 |
| years with positive IC | 70% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0023 / 1.82 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.83 |
| best-net smoothing half-life (sessions) | 5 |
| Sharpe, gross, best-net half-life | 1.33 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.43 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.38 |
| Sharpe, net, traded one session later | 0.29 |
| Sharpe, net of the cost model ($100M) | -0.84 |
| annual return, net of 5 bps | 0.61% |
| daily turnover | 8.7% |
| cost-model cost a year | 2.91% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.90% / 0.97% |
| beta to the equal-weighted market | 0.02 |
| universe coverage | 49% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.81.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.46 | 1.42 |
| best-gross half-life | 2 | 2 |
| Sharpe, gross, unsmoothed | 1.27 | 1.31 |
| residual Sharpe after momentum and reversal | 1.25 | 1.31 |
| Sharpe, gross, returns clipped at ±30% | 1.47 | 1.42 |
| rank IC x 100 | 0.23 | 0.27 |
| IC t-stat | 1.81 | 2.08 |
| P&L t-stat, gross, unsmoothed | 2.83 | 3.11 |
| Sharpe, gross, best-net half-life | 1.33 | 1.16 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.43 | 0.50 |
| best-net half-life | 5 | 10 |
| style R² | 0.30 | 0.23 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=2) | 1.46 | **1.25** | -0.02 | 0.21 | 0.32 |
| unsmoothed (h0) | 1.27 | 1.02 | -0.01 | 0.25 | 0.36 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.33 | 0.31 | 0.00 | -0.10 | 0.06 | 0.18 | -0.06 | -0.45 | 0.04 | -0.18 | 0.06 | 0.16 | 0.11 | 0.14 | -0.01 | 0.30 | -0.26 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.54 | 1.27 | -0.83% | 2.68% | 21.2% |
| 2 | 0.38 | 1.46 | 0.54% | 1.40% | 11.1% |
| 5 | 0.43 | 1.33 | 0.61% | 1.09% | 8.7% |
| 10 | 0.43 | 1.21 | 0.62% | 0.94% | 7.4% |
| 20 | 0.32 | 0.94 | 0.50% | 0.75% | 5.9% |
| 40 | 0.28 | 0.75 | 0.50% | 0.59% | 4.7% |
| 60 | 0.29 | 0.69 | 0.56% | 0.54% | 4.3% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.23 | 0.21 | 0.21 | 0.15 | 0.15 | 0.12 | 0.11 | 0.13 | 0.14 | 0.13 | 0.14 | 0.12 | 0.04 | -0.03 | -0.03 | -0.02 | 0.01 | -0.06 | -0.04 | -0.11 |

## By year

Sharpe gross / net at the best-gross half-life (h=2), unsmoothed (h0) and at the best-net half-life (h=5).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.08 | 2.47 | 0.64 | 1.94 | -1.02 | 2.60 | 1.25 |
| 2013 | -0.03 | 1.17 | -0.79 | 0.59 | -3.13 | 0.81 | -0.72 |
| 2014 | 0.61 | 1.87 | 0.24 | 1.81 | -1.07 | 1.23 | -0.05 |
| 2015 | 0.24 | 1.62 | -0.14 | 1.51 | -2.02 | 0.97 | -0.37 |
| 2016 | 0.28 | 1.29 | 0.06 | 1.69 | -0.57 | 1.58 | 0.63 |
| 2017 | 0.04 | 0.28 | -1.83 | 0.10 | -4.00 | 0.41 | -1.13 |
| 2018 | 0.47 | 1.75 | 0.04 | 2.66 | -0.48 | 1.42 | 0.04 |
| 2019 | -0.26 | 0.23 | -1.49 | 0.06 | -3.60 | 0.70 | -0.59 |
| 2020 | 0.14 | 1.88 | 1.33 | 1.58 | 0.70 | 1.49 | 1.03 |
| 2021 | 0.74 | 4.10 | 3.26 | 3.25 | 1.61 | 4.04 | 3.33 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=2), gross Sharpe 1.46

- Top 1% of name-days: 51% of the gross P&L (12% of the absolute contributions); top 10 names: 7%.
- Returns clipped at ±30%: gross Sharpe 1.47 (return a year 2.00% against 2.07%).
- Against the market: long side 0.99% a year (Sharpe 1.33), short side 1.08% (Sharpe 1.42; positive = its names lagged the market); long share 48%. Raw: long 5.98%, short -3.91%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 31% | 0.65% | 0.82 | 0.19 |
| mid | 35% | 0.73% | 1.09 | 0.19 |
| high | 34% | 0.70% | 1.04 | 0.19 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| TGI@2004-01-02 | TGI | 0.029% | 1.4% | 1439 |
| GME@2004-01-02 | GME | 0.028% | 1.4% | 1234 |
| LL@2007-11-09 | LL | 0.025% | 1.2% | 1203 |
| SPWRA@2008-09-30 | SPWR | 0.024% | 1.2% | 1362 |
| PTCT@2013-06-20 | PTCT | 0.023% | 1.1% | 1120 |
| PRTA@2012-12-21 | PRTA | -0.022% | -1.0% | 1134 |
| NVAX@2004-01-02 | NVAX | 0.022% | 1.0% | 599 |
| SEDG@2015-03-26 | SEDG | 0.021% | 1.0% | 807 |
| INSY@2013-05-02 | INSY | -0.020% | -1.0% | 711 |
| MAXR@2017-10-10 | MAXR | 0.019% | 0.9% | 463 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.00096 | 130.4% | 0.1257% | 0.6% |  |
| 2015-05-06 | GEVA@2011-11-04 | GEVA | -0.00094 | 112.2% | -0.1054% | -0.5% |  |
| 2020-03-19 | GES@2004-01-02 | GES | 0.00083 | 124.5% | 0.1031% | 0.5% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | 0.00058 | 168.1% | 0.0977% | 0.5% |  |
| 2020-03-19 | FLR@2004-01-02 | FLR | 0.00123 | 76.2% | 0.0937% | 0.5% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | 0.00055 | 170.8% | 0.0934% | 0.5% |  |
| 2013-11-12 | VNDA@2006-04-12 | VNDA | 0.00097 | 95.9% | 0.0933% | 0.5% |  |
| 2019-06-06 | LJPC@2004-01-02 | LJPC | 0.00101 | 92.5% | 0.0930% | 0.4% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00039 | 230.9% | -0.0891% | -0.4% |  |
| 2019-08-01 | TCB@2004-01-02 | TCF | -0.00091 | 92.6% | -0.0845% | -0.4% |  |

### Book at the unsmoothed (h=0), gross Sharpe 1.27

- Top 1% of name-days: 52% of the gross P&L (12% of the absolute contributions); top 10 names: 4%.
- Returns clipped at ±30%: gross Sharpe 1.31 (return a year 1.95% against 1.97%).
- Against the market: long side 0.93% a year (Sharpe 1.15), short side 1.05% (Sharpe 1.29; positive = its names lagged the market); long share 47%. Raw: long 5.43%, short -3.46%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 29% | 0.57% | 0.72 | 0.16 |
| mid | 38% | 0.76% | 1.13 | 0.16 |
| high | 33% | 0.64% | 0.91 | 0.16 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| SPWRA@2008-09-30 | SPWR | 0.028% | 1.4% | 1165 |
| TGI@2004-01-02 | TGI | 0.025% | 1.3% | 1212 |
| PLCE@2004-01-02 | PLCE | -0.025% | -1.3% | 1233 |
| FD@2004-01-02 | M | -0.023% | -1.2% | 1201 |
| PRTA@2012-12-21 | PRTA | -0.021% | -1.1% | 984 |
| NVAX@2004-01-02 | NVAX | 0.021% | 1.1% | 543 |
| CSTM@2013-05-23 | CSTM | 0.020% | 1.0% | 934 |
| ACAD@2004-05-27 | ACAD | 0.020% | 1.0% | 1160 |
| LL@2007-11-09 | LL | 0.020% | 1.0% | 1022 |
| BCEI@2011-12-15 | BCEI | 0.019% | 1.0% | 784 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-02-25 | ITMN@2004-01-02 | ITMN | 0.00075 | 170.8% | 0.1274% | 0.6% |  |
| 2020-03-19 | GES@2004-01-02 | GES | 0.00081 | 124.5% | 0.1003% | 0.5% |  |
| 2015-05-06 | GEVA@2011-11-04 | GEVA | -0.00088 | 112.2% | -0.0989% | -0.5% |  |
| 2018-02-14 | FOSL@2004-01-02 | FOSL | -0.00106 | 87.7% | -0.0926% | -0.5% |  |
| 2013-11-12 | VNDA@2006-04-12 | VNDA | 0.00093 | 95.9% | 0.0888% | 0.5% |  |
| 2019-08-01 | TCB@2004-01-02 | TCF | -0.00091 | 92.6% | -0.0845% | -0.4% |  |
| 2020-03-19 | FLR@2004-01-02 | FLR | 0.00110 | 76.2% | 0.0838% | 0.4% |  |
| 2017-08-10 | BW@2015-07-01 | BW | 0.00114 | -72.3% | -0.0824% | -0.4% |  |
| 2019-11-07 | PRTY@2015-04-16 | PRTY | 0.00117 | -67.2% | -0.0786% | -0.4% |  |
| 2020-03-19 | ANK@2004-01-02 | ATNI | -0.00124 | 62.9% | -0.0779% | -0.4% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.14 | 0.05 | 0.49 |

## Trials

Trials in this window, every evaluation counted: **10,852**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
