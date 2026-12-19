# r2_sh79_flow_in_constrained_names__in_ci10

SH79: abnormal short flow says more where shorting is costly; raw = -M_w(a) * (xr(CI) + 1), a = Z_63(q*) the abnormal FINRA short ratio (SH12; files through t-1), CI = SH77's constraint index known at t (weight 0.5 in the least to 1.5 in the most constrained stock); w = 10 unless stated; -M_10(a) inside CI's top tenth only (gated; SH77: CI's information sits in its top decile).

Family SH, catalogue idea SH79; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.13** |
| Sharpe, gross, unsmoothed | -0.10 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.13 / -0.11 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.20 / 0.03 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -364% / 29% / -117% |
| rank IC (1 session ahead), mean | 0.0002 |
| IC information ratio, annualised | 0.14 |
| IC t-stat (Newey-West, 10 lags) | 0.40 |
| years with positive IC | 60% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0007 / 0.51 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.30 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.13 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.12 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.12 |
| Sharpe, net, traded one session later | -0.12 |
| Sharpe, net of the cost model ($100M) | -0.78 |
| annual return, net of 5 bps | -0.48% |
| daily turnover | 5.8% |
| cost-model cost a year | 3.27% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -0.09% / 0.60% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.84.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.13 | 0.20 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | -0.10 | -0.00 |
| residual Sharpe after momentum and reversal | 0.13 | 0.27 |
| Sharpe, gross, returns clipped at ±30% | 0.20 | 0.36 |
| rank IC x 100 | 0.02 | 0.11 |
| IC t-stat | 0.40 | 1.80 |
| P&L t-stat, gross, unsmoothed | -0.30 | -0.01 |
| Sharpe, gross, best-net half-life | 0.13 | 0.20 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.12 | 0.03 |
| best-net half-life | 60 | 60 |
| style R² | 0.09 | 0.36 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.13 | **0.13** | -0.01 | -0.00 | 0.00 |
| unsmoothed (h0) | -0.10 | -0.11 | -0.03 | 0.03 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.03 | -0.07 | -0.18 | 0.01 | 0.03 | -0.24 | -0.03 | -0.02 | -0.07 | 0.14 | 0.04 | 0.04 | 0.12 | 0.02 | -0.05 | 0.09 | -0.17 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.97 | -0.10 | -4.41% | 3.71% | 29.4% |
| 2 | -0.66 | -0.08 | -2.91% | 2.33% | 18.5% |
| 5 | -0.48 | -0.01 | -2.04% | 1.75% | 13.9% |
| 10 | -0.33 | 0.06 | -1.36% | 1.35% | 10.7% |
| 20 | -0.23 | 0.09 | -0.92% | 1.02% | 8.1% |
| 40 | -0.17 | 0.10 | -0.67% | 0.81% | 6.4% |
| 60 | -0.12 | 0.13 | -0.48% | 0.73% | 5.8% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.02 | 0.04 | 0.04 | 0.01 | 0.06 | 0.01 | 0.06 | 0.09 | 0.13 | 0.12 | 0.09 | 0.09 | 0.12 | 0.14 | 0.14 | 0.18 | 0.19 | 0.20 | 0.17 | 0.09 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.02 | 1.32 | 1.04 | 2.22 | 1.20 | 1.32 | 1.04 |
| 2013 | 0.01 | -0.35 | -0.65 | -0.13 | -1.38 | -0.35 | -0.65 |
| 2014 | 0.44 | 1.26 | 0.97 | 1.17 | 0.05 | 1.26 | 0.97 |
| 2015 | 0.06 | -1.73 | -2.02 | -0.25 | -1.15 | -1.73 | -2.02 |
| 2016 | 0.16 | 1.43 | 1.13 | 0.62 | -0.41 | 1.43 | 1.13 |
| 2017 | -0.16 | -0.07 | -0.36 | -1.95 | -2.95 | -0.07 | -0.36 |
| 2018 | -0.22 | 1.21 | 0.95 | 0.65 | -0.15 | 1.21 | 0.95 |
| 2019 | -0.03 | -1.23 | -1.50 | -1.51 | -2.28 | -1.23 | -1.50 |
| 2020 | -0.14 | -1.51 | -1.71 | -0.36 | -1.01 | -1.51 | -1.71 |
| 2021 | 0.07 | 1.34 | 1.14 | -0.81 | -1.47 | 1.34 | 1.14 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.13

- Top 1% of name-days: -364% of the gross P&L (29% of the absolute contributions); top 10 names: -117%.
- Returns clipped at ±30%: gross Sharpe 0.20 (return a year 0.72% against 0.50%).
- Against the market: long side -0.09% a year (Sharpe -0.02), short side 0.60% (Sharpe 0.11; positive = its names lagged the market); long share -19%. Raw: long 7.75%, short -7.26%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 163% | 0.81% | 0.36 | 0.30 |
| mid | 7% | 0.03% | 0.01 | 0.40 |
| high | -69% | -0.34% | -0.15 | 0.29 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| TSLA@2010-06-29 | TSLA | -0.439% | -88.6% | 2517 |
| GPRO@2014-06-26 | GPRO | 0.224% | 45.1% | 1215 |
| AVII@2004-01-02 | SRPT | -0.222% | -44.9% | 2328 |
| CODX@2017-07-12 | CODX | 0.200% | 40.3% | 442 |
| OPK@2007-06-13 | OPK | -0.177% | -35.8% | 1295 |
| TNDM@2013-11-14 | TNDM | -0.171% | -34.4% | 903 |
| AXSM@2015-11-19 | AXSM | -0.161% | -32.5% | 695 |
| CPE@2004-01-02 | CPE | 0.154% | 31.0% | 1426 |
| ITCI@2014-01-31 | ITCI | 0.143% | 28.8% | 1595 |
| IPOA@2017-09-29 | SPCE | -0.129% | -26.1% | 545 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00834 | 171.6% | -1.4315% | -28.9% |  |
| 2018-09-18 | VKTX@2015-04-29 | VKTX | 0.01520 | 87.3% | 1.3271% | 26.8% |  |
| 2015-09-16 | ITCI@2014-01-31 | ITCI | 0.01524 | 86.9% | 1.3238% | 26.7% |  |
| 2013-03-28 | ZONA@2004-01-02 | RPRX | 0.01507 | 76.3% | 1.1502% | 23.2% |  |
| 2017-11-06 | TACX@2004-01-27 | HMNY | -0.02196 | 47.2% | -1.0355% | -20.9% |  |
| 2020-04-16 | CODX@2017-07-12 | CODX | 0.02089 | 43.7% | 0.9127% | 18.4% |  |
| 2019-08-05 | ALLK@2018-07-19 | ALLK | -0.00818 | 110.5% | -0.9041% | -18.3% |  |
| 2013-06-04 | ET@2012-03-22 | ET | -0.01667 | 52.4% | -0.8744% | -17.7% |  |
| 2012-05-04 | BODY@2010-10-15 | BODY | -0.01793 | -48.6% | 0.8705% | 17.6% |  |
| 2021-04-22 | OCGN@2019-09-30 | OCGN | 0.01930 | 42.9% | 0.8282% | 16.7% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.10

- Top 1% of name-days: 294% of the gross P&L (12% of the absolute contributions); top 10 names: -7%.
- Returns clipped at ±30%: gross Sharpe 0.03 (return a year 0.13% against -0.45%).
- Against the market: long side 0.05% a year (Sharpe 0.01), short side -0.53% (Sharpe -0.09; positive = its names lagged the market); long share -11%. Raw: long 7.93%, short -8.38%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 185% | -0.83% | -0.30 | 0.29 |
| mid | -163% | 0.73% | 0.24 | 0.41 |
| high | 78% | -0.35% | -0.14 | 0.30 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| OSTK@2004-01-02 | OSTK | 0.226% | -50.4% | 1221 |
| FLXN@2014-02-12 |  | -0.196% | 43.7% | 780 |
| MARA@2014-07-28 | MARA | 0.196% | -43.6% | 242 |
| CLVS@2011-11-16 | CLVS | 0.188% | -41.9% | 898 |
| ITCI@2014-01-31 | ITCI | -0.185% | 41.2% | 397 |
| AVII@2004-01-02 | SRPT | -0.184% | 41.0% | 1621 |
| ESPR@2013-06-26 | ESPR | -0.184% | 41.0% | 1227 |
| ICPT@2012-10-11 | ICPT | 0.180% | -40.1% | 1398 |
| TSLA@2010-06-29 | TSLA | -0.167% | 37.2% | 1729 |
| GME@2004-01-02 | GME | 0.159% | -35.4% | 1898 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00932 | 193.5% | -1.8031% | 40.2% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00694 | 171.6% | -1.1908% | 26.5% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | -0.00899 | 130.0% | -1.1687% | 26.1% |  |
| 2016-08-08 | MFRM@2011-11-18 | MFRM | 0.00908 | 114.4% | 1.0386% | -23.2% |  |
| 2018-09-18 | VKTX@2015-04-29 | VKTX | 0.01146 | 87.3% | 1.0002% | -22.3% |  |
| 2012-06-22 | HNR@2004-01-02 | HNR | 0.00989 | 86.9% | 0.8591% | -19.2% |  |
| 2021-01-27 | CVM@2004-01-02 | CVM | 0.01152 | 72.5% | 0.8354% | -18.6% |  |
| 2019-11-07 | PRTY@2015-04-16 | PRTY | 0.01225 | -67.2% | -0.8230% | 18.3% |  |
| 2012-12-05 | MMR@2004-01-02 | MMR | 0.00916 | 87.0% | 0.7965% | -17.8% |  |
| 2014-10-06 | SOLR@2008-07-24 | GTAT | -0.00803 | -92.8% | 0.7450% | -16.6% | yes |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.13 | 0.05 | 0.11 |

## Trials

Trials in this window, every evaluation counted: **81,979**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
