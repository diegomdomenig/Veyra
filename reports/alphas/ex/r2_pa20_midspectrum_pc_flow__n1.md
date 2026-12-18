# r2_pa20_midspectrum_pc_flow__n1

PA20 on the last session's factor returns (n = 1).

Family PX-A, catalogue idea PA20; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **-0.08** |
| Sharpe, gross, unsmoothed | -0.08 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.13 / 0.13 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | -0.04 / -0.04 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -101% / 12% / 73% |
| rank IC (1 session ahead), mean | -0.0003 |
| IC information ratio, annualised | -0.14 |
| IC t-stat (Newey-West, 10 lags) | -0.46 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | -0.0003 / -0.46 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.24 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | -0.18 |
| Sharpe, net of 5 bps/side, best-net half-life | -1.47 |
| Sharpe, net of 5 bps/side, best-gross half-life | -11.18 |
| Sharpe, net, traded one session later | -1.48 |
| Sharpe, net of the cost model ($100M) | -4.28 |
| annual return, net of 5 bps | -2.95% |
| daily turnover | 18.5% |
| cost-model cost a year | 8.36% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -0.34% / -0.01% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 99% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.94.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | -0.08 | 0.01 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | -0.08 | 0.01 |
| residual Sharpe after momentum and reversal | 0.13 | 0.20 |
| Sharpe, gross, returns clipped at ±30% | -0.04 | 0.04 |
| rank IC x 100 | -0.03 | -0.01 |
| IC t-stat | -0.46 | -0.20 |
| P&L t-stat, gross, unsmoothed | -0.24 | 0.05 |
| Sharpe, gross, best-net half-life | -0.18 | -0.16 |
| Sharpe, net of 5 bps/side, best-net half-life | -1.47 | -1.26 |
| best-net half-life | 60 | 60 |
| style R² | 0.24 | 0.35 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | -0.08 | **0.13** | -0.01 | -0.09 | 0.06 |
| unsmoothed (h0) | -0.08 | 0.13 | -0.01 | -0.09 | 0.06 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.11 | -0.17 | 0.01 | 0.01 | -0.04 | -0.06 | 0.39 | 0.21 | 0.09 | 0.20 | -0.13 | -0.22 | -0.10 | -0.12 | 0.09 | 0.24 | -1.59 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -11.18 | -0.08 | -17.05% | 16.68% | 132.4% |
| 2 | -6.60 | -0.51 | -11.25% | 10.13% | 80.4% |
| 5 | -4.67 | -0.58 | -8.20% | 6.93% | 55.0% |
| 10 | -3.58 | -0.58 | -6.32% | 5.05% | 40.1% |
| 20 | -2.60 | -0.43 | -4.71% | 3.67% | 29.1% |
| 40 | -1.86 | -0.31 | -3.57% | 2.72% | 21.6% |
| 60 | -1.47 | -0.18 | -2.95% | 2.33% | 18.5% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.03 | -0.01 | -0.03 | 0.02 | -0.09 | 0.03 | -0.00 | -0.02 | -0.07 | 0.01 | 0.05 | 0.04 | -0.03 | 0.08 | 0.08 | 0.11 | 0.02 | 0.12 | 0.02 | -0.12 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.06 | 0.36 | -16.19 | 0.36 | -16.19 | 0.03 | -1.60 |
| 2013 | -0.22 | -0.94 | -15.84 | -0.94 | -15.84 | 0.96 | -0.58 |
| 2014 | 0.17 | 1.24 | -14.08 | 1.24 | -14.08 | 0.19 | -1.38 |
| 2015 | -0.12 | -0.13 | -12.42 | -0.13 | -12.42 | 0.67 | -0.77 |
| 2016 | -0.08 | -0.29 | -13.35 | -0.29 | -13.35 | -2.29 | -3.95 |
| 2017 | 0.09 | 0.55 | -13.00 | 0.55 | -13.00 | 0.10 | -1.48 |
| 2018 | -0.27 | -1.74 | -15.20 | -1.74 | -15.20 | 1.59 | 0.17 |
| 2019 | 0.13 | 1.22 | -11.69 | 1.22 | -11.69 | -0.65 | -2.02 |
| 2020 | -0.06 | -0.09 | -6.62 | -0.09 | -6.62 | -0.96 | -1.76 |
| 2021 | 0.00 | -0.52 | -8.60 | -0.52 | -8.60 | -0.60 | -1.65 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe -0.08

- Top 1% of name-days: -101% of the gross P&L (12% of the absolute contributions); top 10 names: 73%.
- Returns clipped at ±30%: gross Sharpe -0.04 (return a year -0.07% against -0.11%).
- Against the market: long side -0.27% a year (Sharpe -0.25), short side 0.16% (Sharpe 0.14; positive = its names lagged the market); long share 240%. Raw: long 7.61%, short -7.72%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -455% | 0.52% | 0.58 | 0.35 |
| mid | 48% | -0.06% | -0.06 | 0.34 |
| high | 507% | -0.58% | -0.72 | 0.31 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| PBYI@2012-10-19 | PBYI | -0.048% | 42.0% | 1950 |
| NVAX@2004-01-02 | NVAX | 0.045% | -39.2% | 955 |
| WATT@2014-03-28 | WATT | -0.039% | 34.4% | 668 |
| AVII@2004-01-02 | SRPT | -0.039% | 33.9% | 2302 |
| OSTK@2004-01-02 | OSTK | 0.035% | -30.5% | 2171 |
| CLR@2007-05-15 | CLR | -0.031% | 27.2% | 2517 |
| PRTA@2012-12-21 | PRTA | -0.030% | 26.5% | 1908 |
| CSTM@2013-05-23 | CSTM | -0.030% | 26.0% | 1695 |
| ENDP@2004-01-02 | ENDP | 0.028% | -24.1% | 1939 |
| DB@2004-01-02 | DB | 0.027% | -23.7% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00090 | 295.4% | -0.2656% | 23.3% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | -0.00105 | 168.1% | -0.1759% | 15.4% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00070 | 230.9% | 0.1610% | -14.1% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00074 | 193.5% | -0.1432% | 12.5% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | -0.00085 | 151.2% | -0.1283% | 11.2% |  |
| 2021-07-26 | DNJR@2018-03-20 | BTBT | -0.00115 | 109.7% | -0.1267% | 11.1% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | -0.00103 | 119.6% | -0.1232% | 10.8% |  |
| 2021-10-08 | CCXI@2012-02-08 | CCXI | 0.00124 | 96.0% | 0.1192% | -10.4% |  |
| 2016-08-08 | MFRM@2011-11-18 | MFRM | 0.00096 | 114.4% | 0.1103% | -9.7% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | -0.00115 | 95.2% | -0.1100% | 9.6% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.08 | -0.00 | -0.25 |

## Trials

Trials in this window, every evaluation counted: **36,374**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
