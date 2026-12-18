# r2_fc8_profit_trend__cfo

The main slope on cfo_q / assets[1].

Family FU-C, catalogue idea FC8; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.26** |
| Sharpe, gross, unsmoothed | 0.26 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.11 / 0.11 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.33 / 0.33 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -171% / 13% / 44% |
| rank IC (1 session ahead), mean | 0.0043 |
| IC information ratio, annualised | 1.91 |
| IC t-stat (Newey-West, 10 lags) | 5.51 |
| years with positive IC | 80% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0043 / 5.51 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.84 |
| best-net smoothing half-life (sessions) | 0 |
| Sharpe, gross, best-net half-life | 0.26 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.19 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.19 |
| Sharpe, net, traded one session later | -0.39 |
| Sharpe, net of the cost model ($100M) | -0.73 |
| annual return, net of 5 bps | -0.29% |
| daily turnover | 3.5% |
| cost-model cost a year | 1.26% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.50% / -0.11% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 82% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.94.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.26 | 0.06 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.26 | 0.06 |
| residual Sharpe after momentum and reversal | 0.11 | 0.02 |
| Sharpe, gross, returns clipped at ±30% | 0.33 | 0.12 |
| rank IC x 100 | 0.43 | 0.44 |
| IC t-stat | 5.51 | 5.28 |
| P&L t-stat, gross, unsmoothed | 0.84 | 0.19 |
| Sharpe, gross, best-net half-life | 0.26 | 0.06 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.19 | -0.34 |
| best-net half-life | 0 | 0 |
| style R² | 0.30 | 0.34 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.26 | **0.11** | 0.17 | -0.01 | 0.25 |
| unsmoothed (h0) | 0.26 | 0.11 | 0.17 | -0.01 | 0.25 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.02 | -0.11 | 0.02 | -0.03 | 0.01 | -0.08 | 0.47 | 0.01 | 0.15 | 0.11 | -0.12 | -0.15 | 0.02 | -0.10 | 0.28 | 0.30 | -0.44 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.19 | 0.26 | -0.29% | 0.44% | 3.5% |
| 2 | -0.34 | 0.08 | -0.52% | 0.38% | 3.0% |
| 5 | -0.42 | -0.02 | -0.64% | 0.36% | 2.9% |
| 10 | -0.47 | -0.08 | -0.72% | 0.34% | 2.7% |
| 20 | -0.50 | -0.12 | -0.76% | 0.33% | 2.6% |
| 40 | -0.50 | -0.13 | -0.76% | 0.31% | 2.5% |
| 60 | -0.45 | -0.09 | -0.70% | 0.31% | 2.4% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.43 | 0.37 | 0.33 | 0.32 | 0.31 | 0.30 | 0.30 | 0.28 | 0.27 | 0.26 | 0.26 | 0.24 | 0.24 | 0.23 | 0.23 | 0.23 | 0.23 | 0.23 | 0.22 | 0.22 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=0).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.70 | 1.79 | 1.18 | 1.79 | 1.18 | 1.79 | 1.18 |
| 2013 | 0.44 | 1.14 | 0.51 | 1.14 | 0.51 | 1.14 | 0.51 |
| 2014 | 0.47 | 1.14 | 0.57 | 1.14 | 0.57 | 1.14 | 0.57 |
| 2015 | 0.88 | 1.84 | 1.36 | 1.84 | 1.36 | 1.84 | 1.36 |
| 2016 | 0.40 | -0.59 | -1.06 | -0.59 | -1.06 | -0.59 | -1.06 |
| 2017 | 0.88 | -0.21 | -0.64 | -0.21 | -0.64 | -0.21 | -0.64 |
| 2018 | 0.71 | 0.55 | 0.06 | 0.55 | 0.06 | 0.55 | 0.06 |
| 2019 | -0.27 | -0.97 | -1.45 | -0.97 | -1.45 | -0.97 | -1.45 |
| 2020 | -0.49 | -1.99 | -2.32 | -1.99 | -2.32 | -1.99 | -2.32 |
| 2021 | 0.59 | 1.79 | 1.39 | 1.79 | 1.39 | 1.79 | 1.39 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.26

- Top 1% of name-days: -171% of the gross P&L (13% of the absolute contributions); top 10 names: 44%.
- Returns clipped at ±30%: gross Sharpe 0.33 (return a year 0.49% against 0.40%).
- Against the market: long side 0.50% a year (Sharpe 0.36), short side -0.11% (Sharpe -0.09; positive = its names lagged the market); long share 129%. Raw: long 8.38%, short -7.98%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -78% | -0.31% | -0.36 | 0.32 |
| mid | 142% | 0.57% | 0.64 | 0.33 |
| high | 36% | 0.14% | 0.17 | 0.36 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| FSLR@2006-11-17 | FSLR | 0.055% | 13.8% | 2517 |
| TSRO@2012-06-28 |  | -0.052% | -13.0% | 1137 |
| STRP@2013-08-01 |  | -0.046% | -11.6% | 565 |
| ENPH@2012-03-30 | ENPH | 0.045% | 11.3% | 989 |
| CTRN@2005-05-18 | CTRN | 0.045% | 11.3% | 2096 |
| SPWRA@2008-09-30 | SPWR | 0.043% | 10.9% | 2205 |
| EXAS@2004-01-02 | EXAS | 0.043% | 10.7% | 2118 |
| ANR@2005-02-15 | ANR | 0.042% | 10.5% | 564 |
| AAOI@2013-09-26 | AAOI | 0.038% | 9.4% | 1525 |
| X@2004-01-02 | X | -0.036% | -9.1% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00097 | 295.4% | 0.2874% | 7.2% |  |
| 2012-05-07 | VRTX@2004-01-02 | VRTX | 0.00478 | 55.4% | 0.2645% | 6.6% |  |
| 2012-04-30 | BKS@2004-01-02 | BKS | 0.00484 | 51.7% | 0.2501% | 6.3% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00108 | 230.9% | 0.2492% | 6.2% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00135 | 171.6% | -0.2317% | -5.8% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | -0.00122 | 170.8% | -0.2075% | -5.2% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00104 | 193.5% | -0.2009% | -5.0% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | -0.00119 | 168.1% | -0.2001% | -5.0% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | -0.00122 | 145.0% | -0.1772% | -4.4% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | -0.00112 | 151.2% | -0.1686% | -4.2% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.38 | 0.52 | 0.46 |

## Trials

Trials in this window, every evaluation counted: **48,470**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
