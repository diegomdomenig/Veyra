# r2_fc3_fund_breadth__tenq_x5

Magnitude composite of the four other 10-Q lines (turnover, receivables, inventory, CFO - NI; at least 2) minus its cross-sectional fit on the rank of the CFO change: do the other lines add to it?.

Family FU-C, catalogue idea FC3; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.64** |
| Sharpe, gross, unsmoothed | 0.64 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.54 / 0.54 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.59 / 0.59 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 12% / 12% / -0% |
| rank IC (1 session ahead), mean | 0.0026 |
| IC information ratio, annualised | 1.25 |
| IC t-stat (Newey-West, 10 lags) | 3.88 |
| years with positive IC | 90% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0026 / 3.88 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.98 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.60 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.24 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.07 |
| Sharpe, net, traded one session later | 0.24 |
| Sharpe, net of the cost model ($100M) | -0.12 |
| annual return, net of 5 bps | 0.37% |
| daily turnover | 2.5% |
| cost-model cost a year | 0.87% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.64% / 0.29% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 83% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.91.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.64 | 0.60 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.64 | 0.60 |
| residual Sharpe after momentum and reversal | 0.54 | 0.55 |
| Sharpe, gross, returns clipped at ±30% | 0.59 | 0.53 |
| rank IC x 100 | 0.26 | 0.23 |
| IC t-stat | 3.88 | 3.24 |
| P&L t-stat, gross, unsmoothed | 1.98 | 1.92 |
| Sharpe, gross, best-net half-life | 0.60 | 0.51 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.24 | 0.21 |
| best-net half-life | 60 | 60 |
| style R² | 0.29 | 0.41 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.64 | **0.54** | 0.15 | -0.01 | 0.23 |
| unsmoothed (h0) | 0.64 | 0.54 | 0.15 | -0.01 | 0.23 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.03 | -0.12 | 0.13 | -0.04 | 0.01 | 0.06 | 0.38 | -0.08 | 0.05 | 0.10 | -0.20 | -0.22 | -0.18 | -0.17 | 0.38 | 0.29 | 0.11 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.07 | 0.64 | 0.10% | 0.55% | 4.4% |
| 2 | 0.00 | 0.49 | 0.01% | 0.45% | 3.6% |
| 5 | -0.01 | 0.44 | -0.02% | 0.42% | 3.3% |
| 10 | 0.02 | 0.45 | 0.03% | 0.39% | 3.1% |
| 20 | 0.11 | 0.51 | 0.17% | 0.36% | 2.8% |
| 40 | 0.19 | 0.56 | 0.29% | 0.33% | 2.6% |
| 60 | 0.24 | 0.60 | 0.37% | 0.31% | 2.5% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.26 | 0.23 | 0.21 | 0.20 | 0.20 | 0.19 | 0.19 | 0.20 | 0.20 | 0.20 | 0.20 | 0.20 | 0.19 | 0.19 | 0.19 | 0.18 | 0.20 | 0.21 | 0.21 | 0.19 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.40 | 2.27 | 1.57 | 2.27 | 1.57 | 2.17 | 1.70 |
| 2013 | 0.31 | 1.02 | 0.27 | 1.02 | 0.27 | 0.63 | 0.15 |
| 2014 | 0.50 | 2.14 | 1.35 | 2.14 | 1.35 | 2.04 | 1.54 |
| 2015 | 0.36 | -0.20 | -0.83 | -0.20 | -0.83 | 0.58 | 0.16 |
| 2016 | 0.06 | -0.70 | -1.28 | -0.70 | -1.28 | -0.86 | -1.21 |
| 2017 | 0.65 | 2.15 | 1.59 | 2.15 | 1.59 | 1.25 | 0.93 |
| 2018 | 0.33 | 0.29 | -0.32 | 0.29 | -0.32 | 0.93 | 0.54 |
| 2019 | -0.24 | -0.28 | -0.95 | -0.28 | -0.95 | -1.89 | -2.36 |
| 2020 | 0.05 | -0.27 | -0.65 | -0.27 | -0.65 | -0.16 | -0.42 |
| 2021 | 0.20 | 1.55 | 0.96 | 1.55 | 0.96 | 2.29 | 1.94 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.64

- Top 1% of name-days: 12% of the gross P&L (12% of the absolute contributions); top 10 names: -0%.
- Returns clipped at ±30%: gross Sharpe 0.59 (return a year 0.80% against 0.90%).
- Against the market: long side 0.69% a year (Sharpe 0.65), short side 0.21% (Sharpe 0.24; positive = its names lagged the market); long share 77%. Raw: long 8.55%, short -7.66%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 15% | 0.14% | 0.17 | 0.33 |
| mid | 60% | 0.54% | 0.71 | 0.33 |
| high | 25% | 0.22% | 0.35 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| NFLX@2004-01-02 | NFLX | -0.051% | -5.7% | 2517 |
| TSLA@2010-06-29 | TSLA | 0.040% | 4.5% | 2478 |
| ADPT@2014-06-25 | ADPT | 0.038% | 4.3% | 442 |
| NVAX@2004-01-02 | NVAX | 0.038% | 4.3% | 985 |
| LPSN@2004-01-02 | LPSN | -0.035% | -3.9% | 2467 |
| REGN@2004-01-02 | REGN | -0.035% | -3.9% | 2517 |
| WLL@2004-01-02 | WLL | 0.034% | 3.7% | 1985 |
| GME@2004-01-02 | GME | -0.032% | -3.6% | 2285 |
| SNCR@2006-06-15 | SNCR | 0.031% | 3.5% | 1563 |
| RETA@2016-05-26 | RETA | -0.030% | -3.3% | 838 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00101 | 230.9% | 0.2334% | 2.6% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | 0.00121 | 172.2% | 0.2081% | 2.3% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | 0.00117 | 151.2% | 0.1763% | 2.0% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | 0.00114 | 130.0% | 0.1487% | 1.7% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | -0.00084 | 168.1% | -0.1405% | -1.6% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | 0.00075 | 170.8% | 0.1287% | 1.4% |  |
| 2021-06-08 | IPOC@2020-06-12 | CLOV | -0.00146 | 85.8% | -0.1253% | -1.4% |  |
| 2019-12-09 | ARQL@2004-01-02 | ARQL | -0.00117 | 103.9% | -0.1214% | -1.4% |  |
| 2016-08-08 | MFRM@2011-11-18 | MFRM | 0.00098 | 114.4% | 0.1115% | 1.2% |  |
| 2013-02-25 | AFFY@2006-12-15 | AFFY | 0.00128 | -85.4% | -0.1088% | -1.2% | yes |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.16 | 0.38 | 0.23 |

## Trials

Trials in this window, every evaluation counted: **59,936**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
