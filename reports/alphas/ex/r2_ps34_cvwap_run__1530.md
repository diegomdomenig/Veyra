# r2_ps34_cvwap_run__1530

Main on the 15:30 panel: c of t to 15:30 (last_1530 / vwap_1530), then full days t-1 .. t-4.

Family PS, catalogue idea PS34; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=2)** | **1.21** |
| Sharpe, gross, unsmoothed | 1.03 |
| Sharpe, gross, after momentum and reversal (h=2 / h0) | 0.96 / 0.69 |
| Sharpe, gross, returns clipped at ±30% (h=2 / h0) | 1.24 / 1.07 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 63% / 12% / -5% |
| rank IC (1 session ahead), mean | 0.0021 |
| IC information ratio, annualised | 0.61 |
| IC t-stat (Newey-West, 10 lags) | 1.64 |
| years with positive IC | 80% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0021 / 1.64 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.79 |
| best-net smoothing half-life (sessions) | 10 |
| Sharpe, gross, best-net half-life | 1.02 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.03 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.62 |
| Sharpe, net, traded one session later | -0.19 |
| Sharpe, net of the cost model ($100M) | -1.33 |
| annual return, net of 5 bps | 0.07% |
| daily turnover | 18.8% |
| cost-model cost a year | 5.90% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.70% / 0.99% |
| beta to the equal-weighted market | 0.04 |
| universe coverage | 98% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.91.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.21 | 0.93 |
| best-gross half-life | 2 | 2 |
| Sharpe, gross, unsmoothed | 1.03 | 0.75 |
| residual Sharpe after momentum and reversal | 0.96 | 0.65 |
| Sharpe, gross, returns clipped at ±30% | 1.24 | 0.95 |
| rank IC x 100 | 0.21 | 0.30 |
| IC t-stat | 1.64 | 1.90 |
| P&L t-stat, gross, unsmoothed | 2.79 | 2.32 |
| Sharpe, gross, best-net half-life | 1.02 | 0.73 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.03 | 0.06 |
| best-net half-life | 10 | 10 |
| style R² | 0.58 | 0.61 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=2) | 1.21 | **0.96** | -0.00 | 0.58 | 0.62 |
| unsmoothed (h0) | 1.03 | 0.69 | 0.01 | 0.47 | 0.39 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.31 | 0.29 | 0.11 | -0.11 | 0.06 | 0.29 | -0.15 | -0.69 | -0.04 | -0.20 | 0.08 | 0.21 | 0.13 | 0.13 | 0.02 | 0.58 | -1.17 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -2.58 | 1.03 | -7.24% | 9.89% | 78.5% |
| 2 | -0.62 | 1.21 | -1.73% | 4.83% | 38.4% |
| 5 | -0.13 | 1.17 | -0.36% | 3.26% | 25.9% |
| 10 | 0.03 | 1.02 | 0.07% | 2.36% | 18.8% |
| 20 | -0.01 | 0.73 | -0.01% | 1.70% | 13.5% |
| 40 | -0.11 | 0.44 | -0.30% | 1.24% | 9.9% |
| 60 | -0.16 | 0.30 | -0.46% | 1.05% | 8.3% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.21 | 0.03 | 0.07 | 0.05 | -0.04 | -0.04 | -0.03 | -0.09 | -0.04 | -0.02 | 0.08 | 0.18 | 0.11 | 0.03 | 0.02 | 0.01 | -0.06 | -0.14 | -0.15 | -0.25 |

## By year

Sharpe gross / net at the best-gross half-life (h=2), unsmoothed (h0) and at the best-net half-life (h=10).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.40 | 0.66 | -2.67 | -0.16 | -6.68 | 1.54 | -0.11 |
| 2013 | -0.06 | 1.81 | -2.23 | 0.96 | -6.52 | 1.21 | -0.85 |
| 2014 | 0.03 | 0.58 | -1.94 | 0.35 | -4.85 | 0.22 | -1.06 |
| 2015 | 0.60 | 1.92 | -0.44 | 2.10 | -2.52 | 0.60 | -0.54 |
| 2016 | 0.26 | 1.19 | -1.39 | 1.68 | -3.21 | 0.77 | -0.60 |
| 2017 | 0.44 | 0.76 | -2.30 | 1.03 | -5.09 | 0.21 | -1.29 |
| 2018 | 0.05 | 0.53 | -2.69 | 1.07 | -5.57 | -0.06 | -1.53 |
| 2019 | 0.29 | 0.70 | -2.04 | 0.24 | -4.91 | 2.05 | 0.68 |
| 2020 | 0.82 | 2.19 | 1.36 | 1.99 | 0.33 | 1.70 | 1.22 |
| 2021 | 0.07 | 1.61 | 0.03 | 0.81 | -2.20 | 1.87 | 0.97 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=2), gross Sharpe 1.21

- Top 1% of name-days: 63% of the gross P&L (12% of the absolute contributions); top 10 names: -5%.
- Returns clipped at ±30%: gross Sharpe 1.24 (return a year 3.32% against 3.36%).
- Against the market: long side 2.00% a year (Sharpe 1.27), short side 1.35% (Sharpe 1.02; positive = its names lagged the market); long share 60%. Raw: long 9.88%, short -6.52%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 32% | 1.07% | 0.86 | 0.33 |
| mid | 43% | 1.45% | 1.20 | 0.34 |
| high | 25% | 0.84% | 0.71 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| CZR@2012-02-08 |  | -0.035% | -1.1% | 1822 |
| PBYI@2012-10-19 | PBYI | -0.035% | -1.0% | 1951 |
| KMRT@2004-01-02 | SHLD | -0.031% | -0.9% | 1490 |
| STRP@2013-08-01 |  | -0.029% | -0.9% | 565 |
| ALNY@2004-05-28 | ALNY | -0.028% | -0.8% | 2517 |
| PCR@2004-01-02 | TPC | 0.027% | 0.8% | 2517 |
| LL@2007-11-09 | LL | -0.027% | -0.8% | 2075 |
| DVN@2004-01-02 | DVN | -0.026% | -0.8% | 2517 |
| INSM@2004-01-02 | INSM | 0.025% | 0.8% | 2055 |
| AXSM@2015-11-19 | AXSM | -0.025% | -0.8% | 695 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00119 | 171.6% | 0.2035% | 0.6% |  |
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00055 | 281.1% | -0.1540% | -0.5% |  |
| 2021-07-26 | DNJR@2018-03-20 | BTBT | 0.00139 | 109.7% | 0.1524% | 0.5% |  |
| 2021-01-27 | GME@2004-01-02 | GME | -0.00110 | 134.8% | -0.1488% | -0.4% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | -0.00154 | 95.2% | -0.1468% | -0.4% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | 0.00114 | 119.6% | 0.1365% | 0.4% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | 0.00079 | 170.8% | 0.1346% | 0.4% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | 0.00080 | 168.1% | 0.1337% | 0.4% |  |
| 2021-02-24 | GME@2004-01-02 | GME | 0.00122 | 103.9% | 0.1270% | 0.4% |  |
| 2013-07-15 | LEAP@2005-06-29 | LEAP | -0.00112 | 112.4% | -0.1264% | -0.4% |  |

### Book at the unsmoothed (h=0), gross Sharpe 1.03

- Top 1% of name-days: 42% of the gross P&L (12% of the absolute contributions); top 10 names: -9%.
- Returns clipped at ±30%: gross Sharpe 1.07 (return a year 2.89% against 2.90%).
- Against the market: long side 1.46% a year (Sharpe 0.92), short side 1.45% (Sharpe 1.08; positive = its names lagged the market); long share 50%. Raw: long 9.34%, short -6.44%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 40% | 1.16% | 0.95 | 0.33 |
| mid | 40% | 1.16% | 0.93 | 0.34 |
| high | 20% | 0.57% | 0.51 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| WTW@2004-01-02 | WW | -0.045% | -1.5% | 2411 |
| MBI@2004-01-02 | MBI | -0.038% | -1.3% | 2517 |
| STRP@2013-08-01 |  | -0.035% | -1.2% | 564 |
| RAD@2004-01-02 | RAD | -0.029% | -1.0% | 1488 |
| OMER@2009-10-08 | OMER | -0.028% | -1.0% | 1742 |
| ICPT@2012-10-11 | ICPT | -0.027% | -0.9% | 2013 |
| ZAGG@2009-11-10 | ZAGG | 0.027% | 0.9% | 1087 |
| KMRT@2004-01-02 | SHLD | -0.027% | -0.9% | 1490 |
| LL@2007-11-09 | LL | -0.027% | -0.9% | 2075 |
| PBYI@2012-10-19 | PBYI | -0.026% | -0.9% | 1951 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-01-27 | GME@2004-01-02 | GME | -0.00188 | 134.8% | -0.2536% | -0.9% |  |
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00067 | 281.1% | -0.1892% | -0.7% |  |
| 2021-07-26 | DNJR@2018-03-20 | BTBT | 0.00139 | 109.7% | 0.1523% | 0.5% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00072 | 199.7% | 0.1435% | 0.5% |  |
| 2018-10-30 | ESIO@2004-01-02 | ESIO | -0.00137 | 91.1% | -0.1250% | -0.4% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | -0.00094 | 130.4% | -0.1232% | -0.4% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | 0.00101 | 119.6% | 0.1208% | 0.4% |  |
| 2020-04-06 | IMMU@2004-01-02 | IMMU | -0.00115 | 99.8% | -0.1149% | -0.4% |  |
| 2020-03-19 | GES@2004-01-02 | GES | 0.00088 | 124.5% | 0.1102% | 0.4% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | -0.00082 | 130.0% | -0.1072% | -0.4% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.02 | 0.27 | 0.34 |

## Trials

Trials in this window, every evaluation counted: **81,461**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
