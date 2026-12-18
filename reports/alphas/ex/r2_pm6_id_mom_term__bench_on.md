# r2_pm6_id_mom_term__bench_on

Benchmark: T-stat of the industry-relative overnight return, 12-1.

Family PM, catalogue idea PM6; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.04** |
| Sharpe, gross, unsmoothed | 0.04 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | -0.51 / -0.51 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.05 / 0.05 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -734% / 12% / 265% |
| rank IC (1 session ahead), mean | 0.0029 |
| IC information ratio, annualised | 0.85 |
| IC t-stat (Newey-West, 10 lags) | 2.73 |
| years with positive IC | 60% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0029 / 2.73 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.14 |
| best-net smoothing half-life (sessions) | 5 |
| Sharpe, gross, best-net half-life | -0.00 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.26 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.38 |
| Sharpe, net, traded one session later | -0.27 |
| Sharpe, net of the cost model ($100M) | -0.51 |
| annual return, net of 5 bps | -0.63% |
| daily turnover | 2.9% |
| cost-model cost a year | 0.94% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.08% / -0.06% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.79.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.04 | 0.18 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.04 | 0.18 |
| residual Sharpe after momentum and reversal | -0.51 | 0.04 |
| Sharpe, gross, returns clipped at ±30% | 0.05 | 0.15 |
| rank IC x 100 | 0.29 | 0.19 |
| IC t-stat | 2.73 | 1.35 |
| P&L t-stat, gross, unsmoothed | 0.14 | 0.58 |
| Sharpe, gross, best-net half-life | -0.00 | 0.17 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.26 | -0.03 |
| best-net half-life | 5 | 2 |
| style R² | 0.67 | 0.63 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.04 | **-0.51** | 0.43 | 0.03 | 0.66 |
| unsmoothed (h0) | 0.04 | -0.51 | 0.43 | 0.03 | 0.66 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.03 | -0.12 | 0.27 | -0.01 | -0.01 | 0.16 | 0.77 | -0.07 | 0.36 | 0.07 | -0.31 | -0.32 | -0.30 | -0.28 | 0.32 | 0.67 | -0.96 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.38 | 0.04 | -0.91% | 0.77% | 6.1% |
| 2 | -0.27 | 0.03 | -0.63% | 0.45% | 3.6% |
| 5 | -0.26 | -0.00 | -0.63% | 0.37% | 2.9% |
| 10 | -0.29 | -0.04 | -0.68% | 0.33% | 2.6% |
| 20 | -0.33 | -0.10 | -0.77% | 0.30% | 2.4% |
| 40 | -0.38 | -0.15 | -0.88% | 0.28% | 2.2% |
| 60 | -0.41 | -0.17 | -0.92% | 0.27% | 2.2% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.29 | 0.28 | 0.27 | 0.27 | 0.26 | 0.26 | 0.24 | 0.24 | 0.23 | 0.22 | 0.22 | 0.21 | 0.20 | 0.19 | 0.18 | 0.18 | 0.17 | 0.17 | 0.16 | 0.16 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=5).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.04 | -1.08 | -1.69 | -1.08 | -1.69 | -1.16 | -1.54 |
| 2013 | 0.20 | -0.29 | -0.95 | -0.29 | -0.95 | -0.42 | -0.83 |
| 2014 | 0.26 | 0.01 | -0.59 | 0.01 | -0.59 | -0.20 | -0.57 |
| 2015 | 1.29 | 1.24 | 0.95 | 1.24 | 0.95 | 1.21 | 1.03 |
| 2016 | -0.22 | -2.19 | -2.57 | -2.19 | -2.57 | -2.25 | -2.49 |
| 2017 | 0.69 | 0.21 | -0.31 | 0.21 | -0.31 | 0.13 | -0.18 |
| 2018 | -0.44 | -1.55 | -2.12 | -1.55 | -2.12 | -1.81 | -2.15 |
| 2019 | -0.26 | -1.03 | -1.51 | -1.03 | -1.51 | -0.90 | -1.20 |
| 2020 | 0.56 | 1.00 | 0.70 | 1.00 | 0.70 | 1.05 | 0.84 |
| 2021 | 0.91 | 1.99 | 1.54 | 1.99 | 1.54 | 2.00 | 1.74 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.04

- Top 1% of name-days: -734% of the gross P&L (12% of the absolute contributions); top 10 names: 265%.
- Returns clipped at ±30%: gross Sharpe 0.05 (return a year 0.11% against 0.11%).
- Against the market: long side 0.16% a year (Sharpe 0.12), short side -0.03% (Sharpe -0.02; positive = its names lagged the market); long share 123%. Raw: long 8.01%, short -7.91%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -667% | -0.72% | -0.74 | 0.35 |
| mid | 218% | 0.23% | 0.20 | 0.33 |
| high | 548% | 0.59% | 0.51 | 0.32 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| BCEI@2011-12-15 |  | 0.040% | 37.6% | 1590 |
| TGH@2007-10-10 | TGH | -0.040% | -36.9% | 2517 |
| TDSC@2004-01-02 | DDD | 0.038% | 35.5% | 2434 |
| PENN@2004-01-02 | PENN | 0.037% | 34.8% | 2517 |
| NVAX@2004-01-02 | NVAX | 0.037% | 34.4% | 985 |
| RUBI@2014-04-02 | MGNI | 0.036% | 33.6% | 944 |
| NVDA@2004-01-02 | NVDA | 0.036% | 33.4% | 2517 |
| MRNA@2018-12-07 | MRNA | 0.035% | 32.7% | 525 |
| MU@2004-01-02 | MU | 0.033% | 30.5% | 2517 |
| TSLA@2010-06-29 | TSLA | 0.032% | 29.6% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00145 | 171.6% | 0.2480% | 23.1% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | 0.00157 | 146.0% | 0.2293% | 21.4% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00076 | 230.9% | -0.1759% | -16.4% |  |
| 2018-09-18 | VKTX@2015-04-29 | VKTX | 0.00190 | 87.3% | 0.1659% | 15.5% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | -0.00119 | 130.0% | -0.1552% | -14.5% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00052 | 295.4% | -0.1537% | -14.3% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00072 | 199.7% | 0.1440% | 13.4% |  |
| 2013-01-31 | CLN@2004-01-02 | CLSN | 0.00165 | -81.2% | -0.1336% | -12.5% | yes |
| 2019-12-09 | ARQL@2004-01-02 | ARQL | 0.00123 | 103.9% | 0.1274% | 11.9% |  |
| 2021-05-07 | CCXI@2012-02-08 | CCXI | -0.00193 | -61.9% | 0.1197% | 11.2% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.03 | 0.35 | 0.55 |

## Trials

Trials in this window, every evaluation counted: **5,168**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
