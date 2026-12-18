# r2_pa20_midspectrum_pc_flow__indmom_ctrl

Control: industry momentum, the 2-digit SIC members' mean 12-1 log return, bars to t-1; market-neutral (industry neutralisation would remove it).

Family PX-A, catalogue idea PA20; neutralisation: market+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=5)** | **0.60** |
| Sharpe, gross, unsmoothed | 0.60 |
| Sharpe, gross, after momentum and reversal (h=5 / h0) | 0.40 / 0.38 |
| Sharpe, gross, returns clipped at ±30% (h=5 / h0) | 0.56 / 0.55 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 16% / 12% / 8% |
| rank IC (1 session ahead), mean | 0.0069 |
| IC information ratio, annualised | 0.94 |
| IC t-stat (Newey-West, 10 lags) | 3.21 |
| years with positive IC | 80% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0069 / 3.21 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.97 |
| best-net smoothing half-life (sessions) | 10 |
| Sharpe, gross, best-net half-life | 0.60 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.46 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.45 |
| Sharpe, net, traded one session later | 0.46 |
| Sharpe, net of the cost model ($100M) | 0.34 |
| annual return, net of 5 bps | 2.10% |
| daily turnover | 2.9% |
| cost-model cost a year | 0.90% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.60% / 1.12% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 92% |

## Two neutralisations

Headline: **market+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: market. Correlation of their daily gross P&L: 0.93.

| metric | **market+style** (headline) | market |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.60 | 0.24 |
| best-gross half-life | 5 | 0 |
| Sharpe, gross, unsmoothed | 0.60 | 0.24 |
| residual Sharpe after momentum and reversal | 0.40 | 0.26 |
| Sharpe, gross, returns clipped at ±30% | 0.56 | 0.21 |
| rank IC x 100 | 0.69 | 0.62 |
| IC t-stat | 3.21 | 2.27 |
| P&L t-stat, gross, unsmoothed | 1.97 | 0.79 |
| Sharpe, gross, best-net half-life | 0.60 | 0.23 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.46 | 0.13 |
| best-net half-life | 10 | 10 |
| style R² | 0.56 | 0.59 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (market+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=5) | 0.60 | **0.40** | 0.69 | -0.01 | 0.75 |
| unsmoothed (h0) | 0.60 | 0.38 | 0.70 | -0.00 | 0.75 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.06 | -0.15 | 0.13 | 0.05 | -0.04 | 0.03 | 0.70 | 0.05 | 0.26 | 0.14 | -0.34 | -0.32 | -0.29 | -0.23 | 0.24 | 0.56 | 0.51 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.24 | 0.60 | 1.12% | 1.37% | 10.8% |
| 2 | 0.40 | 0.59 | 1.82% | 0.62% | 4.9% |
| 5 | 0.45 | 0.60 | 2.04% | 0.44% | 3.5% |
| 10 | 0.46 | 0.60 | 2.10% | 0.36% | 2.9% |
| 20 | 0.44 | 0.57 | 2.02% | 0.32% | 2.5% |
| 40 | 0.42 | 0.54 | 1.93% | 0.30% | 2.3% |
| 60 | 0.42 | 0.53 | 1.93% | 0.29% | 2.3% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.69 | 0.68 | 0.67 | 0.66 | 0.67 | 0.70 | 0.72 | 0.69 | 0.70 | 0.68 | 0.68 | 0.71 | 0.68 | 0.66 | 0.66 | 0.65 | 0.65 | 0.66 | 0.66 | 0.65 |

## By year

Sharpe gross / net at the best-gross half-life (h=5), unsmoothed (h0) and at the best-net half-life (h=10).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 1.22 | 1.87 | 1.64 | 1.73 | 1.17 | 1.86 | 1.65 |
| 2013 | 0.56 | 1.04 | 0.77 | 0.95 | 0.31 | 1.11 | 0.87 |
| 2014 | -0.08 | -0.06 | -0.27 | 0.25 | -0.24 | -0.24 | -0.44 |
| 2015 | 1.38 | 1.08 | 0.96 | 1.11 | 0.85 | 1.04 | 0.94 |
| 2016 | 0.17 | -0.48 | -0.68 | -0.26 | -0.73 | -0.62 | -0.80 |
| 2017 | -0.10 | -0.64 | -0.83 | -0.33 | -0.79 | -0.69 | -0.86 |
| 2018 | 0.97 | 1.17 | 0.97 | 1.16 | 0.66 | 1.14 | 0.97 |
| 2019 | 0.73 | 0.26 | 0.11 | 0.21 | -0.17 | 0.30 | 0.17 |
| 2020 | 1.77 | 1.27 | 1.18 | 1.05 | 0.86 | 1.39 | 1.30 |
| 2021 | 0.30 | 0.36 | 0.20 | 0.33 | -0.05 | 0.37 | 0.23 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=5), gross Sharpe 0.60

- Top 1% of name-days: 16% of the gross P&L (12% of the absolute contributions); top 10 names: 8%.
- Returns clipped at ±30%: gross Sharpe 0.56 (return a year 2.53% against 2.73%).
- Against the market: long side 1.62% a year (Sharpe 0.72), short side 1.12% (Sharpe 0.43; positive = its names lagged the market); long share 59%. Raw: long 9.49%, short -6.75%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 13% | 0.35% | 0.22 | 0.32 |
| mid | 47% | 1.30% | 0.77 | 0.32 |
| high | 40% | 1.09% | 0.61 | 0.35 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | 0.050% | 1.8% | 2285 |
| CLF@2004-01-02 | CLF | 0.039% | 1.4% | 2223 |
| FCX@2004-01-02 | FCX | 0.038% | 1.4% | 2497 |
| NVDA@2004-01-02 | NVDA | 0.037% | 1.4% | 2517 |
| CDE@2004-01-02 | CDE | 0.036% | 1.3% | 1968 |
| WLT@2004-01-02 | WLT | 0.033% | 1.2% | 670 |
| TROX@2012-06-18 | TROX | -0.032% | -1.2% | 1658 |
| RCL@2004-01-02 | RCL | -0.029% | -1.1% | 2517 |
| MAXR@2017-10-10 | MAXR | 0.029% | 1.0% | 693 |
| FLGT@2016-09-29 | FLGT | 0.028% | 1.0% | 442 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00116 | 199.7% | 0.2320% | 0.8% |  |
| 2014-01-09 | ICPT@2012-10-11 | ICPT | 0.00059 | 281.1% | 0.1657% | 0.6% |  |
| 2012-01-09 | INHX@2004-06-04 | INHX | 0.00113 | 140.1% | 0.1581% | 0.6% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00068 | 230.9% | 0.1572% | 0.6% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00051 | 295.4% | 0.1506% | 0.6% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00081 | 171.6% | 0.1386% | 0.5% |  |
| 2021-01-27 | GME@2004-01-02 | GME | 0.00096 | 134.8% | 0.1289% | 0.5% |  |
| 2021-06-02 | KOSS@2004-01-02 | KOSS | 0.00182 | 68.6% | 0.1248% | 0.5% |  |
| 2016-08-08 | MFRM@2011-11-18 | MFRM | -0.00108 | 114.4% | -0.1235% | -0.5% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | 0.00070 | 170.8% | 0.1194% | 0.4% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.60

- Top 1% of name-days: 13% of the gross P&L (12% of the absolute contributions); top 10 names: 10%.
- Returns clipped at ±30%: gross Sharpe 0.55 (return a year 2.52% against 2.74%).
- Against the market: long side 1.64% a year (Sharpe 0.72), short side 1.10% (Sharpe 0.42; positive = its names lagged the market); long share 60%. Raw: long 9.51%, short -6.77%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 13% | 0.36% | 0.22 | 0.32 |
| mid | 48% | 1.31% | 0.77 | 0.32 |
| high | 39% | 1.07% | 0.60 | 0.35 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | 0.050% | 1.8% | 2285 |
| CDE@2004-01-02 | CDE | 0.041% | 1.5% | 1968 |
| FCX@2004-01-02 | FCX | 0.037% | 1.4% | 2497 |
| CLF@2004-01-02 | CLF | 0.036% | 1.3% | 2223 |
| NVDA@2004-01-02 | NVDA | 0.035% | 1.3% | 2517 |
| TROX@2012-06-18 | TROX | -0.033% | -1.2% | 1658 |
| WLT@2004-01-02 | WLT | 0.032% | 1.2% | 670 |
| MAXR@2017-10-10 | MAXR | 0.030% | 1.1% | 693 |
| SIG@2004-11-16 | SIG | 0.030% | 1.1% | 2517 |
| UCTT@2004-03-25 | UCTT | 0.028% | 1.0% | 1196 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00112 | 199.7% | 0.2245% | 0.8% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00087 | 230.9% | 0.2020% | 0.7% |  |
| 2014-01-09 | ICPT@2012-10-11 | ICPT | 0.00059 | 281.1% | 0.1650% | 0.6% |  |
| 2012-01-09 | INHX@2004-06-04 | INHX | 0.00109 | 140.1% | 0.1527% | 0.6% |  |
| 2021-06-02 | KOSS@2004-01-02 | KOSS | 0.00199 | 68.6% | 0.1368% | 0.5% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00044 | 295.4% | 0.1291% | 0.5% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | 0.00071 | 170.8% | 0.1219% | 0.4% |  |
| 2015-05-06 | GEVA@2011-11-04 | GEVA | 0.00106 | 112.2% | 0.1188% | 0.4% |  |
| 2021-01-27 | GME@2004-01-02 | GME | 0.00087 | 134.8% | 0.1174% | 0.4% |  |
| 2016-08-08 | MFRM@2011-11-18 | MFRM | -0.00102 | 114.4% | -0.1165% | -0.4% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.42 | 0.64 | 1.03 |

## Trials

Trials in this window, every evaluation counted: **38,446**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
