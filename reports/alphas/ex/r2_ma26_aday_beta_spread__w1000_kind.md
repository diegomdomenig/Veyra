# r2_ma26_aday_beta_spread__w1000_kind

Announcement-day beta spread: on the eve of an A-day (FOMC statement, payrolls, CPI), the stock's market beta on past A-days minus its beta on the other sessions, shrunk to the SIC2 median, held over the A-day: each kind its own spread: beta on that kind's days (at least 20 in the 1,000-session window) minus beta on the other sessions, shrunk, on its eves.

Family MA, catalogue idea MA26; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.66** |
| Sharpe, gross, unsmoothed | 0.14 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.69 / 0.14 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.70 / 0.15 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -39% / 13% / 4% |
| rank IC (1 session ahead), mean | 0.0042 |
| IC information ratio, annualised | 1.69 |
| IC t-stat (Newey-West, 10 lags) | 2.08 |
| years with positive IC | 70% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0042 / 2.03 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.45 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.66 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.31 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.31 |
| Sharpe, net, traded one session later | 0.33 |
| Sharpe, net of the cost model ($100M) | -0.04 |
| annual return, net of 5 bps | 0.47% |
| daily turnover | 2.2% |
| cost-model cost a year | 0.82% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.75% / 0.25% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 12% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.81.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.66 | 0.39 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | 0.14 | 0.10 |
| residual Sharpe after momentum and reversal | 0.69 | 0.59 |
| Sharpe, gross, returns clipped at ±30% | 0.70 | 0.42 |
| rank IC x 100 | 0.42 | 0.35 |
| IC t-stat | 2.08 | 1.27 |
| P&L t-stat, gross, unsmoothed | 0.45 | 0.31 |
| Sharpe, gross, best-net half-life | 0.66 | 0.39 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.31 | 0.15 |
| best-net half-life | 60 | 60 |
| style R² | 0.19 | 0.43 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.66 | **0.69** | 0.06 | -0.04 | 0.05 |
| unsmoothed (h0) | 0.14 | 0.14 | 0.00 | -0.00 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.05 | -0.10 | -0.06 | -0.08 | 0.12 | -0.27 | 0.14 | 0.08 | 0.17 | 0.04 | -0.16 | -0.19 | -0.16 | -0.16 | -0.04 | 0.19 | 0.50 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -4.97 | 0.14 | -3.02% | 3.06% | 24.3% |
| 2 | -2.12 | 0.18 | -2.55% | 2.62% | 20.8% |
| 5 | -0.76 | 0.50 | -1.14% | 1.65% | 13.1% |
| 10 | 0.17 | 0.60 | 0.26% | 0.41% | 3.2% |
| 20 | 0.25 | 0.63 | 0.38% | 0.32% | 2.5% |
| 40 | 0.29 | 0.65 | 0.44% | 0.29% | 2.3% |
| 60 | 0.31 | 0.66 | 0.47% | 0.28% | 2.2% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.42 | 0.28 | 0.07 | 0.09 | -0.08 | 0.26 | 0.23 | 0.64 | 0.43 | 0.32 | 0.39 | 0.45 | 0.28 | 0.19 | 0.45 | -0.03 | 0.24 | 0.45 | 0.13 | 0.41 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.29 | 2.12 | 1.76 | -0.42 | -6.12 | 2.12 | 1.76 |
| 2013 | -0.23 | 0.58 | 0.16 | -0.29 | -5.63 | 0.58 | 0.16 |
| 2014 | -0.10 | 1.45 | 1.08 | -0.76 | -5.67 | 1.45 | 1.08 |
| 2015 | 0.11 | 1.14 | 0.80 | 0.17 | -5.35 | 1.14 | 0.80 |
| 2016 | -0.59 | -1.52 | -1.92 | -1.22 | -5.19 | -1.52 | -1.92 |
| 2017 | 1.17 | -1.16 | -1.64 | 0.95 | -4.33 | -1.16 | -1.64 |
| 2018 | 1.52 | 2.82 | 2.46 | 2.40 | -3.48 | 2.82 | 2.46 |
| 2019 | 0.83 | -0.10 | -0.43 | 0.65 | -5.39 | -0.10 | -0.43 |
| 2020 | 0.73 | 1.47 | 1.15 | 0.50 | -3.73 | 1.47 | 1.15 |
| 2021 | 0.52 | -0.50 | -0.79 | -0.64 | -5.36 | -0.50 | -0.79 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.66

- Top 1% of name-days: -39% of the gross P&L (13% of the absolute contributions); top 10 names: 4%.
- Returns clipped at ±30%: gross Sharpe 0.70 (return a year 1.04% against 1.01%).
- Against the market: long side 0.75% a year (Sharpe 0.83), short side 0.25% (Sharpe 0.27; positive = its names lagged the market); long share 75%. Raw: long 8.62%, short -7.61%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 81% | 0.81% | 0.67 | 0.35 |
| mid | 6% | 0.06% | 0.05 | 0.33 |
| high | 14% | 0.14% | 0.19 | 0.32 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| PLUG@2004-01-02 | PLUG | -0.070% | -7.0% | 440 |
| NVAX@2004-01-02 | NVAX | -0.050% | -4.9% | 974 |
| PTC@2004-01-02 | PAR | -0.048% | -4.8% | 441 |
| POOL@2004-01-02 | POOL | 0.043% | 4.3% | 2517 |
| SGMS@2004-01-02 | SGMS | 0.042% | 4.2% | 2517 |
| CRVL@2004-01-02 | CRVL | 0.040% | 4.0% | 2517 |
| WIX@2013-11-06 | WIX | 0.039% | 3.9% | 1342 |
| GME@2004-01-02 | GME | -0.039% | -3.9% | 2283 |
| MNK@2013-07-01 | MNK | 0.039% | 3.9% | 1025 |
| PCYC@2004-01-02 |  | 0.039% | 3.8% | 857 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-05-05 | PTLA@2013-05-22 | PTLA | 0.00126 | 130.0% | 0.1642% | 1.6% |  |
| 2015-05-06 | GEVA@2011-11-04 | GEVA | 0.00134 | 112.2% | 0.1499% | 1.5% |  |
| 2020-09-14 | NABI@2004-01-02 | VXRT | -0.00299 | 46.8% | -0.1400% | -1.4% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00082 | 171.6% | -0.1398% | -1.4% |  |
| 2021-02-03 | NABI@2004-01-02 | VXRT | -0.00215 | -57.8% | 0.1241% | 1.2% |  |
| 2021-01-07 | PLUG@2004-01-02 | PLUG | -0.00351 | 35.1% | -0.1232% | -1.2% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | 0.00063 | 193.5% | 0.1223% | 1.2% |  |
| 2021-06-02 | KOSS@2004-01-02 | KOSS | 0.00176 | 68.6% | 0.1205% | 1.2% |  |
| 2021-01-29 | NVAX@2004-01-02 | NVAX | -0.00183 | 64.9% | -0.1190% | -1.2% |  |
| 2021-08-12 | XONE@2013-02-07 | XONE | -0.00250 | 45.1% | -0.1131% | -1.1% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.14

- Top 1% of name-days: -252% of the gross P&L (12% of the absolute contributions); top 10 names: -1%.
- Returns clipped at ±30%: gross Sharpe 0.15 (return a year 0.07% against 0.07%).
- Against the market: long side 0.01% a year (Sharpe 0.03), short side 0.06% (Sharpe 0.19; positive = its names lagged the market); long share 14%. Raw: long 2.09%, short -2.02%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 293% | 0.21% | 0.70 | 0.04 |
| mid | -180% | -0.13% | -0.41 | 0.04 |
| high | -13% | -0.01% | -0.04 | 0.04 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| LRN@2007-12-13 | LRN | 0.013% | 18.0% | 310 |
| SNCR@2006-06-15 | SNCR | -0.012% | -17.4% | 199 |
| Z@2011-07-20 | Z | -0.012% | -17.3% | 255 |
| BLUE@2013-06-19 | BLUE | -0.012% | -17.0% | 195 |
| IIVI@2004-01-02 | IIVI | 0.011% | 16.0% | 310 |
| SGMS@2004-01-02 | SGMS | 0.011% | 15.9% | 310 |
| SSRI@2004-01-02 | SSRM | 0.011% | 14.9% | 293 |
| AVII@2004-01-02 | SRPT | -0.011% | -14.7% | 286 |
| AG@2010-12-15 | AG | 0.010% | 14.2% | 238 |
| NCR@2004-01-02 | NCR | -0.010% | -13.8% | 310 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-11-05 | DCPH@2017-09-28 | DCPH | -0.00110 | -75.5% | 0.0833% | 11.7% |  |
| 2017-08-04 | EFII@2004-01-02 | EFII | 0.00178 | -45.3% | -0.0805% | -11.3% |  |
| 2013-12-06 | IOC@2004-09-08 | IOC | -0.00164 | -37.4% | 0.0614% | 8.6% |  |
| 2021-11-05 | BLUE@2013-06-19 | BLUE | 0.00124 | -47.8% | -0.0595% | -8.3% |  |
| 2012-01-25 | ILMN@2004-01-02 | ILMN | 0.00128 | 46.3% | 0.0592% | 8.3% |  |
| 2018-02-14 | FOSL@2004-01-02 | FOSL | -0.00067 | 87.7% | -0.0587% | -8.2% |  |
| 2021-11-03 | IRTC@2016-10-20 | IRTC | -0.00099 | 59.0% | -0.0583% | -8.2% |  |
| 2021-01-08 | AVII@2004-01-02 | SRPT | 0.00109 | -51.3% | -0.0559% | -7.8% |  |
| 2014-11-07 | SLXP@2004-01-02 | SLXP | 0.00163 | -34.0% | -0.0554% | -7.8% |  |
| 2021-07-02 | ALEC@2019-02-07 | ALEC | -0.00088 | 57.1% | -0.0504% | -7.1% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.52 | 0.56 | 0.35 |

## Trials

Trials in this window, every evaluation counted: **63,919**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
