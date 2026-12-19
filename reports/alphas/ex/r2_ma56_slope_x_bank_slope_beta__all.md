# r2_ma56_slope_x_bank_slope_beta__all

Slope x bank slope beta: within financials (SIC2 60-67), the stock's joint exposure to daily changes of the ten-year minus three-month Treasury slope (with the ten-year level; both purged of SPY, 700 sessions, through t-6) times the slope's state (its 126-session change over the deviation of such changes plus half its z-score, over 720 sessions, from yields known by t): all stocks, with the within-industry exposure Bw (B minus its SIC2 median).

Family MA, catalogue idea MA56; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.31** |
| Sharpe, gross, unsmoothed | -0.15 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.37 / -0.09 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.29 / -0.13 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 31% / 11% / 87% |
| rank IC (1 session ahead), mean | -0.0001 |
| IC information ratio, annualised | -0.02 |
| IC t-stat (Newey-West, 10 lags) | -0.07 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 2% |
| event IC (scored names only), mean / t-stat | 0.0000 / 0.04 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.47 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.31 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.08 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.08 |
| Sharpe, net, traded one session later | -0.08 |
| Sharpe, net of the cost model ($100M) | -0.34 |
| annual return, net of 5 bps | -0.12% |
| daily turnover | 2.5% |
| cost-model cost a year | 0.67% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.89% / -0.47% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.65.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.31 | -0.39 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | -0.15 | -0.76 |
| residual Sharpe after momentum and reversal | 0.37 | -0.40 |
| Sharpe, gross, returns clipped at ±30% | 0.29 | -0.39 |
| rank IC x 100 | -0.01 | -0.11 |
| IC t-stat | -0.07 | -1.05 |
| P&L t-stat, gross, unsmoothed | -0.47 | -2.39 |
| Sharpe, gross, best-net half-life | 0.31 | -0.39 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.08 | -0.64 |
| best-net half-life | 60 | 60 |
| style R² | 0.08 | 0.32 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.31 | **0.37** | 0.04 | -0.05 | 0.03 |
| unsmoothed (h0) | -0.15 | -0.09 | 0.04 | -0.05 | 0.03 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.03 | -0.07 | -0.05 | -0.06 | 0.08 | -0.11 | 0.11 | 0.17 | -0.05 | 0.06 | -0.02 | -0.11 | 0.02 | -0.08 | -0.03 | 0.08 | 0.05 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.95 | -0.15 | -1.43% | 0.96% | 7.6% |
| 2 | -0.68 | -0.03 | -1.00% | 0.72% | 5.7% |
| 5 | -0.67 | -0.09 | -0.98% | 0.60% | 4.8% |
| 10 | -0.61 | -0.08 | -0.89% | 0.53% | 4.2% |
| 20 | -0.45 | 0.02 | -0.64% | 0.42% | 3.3% |
| 40 | -0.20 | 0.22 | -0.28% | 0.34% | 2.7% |
| 60 | -0.08 | 0.31 | -0.12% | 0.31% | 2.5% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.01 | 0.04 | -0.00 | 0.01 | -0.04 | -0.05 | -0.02 | -0.01 | -0.04 | -0.05 | -0.03 | -0.00 | -0.00 | -0.01 | 0.01 | 0.01 | 0.02 | 0.04 | 0.03 | 0.01 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.11 | -0.85 | -1.36 | -1.05 | -1.75 | -0.85 | -1.36 |
| 2013 | 0.30 | 0.61 | -0.09 | 0.56 | -0.96 | 0.61 | -0.09 |
| 2014 | 0.10 | 0.69 | 0.07 | 0.50 | -1.72 | 0.69 | 0.07 |
| 2015 | -0.30 | 0.66 | 0.08 | -1.20 | -2.73 | 0.66 | 0.08 |
| 2016 | -0.34 | -1.11 | -1.37 | -0.90 | -1.26 | -1.11 | -1.37 |
| 2017 | 0.29 | 1.51 | 0.97 | 1.42 | 0.56 | 1.51 | 0.97 |
| 2018 | 0.07 | -0.29 | -0.75 | -0.03 | -0.95 | -0.29 | -0.75 |
| 2019 | -0.25 | 1.39 | 0.91 | -0.32 | -0.99 | 1.39 | 0.91 |
| 2020 | -0.29 | -0.36 | -0.69 | -1.44 | -2.04 | -0.36 | -0.69 |
| 2021 | 0.47 | 1.56 | 1.33 | 1.90 | 1.53 | 1.56 | 1.33 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.31

- Top 1% of name-days: 31% of the gross P&L (11% of the absolute contributions); top 10 names: 87%.
- Returns clipped at ±30%: gross Sharpe 0.29 (return a year 0.41% against 0.44%).
- Against the market: long side 0.89% a year (Sharpe 0.69), short side -0.47% (Sharpe -0.42; positive = its names lagged the market); long share 210%. Raw: long 8.77%, short -8.33%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 93% | 0.41% | 0.53 | 0.31 |
| mid | 2% | 0.01% | 0.01 | 0.32 |
| high | 5% | 0.02% | 0.03 | 0.37 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | 0.052% | 11.8% | 2285 |
| NTLA@2016-05-06 | NTLA | 0.043% | 9.6% | 606 |
| CPS@2013-10-17 | CPS | 0.041% | 9.2% | 963 |
| OMI@2004-01-02 | OMI | 0.038% | 8.6% | 2367 |
| X@2004-01-02 | X | 0.036% | 8.1% | 2517 |
| CLR@2007-05-15 | CLR | 0.036% | 8.1% | 2517 |
| ABFS@2004-01-02 | ARCB | 0.036% | 8.1% | 2517 |
| CLVS@2011-11-16 | CLVS | 0.036% | 8.1% | 1448 |
| CCw@2015-06-19 | CC | 0.035% | 8.0% | 921 |
| FCX@2004-01-02 | FCX | 0.034% | 7.7% | 2497 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00100 | 171.6% | -0.1715% | -3.9% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00064 | 230.9% | -0.1486% | -3.4% |  |
| 2016-06-27 | HTWR@2009-02-25 | HTWR | 0.00142 | 92.8% | 0.1322% | 3.0% |  |
| 2017-05-25 | BCRX@2004-01-02 | BCRX | 0.00417 | 31.2% | 0.1301% | 2.9% |  |
| 2016-06-29 | TSRO@2012-06-28 | TSRO | 0.00116 | 108.0% | 0.1254% | 2.8% |  |
| 2015-05-06 | GEVA@2011-11-04 | GEVA | 0.00107 | 112.2% | 0.1203% | 2.7% |  |
| 2020-03-17 | NVAX@2004-01-02 | NVAX | 0.00312 | 37.5% | 0.1168% | 2.6% |  |
| 2020-03-30 | OMI@2004-01-02 | OMI | 0.00222 | 52.3% | 0.1163% | 2.6% |  |
| 2021-01-27 | GME@2004-01-02 | GME | 0.00082 | 134.8% | 0.1106% | 2.5% |  |
| 2019-08-01 | TCB@2004-01-02 | TCF | 0.00116 | 92.6% | 0.1076% | 2.4% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.15

- Top 1% of name-days: 6% of the gross P&L (11% of the absolute contributions); top 10 names: -181%.
- Returns clipped at ±30%: gross Sharpe -0.13 (return a year -0.19% against -0.22%).
- Against the market: long side 0.42% a year (Sharpe 0.33), short side -0.65% (Sharpe -0.58; positive = its names lagged the market); long share -177%. Raw: long 8.29%, short -8.51%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -91% | 0.20% | 0.25 | 0.30 |
| mid | 48% | -0.11% | -0.15 | 0.33 |
| high | 143% | -0.32% | -0.39 | 0.37 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| NTLA@2016-05-06 | NTLA | 0.050% | -22.9% | 606 |
| CCw@2015-06-19 | CC | 0.046% | -20.8% | 921 |
| CPS@2013-10-17 | CPS | 0.044% | -19.9% | 963 |
| LE@2014-04-07 | LE | 0.040% | -18.1% | 1236 |
| SIG@2004-11-16 | SIG | 0.039% | -17.5% | 2517 |
| DDS@2004-01-02 | DDS | 0.038% | -17.3% | 2517 |
| CLR@2007-05-15 | CLR | 0.037% | -16.6% | 2517 |
| ABFS@2004-01-02 | ARCB | 0.036% | -16.3% | 2517 |
| GME@2004-01-02 | GME | 0.036% | -16.1% | 2285 |
| FLR@2004-01-02 | FLR | 0.034% | -15.6% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00129 | 171.6% | -0.2210% | 10.0% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00085 | 230.9% | -0.1964% | 8.9% |  |
| 2015-05-06 | GEVA@2011-11-04 | GEVA | 0.00114 | 112.2% | 0.1276% | -5.8% |  |
| 2016-06-29 | TSRO@2012-06-28 | TSRO | 0.00116 | 108.0% | 0.1249% | -5.7% |  |
| 2016-06-27 | HTWR@2009-02-25 | HTWR | 0.00118 | 92.8% | 0.1098% | -5.0% |  |
| 2021-01-27 | GME@2004-01-02 | GME | 0.00079 | 134.8% | 0.1060% | -4.8% |  |
| 2019-08-01 | TCB@2004-01-02 | TCF | 0.00109 | 92.6% | 0.1014% | -4.6% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | 0.00054 | 172.2% | 0.0934% | -4.2% |  |
| 2020-03-19 | PCR@2004-01-02 | TPC | 0.00140 | 65.2% | 0.0915% | -4.2% |  |
| 2021-06-28 | NTLA@2016-05-06 | NTLA | 0.00180 | 50.2% | 0.0906% | -4.1% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.04 | -0.07 | 0.02 |

## Trials

Trials in this window, every evaluation counted: **73,775**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
