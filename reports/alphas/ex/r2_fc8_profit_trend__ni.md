# r2_fc8_profit_trend__ni

The main slope on net_income_q / assets[1] (ROA trend).

Family FU-C, catalogue idea FC8; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.16** |
| Sharpe, gross, unsmoothed | 0.16 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | -0.16 / -0.16 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.16 / 0.16 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -248% / 13% / 34% |
| rank IC (1 session ahead), mean | 0.0037 |
| IC information ratio, annualised | 1.43 |
| IC t-stat (Newey-West, 10 lags) | 4.51 |
| years with positive IC | 90% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0037 / 4.51 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.49 |
| best-net smoothing half-life (sessions) | 0 |
| Sharpe, gross, best-net half-life | 0.16 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.23 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.23 |
| Sharpe, net, traded one session later | -0.34 |
| Sharpe, net of the cost model ($100M) | -0.68 |
| annual return, net of 5 bps | -0.40% |
| daily turnover | 3.3% |
| cost-model cost a year | 1.19% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.08% / 0.18% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 83% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.91.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.16 | -0.07 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.16 | -0.07 |
| residual Sharpe after momentum and reversal | -0.16 | -0.21 |
| Sharpe, gross, returns clipped at ±30% | 0.16 | -0.07 |
| rank IC x 100 | 0.37 | 0.38 |
| IC t-stat | 4.51 | 4.05 |
| P&L t-stat, gross, unsmoothed | 0.49 | -0.23 |
| Sharpe, gross, best-net half-life | 0.16 | -0.07 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.23 | -0.38 |
| best-net half-life | 0 | 0 |
| style R² | 0.46 | 0.51 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.16 | **-0.16** | 0.24 | 0.02 | 0.41 |
| unsmoothed (h0) | 0.16 | -0.16 | 0.24 | 0.02 | 0.41 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.07 | -0.17 | 0.04 | -0.02 | -0.01 | -0.01 | 0.58 | -0.08 | 0.28 | 0.14 | -0.24 | -0.23 | -0.04 | -0.14 | 0.37 | 0.46 | -0.80 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.23 | 0.16 | -0.40% | 0.42% | 3.3% |
| 2 | -0.29 | 0.06 | -0.50% | 0.36% | 2.8% |
| 5 | -0.33 | 0.01 | -0.57% | 0.34% | 2.7% |
| 10 | -0.36 | -0.02 | -0.61% | 0.33% | 2.6% |
| 20 | -0.37 | -0.04 | -0.62% | 0.31% | 2.5% |
| 40 | -0.32 | 0.01 | -0.54% | 0.31% | 2.4% |
| 60 | -0.25 | 0.07 | -0.43% | 0.30% | 2.4% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.37 | 0.34 | 0.33 | 0.31 | 0.30 | 0.30 | 0.31 | 0.30 | 0.28 | 0.28 | 0.28 | 0.26 | 0.26 | 0.25 | 0.25 | 0.25 | 0.24 | 0.24 | 0.24 | 0.24 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=0).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.94 | 1.53 | 1.09 | 1.53 | 1.09 | 1.53 | 1.09 |
| 2013 | 0.21 | -0.13 | -0.69 | -0.13 | -0.69 | -0.13 | -0.69 |
| 2014 | 0.52 | 0.88 | 0.28 | 0.88 | 0.28 | 0.88 | 0.28 |
| 2015 | 0.90 | 1.47 | 1.11 | 1.47 | 1.11 | 1.47 | 1.11 |
| 2016 | 0.12 | -1.94 | -2.32 | -1.94 | -2.32 | -1.94 | -2.32 |
| 2017 | 0.62 | 0.02 | -0.39 | 0.02 | -0.39 | 0.02 | -0.39 |
| 2018 | 0.12 | -0.13 | -0.61 | -0.13 | -0.61 | -0.13 | -0.61 |
| 2019 | -0.05 | -0.51 | -0.93 | -0.51 | -0.93 | -0.51 | -0.93 |
| 2020 | 0.06 | -0.03 | -0.30 | -0.03 | -0.30 | -0.03 | -0.30 |
| 2021 | 0.24 | 0.69 | 0.29 | 0.69 | 0.29 | 0.69 | 0.29 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.16

- Top 1% of name-days: -248% of the gross P&L (13% of the absolute contributions); top 10 names: 34%.
- Returns clipped at ±30%: gross Sharpe 0.16 (return a year 0.27% against 0.27%).
- Against the market: long side 0.08% a year (Sharpe 0.05), short side 0.18% (Sharpe 0.14; positive = its names lagged the market); long share 32%. Raw: long 7.95%, short -7.68%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -80% | -0.22% | -0.25 | 0.31 |
| mid | 10% | 0.03% | 0.03 | 0.33 |
| high | 170% | 0.46% | 0.49 | 0.37 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| SPWRA@2008-09-30 | SPWR | 0.059% | 21.9% | 2205 |
| TSRO@2012-06-28 |  | -0.057% | -21.2% | 1138 |
| ALNY@2004-05-28 | ALNY | -0.054% | -20.1% | 2366 |
| PTCT@2013-06-20 | PTCT | 0.051% | 19.1% | 1617 |
| EXAS@2004-01-02 | EXAS | 0.049% | 18.3% | 2127 |
| X@2004-01-02 | X | -0.048% | -17.8% | 2517 |
| WFR@2004-01-02 | SUNE | 0.047% | 17.4% | 671 |
| WTW@2004-01-02 | WW | 0.046% | 17.1% | 2263 |
| STRP@2013-08-01 |  | -0.045% | -16.8% | 565 |
| NIHD@2004-01-02 | NIHD | 0.043% | 16.0% | 420 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00117 | 295.4% | 0.3461% | 12.9% |  |
| 2012-05-07 | VRTX@2004-01-02 | VRTX | 0.00528 | 55.4% | 0.2921% | 10.9% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00099 | 230.9% | 0.2287% | 8.5% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | -0.00131 | 170.8% | -0.2233% | -8.3% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00129 | 171.6% | -0.2206% | -8.2% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00104 | 193.5% | -0.2020% | -7.5% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | -0.00124 | 151.2% | -0.1877% | -7.0% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00116 | 145.0% | 0.1677% | 6.3% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | -0.00092 | 168.1% | -0.1550% | -5.8% |  |
| 2012-01-31 | RSH@2004-01-02 | RSH | -0.00493 | -29.8% | 0.1470% | 5.5% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.19 | 0.35 | 0.51 |

## Trials

Trials in this window, every evaluation counted: **39,062**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
