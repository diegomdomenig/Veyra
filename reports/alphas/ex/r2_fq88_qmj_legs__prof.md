# r2_fq88_qmj_legs__prof

Control: PROF leg alone (GP / A, ROE, ROA, CFO / A, gross margin, -accruals / A).

Family FU-Q, catalogue idea FQ88; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.91** |
| Sharpe, gross, unsmoothed | 0.91 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.93 / 0.93 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 1.06 / 1.06 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -43% / 12% / 11% |
| rank IC (1 session ahead), mean | 0.0080 |
| IC information ratio, annualised | 2.68 |
| IC t-stat (Newey-West, 10 lags) | 7.54 |
| years with positive IC | 90% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0080 / 7.54 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.51 |
| best-net smoothing half-life (sessions) | 0 |
| Sharpe, gross, best-net half-life | 0.91 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.60 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.60 |
| Sharpe, net, traded one session later | 0.49 |
| Sharpe, net of the cost model ($100M) | 0.27 |
| annual return, net of 5 bps | 1.18% |
| daily turnover | 2.9% |
| cost-model cost a year | 1.01% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.95% / 0.82% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 77% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.68.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.91 | 0.22 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.91 | 0.22 |
| residual Sharpe after momentum and reversal | 0.93 | 0.43 |
| Sharpe, gross, returns clipped at ±30% | 1.06 | 0.35 |
| rank IC x 100 | 0.80 | 1.07 |
| IC t-stat | 7.54 | 5.74 |
| P&L t-stat, gross, unsmoothed | 2.51 | 0.62 |
| Sharpe, gross, best-net half-life | 0.91 | 0.22 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.60 | 0.08 |
| best-net half-life | 0 | 0 |
| style R² | 0.35 | 0.79 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.91 | **0.93** | 0.05 | -0.04 | 0.02 |
| unsmoothed (h0) | 0.91 | 0.93 | 0.05 | -0.04 | 0.02 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.15 | -0.20 | -0.35 | 0.10 | 0.02 | -0.19 | 0.05 | 0.08 | -0.02 | 0.21 | 0.02 | -0.10 | 0.45 | -0.01 | -0.03 | 0.35 | 0.53 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.60 | 0.91 | 1.18% | 0.36% | 2.9% |
| 2 | 0.51 | 0.79 | 1.01% | 0.30% | 2.4% |
| 5 | 0.46 | 0.73 | 0.89% | 0.29% | 2.3% |
| 10 | 0.42 | 0.69 | 0.82% | 0.28% | 2.2% |
| 20 | 0.41 | 0.67 | 0.79% | 0.27% | 2.1% |
| 40 | 0.41 | 0.68 | 0.79% | 0.26% | 2.1% |
| 60 | 0.43 | 0.69 | 0.81% | 0.26% | 2.1% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.80 | 0.76 | 0.74 | 0.73 | 0.72 | 0.72 | 0.71 | 0.70 | 0.69 | 0.68 | 0.68 | 0.67 | 0.67 | 0.66 | 0.66 | 0.66 | 0.66 | 0.66 | 0.65 | 0.65 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=0).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.49 | -0.63 | -1.00 | -0.63 | -1.00 | -0.63 | -1.00 |
| 2013 | 0.31 | -0.42 | -0.84 | -0.42 | -0.84 | -0.42 | -0.84 |
| 2014 | 1.07 | 0.78 | 0.41 | 0.78 | 0.41 | 0.78 | 0.41 |
| 2015 | 0.89 | 1.77 | 1.42 | 1.77 | 1.42 | 1.77 | 1.42 |
| 2016 | 0.75 | 2.55 | 2.19 | 2.55 | 2.19 | 2.55 | 2.19 |
| 2017 | 1.21 | 0.90 | 0.52 | 0.90 | 0.52 | 0.90 | 0.52 |
| 2018 | 1.41 | 2.51 | 2.21 | 2.51 | 2.21 | 2.51 | 2.21 |
| 2019 | -0.06 | -1.95 | -2.31 | -1.95 | -2.31 | -1.95 | -2.31 |
| 2020 | 0.03 | -0.60 | -0.86 | -0.60 | -0.86 | -0.60 | -0.86 |
| 2021 | 1.89 | 3.18 | 2.96 | 3.18 | 2.96 | 3.18 | 2.96 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.91

- Top 1% of name-days: -43% of the gross P&L (12% of the absolute contributions); top 10 names: 11%.
- Returns clipped at ±30%: gross Sharpe 1.06 (return a year 2.05% against 1.79%).
- Against the market: long side 0.95% a year (Sharpe 0.68), short side 0.82% (Sharpe 0.53; positive = its names lagged the market); long share 54%. Raw: long 8.82%, short -7.03%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 49% | 0.87% | 0.90 | 0.31 |
| mid | 30% | 0.54% | 0.54 | 0.34 |
| high | 21% | 0.38% | 0.39 | 0.35 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| MED@2004-01-02 | MED | 0.072% | 4.0% | 2465 |
| TSLA@2010-06-29 | TSLA | -0.069% | -3.9% | 2478 |
| UBNT@2011-10-14 | UI | 0.058% | 3.3% | 2307 |
| AVII@2004-01-02 | SRPT | -0.056% | -3.1% | 2328 |
| ALGN@2004-01-02 | ALGN | 0.053% | 3.0% | 2517 |
| NFLX@2004-01-02 | NFLX | -0.052% | -2.9% | 2517 |
| USNA@2004-01-02 | USNA | 0.050% | 2.8% | 2466 |
| TWP@2004-01-02 | TREX | 0.050% | 2.8% | 2471 |
| DPZ@2004-07-13 | DPZ | 0.048% | 2.7% | 2477 |
| ABMD@2004-01-02 | ABMD | 0.048% | 2.7% | 2410 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-10-03 | AVII@2004-01-02 | SRPT | -0.00152 | 199.7% | -0.3030% | -1.7% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | 0.00182 | 146.0% | 0.2661% | 1.5% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00080 | 295.4% | -0.2359% | -1.3% |  |
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00078 | 281.1% | -0.2204% | -1.2% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | -0.00120 | 168.1% | -0.2019% | -1.1% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00098 | 171.6% | -0.1676% | -0.9% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00069 | 193.5% | -0.1342% | -0.8% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00057 | 230.9% | -0.1316% | -0.7% |  |
| 2018-10-30 | ESIO@2004-01-02 | ESIO | 0.00143 | 91.1% | 0.1300% | 0.7% |  |
| 2012-04-19 | HGSI@2004-01-02 | HGSI | -0.00129 | 97.6% | -0.1257% | -0.7% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.90 | 0.69 | 0.79 |

## Trials

Trials in this window, every evaluation counted: **85,563**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
