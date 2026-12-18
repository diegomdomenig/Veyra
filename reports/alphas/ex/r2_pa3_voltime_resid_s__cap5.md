# r2_pa3_voltime_resid_s__cap5

PA3 with the trading-time weight capped at 5.

Family PX-A, catalogue idea PA3; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=2)** | **1.30** |
| Sharpe, gross, unsmoothed | 1.14 |
| Sharpe, gross, after momentum and reversal (h=2 / h0) | 1.07 / 0.84 |
| Sharpe, gross, returns clipped at ±30% (h=2 / h0) | 1.36 / 1.21 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 51% / 12% / 6% |
| rank IC (1 session ahead), mean | 0.0008 |
| IC information ratio, annualised | 0.35 |
| IC t-stat (Newey-West, 10 lags) | 0.96 |
| years with positive IC | 70% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0008 / 0.96 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.76 |
| best-net smoothing half-life (sessions) | 5 |
| Sharpe, gross, best-net half-life | 1.19 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.13 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.10 |
| Sharpe, net, traded one session later | 0.05 |
| Sharpe, net of the cost model ($100M) | -1.10 |
| annual return, net of 5 bps | 0.20% |
| daily turnover | 11.1% |
| cost-model cost a year | 3.30% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.79% / 1.05% |
| beta to the equal-weighted market | 0.02 |
| universe coverage | 98% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.77.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.30 | 1.13 |
| best-gross half-life | 2 | 2 |
| Sharpe, gross, unsmoothed | 1.14 | 1.02 |
| residual Sharpe after momentum and reversal | 1.07 | 1.00 |
| Sharpe, gross, returns clipped at ±30% | 1.36 | 1.17 |
| rank IC x 100 | 0.08 | 0.10 |
| IC t-stat | 0.96 | 1.16 |
| P&L t-stat, gross, unsmoothed | 2.76 | 2.81 |
| Sharpe, gross, best-net half-life | 1.19 | 0.93 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.13 | 0.26 |
| best-net half-life | 5 | 10 |
| style R² | 0.28 | 0.17 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=2) | 1.30 | **1.07** | -0.02 | 0.23 | 0.30 |
| unsmoothed (h0) | 1.14 | 0.84 | -0.00 | 0.28 | 0.36 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.30 | 0.28 | -0.01 | -0.09 | 0.06 | 0.16 | -0.08 | -0.45 | 0.03 | -0.17 | 0.07 | 0.15 | 0.12 | 0.12 | 0.00 | 0.28 | -0.58 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.54 | 1.14 | -2.64% | 4.35% | 34.5% |
| 2 | -0.10 | 1.30 | -0.16% | 1.97% | 15.6% |
| 5 | 0.13 | 1.19 | 0.20% | 1.40% | 11.1% |
| 10 | 0.10 | 0.97 | 0.16% | 1.14% | 9.1% |
| 20 | 0.02 | 0.75 | 0.04% | 0.98% | 7.8% |
| 40 | -0.03 | 0.57 | -0.05% | 0.85% | 6.8% |
| 60 | -0.04 | 0.50 | -0.07% | 0.79% | 6.3% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.08 | 0.13 | 0.16 | 0.16 | 0.15 | 0.13 | 0.10 | 0.10 | 0.09 | 0.12 | 0.12 | 0.06 | 0.06 | 0.01 | 0.02 | 0.02 | 0.01 | -0.04 | -0.04 | -0.04 |

## By year

Sharpe gross / net at the best-gross half-life (h=2), unsmoothed (h0) and at the best-net half-life (h=5).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.14 | 0.62 | -1.39 | 0.55 | -3.64 | 1.00 | -0.45 |
| 2013 | 0.24 | 1.65 | -0.78 | 1.79 | -3.08 | 1.11 | -0.69 |
| 2014 | 0.20 | 0.85 | -0.99 | 0.77 | -2.95 | 0.51 | -0.85 |
| 2015 | 0.19 | 1.73 | -0.16 | 1.71 | -2.13 | 1.20 | -0.16 |
| 2016 | -0.19 | 0.68 | -1.04 | 0.32 | -3.21 | 1.14 | -0.14 |
| 2017 | 0.40 | 2.44 | 0.21 | 2.29 | -2.50 | 2.58 | 0.99 |
| 2018 | 0.28 | 1.67 | -0.06 | 2.41 | -1.19 | 1.09 | -0.21 |
| 2019 | -0.34 | 0.53 | -1.33 | -0.41 | -4.30 | 0.82 | -0.51 |
| 2020 | 0.09 | 1.23 | 0.56 | 1.25 | 0.05 | 0.96 | 0.43 |
| 2021 | 0.03 | 2.97 | 1.66 | 2.27 | -0.24 | 2.85 | 1.83 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=2), gross Sharpe 1.30

- Top 1% of name-days: 51% of the gross P&L (12% of the absolute contributions); top 10 names: 6%.
- Returns clipped at ±30%: gross Sharpe 1.36 (return a year 2.07% against 2.06%).
- Against the market: long side 0.94% a year (Sharpe 1.12), short side 1.12% (Sharpe 1.30; positive = its names lagged the market); long share 46%. Raw: long 8.82%, short -6.76%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 24% | 0.50% | 0.52 | 0.34 |
| mid | 44% | 0.91% | 1.13 | 0.33 |
| high | 32% | 0.65% | 0.85 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| WRLD@2004-01-02 | WRLD | 0.030% | 1.5% | 2517 |
| SNTA@2007-02-06 | MDGL | 0.030% | 1.5% | 1319 |
| TGI@2004-01-02 | TGI | 0.027% | 1.3% | 2509 |
| WATT@2014-03-28 | WATT | 0.027% | 1.3% | 669 |
| INSM@2004-01-02 | INSM | 0.026% | 1.3% | 2054 |
| PTCT@2013-06-20 | PTCT | 0.026% | 1.3% | 1825 |
| OMER@2009-10-08 | OMER | -0.025% | -1.2% | 1742 |
| SNCR@2006-06-15 | SNCR | -0.025% | -1.2% | 1606 |
| GEB@2004-01-02 | INO | -0.024% | -1.2% | 1305 |
| TEX@2004-01-02 | TEX | 0.023% | 1.1% | 2499 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00104 | 281.1% | -0.2933% | -1.4% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | 0.00089 | 168.1% | 0.1492% | 0.7% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | -0.00096 | 151.2% | -0.1456% | -0.7% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00079 | 171.6% | 0.1354% | 0.7% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.00104 | 130.4% | 0.1351% | 0.7% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | 0.00112 | 119.6% | 0.1341% | 0.7% |  |
| 2020-03-19 | GES@2004-01-02 | GES | 0.00093 | 124.5% | 0.1160% | 0.6% |  |
| 2012-01-09 | INHX@2004-06-04 | INHX | 0.00077 | 140.1% | 0.1072% | 0.5% |  |
| 2019-08-01 | TCB@2004-01-02 | TCF | -0.00113 | 92.6% | -0.1051% | -0.5% |  |
| 2020-12-14 | ARVN@2018-09-27 | ARVN | -0.00108 | 95.1% | -0.1025% | -0.5% |  |

### Book at the unsmoothed (h=0), gross Sharpe 1.14

- Top 1% of name-days: 58% of the gross P&L (11% of the absolute contributions); top 10 names: 5%.
- Returns clipped at ±30%: gross Sharpe 1.21 (return a year 2.00% against 1.96%).
- Against the market: long side 0.95% a year (Sharpe 1.05), short side 1.01% (Sharpe 1.09; positive = its names lagged the market); long share 48%. Raw: long 8.83%, short -6.87%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 23% | 0.45% | 0.46 | 0.34 |
| mid | 42% | 0.82% | 1.00 | 0.33 |
| high | 35% | 0.69% | 0.85 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| SNTA@2007-02-06 | MDGL | 0.034% | 1.8% | 1311 |
| SNCR@2006-06-15 | SNCR | -0.030% | -1.5% | 1597 |
| GEB@2004-01-02 | INO | -0.026% | -1.3% | 1305 |
| TEX@2004-01-02 | TEX | 0.026% | 1.3% | 2474 |
| WATT@2014-03-28 | WATT | 0.026% | 1.3% | 665 |
| TGI@2004-01-02 | TGI | 0.024% | 1.3% | 2465 |
| CLVS@2011-11-16 | CLVS | 0.024% | 1.2% | 1906 |
| CSTE@2012-03-22 | CSTE | 0.024% | 1.2% | 1631 |
| OMER@2009-10-08 | OMER | -0.024% | -1.2% | 1734 |
| WRLD@2004-01-02 | WRLD | 0.023% | 1.2% | 2512 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00099 | 281.1% | -0.2783% | -1.4% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | 0.00093 | 168.1% | 0.1560% | 0.8% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | -0.00084 | 151.2% | -0.1269% | -0.6% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.00097 | 130.4% | 0.1268% | 0.6% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | -0.00061 | 199.7% | -0.1224% | -0.6% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | 0.00102 | 119.6% | 0.1224% | 0.6% |  |
| 2020-03-19 | GES@2004-01-02 | GES | 0.00092 | 124.5% | 0.1151% | 0.6% |  |
| 2021-01-27 | GME@2004-01-02 | GME | -0.00084 | 134.8% | -0.1128% | -0.6% |  |
| 2021-10-08 | CCXI@2012-02-08 | CCXI | -0.00111 | 96.0% | -0.1065% | -0.5% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00062 | 171.6% | 0.1063% | 0.5% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.10 | 0.05 | 0.27 |

## Trials

Trials in this window, every evaluation counted: **9,606**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
