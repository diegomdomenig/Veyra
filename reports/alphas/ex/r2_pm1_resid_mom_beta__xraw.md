# r2_pm1_resid_mom_beta__xraw

Main with raw 12-1 momentum T-stat regressed out each day.

Family PM, catalogue idea PM1; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.55** |
| Sharpe, gross, unsmoothed | 0.46 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.43 / 0.29 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.55 / 0.44 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -48% / 14% / 14% |
| rank IC (1 session ahead), mean | 0.0054 |
| IC information ratio, annualised | 1.26 |
| IC t-stat (Newey-West, 10 lags) | 4.13 |
| years with positive IC | 90% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0054 / 4.13 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.49 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.55 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.36 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.36 |
| Sharpe, net, traded one session later | 0.37 |
| Sharpe, net of the cost model ($100M) | 0.21 |
| annual return, net of 5 bps | 1.08% |
| daily turnover | 2.3% |
| cost-model cost a year | 0.74% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.77% / 0.86% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.82.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.55 | 0.04 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | 0.46 | -0.00 |
| residual Sharpe after momentum and reversal | 0.43 | -0.08 |
| Sharpe, gross, returns clipped at ±30% | 0.55 | 0.02 |
| rank IC x 100 | 0.54 | 0.38 |
| IC t-stat | 4.13 | 2.26 |
| P&L t-stat, gross, unsmoothed | 1.49 | -0.00 |
| Sharpe, gross, best-net half-life | 0.55 | 0.04 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.36 | -0.09 |
| best-net half-life | 60 | 60 |
| style R² | 0.67 | 0.65 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.55 | **0.43** | 0.52 | -0.01 | 0.65 |
| unsmoothed (h0) | 0.46 | 0.29 | 0.57 | -0.01 | 0.69 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.01 | -0.10 | 0.13 | -0.03 | 0.02 | 0.01 | 0.78 | 0.02 | 0.42 | 0.04 | -0.26 | -0.37 | -0.27 | -0.21 | 0.28 | 0.67 | 0.20 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.04 | 0.46 | -0.11% | 1.29% | 10.3% |
| 2 | 0.16 | 0.44 | 0.50% | 0.62% | 4.9% |
| 5 | 0.23 | 0.46 | 0.70% | 0.46% | 3.6% |
| 10 | 0.27 | 0.48 | 0.83% | 0.38% | 3.0% |
| 20 | 0.31 | 0.50 | 0.93% | 0.33% | 2.6% |
| 40 | 0.34 | 0.52 | 1.00% | 0.30% | 2.4% |
| 60 | 0.36 | 0.55 | 1.08% | 0.29% | 2.3% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.54 | 0.53 | 0.52 | 0.52 | 0.53 | 0.54 | 0.53 | 0.55 | 0.55 | 0.54 | 0.54 | 0.54 | 0.53 | 0.53 | 0.53 | 0.54 | 0.53 | 0.53 | 0.52 | 0.51 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.37 | 0.81 | 0.57 | 0.22 | -0.46 | 0.81 | 0.57 |
| 2013 | 0.10 | 0.86 | 0.59 | 0.46 | -0.26 | 0.86 | 0.59 |
| 2014 | 0.34 | 1.02 | 0.78 | 0.57 | -0.07 | 1.02 | 0.78 |
| 2015 | 1.60 | 1.39 | 1.28 | 1.41 | 1.09 | 1.39 | 1.28 |
| 2016 | 0.08 | -1.35 | -1.54 | -0.81 | -1.39 | -1.35 | -1.54 |
| 2017 | 0.78 | -0.54 | -0.76 | 0.40 | -0.17 | -0.54 | -0.76 |
| 2018 | 0.99 | 1.12 | 0.92 | 1.19 | 0.61 | 1.12 | 0.92 |
| 2019 | -0.06 | -0.58 | -0.76 | -0.74 | -1.25 | -0.58 | -0.76 |
| 2020 | 0.65 | 1.39 | 1.22 | 0.45 | 0.09 | 1.39 | 1.22 |
| 2021 | 0.59 | 0.93 | 0.72 | 0.97 | 0.46 | 0.93 | 0.72 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.55

- Top 1% of name-days: -48% of the gross P&L (14% of the absolute contributions); top 10 names: 14%.
- Returns clipped at ±30%: gross Sharpe 0.55 (return a year 1.62% against 1.62%).
- Against the market: long side 0.77% a year (Sharpe 0.54), short side 0.86% (Sharpe 0.47; positive = its names lagged the market); long share 47%. Raw: long 8.61%, short -6.99%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 25% | 0.41% | 0.38 | 0.31 |
| mid | 48% | 0.77% | 0.57 | 0.33 |
| high | 27% | 0.43% | 0.36 | 0.36 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| BCEI@2011-12-15 |  | 0.043% | 2.6% | 1590 |
| WLT@2004-01-02 | WLT | 0.040% | 2.5% | 670 |
| ODFL@2004-01-02 | ODFL | 0.038% | 2.3% | 2517 |
| BRY@2018-07-26 | BRY | 0.035% | 2.2% | 41 |
| CWEI@2004-01-02 |  | -0.033% | -2.1% | 1340 |
| NVDA@2004-01-02 | NVDA | 0.033% | 2.0% | 2517 |
| MNRL@2019-04-18 | MNRL | -0.032% | -2.0% | 442 |
| HOME@2016-08-04 |  | 0.032% | 2.0% | 670 |
| MPWR@2004-11-19 | MPWR | 0.032% | 2.0% | 2517 |
| EHTH@2006-10-13 | EHTH | 0.032% | 2.0% | 1802 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2016-01-29 | TMSTw@2014-06-19 | TMST | -0.00296 | 75.0% | -0.2215% | -1.4% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00098 | 199.7% | 0.1960% | 1.2% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | -0.00092 | 146.0% | -0.1337% | -0.8% |  |
| 2016-01-11 | TMSTw@2014-06-19 | TMST | -0.00305 | -41.2% | 0.1255% | 0.8% |  |
| 2020-03-19 | DSW@2005-06-29 | DBI | -0.00145 | 85.2% | -0.1234% | -0.8% |  |
| 2021-02-03 | NABI@2004-01-02 | VXRT | -0.00202 | -57.8% | 0.1165% | 0.7% |  |
| 2020-08-19 | MNTA@2004-06-22 | MNTA | 0.00165 | 69.2% | 0.1138% | 0.7% |  |
| 2019-08-05 | ALLK@2018-07-19 | ALLK | -0.00103 | 110.5% | -0.1136% | -0.7% |  |
| 2015-09-16 | ITCI@2014-01-31 | ITCI | 0.00130 | 86.9% | 0.1128% | 0.7% |  |
| 2016-11-14 | CRBP@2015-04-16 | CRBP | -0.00210 | 51.3% | -0.1078% | -0.7% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.46

- Top 1% of name-days: -74% of the gross P&L (13% of the absolute contributions); top 10 names: 25%.
- Returns clipped at ±30%: gross Sharpe 0.44 (return a year 1.37% against 1.43%).
- Against the market: long side 0.74% a year (Sharpe 0.50), short side 0.69% (Sharpe 0.36; positive = its names lagged the market); long share 52%. Raw: long 8.57%, short -7.14%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 16% | 0.23% | 0.21 | 0.31 |
| mid | 56% | 0.81% | 0.57 | 0.33 |
| high | 28% | 0.39% | 0.31 | 0.36 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| WLT@2004-01-02 | WLT | 0.045% | 3.1% | 670 |
| BCEI@2011-12-15 |  | 0.041% | 2.8% | 1590 |
| NFLX@2004-01-02 | NFLX | 0.037% | 2.6% | 2517 |
| LNG@2004-01-02 | LNG | 0.035% | 2.4% | 2517 |
| ABFS@2004-01-02 | ARCB | 0.035% | 2.4% | 2517 |
| NVDA@2004-01-02 | NVDA | 0.034% | 2.4% | 2517 |
| CLF@2004-01-02 | CLF | 0.034% | 2.4% | 2223 |
| LL@2007-11-09 | LL | 0.034% | 2.4% | 2075 |
| EXXI@2007-08-01 | EXXI | 0.034% | 2.4% | 733 |
| REXX@2007-07-25 | REXX | 0.032% | 2.2% | 839 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-03-19 | PVAC@2016-12-28 | PVAC | -0.00146 | 146.0% | -0.2126% | -1.5% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00079 | 199.7% | 0.1583% | 1.1% |  |
| 2016-01-29 | TMSTw@2014-06-19 | TMST | -0.00190 | 75.0% | -0.1427% | -1.0% |  |
| 2014-11-28 | EXXI@2007-08-01 | EXXI | -0.00336 | -36.7% | 0.1231% | 0.9% |  |
| 2016-01-11 | TMSTw@2014-06-19 | TMST | -0.00275 | -41.2% | 0.1130% | 0.8% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00057 | 193.5% | -0.1099% | -0.8% |  |
| 2021-05-07 | CCXI@2012-02-08 | CCXI | -0.00176 | -61.9% | 0.1089% | 0.8% |  |
| 2019-01-24 | PCG@2004-01-02 | PCG | 0.00142 | 74.6% | 0.1062% | 0.7% |  |
| 2021-08-23 | TRIL@2014-12-19 | TRIL | -0.00055 | 188.8% | -0.1033% | -0.7% |  |
| 2021-02-03 | NABI@2004-01-02 | VXRT | -0.00172 | -57.8% | 0.0992% | 0.7% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.35 | 0.68 | 0.63 |

## Trials

Trials in this window, every evaluation counted: **1,696**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
