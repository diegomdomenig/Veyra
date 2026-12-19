# r2_pa60_ll_dimson_multilag__1530_mkt

PA60 with the 15:30 lag 1 (industry + cluster), market + style.

Family PX-A, catalogue idea PA60; neutralisation: market+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.31** |
| Sharpe, gross, unsmoothed | 0.31 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.37 / 0.37 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.32 / 0.32 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 54% / 11% / 2% |
| rank IC (1 session ahead), mean | 0.0008 |
| IC information ratio, annualised | 0.24 |
| IC t-stat (Newey-West, 10 lags) | 0.77 |
| years with positive IC | 40% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0008 / 0.77 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.00 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | -0.04 |
| Sharpe, net of 5 bps/side, best-net half-life | -1.16 |
| Sharpe, net of 5 bps/side, best-gross half-life | -8.24 |
| Sharpe, net, traded one session later | -1.26 |
| Sharpe, net of the cost model ($100M) | -3.03 |
| annual return, net of 5 bps | -2.58% |
| daily turnover | 17.8% |
| cost-model cost a year | 6.43% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.65% / -0.73% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 86% |

## Two neutralisations

Headline: **market+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: market. Correlation of their daily gross P&L: 0.91.

| metric | **market+style** (headline) | market |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.31 | 0.41 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.31 | 0.41 |
| residual Sharpe after momentum and reversal | 0.37 | 0.38 |
| Sharpe, gross, returns clipped at ±30% | 0.32 | 0.42 |
| rank IC x 100 | 0.08 | 0.15 |
| IC t-stat | 0.77 | 1.28 |
| P&L t-stat, gross, unsmoothed | 1.00 | 1.30 |
| Sharpe, gross, best-net half-life | -0.04 | -0.02 |
| Sharpe, net of 5 bps/side, best-net half-life | -1.16 | -0.97 |
| best-net half-life | 60 | 60 |
| style R² | 0.06 | 0.07 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (market+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.31 | **0.37** | -0.03 | -0.01 | 0.01 |
| unsmoothed (h0) | 0.31 | 0.37 | -0.03 | -0.01 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.06 | -0.12 | -0.13 | 0.02 | -0.00 | -0.12 | 0.01 | 0.06 | -0.08 | -0.04 | 0.04 | 0.01 | 0.05 | 0.08 | -0.06 | 0.06 | -1.08 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -8.24 | 0.31 | -15.88% | 16.23% | 128.8% |
| 2 | -4.77 | 0.11 | -10.27% | 10.26% | 81.4% |
| 5 | -3.32 | 0.01 | -7.36% | 7.15% | 56.7% |
| 10 | -2.44 | 0.00 | -5.47% | 5.23% | 41.5% |
| 20 | -1.76 | 0.02 | -3.94% | 3.73% | 29.6% |
| 40 | -1.29 | 0.02 | -2.88% | 2.68% | 21.3% |
| 60 | -1.16 | -0.04 | -2.58% | 2.24% | 17.8% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.08 | 0.01 | -0.01 | -0.04 | 0.04 | -0.06 | 0.11 | 0.03 | 0.06 | -0.13 | 0.11 | 0.11 | 0.08 | -0.02 | 0.03 | 0.17 | 0.08 | -0.07 | 0.23 | -0.25 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.34 | 0.86 | -10.88 | 0.86 | -10.88 | 1.33 | -0.07 |
| 2013 | -0.19 | -0.51 | -13.54 | -0.51 | -13.54 | 0.75 | -0.67 |
| 2014 | 0.70 | 2.20 | -9.65 | 2.20 | -9.65 | -0.04 | -1.20 |
| 2015 | -0.21 | -0.57 | -10.89 | -0.57 | -10.89 | 0.49 | -0.52 |
| 2016 | -0.03 | -0.39 | -9.06 | -0.39 | -9.06 | -0.81 | -1.77 |
| 2017 | -0.10 | -0.80 | -13.69 | -0.80 | -13.69 | -0.73 | -2.21 |
| 2018 | -0.09 | -0.63 | -9.95 | -0.63 | -9.95 | -0.01 | -1.54 |
| 2019 | -0.43 | -1.45 | -12.00 | -1.45 | -12.00 | 1.58 | 0.23 |
| 2020 | 0.57 | 1.91 | -2.51 | 1.91 | -2.51 | -1.02 | -1.77 |
| 2021 | 0.24 | 0.54 | -8.49 | 0.54 | -8.49 | -0.63 | -1.66 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.31

- Top 1% of name-days: 54% of the gross P&L (11% of the absolute contributions); top 10 names: 2%.
- Returns clipped at ±30%: gross Sharpe 0.32 (return a year 0.60% against 0.60%).
- Against the market: long side 0.45% a year (Sharpe 0.36), short side 0.16% (Sharpe 0.13; positive = its names lagged the market); long share 74%. Raw: long 8.33%, short -7.73%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 108% | 0.65% | 0.71 | 0.32 |
| mid | 21% | 0.13% | 0.15 | 0.33 |
| high | -29% | -0.18% | -0.20 | 0.35 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| PENN@2004-01-02 | PENN | 0.039% | 6.4% | 2496 |
| X@2004-01-02 | X | -0.037% | -6.1% | 2517 |
| AMBC@2013-05-01 | AMBC | 0.032% | 5.3% | 1799 |
| PTCT@2013-06-20 | PTCT | 0.031% | 5.1% | 1676 |
| ITMN@2004-01-02 | ITMN | -0.027% | -4.5% | 678 |
| AVII@2004-01-02 | SRPT | -0.027% | -4.5% | 2145 |
| GDOT@2010-07-22 | GDOT | 0.026% | 4.4% | 2489 |
| CREE@2004-01-02 | WOLF | 0.026% | 4.2% | 2516 |
| AL@2011-04-19 | AL | -0.025% | -4.1% | 2275 |
| REGI@2012-01-19 | REGI | -0.025% | -4.1% | 1964 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-02-25 | ITMN@2004-01-02 | ITMN | -0.00162 | 170.8% | -0.2767% | -4.6% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00072 | 295.4% | 0.2128% | 3.5% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | 0.00086 | 193.5% | 0.1669% | 2.8% |  |
| 2019-02-25 | ONCE@2015-01-30 | ONCE | -0.00125 | 120.1% | -0.1496% | -2.5% |  |
| 2021-10-08 | CCXI@2012-02-08 | CCXI | -0.00110 | 96.0% | -0.1052% | -1.7% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | -0.00062 | 168.1% | -0.1046% | -1.7% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | -0.00065 | 151.2% | -0.0990% | -1.6% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | 0.00081 | 119.6% | 0.0970% | 1.6% |  |
| 2016-01-29 | GGC@2004-01-02 | AXLL | -0.00116 | 83.0% | -0.0964% | -1.6% |  |
| 2021-11-18 | DRNA@2014-01-30 | DRNA | -0.00122 | 78.7% | -0.0957% | -1.6% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.15 | 0.03 | 0.03 |

## Trials

Trials in this window, every evaluation counted: **90,449**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
