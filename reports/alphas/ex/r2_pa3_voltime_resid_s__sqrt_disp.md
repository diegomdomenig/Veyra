# r2_pa3_voltime_resid_s__sqrt_disp

__sqrt traded only after sessions of above-norm residual dispersion (PA83, as PA1 __disp); flat otherwise.

Family PX-A, catalogue idea PA3; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=2)** | **1.36** |
| Sharpe, gross, unsmoothed | 1.16 |
| Sharpe, gross, after momentum and reversal (h=2 / h0) | 1.15 / 0.91 |
| Sharpe, gross, returns clipped at ±30% (h=2 / h0) | 1.36 / 1.19 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 50% / 12% / 8% |
| rank IC (1 session ahead), mean | 0.0018 |
| IC information ratio, annualised | 0.80 |
| IC t-stat (Newey-West, 10 lags) | 1.46 |
| years with positive IC | 70% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0019 / 1.47 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.77 |
| best-net smoothing half-life (sessions) | 10 |
| Sharpe, gross, best-net half-life | 1.22 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.43 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.24 |
| Sharpe, net, traded one session later | 0.35 |
| Sharpe, net of the cost model ($100M) | -0.60 |
| annual return, net of 5 bps | 0.62% |
| daily turnover | 7.5% |
| cost-model cost a year | 2.44% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.80% / 0.95% |
| beta to the equal-weighted market | 0.02 |
| universe coverage | 49% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.89.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.36 | 1.25 |
| best-gross half-life | 2 | 2 |
| Sharpe, gross, unsmoothed | 1.16 | 1.10 |
| residual Sharpe after momentum and reversal | 1.15 | 1.12 |
| Sharpe, gross, returns clipped at ±30% | 1.36 | 1.25 |
| rank IC x 100 | 0.18 | 0.21 |
| IC t-stat | 1.46 | 1.60 |
| P&L t-stat, gross, unsmoothed | 2.77 | 2.97 |
| Sharpe, gross, best-net half-life | 1.22 | 1.17 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.43 | 0.51 |
| best-net half-life | 10 | 10 |
| style R² | 0.29 | 0.23 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=2) | 1.36 | **1.15** | -0.01 | 0.21 | 0.31 |
| unsmoothed (h0) | 1.16 | 0.91 | -0.01 | 0.21 | 0.29 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.33 | 0.31 | 0.01 | -0.11 | 0.06 | 0.15 | -0.13 | -0.43 | -0.01 | -0.18 | 0.08 | 0.16 | 0.13 | 0.04 | -0.05 | 0.29 | -0.19 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.74 | 1.16 | -1.09% | 2.69% | 21.3% |
| 2 | 0.24 | 1.36 | 0.33% | 1.41% | 11.2% |
| 5 | 0.39 | 1.30 | 0.54% | 1.10% | 8.7% |
| 10 | 0.43 | 1.22 | 0.62% | 0.94% | 7.5% |
| 20 | 0.34 | 0.96 | 0.54% | 0.75% | 6.0% |
| 40 | 0.28 | 0.75 | 0.50% | 0.59% | 4.7% |
| 60 | 0.27 | 0.68 | 0.52% | 0.54% | 4.3% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.18 | 0.18 | 0.19 | 0.15 | 0.15 | 0.13 | 0.12 | 0.18 | 0.18 | 0.15 | 0.14 | 0.11 | 0.04 | -0.02 | -0.01 | 0.00 | 0.01 | -0.07 | -0.05 | -0.11 |

## By year

Sharpe gross / net at the best-gross half-life (h=2), unsmoothed (h0) and at the best-net half-life (h=10).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.26 | 1.78 | 0.14 | 1.19 | -1.67 | 1.75 | 0.65 |
| 2013 | -0.03 | 0.95 | -0.92 | 0.31 | -3.21 | 0.83 | -0.47 |
| 2014 | 0.72 | 2.37 | 0.75 | 2.20 | -0.68 | 0.79 | -0.22 |
| 2015 | 0.20 | 1.50 | -0.23 | 1.50 | -1.90 | -0.05 | -1.18 |
| 2016 | 0.16 | 0.97 | -0.12 | 1.13 | -0.89 | 1.89 | 1.10 |
| 2017 | 0.01 | 0.08 | -2.07 | -0.04 | -4.10 | 1.77 | 0.42 |
| 2018 | 0.39 | 1.76 | -0.00 | 2.39 | -0.93 | 1.07 | -0.03 |
| 2019 | -0.30 | 0.13 | -1.63 | 0.11 | -3.58 | 0.86 | -0.25 |
| 2020 | 0.10 | 1.69 | 1.10 | 1.35 | 0.38 | 1.29 | 0.89 |
| 2021 | 0.53 | 3.56 | 2.66 | 2.94 | 1.39 | 3.83 | 3.11 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=2), gross Sharpe 1.36

- Top 1% of name-days: 50% of the gross P&L (12% of the absolute contributions); top 10 names: 8%.
- Returns clipped at ±30%: gross Sharpe 1.36 (return a year 1.82% against 1.88%).
- Against the market: long side 0.93% a year (Sharpe 1.26), short side 0.95% (Sharpe 1.30; positive = its names lagged the market); long share 49%. Raw: long 5.85%, short -3.97%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 34% | 0.64% | 0.93 | 0.19 |
| mid | 38% | 0.72% | 1.08 | 0.19 |
| high | 28% | 0.52% | 0.72 | 0.19 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | 0.028% | 1.5% | 1239 |
| NVAX@2004-01-02 | NVAX | 0.027% | 1.5% | 595 |
| LL@2007-11-09 | LL | 0.027% | 1.4% | 1211 |
| TGI@2004-01-02 | TGI | 0.025% | 1.3% | 1444 |
| PRTA@2012-12-21 | PRTA | -0.024% | -1.3% | 1155 |
| BZH@2004-01-02 | BZH | 0.022% | 1.2% | 1364 |
| VRX@2004-01-02 | BHC | -0.022% | -1.2% | 1442 |
| SEDG@2015-03-26 | SEDG | 0.022% | 1.2% | 809 |
| PTCT@2013-06-20 | PTCT | 0.022% | 1.2% | 1120 |
| CONN@2004-01-02 | CONN | 0.022% | 1.1% | 1154 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.00097 | 130.4% | 0.1263% | 0.7% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | 0.00077 | 146.0% | 0.1128% | 0.6% |  |
| 2020-03-19 | FLR@2004-01-02 | FLR | 0.00146 | 76.2% | 0.1109% | 0.6% |  |
| 2015-05-06 | GEVA@2011-11-04 | GEVA | -0.00096 | 112.2% | -0.1073% | -0.6% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | 0.00061 | 170.8% | 0.1048% | 0.6% |  |
| 2020-03-24 | PLAY@2014-10-10 | PLAY | 0.00163 | 57.1% | 0.0933% | 0.5% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00040 | 230.9% | -0.0930% | -0.5% |  |
| 2020-03-19 | PLAY@2014-10-10 | PLAY | 0.00121 | 76.6% | 0.0926% | 0.5% |  |
| 2019-06-06 | LJPC@2004-01-02 | LJPC | 0.00094 | 92.5% | 0.0869% | 0.5% |  |
| 2019-08-01 | TCB@2004-01-02 | TCF | -0.00091 | 92.6% | -0.0842% | -0.4% |  |

### Book at the unsmoothed (h=0), gross Sharpe 1.16

- Top 1% of name-days: 49% of the gross P&L (12% of the absolute contributions); top 10 names: 3%.
- Returns clipped at ±30%: gross Sharpe 1.19 (return a year 1.71% against 1.71%).
- Against the market: long side 0.77% a year (Sharpe 0.99), short side 0.95% (Sharpe 1.21; positive = its names lagged the market); long share 45%. Raw: long 5.33%, short -3.61%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 38% | 0.65% | 0.95 | 0.16 |
| mid | 35% | 0.60% | 0.88 | 0.16 |
| high | 28% | 0.47% | 0.65 | 0.16 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| SPWRA@2008-09-30 | SPWR | 0.027% | 1.6% | 1161 |
| CSTM@2013-05-23 | CSTM | 0.027% | 1.6% | 924 |
| PLCE@2004-01-02 | PLCE | -0.025% | -1.5% | 1226 |
| PRTA@2012-12-21 | PRTA | -0.025% | -1.5% | 990 |
| NVAX@2004-01-02 | NVAX | 0.025% | 1.5% | 537 |
| BZH@2004-01-02 | BZH | 0.024% | 1.4% | 1166 |
| TGI@2004-01-02 | TGI | 0.023% | 1.4% | 1217 |
| W@2014-10-02 | W | -0.023% | -1.4% | 803 |
| FD@2004-01-02 | M | -0.022% | -1.3% | 1197 |
| SEDG@2015-03-26 | SEDG | 0.020% | 1.2% | 673 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-02-25 | ITMN@2004-01-02 | ITMN | 0.00081 | 170.8% | 0.1376% | 0.8% |  |
| 2020-03-19 | PLAY@2014-10-10 | PLAY | 0.00143 | 76.6% | 0.1095% | 0.6% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | 0.00074 | 146.0% | 0.1084% | 0.6% |  |
| 2015-05-06 | GEVA@2011-11-04 | GEVA | -0.00090 | 112.2% | -0.1015% | -0.6% |  |
| 2020-03-19 | FLR@2004-01-02 | FLR | 0.00116 | 76.2% | 0.0880% | 0.5% |  |
| 2018-02-14 | FOSL@2004-01-02 | FOSL | -0.00097 | 87.7% | -0.0848% | -0.5% |  |
| 2019-08-01 | TCB@2004-01-02 | TCF | -0.00091 | 92.6% | -0.0842% | -0.5% |  |
| 2020-03-24 | PLAY@2014-10-10 | PLAY | 0.00137 | 57.1% | 0.0781% | 0.5% |  |
| 2017-08-10 | BW@2015-07-01 | BW | 0.00108 | -72.3% | -0.0779% | -0.5% |  |
| 2020-03-19 | ANK@2004-01-02 | ATNI | -0.00115 | 62.9% | -0.0725% | -0.4% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.20 | 0.00 | 0.33 |

## Trials

Trials in this window, every evaluation counted: **3,236**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
