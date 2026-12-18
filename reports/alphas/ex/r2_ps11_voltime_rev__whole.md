# r2_ps11_voltime_rev__whole

PS11 main with the boundary day taken whole.

Family PS, catalogue idea PS11; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.92** |
| Sharpe, gross, unsmoothed | 0.92 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.58 / 0.58 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.93 / 0.93 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 65% / 12% / 1% |
| rank IC (1 session ahead), mean | 0.0005 |
| IC information ratio, annualised | 0.13 |
| IC t-stat (Newey-West, 10 lags) | 0.38 |
| years with positive IC | 60% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0005 / 0.38 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.29 |
| best-net smoothing half-life (sessions) | 10 |
| Sharpe, gross, best-net half-life | 0.72 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.03 |
| Sharpe, net of 5 bps/side, best-gross half-life | -1.40 |
| Sharpe, net, traded one session later | -0.11 |
| Sharpe, net of the cost model ($100M) | -0.87 |
| annual return, net of 5 bps | 0.11% |
| daily turnover | 17.8% |
| cost-model cost a year | 5.50% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.54% / 1.07% |
| beta to the equal-weighted market | 0.07 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.90.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.92 | 0.71 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.92 | 0.71 |
| residual Sharpe after momentum and reversal | 0.58 | 0.25 |
| Sharpe, gross, returns clipped at ±30% | 0.93 | 0.72 |
| rank IC x 100 | 0.05 | 0.13 |
| IC t-stat | 0.38 | 0.67 |
| P&L t-stat, gross, unsmoothed | 2.29 | 1.92 |
| Sharpe, gross, best-net half-life | 0.72 | 0.36 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.03 | 0.01 |
| best-net half-life | 10 | 20 |
| style R² | 0.57 | 0.59 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.92 | **0.58** | 0.01 | 0.84 | 0.92 |
| unsmoothed (h0) | 0.92 | 0.58 | 0.01 | 0.84 | 0.92 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.36 | 0.37 | 0.06 | -0.13 | 0.07 | 0.28 | -0.26 | -0.61 | -0.06 | -0.28 | 0.16 | 0.26 | 0.17 | 0.18 | -0.02 | 0.57 | -1.02 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.40 | 0.92 | -4.59% | 7.35% | 58.3% |
| 2 | -0.44 | 0.83 | -1.51% | 4.12% | 32.7% |
| 5 | -0.15 | 0.76 | -0.52% | 2.96% | 23.5% |
| 10 | 0.03 | 0.72 | 0.11% | 2.25% | 17.8% |
| 20 | 0.03 | 0.54 | 0.10% | 1.68% | 13.3% |
| 40 | -0.08 | 0.29 | -0.34% | 1.26% | 10.0% |
| 60 | -0.17 | 0.14 | -0.73% | 1.09% | 8.6% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.05 | 0.03 | -0.01 | -0.14 | -0.11 | -0.07 | -0.07 | -0.02 | -0.04 | 0.07 | 0.07 | 0.03 | -0.07 | -0.15 | -0.06 | -0.02 | -0.02 | -0.02 | -0.08 | -0.10 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=10).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.26 | 2.33 | -2.63 | 2.33 | -2.63 | 1.72 | 0.55 |
| 2013 | 0.22 | 2.07 | -3.62 | 2.07 | -3.62 | -0.02 | -1.44 |
| 2014 | -0.32 | -0.60 | -4.31 | -0.60 | -4.31 | -0.48 | -1.38 |
| 2015 | -0.16 | 0.80 | -2.42 | 0.80 | -2.42 | -0.60 | -1.38 |
| 2016 | -0.36 | -0.38 | -3.76 | -0.38 | -3.76 | 1.37 | 0.41 |
| 2017 | 0.33 | 0.96 | -3.22 | 0.96 | -3.22 | 1.17 | -0.03 |
| 2018 | 0.28 | 1.36 | -2.50 | 1.36 | -2.50 | 0.23 | -0.84 |
| 2019 | -0.46 | -0.24 | -3.61 | -0.24 | -3.61 | 2.03 | 1.06 |
| 2020 | 0.75 | 2.29 | 1.27 | 2.29 | 1.27 | 1.07 | 0.76 |
| 2021 | 0.01 | 0.59 | -1.33 | 0.59 | -1.33 | 1.26 | 0.64 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.92

- Top 1% of name-days: 65% of the gross P&L (12% of the absolute contributions); top 10 names: 1%.
- Returns clipped at ±30%: gross Sharpe 0.93 (return a year 2.95% against 3.01%).
- Against the market: long side 1.69% a year (Sharpe 0.95), short side 1.32% (Sharpe 0.83; positive = its names lagged the market); long share 56%. Raw: long 9.58%, short -6.57%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 20% | 0.59% | 0.48 | 0.33 |
| mid | 42% | 1.27% | 0.94 | 0.34 |
| high | 38% | 1.15% | 0.87 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | -0.052% | -1.7% | 2285 |
| GCO@2004-01-02 | GCO | 0.029% | 1.0% | 2517 |
| CVI@2007-10-23 | CVI | -0.029% | -1.0% | 2517 |
| CRC@2014-12-01 | CRC | 0.027% | 0.9% | 943 |
| VRX@2004-01-02 | BHC | 0.026% | 0.9% | 2517 |
| BWS@2004-01-02 | CAL | 0.026% | 0.9% | 2517 |
| INSM@2004-01-02 | INSM | 0.026% | 0.9% | 2054 |
| ICPT@2012-10-11 | ICPT | -0.026% | -0.9% | 2013 |
| CLF@2004-01-02 | CLF | -0.025% | -0.8% | 2223 |
| CENX@2004-01-02 | CENX | 0.025% | 0.8% | 1972 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00099 | 171.6% | 0.1703% | 0.6% |  |
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00054 | 281.1% | -0.1522% | -0.5% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00096 | 145.0% | 0.1393% | 0.5% |  |
| 2021-01-27 | GME@2004-01-02 | GME | -0.00096 | 134.8% | -0.1299% | -0.4% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00042 | 295.4% | 0.1242% | 0.4% |  |
| 2016-06-29 | TSRO@2012-06-28 | TSRO | -0.00111 | 108.0% | -0.1203% | -0.4% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | 0.00094 | 119.6% | 0.1121% | 0.4% |  |
| 2021-01-26 | GME@2004-01-02 | GME | -0.00116 | 92.7% | -0.1073% | -0.4% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | 0.00054 | 193.5% | 0.1051% | 0.3% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | -0.00052 | 199.7% | -0.1031% | -0.3% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.23 | 0.09 | 0.28 |

## Trials

Trials in this window, every evaluation counted: **9,704**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
