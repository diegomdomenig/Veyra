# r2_ma16_foreign_overnight_gap__k3_mkt

Foreign overnight gap: the move a stock's within-industry exposures to market-purged country ETF returns imply from today's overnight country-ETF moves (the foreign sessions), the part not in its own open: ``__k3`` with the un-demeaned exposures B, market (and style) neutral.

Family MA, catalogue idea MA16; neutralisation: market+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.56** |
| Sharpe, gross, unsmoothed | 0.56 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.62 / 0.62 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.53 / 0.53 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 36% / 11% / 1% |
| rank IC (1 session ahead), mean | 0.0017 |
| IC information ratio, annualised | 0.41 |
| IC t-stat (Newey-West, 10 lags) | 1.33 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0017 / 1.33 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.78 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.38 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.23 |
| Sharpe, net of 5 bps/side, best-gross half-life | -3.88 |
| Sharpe, net, traded one session later | -0.29 |
| Sharpe, net of the cost model ($100M) | -1.10 |
| annual return, net of 5 bps | -0.62% |
| daily turnover | 11.1% |
| cost-model cost a year | 3.76% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.84% / 0.19% |
| beta to the equal-weighted market | -0.02 |
| universe coverage | 84% |

## Two neutralisations

Headline: **market+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: market. Correlation of their daily gross P&L: 0.82.

| metric | **market+style** (headline) | market |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.56 | 0.41 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.56 | 0.41 |
| residual Sharpe after momentum and reversal | 0.62 | 0.50 |
| Sharpe, gross, returns clipped at ±30% | 0.53 | 0.39 |
| rank IC x 100 | 0.17 | 0.18 |
| IC t-stat | 1.33 | 1.06 |
| P&L t-stat, gross, unsmoothed | 1.78 | 1.26 |
| Sharpe, gross, best-net half-life | 0.38 | 0.08 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.23 | -0.37 |
| best-net half-life | 60 | 60 |
| style R² | 0.15 | 0.29 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (market+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.56 | **0.62** | 0.01 | -0.05 | 0.01 |
| unsmoothed (h0) | 0.56 | 0.62 | 0.01 | -0.05 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.13 | -0.17 | 0.08 | -0.06 | 0.03 | -0.00 | 0.27 | 0.14 | 0.17 | 0.04 | -0.13 | -0.24 | -0.19 | -0.20 | 0.11 | 0.15 | -0.12 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -3.88 | 0.56 | -9.02% | 10.06% | 79.9% |
| 2 | -2.60 | 0.22 | -6.16% | 6.43% | 51.1% |
| 5 | -1.49 | 0.45 | -3.60% | 4.45% | 35.3% |
| 10 | -0.96 | 0.42 | -2.40% | 3.20% | 25.4% |
| 20 | -0.63 | 0.37 | -1.61% | 2.30% | 18.2% |
| 40 | -0.34 | 0.39 | -0.90% | 1.67% | 13.3% |
| 60 | -0.23 | 0.38 | -0.62% | 1.40% | 11.1% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.17 | -0.14 | -0.03 | 0.11 | 0.13 | 0.29 | 0.15 | 0.27 | 0.24 | 0.06 | 0.12 | -0.13 | -0.12 | 0.04 | 0.02 | 0.18 | 0.14 | 0.19 | 0.27 | -0.03 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.24 | 0.61 | -4.41 | 0.61 | -4.41 | 0.14 | -0.48 |
| 2013 | -0.25 | -0.48 | -7.43 | -0.48 | -7.43 | 1.49 | 0.68 |
| 2014 | -0.19 | 0.16 | -5.37 | 0.16 | -5.37 | 0.19 | -0.36 |
| 2015 | -0.13 | -0.27 | -5.06 | -0.27 | -5.06 | 0.35 | -0.21 |
| 2016 | -0.03 | -0.16 | -4.18 | -0.16 | -4.18 | -0.83 | -1.47 |
| 2017 | 0.49 | 1.17 | -3.83 | 1.17 | -3.83 | -1.13 | -2.02 |
| 2018 | 0.44 | 1.37 | -3.36 | 1.37 | -3.36 | 0.84 | 0.07 |
| 2019 | 0.84 | 1.51 | -2.79 | 1.51 | -2.79 | -1.59 | -2.43 |
| 2020 | 0.46 | 1.08 | -1.91 | 1.08 | -1.91 | 2.05 | 1.64 |
| 2021 | -0.18 | 0.11 | -4.05 | 0.11 | -4.05 | 1.44 | 0.88 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.56

- Top 1% of name-days: 36% of the gross P&L (11% of the absolute contributions); top 10 names: 1%.
- Returns clipped at ±30%: gross Sharpe 0.53 (return a year 1.21% against 1.29%).
- Against the market: long side 1.09% a year (Sharpe 0.76), short side 0.20% (Sharpe 0.14; positive = its names lagged the market); long share 85%. Raw: long 8.97%, short -7.69%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 8% | 0.10% | 0.11 | 0.31 |
| mid | 55% | 0.71% | 0.74 | 0.33 |
| high | 36% | 0.47% | 0.42 | 0.36 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| CLF@2004-01-02 | CLF | 0.056% | 4.3% | 2223 |
| FCX@2004-01-02 | FCX | 0.041% | 3.2% | 2497 |
| YELL@2004-01-02 | YRCW | -0.036% | -2.8% | 1386 |
| W@2014-10-02 | W | -0.034% | -2.6% | 1257 |
| VRTV@2014-07-02 | VRTV | -0.032% | -2.5% | 624 |
| LL@2007-11-09 | LL | -0.032% | -2.5% | 2075 |
| HIBB@2004-01-02 | HIBB | -0.032% | -2.5% | 2517 |
| LAYN@2004-01-02 | LAYN | 0.029% | 2.3% | 965 |
| CVI@2007-10-23 | CVI | 0.029% | 2.3% | 2517 |
| CLW@2008-12-17 | CLW | 0.029% | 2.2% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00116 | 171.6% | -0.1984% | -1.5% |  |
| 2021-01-27 | GME@2004-01-02 | GME | -0.00136 | 134.8% | -0.1833% | -1.4% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00069 | 230.9% | 0.1591% | 1.2% |  |
| 2021-02-24 | GME@2004-01-02 | GME | 0.00151 | 103.9% | 0.1565% | 1.2% |  |
| 2013-07-15 | LEAP@2005-06-29 | LEAP | -0.00112 | 112.4% | -0.1263% | -1.0% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | 0.00124 | 95.2% | 0.1184% | 0.9% |  |
| 2021-01-26 | GME@2004-01-02 | GME | -0.00123 | 92.7% | -0.1143% | -0.9% |  |
| 2020-03-19 | GES@2004-01-02 | GES | 0.00089 | 124.5% | 0.1105% | 0.9% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | 0.00084 | 119.6% | 0.1007% | 0.8% |  |
| 2020-03-24 | LACO@2004-01-02 | GDEN | -0.00183 | 51.8% | -0.0946% | -0.7% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.06 | 0.20 | 0.22 |

## Trials

Trials in this window, every evaluation counted: **34,792**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
