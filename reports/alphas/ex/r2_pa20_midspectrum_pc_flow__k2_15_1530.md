# r2_pa20_midspectrum_pc_flow__k2_15_1530

Continuation of PCs 2-15 (market factor out) with the partial day t to 15:30 as the newer of the 2 days.

Family PX-A, catalogue idea PA20; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.62** |
| Sharpe, gross, unsmoothed | 0.62 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.81 / 0.81 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.62 / 0.62 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 54% / 13% / 4% |
| rank IC (1 session ahead), mean | 0.0006 |
| IC information ratio, annualised | 0.12 |
| IC t-stat (Newey-West, 10 lags) | 0.41 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0006 / 0.41 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.95 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.50 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.01 |
| Sharpe, net of 5 bps/side, best-gross half-life | -3.15 |
| Sharpe, net, traded one session later | -0.09 |
| Sharpe, net of the cost model ($100M) | -1.02 |
| annual return, net of 5 bps | -0.04% |
| daily turnover | 12.2% |
| cost-model cost a year | 5.08% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.96% / 0.78% |
| beta to the equal-weighted market | -0.03 |
| universe coverage | 99% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.86.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.62 | 0.76 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.62 | 0.76 |
| residual Sharpe after momentum and reversal | 0.81 | 0.95 |
| Sharpe, gross, returns clipped at ±30% | 0.62 | 0.75 |
| rank IC x 100 | 0.06 | 0.12 |
| IC t-stat | 0.41 | 0.63 |
| P&L t-stat, gross, unsmoothed | 1.95 | 2.33 |
| Sharpe, gross, best-net half-life | 0.50 | 0.30 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.01 | -0.05 |
| best-net half-life | 60 | 60 |
| style R² | 0.43 | 0.56 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.62 | **0.81** | -0.04 | -0.17 | 0.04 |
| unsmoothed (h0) | 0.62 | 0.81 | -0.04 | -0.17 | 0.04 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.16 | -0.24 | 0.01 | 0.11 | -0.05 | -0.05 | 0.49 | 0.28 | 0.29 | 0.17 | -0.30 | -0.33 | -0.23 | -0.23 | 0.19 | 0.43 | 0.05 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -3.15 | 0.62 | -10.46% | 12.27% | 97.4% |
| 2 | -1.74 | 0.44 | -5.89% | 7.12% | 56.5% |
| 5 | -1.15 | 0.33 | -3.95% | 4.82% | 38.2% |
| 10 | -0.75 | 0.34 | -2.57% | 3.47% | 27.5% |
| 20 | -0.40 | 0.40 | -1.36% | 2.48% | 19.7% |
| 40 | -0.15 | 0.45 | -0.50% | 1.81% | 14.4% |
| 60 | -0.01 | 0.50 | -0.04% | 1.54% | 12.2% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.06 | -0.04 | -0.22 | -0.00 | 0.09 | -0.02 | 0.09 | 0.12 | 0.16 | 0.10 | 0.06 | -0.02 | -0.04 | 0.11 | 0.29 | 0.07 | 0.03 | -0.16 | -0.19 | -0.05 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.10 | 0.67 | -5.07 | 0.67 | -5.07 | 0.04 | -0.80 |
| 2013 | -0.10 | 0.09 | -7.12 | 0.09 | -7.12 | 0.70 | -0.30 |
| 2014 | 0.31 | 1.81 | -3.36 | 1.81 | -3.36 | 1.77 | 1.22 |
| 2015 | -0.20 | -0.38 | -4.17 | -0.38 | -4.17 | 1.70 | 1.35 |
| 2016 | -0.57 | -0.47 | -4.37 | -0.47 | -4.37 | -0.21 | -0.88 |
| 2017 | 0.08 | 0.43 | -4.14 | 0.43 | -4.14 | 0.63 | -0.03 |
| 2018 | 0.31 | 0.62 | -4.07 | 0.62 | -4.07 | -0.47 | -1.14 |
| 2019 | 0.80 | 1.93 | -2.03 | 1.93 | -2.03 | -0.48 | -1.09 |
| 2020 | -0.03 | 1.12 | -0.96 | 1.12 | -0.96 | 0.90 | 0.62 |
| 2021 | -0.08 | 0.53 | -2.79 | 0.53 | -2.79 | -0.19 | -0.67 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.62

- Top 1% of name-days: 54% of the gross P&L (13% of the absolute contributions); top 10 names: 4%.
- Returns clipped at ±30%: gross Sharpe 0.62 (return a year 2.03% against 2.06%).
- Against the market: long side 1.02% a year (Sharpe 0.57), short side 1.04% (Sharpe 0.56; positive = its names lagged the market); long share 49%. Raw: long 8.90%, short -6.84%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 5% | 0.09% | 0.06 | 0.35 |
| mid | 52% | 1.08% | 0.75 | 0.34 |
| high | 43% | 0.89% | 0.63 | 0.31 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| CVNA@2017-04-28 | CVNA | 0.044% | 2.1% | 900 |
| AVAN@2008-04-07 | CLDX | 0.036% | 1.7% | 900 |
| AG@2010-12-15 | AG | -0.035% | -1.7% | 2238 |
| Z@2011-07-20 | Z | 0.035% | 1.7% | 2318 |
| TKMR@2010-11-15 | ABUS | -0.034% | -1.6% | 440 |
| PAAS@2004-01-02 | PAAS | -0.033% | -1.6% | 2517 |
| UNFI@2004-01-02 | UNFI | 0.033% | 1.6% | 2517 |
| W@2014-10-02 | W | 0.032% | 1.6% | 1572 |
| CROX@2006-02-08 | CROX | 0.032% | 1.6% | 2517 |
| AIR@2004-01-02 | AIR | -0.031% | -1.5% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00144 | 171.6% | 0.2472% | 1.2% |  |
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00075 | 281.1% | -0.2111% | -1.0% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | -0.00118 | 170.8% | -0.2013% | -1.0% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | -0.00130 | 151.2% | -0.1964% | -1.0% |  |
| 2018-10-30 | ESIO@2004-01-02 | ESIO | 0.00171 | 91.1% | 0.1558% | 0.8% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00066 | 230.9% | 0.1514% | 0.7% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00046 | 295.4% | -0.1367% | -0.7% |  |
| 2019-12-16 | AXSM@2015-11-19 | AXSM | -0.00193 | 70.5% | -0.1360% | -0.7% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | -0.00074 | 172.2% | -0.1277% | -0.6% |  |
| 2020-03-19 | PCR@2004-01-02 | TPC | 0.00196 | 65.2% | 0.1275% | 0.6% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.13 | 0.09 | -0.02 |

## Trials

Trials in this window, every evaluation counted: **37,816**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
