# r2_ma16_foreign_overnight_gap__fxi_k3

Foreign overnight gap: the move a stock's within-industry exposures to market-purged country ETF returns imply from today's overnight country-ETF moves (the foreign sessions), the part not in its own open: ``__k3`` with FXI alone (OLS exposure).

Family MA, catalogue idea MA16; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.67** |
| Sharpe, gross, unsmoothed | 0.67 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.70 / 0.70 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.67 / 0.67 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 18% / 10% / 8% |
| rank IC (1 session ahead), mean | 0.0019 |
| IC information ratio, annualised | 0.65 |
| IC t-stat (Newey-West, 10 lags) | 2.16 |
| years with positive IC | 80% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0019 / 2.16 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.12 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | -0.33 |
| Sharpe, net of 5 bps/side, best-net half-life | -1.42 |
| Sharpe, net of 5 bps/side, best-gross half-life | -4.08 |
| Sharpe, net, traded one session later | -1.22 |
| Sharpe, net of the cost model ($100M) | -3.04 |
| annual return, net of 5 bps | -2.29% |
| daily turnover | 12.0% |
| cost-model cost a year | 4.27% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.38% / -0.91% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 84% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.76.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.67 | 0.60 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.67 | 0.60 |
| residual Sharpe after momentum and reversal | 0.70 | 0.62 |
| Sharpe, gross, returns clipped at ±30% | 0.67 | 0.61 |
| rank IC x 100 | 0.19 | 0.23 |
| IC t-stat | 2.16 | 1.84 |
| P&L t-stat, gross, unsmoothed | 2.12 | 1.95 |
| Sharpe, gross, best-net half-life | -0.33 | -0.11 |
| Sharpe, net of 5 bps/side, best-net half-life | -1.42 | -0.92 |
| best-net half-life | 60 | 60 |
| style R² | 0.04 | 0.11 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.67 | **0.70** | 0.01 | -0.02 | 0.01 |
| unsmoothed (h0) | 0.67 | 0.70 | 0.01 | -0.02 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.07 | -0.06 | -0.06 | -0.03 | -0.02 | -0.07 | 0.02 | 0.11 | -0.05 | 0.03 | 0.04 | -0.05 | -0.02 | -0.01 | -0.10 | 0.04 | -1.26 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -4.08 | 0.67 | -6.83% | 7.61% | 60.4% |
| 2 | -3.24 | 0.17 | -5.83% | 5.87% | 46.6% |
| 5 | -2.62 | 0.20 | -4.41% | 4.48% | 35.6% |
| 10 | -2.55 | -0.14 | -4.13% | 3.65% | 29.0% |
| 20 | -2.04 | -0.23 | -3.23% | 2.62% | 20.8% |
| 40 | -1.76 | -0.47 | -2.81% | 1.82% | 14.4% |
| 60 | -1.42 | -0.33 | -2.29% | 1.52% | 12.0% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.19 | 0.00 | 0.01 | -0.03 | -0.08 | 0.12 | 0.10 | 0.03 | -0.03 | -0.00 | 0.05 | 0.01 | -0.13 | 0.13 | 0.08 | -0.05 | -0.15 | -0.12 | 0.04 | 0.01 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.31 | 1.34 | -5.76 | 1.34 | -5.76 | -1.41 | -2.79 |
| 2013 | -0.14 | -0.42 | -6.46 | -0.42 | -6.46 | 1.26 | 0.12 |
| 2014 | 0.06 | 0.84 | -5.82 | 0.84 | -5.82 | -0.20 | -1.50 |
| 2015 | 0.23 | 0.28 | -6.54 | 0.28 | -6.54 | 0.95 | -0.72 |
| 2016 | 0.16 | 0.66 | -4.19 | 0.66 | -4.19 | -1.84 | -3.03 |
| 2017 | 0.20 | 0.89 | -4.04 | 0.89 | -4.04 | -2.18 | -4.07 |
| 2018 | 0.10 | 0.97 | -3.92 | 0.97 | -3.92 | 1.12 | 0.19 |
| 2019 | 0.89 | 2.65 | -1.85 | 2.65 | -1.85 | -0.29 | -1.73 |
| 2020 | 0.36 | 1.06 | -2.18 | 1.06 | -2.18 | 0.23 | -0.60 |
| 2021 | -0.29 | -1.15 | -4.80 | -1.15 | -4.80 | -1.05 | -1.70 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.67

- Top 1% of name-days: 18% of the gross P&L (10% of the absolute contributions); top 10 names: 8%.
- Returns clipped at ±30%: gross Sharpe 0.67 (return a year 1.02% against 1.03%).
- Against the market: long side 0.91% a year (Sharpe 0.76), short side 0.13% (Sharpe 0.11; positive = its names lagged the market); long share 88%. Raw: long 8.79%, short -7.76%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 17% | 0.17% | 0.24 | 0.30 |
| mid | 60% | 0.62% | 0.89 | 0.33 |
| high | 23% | 0.24% | 0.29 | 0.38 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| AVII@2004-01-02 | SRPT | -0.026% | -2.5% | 2010 |
| GME@2004-01-02 | GME | -0.024% | -2.4% | 2285 |
| HRTX@2014-01-23 | HRTX | 0.024% | 2.3% | 1299 |
| MRO@2004-01-02 | MRO | 0.023% | 2.3% | 2454 |
| BWA@2004-01-02 | BWA | 0.022% | 2.2% | 2517 |
| ERI@2014-09-22 | CZR | -0.022% | -2.2% | 858 |
| BBG@2004-12-10 | HPR | 0.022% | 2.1% | 1364 |
| NVCR@2015-10-02 | NVCR | 0.022% | 2.1% | 795 |
| LL@2007-11-09 | LL | 0.022% | 2.1% | 2075 |
| TRIP@2011-12-21 | TRIP | 0.022% | 2.1% | 1950 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-06-02 | AMC@2013-12-18 | AMC | -0.00175 | 95.2% | -0.1663% | -1.6% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00073 | 193.5% | -0.1413% | -1.4% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | 0.00092 | 119.6% | 0.1098% | 1.1% |  |
| 2021-11-29 | KRYS@2017-09-20 | KRYS | 0.00085 | 121.7% | 0.1034% | 1.0% |  |
| 2020-03-19 | PCR@2004-01-02 | TPC | -0.00154 | 65.2% | -0.1002% | -1.0% |  |
| 2019-02-25 | ONCE@2015-01-30 | ONCE | -0.00081 | 120.1% | -0.0968% | -0.9% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00040 | 230.9% | 0.0929% | 0.9% |  |
| 2020-03-09 | MTDR@2012-02-02 | MTDR | -0.00142 | -64.1% | 0.0909% | 0.9% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.00067 | 130.4% | 0.0880% | 0.9% |  |
| 2020-03-09 | SM@2004-01-02 | SM | -0.00142 | -61.3% | 0.0869% | 0.8% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.09 | 0.28 | 0.24 |

## Trials

Trials in this window, every evaluation counted: **34,974**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
