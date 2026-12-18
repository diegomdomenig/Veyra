# r2_fc10_cash_vs_accrual_growth__ttm_fcf

TTM version with free cash flow: the four-quarter change of (2 x (cfo_ttm - capex_ttm) - net_income_ttm) over assets[4]; held 60 sessions.

Family FU-C, catalogue idea FC10; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **1.15** |
| Sharpe, gross, unsmoothed | 1.15 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 1.12 / 1.12 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 1.19 / 1.19 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -21% / 12% / 12% |
| rank IC (1 session ahead), mean | 0.0054 |
| IC information ratio, annualised | 2.44 |
| IC t-stat (Newey-West, 10 lags) | 7.12 |
| years with positive IC | 90% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0054 / 7.12 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 3.72 |
| best-net smoothing half-life (sessions) | 0 |
| Sharpe, gross, best-net half-life | 1.15 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.32 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.32 |
| Sharpe, net, traded one session later | 0.05 |
| Sharpe, net of the cost model ($100M) | -1.20 |
| annual return, net of 5 bps | 0.48% |
| daily turnover | 7.7% |
| cost-model cost a year | 3.24% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.63% / 0.08% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 72% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.97.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.15 | 1.05 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 1.15 | 1.05 |
| residual Sharpe after momentum and reversal | 1.12 | 1.06 |
| Sharpe, gross, returns clipped at ±30% | 1.19 | 1.08 |
| rank IC x 100 | 0.54 | 0.54 |
| IC t-stat | 7.12 | 6.67 |
| P&L t-stat, gross, unsmoothed | 3.72 | 3.34 |
| Sharpe, gross, best-net half-life | 1.15 | 1.05 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.32 | 0.27 |
| best-net half-life | 0 | 0 |
| style R² | 0.10 | 0.11 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 1.15 | **1.12** | 0.08 | -0.01 | 0.06 |
| unsmoothed (h0) | 1.15 | 1.12 | 0.08 | -0.01 | 0.06 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.00 | -0.04 | -0.01 | -0.01 | -0.02 | -0.07 | 0.23 | 0.02 | -0.01 | 0.08 | -0.07 | -0.07 | 0.04 | -0.01 | 0.12 | 0.10 | 0.30 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.32 | 1.15 | 0.48% | 0.97% | 7.7% |
| 2 | 0.23 | 0.87 | 0.34% | 0.67% | 5.3% |
| 5 | 0.17 | 0.72 | 0.25% | 0.54% | 4.3% |
| 10 | 0.16 | 0.60 | 0.22% | 0.38% | 3.0% |
| 20 | 0.11 | 0.52 | 0.16% | 0.34% | 2.7% |
| 40 | 0.13 | 0.52 | 0.19% | 0.32% | 2.5% |
| 60 | 0.11 | 0.49 | 0.17% | 0.31% | 2.5% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.54 | 0.46 | 0.44 | 0.42 | 0.39 | 0.39 | 0.40 | 0.42 | 0.41 | 0.39 | 0.37 | 0.36 | 0.35 | 0.34 | 0.32 | 0.31 | 0.31 | 0.32 | 0.29 | 0.27 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=0).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.73 | 1.86 | 0.95 | 1.86 | 0.95 | 1.86 | 0.95 |
| 2013 | 0.27 | 0.89 | -0.27 | 0.89 | -0.27 | 0.89 | -0.27 |
| 2014 | 0.60 | 2.17 | 1.24 | 2.17 | 1.24 | 2.17 | 1.24 |
| 2015 | 0.34 | 0.10 | -0.89 | 0.10 | -0.89 | 0.10 | -0.89 |
| 2016 | 0.46 | 1.21 | 0.27 | 1.21 | 0.27 | 1.21 | 0.27 |
| 2017 | 0.66 | 1.24 | 0.33 | 1.24 | 0.33 | 1.24 | 0.33 |
| 2018 | 1.45 | 3.90 | 3.13 | 3.90 | 3.13 | 3.90 | 3.13 |
| 2019 | 0.19 | -0.26 | -1.20 | -0.26 | -1.20 | -0.26 | -1.20 |
| 2020 | -0.19 | -1.26 | -1.84 | -1.26 | -1.84 | -1.26 | -1.84 |
| 2021 | 0.89 | 2.53 | 1.81 | 2.53 | 1.81 | 2.53 | 1.81 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 1.15

- Top 1% of name-days: -21% of the gross P&L (12% of the absolute contributions); top 10 names: 12%.
- Returns clipped at ±30%: gross Sharpe 1.19 (return a year 1.68% against 1.70%).
- Against the market: long side 1.63% a year (Sharpe 1.18), short side 0.08% (Sharpe 0.06; positive = its names lagged the market); long share 95%. Raw: long 9.49%, short -7.79%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 17% | 0.28% | 0.30 | 0.34 |
| mid | 44% | 0.75% | 0.80 | 0.34 |
| high | 39% | 0.66% | 0.87 | 0.32 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ICPT@2012-10-11 | ICPT | 0.098% | 5.8% | 1831 |
| NVAX@2004-01-02 | NVAX | 0.080% | 4.7% | 878 |
| UBNT@2011-10-14 | UI | 0.056% | 3.3% | 2128 |
| GBX@2004-01-02 | GBX | 0.052% | 3.1% | 1726 |
| BHVN@2017-05-04 | BHVN | -0.050% | -2.9% | 792 |
| MGNX@2013-10-10 | MGNX | 0.046% | 2.7% | 1569 |
| BLUE@2013-06-19 | BLUE | -0.045% | -2.7% | 1421 |
| BBBY@2004-01-02 | BBBY | -0.040% | -2.3% | 2257 |
| FSLR@2006-11-17 | FSLR | 0.039% | 2.3% | 2270 |
| ARVN@2018-09-27 | ARVN | -0.039% | -2.3% | 456 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2012-10-11 | ICPT | 0.00149 | 281.1% | 0.4189% | 2.5% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00144 | 230.9% | 0.3330% | 2.0% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.00240 | 130.4% | 0.3130% | 1.8% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | -0.00135 | 199.7% | -0.2705% | -1.6% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00119 | 171.6% | -0.2039% | -1.2% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | 0.00154 | 130.0% | 0.1999% | 1.2% |  |
| 2018-02-12 | CSRA@2015-11-30 | CSRA | -0.00532 | 31.1% | -0.1653% | -1.0% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | 0.00093 | 172.2% | 0.1605% | 0.9% |  |
| 2018-10-30 | ESIO@2004-01-02 | ESIO | -0.00169 | 91.1% | -0.1542% | -0.9% |  |
| 2021-11-05 | DCPH@2017-09-28 | DCPH | 0.00174 | -75.5% | -0.1311% | -0.8% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.46 | 0.56 | 0.63 |

## Trials

Trials in this window, every evaluation counted: **49,590**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
