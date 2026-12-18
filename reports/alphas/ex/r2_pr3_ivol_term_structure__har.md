# r2_pr3_ivol_term_structure__har

Minus ln iv_21 above its pooled HAR forecast made 21 sessions earlier.

Family PX-R, catalogue idea PR3; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=10)** | **0.40** |
| Sharpe, gross, unsmoothed | -0.01 |
| Sharpe, gross, after momentum and reversal (h=10 / h0) | 0.39 / -0.05 |
| Sharpe, gross, returns clipped at ±30% (h=10 / h0) | 0.34 / 0.04 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 49% / 13% / 46% |
| rank IC (1 session ahead), mean | 0.0017 |
| IC information ratio, annualised | 0.95 |
| IC t-stat (Newey-West, 10 lags) | 2.83 |
| years with positive IC | 80% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0017 / 2.83 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.02 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.29 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.19 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.48 |
| Sharpe, net, traded one session later | -0.17 |
| Sharpe, net of the cost model ($100M) | -0.76 |
| annual return, net of 5 bps | -0.35% |
| daily turnover | 5.1% |
| cost-model cost a year | 1.70% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.72% / -0.13% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 89% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.11.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.40 | 0.08 |
| best-gross half-life | 10 | 10 |
| Sharpe, gross, unsmoothed | -0.01 | -0.12 |
| residual Sharpe after momentum and reversal | 0.39 | 0.24 |
| Sharpe, gross, returns clipped at ±30% | 0.34 | 0.13 |
| rank IC x 100 | 0.17 | 0.37 |
| IC t-stat | 2.83 | 4.22 |
| P&L t-stat, gross, unsmoothed | -0.02 | -0.41 |
| Sharpe, gross, best-net half-life | 0.29 | 0.00 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.19 | -0.18 |
| best-net half-life | 60 | 60 |
| style R² | 0.26 | 0.81 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=10) | 0.40 | **0.39** | 0.04 | -0.01 | 0.02 |
| unsmoothed (h0) | -0.01 | -0.05 | 0.02 | 0.01 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.11 | -0.09 | 0.30 | -0.07 | 0.01 | 0.26 | 0.24 | 0.00 | 0.14 | -0.19 | -0.18 | -0.24 | -0.28 | -0.29 | 0.13 | 0.26 | -0.03 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -2.49 | -0.01 | -3.26% | 3.01% | 23.9% |
| 2 | -1.37 | 0.11 | -1.84% | 1.74% | 13.8% |
| 5 | -0.83 | 0.29 | -1.17% | 1.34% | 10.6% |
| 10 | -0.48 | 0.40 | -0.73% | 1.10% | 8.7% |
| 20 | -0.30 | 0.39 | -0.49% | 0.88% | 7.0% |
| 40 | -0.20 | 0.34 | -0.36% | 0.72% | 5.7% |
| 60 | -0.19 | 0.29 | -0.35% | 0.64% | 5.1% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.17 | 0.14 | 0.11 | 0.15 | 0.19 | 0.17 | 0.16 | 0.17 | 0.15 | 0.15 | 0.11 | 0.10 | 0.11 | 0.12 | 0.09 | 0.07 | 0.05 | 0.05 | 0.05 | 0.02 |

## By year

Sharpe gross / net at the best-gross half-life (h=10), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.12 | 0.44 | -0.85 | 0.50 | -2.68 | -0.39 | -1.12 |
| 2013 | 0.07 | -0.71 | -2.19 | -0.44 | -3.87 | -0.19 | -0.94 |
| 2014 | 0.36 | 1.12 | -0.02 | 0.25 | -2.59 | 1.63 | 0.97 |
| 2015 | 0.12 | 1.71 | 0.70 | 0.39 | -2.38 | 1.78 | 1.34 |
| 2016 | 0.27 | -0.65 | -1.62 | -0.99 | -3.76 | -0.73 | -1.20 |
| 2017 | 0.51 | 0.64 | -0.43 | 1.38 | -1.92 | -0.12 | -0.72 |
| 2018 | -0.06 | 0.57 | -0.51 | -1.31 | -4.30 | 1.48 | 0.94 |
| 2019 | 0.10 | -0.33 | -1.41 | -0.35 | -3.05 | -0.94 | -1.58 |
| 2020 | 0.43 | 1.03 | 0.56 | 1.03 | -0.45 | 0.70 | 0.38 |
| 2021 | -0.18 | -0.29 | -1.19 | -1.32 | -4.01 | -0.47 | -0.87 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=10), gross Sharpe 0.40

- Top 1% of name-days: 49% of the gross P&L (13% of the absolute contributions); top 10 names: 46%.
- Returns clipped at ±30%: gross Sharpe 0.34 (return a year 0.51% against 0.62%).
- Against the market: long side 0.93% a year (Sharpe 0.90), short side -0.27% (Sharpe -0.35; positive = its names lagged the market); long share 141%. Raw: long 8.76%, short -8.15%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 1% | 0.01% | 0.01 | 0.33 |
| mid | 35% | 0.21% | 0.25 | 0.33 |
| high | 64% | 0.39% | 0.48 | 0.34 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| NVAX@2004-01-02 | NVAX | 0.052% | 8.5% | 985 |
| OMI@2004-01-02 | OMI | 0.036% | 5.9% | 2367 |
| DXCM@2005-04-14 | DXCM | 0.035% | 5.7% | 2517 |
| ABMD@2004-01-02 | ABMD | 0.034% | 5.5% | 2516 |
| ISIS@2004-01-02 | IONS | 0.033% | 5.4% | 2517 |
| GMCR@2004-01-02 |  | 0.032% | 5.3% | 1068 |
| RUBI@2014-04-02 | MGNI | -0.032% | -5.2% | 833 |
| IMMU@2004-01-02 |  | 0.031% | 5.1% | 815 |
| AVN@2004-01-02 |  | 0.029% | 4.7% | 169 |
| AMC@2013-12-18 | AMC | 0.029% | 4.7% | 1380 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00206 | 145.0% | 0.2984% | 4.9% |  |
| 2015-09-17 | AERI@2013-10-25 | AERI | 0.00295 | 67.1% | 0.1979% | 3.2% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | 0.00130 | 151.2% | 0.1973% | 3.2% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | -0.00114 | 172.2% | -0.1958% | -3.2% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | -0.00129 | 119.6% | -0.1544% | -2.5% |  |
| 2020-09-14 | IMMU@2004-01-02 | IMMU | 0.00157 | 98.0% | 0.1539% | 2.5% |  |
| 2014-01-07 | NBIX@2004-01-02 | NBIX | 0.00166 | 89.7% | 0.1487% | 2.4% |  |
| 2016-09-19 | AVII@2004-01-02 | SRPT | 0.00194 | 73.9% | 0.1433% | 2.3% |  |
| 2020-09-24 | OMI@2004-01-02 | OMI | 0.00301 | 47.3% | 0.1422% | 2.3% |  |
| 2014-09-15 | AVN@2004-01-02 | AVNR | 0.00164 | 85.3% | 0.1399% | 2.3% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.01

- Top 1% of name-days: 6403% of the gross P&L (12% of the absolute contributions); top 10 names: 755%.
- Returns clipped at ±30%: gross Sharpe 0.04 (return a year 0.05% against -0.01%).
- Against the market: long side 0.50% a year (Sharpe 0.58), short side -0.48% (Sharpe -0.62; positive = its names lagged the market); long share 2618%. Raw: long 8.36%, short -8.36%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 3382% | -0.24% | -0.30 | 0.33 |
| mid | -2955% | 0.21% | 0.27 | 0.33 |
| high | -327% | 0.02% | 0.03 | 0.34 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| NVAX@2004-01-02 | NVAX | 0.042% | -589.4% | 985 |
| OSTK@2004-01-02 | OSTK | -0.039% | 536.7% | 2181 |
| ACAD@2004-05-27 | ACAD | 0.034% | -478.2% | 2134 |
| MGNX@2013-10-10 | MGNX | -0.033% | 457.8% | 1631 |
| IRBT@2005-11-09 | IRBT | -0.031% | 428.3% | 2517 |
| INSM@2004-01-02 | INSM | -0.030% | 412.4% | 1944 |
| WVE@2015-11-11 | WVE | 0.028% | -393.0% | 521 |
| CWH@2016-10-07 | CWH | -0.028% | 387.0% | 959 |
| LSCC@2004-01-02 | LSCC | 0.026% | -358.0% | 1933 |
| AXK@2004-01-02 | AXDX | -0.025% | 351.8% | 1191 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00106 | 230.9% | -0.2459% | 342.8% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00147 | 145.0% | 0.2136% | -297.8% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | -0.00093 | 170.8% | -0.1585% | 220.9% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | -0.00086 | 172.2% | -0.1489% | 207.6% |  |
| 2016-11-14 | DVAX@2004-02-19 | DVAX | 0.00207 | -64.7% | -0.1336% | 186.2% |  |
| 2013-11-12 | AVII@2004-01-02 | SRPT | 0.00204 | -64.0% | -0.1308% | 182.4% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00066 | 193.5% | -0.1281% | 178.6% |  |
| 2020-07-21 | OMI@2004-01-02 | OMI | 0.00145 | 81.4% | 0.1181% | -164.7% |  |
| 2020-09-14 | IMMU@2004-01-02 | IMMU | 0.00120 | 98.0% | 0.1178% | -164.2% |  |
| 2020-09-24 | OMI@2004-01-02 | OMI | 0.00220 | 47.3% | 0.1042% | -145.3% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.13 | 0.25 | 0.12 |

## Trials

Trials in this window, every evaluation counted: **6,344**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
