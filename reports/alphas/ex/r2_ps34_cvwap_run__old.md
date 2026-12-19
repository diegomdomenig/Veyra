# r2_ps34_cvwap_run__old

Doubt test: the main without the newest day (days t-2 .. t-5 only, the same names).

Family PS, catalogue idea PS34; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **1.15** |
| Sharpe, gross, unsmoothed | 1.15 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.87 / 0.87 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 1.17 / 1.17 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 54% / 12% / -5% |
| rank IC (1 session ahead), mean | 0.0007 |
| IC information ratio, annualised | 0.25 |
| IC t-stat (Newey-West, 10 lags) | 0.68 |
| years with positive IC | 80% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0007 / 0.68 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.90 |
| best-net smoothing half-life (sessions) | 20 |
| Sharpe, gross, best-net half-life | 0.60 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.20 |
| Sharpe, net of 5 bps/side, best-gross half-life | -3.07 |
| Sharpe, net, traded one session later | -0.35 |
| Sharpe, net of the cost model ($100M) | -1.28 |
| annual return, net of 5 bps | -0.49% |
| daily turnover | 13.5% |
| cost-model cost a year | 4.30% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.95% / 0.52% |
| beta to the equal-weighted market | 0.03 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.83.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.15 | 1.02 |
| best-gross half-life | 0 | 2 |
| Sharpe, gross, unsmoothed | 1.15 | 0.98 |
| residual Sharpe after momentum and reversal | 0.87 | 0.80 |
| Sharpe, gross, returns clipped at ±30% | 1.17 | 1.03 |
| rank IC x 100 | 0.07 | 0.18 |
| IC t-stat | 0.68 | 1.16 |
| P&L t-stat, gross, unsmoothed | 2.90 | 2.55 |
| Sharpe, gross, best-net half-life | 0.60 | 0.73 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.20 | -0.05 |
| best-net half-life | 20 | 10 |
| style R² | 0.46 | 0.47 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 1.15 | **0.87** | -0.03 | 0.40 | 0.49 |
| unsmoothed (h0) | 1.15 | 0.87 | -0.03 | 0.40 | 0.49 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.24 | 0.26 | 0.02 | -0.11 | 0.05 | 0.29 | -0.38 | -0.42 | -0.18 | -0.22 | 0.20 | 0.29 | 0.23 | 0.22 | -0.09 | 0.46 | -0.94 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -3.07 | 1.15 | -6.54% | 8.74% | 69.3% |
| 2 | -1.17 | 1.13 | -2.55% | 4.76% | 37.8% |
| 5 | -0.54 | 1.04 | -1.20% | 3.27% | 25.9% |
| 10 | -0.27 | 0.87 | -0.62% | 2.37% | 18.8% |
| 20 | -0.20 | 0.60 | -0.49% | 1.70% | 13.5% |
| 40 | -0.24 | 0.33 | -0.63% | 1.23% | 9.8% |
| 60 | -0.26 | 0.22 | -0.70% | 1.03% | 8.2% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.07 | 0.11 | -0.03 | 0.05 | 0.05 | -0.15 | -0.03 | -0.03 | 0.10 | 0.18 | 0.12 | 0.08 | 0.02 | 0.05 | -0.03 | -0.06 | -0.10 | -0.21 | -0.22 | -0.26 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=20).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.04 | 1.32 | -5.38 | 1.32 | -5.38 | 1.61 | 0.44 |
| 2013 | 0.20 | 2.10 | -6.04 | 2.10 | -6.04 | 0.18 | -1.28 |
| 2014 | 0.11 | 1.02 | -4.54 | 1.02 | -4.54 | 0.40 | -0.72 |
| 2015 | 0.25 | 1.54 | -3.11 | 1.54 | -3.11 | -0.79 | -1.57 |
| 2016 | -0.32 | -0.10 | -5.52 | -0.10 | -5.52 | 0.24 | -0.90 |
| 2017 | 0.03 | 0.82 | -5.24 | 0.82 | -5.24 | 0.29 | -0.71 |
| 2018 | -0.31 | -0.54 | -7.09 | -0.54 | -7.09 | -0.60 | -1.55 |
| 2019 | 0.07 | 0.52 | -4.89 | 0.52 | -4.89 | 1.70 | 0.82 |
| 2020 | 0.49 | 2.61 | 0.54 | 2.61 | 0.54 | 0.86 | 0.41 |
| 2021 | 0.16 | 1.17 | -2.32 | 1.17 | -2.32 | 1.89 | 1.17 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 1.15

- Top 1% of name-days: 54% of the gross P&L (12% of the absolute contributions); top 10 names: -5%.
- Returns clipped at ±30%: gross Sharpe 1.17 (return a year 2.46% against 2.44%).
- Against the market: long side 1.42% a year (Sharpe 1.18), short side 1.03% (Sharpe 0.96; positive = its names lagged the market); long share 58%. Raw: long 9.30%, short -6.86%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 34% | 0.83% | 0.78 | 0.34 |
| mid | 42% | 1.02% | 0.98 | 0.34 |
| high | 24% | 0.59% | 0.59 | 0.32 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| AVII@2004-01-02 | SRPT | -0.041% | -1.7% | 2327 |
| CZR@2012-02-08 |  | -0.035% | -1.4% | 1819 |
| PCR@2004-01-02 | TPC | 0.033% | 1.3% | 2517 |
| PBYI@2012-10-19 | PBYI | -0.030% | -1.2% | 1951 |
| LL@2007-11-09 | LL | -0.028% | -1.2% | 2075 |
| GDOT@2010-07-22 | GDOT | -0.028% | -1.2% | 2517 |
| DVN@2004-01-02 | DVN | -0.027% | -1.1% | 2517 |
| HIIQ@2013-02-08 |  | 0.027% | 1.1% | 748 |
| GME@2004-01-02 | GME | -0.027% | -1.1% | 2285 |
| BLI@2004-01-02 | BIG | 0.025% | 1.0% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00105 | 230.9% | 0.2418% | 1.0% |  |
| 2021-01-27 | GME@2004-01-02 | GME | -0.00146 | 134.8% | -0.1963% | -0.8% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | -0.00096 | 199.7% | -0.1908% | -0.8% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00101 | 171.6% | 0.1734% | 0.7% |  |
| 2014-01-09 | ICPT@2012-10-11 | ICPT | 0.00061 | 281.1% | 0.1720% | 0.7% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | 0.00122 | 119.6% | 0.1454% | 0.6% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | 0.00081 | 170.8% | 0.1376% | 0.6% |  |
| 2013-02-25 | AFFY@2006-12-15 | AFFY | -0.00149 | -85.4% | 0.1272% | 0.5% | yes |
| 2021-06-02 | AMC@2013-12-18 | AMC | -0.00130 | 95.2% | -0.1236% | -0.5% |  |
| 2021-01-29 | GME@2004-01-02 | GME | -0.00174 | 67.9% | -0.1182% | -0.5% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.09 | 0.21 | 0.10 |

## Trials

Trials in this window, every evaluation counted: **81,006**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
