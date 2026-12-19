# r2_fq86_fscore__cont_lvl

Continuous level part: mean rank of NI / A_lag, CFO / A_lag, (CFO - NI) / A_lag and -equity issued / A (quantities of checks 1, 2, 4, 7).

Family FU-Q, catalogue idea FQ86; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.77** |
| Sharpe, gross, unsmoothed | 0.77 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.79 / 0.79 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.94 / 0.94 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -77% / 12% / 13% |
| rank IC (1 session ahead), mean | 0.0077 |
| IC information ratio, annualised | 2.79 |
| IC t-stat (Newey-West, 10 lags) | 8.05 |
| years with positive IC | 100% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0077 / 8.04 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.23 |
| best-net smoothing half-life (sessions) | 0 |
| Sharpe, gross, best-net half-life | 0.77 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.44 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.44 |
| Sharpe, net, traded one session later | 0.35 |
| Sharpe, net of the cost model ($100M) | 0.07 |
| annual return, net of 5 bps | 0.83% |
| daily turnover | 2.9% |
| cost-model cost a year | 1.07% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.98% / 0.45% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 76% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.73.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.77 | 0.25 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.77 | 0.25 |
| residual Sharpe after momentum and reversal | 0.79 | 0.45 |
| Sharpe, gross, returns clipped at ±30% | 0.94 | 0.39 |
| rank IC x 100 | 0.77 | 0.97 |
| IC t-stat | 8.05 | 6.52 |
| P&L t-stat, gross, unsmoothed | 2.23 | 0.71 |
| Sharpe, gross, best-net half-life | 0.77 | 0.25 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.44 | 0.06 |
| best-net half-life | 0 | 0 |
| style R² | 0.33 | 0.70 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.77 | **0.79** | 0.04 | -0.03 | 0.01 |
| unsmoothed (h0) | 0.77 | 0.79 | 0.04 | -0.03 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.09 | -0.12 | -0.33 | 0.08 | 0.01 | -0.19 | 0.04 | 0.07 | -0.08 | 0.20 | 0.06 | -0.01 | 0.47 | 0.03 | -0.05 | 0.33 | 0.33 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.44 | 0.77 | 0.83% | 0.37% | 2.9% |
| 2 | 0.36 | 0.66 | 0.68% | 0.32% | 2.5% |
| 5 | 0.31 | 0.60 | 0.58% | 0.30% | 2.4% |
| 10 | 0.27 | 0.56 | 0.51% | 0.29% | 2.3% |
| 20 | 0.21 | 0.49 | 0.39% | 0.28% | 2.2% |
| 40 | 0.19 | 0.47 | 0.35% | 0.26% | 2.1% |
| 60 | 0.17 | 0.44 | 0.31% | 0.26% | 2.1% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.77 | 0.74 | 0.71 | 0.70 | 0.69 | 0.69 | 0.68 | 0.67 | 0.66 | 0.65 | 0.65 | 0.65 | 0.64 | 0.64 | 0.64 | 0.63 | 0.63 | 0.62 | 0.61 | 0.61 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=0).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.39 | -0.84 | -1.29 | -0.84 | -1.29 | -0.84 | -1.29 |
| 2013 | 0.42 | -0.81 | -1.30 | -0.81 | -1.30 | -0.81 | -1.30 |
| 2014 | 0.88 | 0.14 | -0.24 | 0.14 | -0.24 | 0.14 | -0.24 |
| 2015 | 0.82 | 1.44 | 1.05 | 1.44 | 1.05 | 1.44 | 1.05 |
| 2016 | 0.69 | 2.26 | 1.87 | 2.26 | 1.87 | 2.26 | 1.87 |
| 2017 | 1.14 | 0.98 | 0.59 | 0.98 | 0.59 | 0.98 | 0.59 |
| 2018 | 1.33 | 2.09 | 1.76 | 2.09 | 1.76 | 2.09 | 1.76 |
| 2019 | 0.05 | -1.64 | -2.03 | -1.64 | -2.03 | -1.64 | -2.03 |
| 2020 | 0.06 | -0.54 | -0.80 | -0.54 | -0.80 | -0.54 | -0.80 |
| 2021 | 1.94 | 3.24 | 3.01 | 3.24 | 3.01 | 3.24 | 3.01 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.77

- Top 1% of name-days: -77% of the gross P&L (12% of the absolute contributions); top 10 names: 13%.
- Returns clipped at ±30%: gross Sharpe 0.94 (return a year 1.73% against 1.45%).
- Against the market: long side 0.98% a year (Sharpe 0.73), short side 0.45% (Sharpe 0.30; positive = its names lagged the market); long share 68%. Raw: long 8.85%, short -7.40%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 47% | 0.69% | 0.72 | 0.31 |
| mid | 17% | 0.25% | 0.25 | 0.34 |
| high | 35% | 0.51% | 0.56 | 0.35 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| NFLX@2004-01-02 | NFLX | -0.056% | -3.9% | 2517 |
| MED@2004-01-02 | MED | 0.053% | 3.6% | 2402 |
| ABMD@2004-01-02 | ABMD | 0.050% | 3.5% | 2410 |
| UBNT@2011-10-14 | UI | 0.050% | 3.4% | 2307 |
| EDMC@2009-10-02 | EDMC | 0.049% | 3.4% | 147 |
| AVII@2004-01-02 | SRPT | -0.049% | -3.4% | 2328 |
| SEDG@2015-03-26 | SEDG | 0.049% | 3.4% | 1421 |
| ENPH@2012-03-30 | ENPH | 0.046% | 3.2% | 989 |
| DPZ@2004-07-13 | DPZ | 0.046% | 3.2% | 2477 |
| WHR@2004-01-02 | WHR | -0.046% | -3.1% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-10-03 | AVII@2004-01-02 | SRPT | -0.00155 | 199.7% | -0.3102% | -2.1% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00100 | 295.4% | -0.2952% | -2.0% |  |
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00098 | 281.1% | -0.2742% | -1.9% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | 0.00136 | 146.0% | 0.1989% | 1.4% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00104 | 171.6% | -0.1783% | -1.2% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00069 | 230.9% | -0.1600% | -1.1% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | -0.00080 | 170.8% | -0.1374% | -0.9% |  |
| 2012-04-19 | HGSI@2004-01-02 | HGSI | -0.00132 | 97.6% | -0.1290% | -0.9% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | -0.00075 | 168.1% | -0.1261% | -0.9% |  |
| 2015-05-06 | GEVA@2011-11-04 | GEVA | -0.00106 | 112.2% | -0.1185% | -0.8% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.81 | 0.66 | 0.85 |

## Trials

Trials in this window, every evaluation counted: **83,995**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
