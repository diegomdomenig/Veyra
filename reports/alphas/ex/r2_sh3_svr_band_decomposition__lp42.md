# r2_sh3_svr_band_decomposition__lp42

SH3: one frequency band of the off-exchange short ratio; E_h = exponentially weighted mean (truncated at min(6h, 1,000) sessions, 940 on dsv; valid days only) of q* = logit FINRA short ratio SV/TV minus its daily median; fast = E2 - E10, mid = E10 - E42, slow = E42 - E168, base = E168 ⟂ K (SH1's structural controls); raw = -band; FINRA files and bars through t-1; cumulative low-pass -(E42 ⟂ K): slow + base together.

Family SH, catalogue idea SH3; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=10)** | **0.85** |
| Sharpe, gross, unsmoothed | 0.83 |
| Sharpe, gross, after momentum and reversal (h=10 / h0) | 0.59 / 0.63 |
| Sharpe, gross, returns clipped at ±30% (h=10 / h0) | 0.86 / 0.87 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 5% / 11% / -9% |
| rank IC (1 session ahead), mean | 0.0008 |
| IC information ratio, annualised | 0.38 |
| IC t-stat (Newey-West, 10 lags) | 1.10 |
| years with positive IC | 70% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0008 / 1.10 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.42 |
| best-net smoothing half-life (sessions) | 20 |
| Sharpe, gross, best-net half-life | 0.84 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.53 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.51 |
| Sharpe, net, traded one session later | 0.50 |
| Sharpe, net of the cost model ($100M) | 0.26 |
| annual return, net of 5 bps | 0.88% |
| daily turnover | 2.2% |
| cost-model cost a year | 0.72% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.76% / 0.67% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 99% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.96.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.85 | 0.91 |
| best-gross half-life | 10 | 5 |
| Sharpe, gross, unsmoothed | 0.83 | 0.89 |
| residual Sharpe after momentum and reversal | 0.59 | 0.76 |
| Sharpe, gross, returns clipped at ±30% | 0.86 | 0.94 |
| rank IC x 100 | 0.08 | 0.14 |
| IC t-stat | 1.10 | 1.73 |
| P&L t-stat, gross, unsmoothed | 2.42 | 2.62 |
| Sharpe, gross, best-net half-life | 0.84 | 0.90 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.53 | 0.61 |
| best-net half-life | 20 | 20 |
| style R² | 0.26 | 0.28 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=10) | 0.85 | **0.59** | 0.10 | 0.11 | 0.14 |
| unsmoothed (h0) | 0.83 | 0.63 | 0.10 | 0.07 | 0.10 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.03 | -0.00 | -0.07 | -0.00 | 0.08 | -0.10 | 0.26 | -0.34 | 0.20 | 0.08 | -0.16 | 0.00 | 0.03 | 0.01 | 0.11 | 0.26 | 0.04 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.32 | 0.83 | 0.53% | 0.59% | 4.7% |
| 2 | 0.45 | 0.83 | 0.75% | 0.40% | 3.2% |
| 5 | 0.49 | 0.84 | 0.83% | 0.34% | 2.7% |
| 10 | 0.51 | 0.85 | 0.86% | 0.31% | 2.4% |
| 20 | 0.53 | 0.84 | 0.88% | 0.28% | 2.2% |
| 40 | 0.49 | 0.80 | 0.82% | 0.26% | 2.1% |
| 60 | 0.45 | 0.75 | 0.75% | 0.25% | 2.0% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.08 | 0.08 | 0.07 | 0.08 | 0.08 | 0.09 | 0.09 | 0.08 | 0.09 | 0.08 | 0.08 | 0.07 | 0.07 | 0.07 | 0.07 | 0.07 | 0.07 | 0.07 | 0.07 | 0.06 |

## By year

Sharpe gross / net at the best-gross half-life (h=10), unsmoothed (h0) and at the best-net half-life (h=20).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.23 | 2.41 | 1.89 | 2.34 | 1.51 | 2.37 | 1.88 |
| 2013 | -0.04 | 0.16 | -0.43 | 0.40 | -0.53 | 0.15 | -0.40 |
| 2014 | 0.31 | 2.46 | 1.99 | 2.83 | 2.10 | 2.27 | 1.83 |
| 2015 | 0.02 | 1.28 | 0.79 | 1.22 | 0.51 | 1.33 | 0.87 |
| 2016 | 0.29 | 1.15 | 0.80 | 1.21 | 0.69 | 1.12 | 0.78 |
| 2017 | 0.16 | 2.18 | 1.76 | 2.37 | 1.74 | 2.17 | 1.78 |
| 2018 | -0.49 | -0.15 | -0.52 | -0.21 | -0.73 | -0.16 | -0.51 |
| 2019 | 0.18 | 2.12 | 1.69 | 2.11 | 1.48 | 2.16 | 1.74 |
| 2020 | -0.26 | -0.79 | -1.00 | -1.18 | -1.48 | -0.76 | -0.96 |
| 2021 | 0.43 | 1.32 | 1.06 | 1.21 | 0.82 | 1.33 | 1.09 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=10), gross Sharpe 0.85

- Top 1% of name-days: 5% of the gross P&L (11% of the absolute contributions); top 10 names: -9%.
- Returns clipped at ±30%: gross Sharpe 0.86 (return a year 1.41% against 1.42%).
- Against the market: long side 0.80% a year (Sharpe 0.93), short side 0.63% (Sharpe 0.69; positive = its names lagged the market); long share 56%. Raw: long 8.66%, short -7.24%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 77% | 1.10% | 0.78 | 0.34 |
| mid | -2% | -0.03% | -0.02 | 0.34 |
| high | 25% | 0.35% | 0.50 | 0.32 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| CD@2004-01-02 | CAR | -0.040% | -2.8% | 2517 |
| TWP@2004-01-02 | TREX | -0.033% | -2.3% | 2517 |
| WAL@2005-06-30 | WAL | 0.032% | 2.2% | 2517 |
| W@2014-10-02 | W | -0.032% | -2.2% | 1573 |
| AMD@2004-01-02 | AMD | -0.032% | -2.2% | 1531 |
| NXPI@2010-08-06 | NXPI | 0.030% | 2.1% | 2517 |
| EXAS@2004-01-02 | EXAS | -0.030% | -2.1% | 2517 |
| SGMS@2004-01-02 | SGMS | -0.029% | -2.0% | 2517 |
| LOGI@2004-01-02 | LOGI | -0.027% | -1.9% | 2517 |
| PRTA@2012-12-21 | PRTA | 0.027% | 1.9% | 1910 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00098 | 230.9% | 0.2253% | 1.6% |  |
| 2021-11-29 | KRYS@2017-09-20 | KRYS | -0.00104 | 121.7% | -0.1266% | -0.9% |  |
| 2015-05-06 | GEVA@2011-11-04 | GEVA | -0.00108 | 112.2% | -0.1213% | -0.9% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00060 | 199.7% | 0.1193% | 0.8% |  |
| 2019-08-05 | ALLK@2018-07-19 | ALLK | -0.00106 | 110.5% | -0.1171% | -0.8% |  |
| 2014-01-09 | ICPT@2012-10-11 | ICPT | 0.00041 | 281.1% | 0.1151% | 0.8% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00065 | 171.6% | -0.1111% | -0.8% |  |
| 2019-12-03 | BOLD@2016-07-20 | BOLD | 0.00100 | 106.0% | 0.1058% | 0.7% |  |
| 2013-07-15 | LEAP@2005-06-29 | LEAP | -0.00091 | 112.4% | -0.1027% | -0.7% |  |
| 2021-12-27 | BBIO@2019-06-27 | BBIO | -0.00121 | -72.0% | 0.0872% | 0.6% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.83

- Top 1% of name-days: -6% of the gross P&L (11% of the absolute contributions); top 10 names: -6%.
- Returns clipped at ±30%: gross Sharpe 0.87 (return a year 1.41% against 1.37%).
- Against the market: long side 0.78% a year (Sharpe 0.90), short side 0.59% (Sharpe 0.66; positive = its names lagged the market); long share 57%. Raw: long 8.66%, short -7.29%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 73% | 1.00% | 0.72 | 0.34 |
| mid | -1% | -0.01% | -0.01 | 0.34 |
| high | 28% | 0.38% | 0.55 | 0.32 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| CD@2004-01-02 | CAR | -0.044% | -3.2% | 2517 |
| TWP@2004-01-02 | TREX | -0.033% | -2.4% | 2517 |
| AMD@2004-01-02 | AMD | -0.033% | -2.4% | 1531 |
| W@2014-10-02 | W | -0.031% | -2.3% | 1573 |
| WAL@2005-06-30 | WAL | 0.031% | 2.2% | 2517 |
| SGMS@2004-01-02 | SGMS | -0.031% | -2.2% | 2517 |
| NXPI@2010-08-06 | NXPI | 0.030% | 2.2% | 2517 |
| EXAS@2004-01-02 | EXAS | -0.028% | -2.1% | 2516 |
| HEES@2006-01-31 | HEES | 0.027% | 2.0% | 2411 |
| PRTA@2012-12-21 | PRTA | 0.026% | 1.9% | 1910 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00094 | 230.9% | 0.2174% | 1.6% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00080 | 171.6% | -0.1379% | -1.0% |  |
| 2021-11-29 | KRYS@2017-09-20 | KRYS | -0.00109 | 121.7% | -0.1331% | -1.0% |  |
| 2015-05-06 | GEVA@2011-11-04 | GEVA | -0.00110 | 112.2% | -0.1236% | -0.9% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00061 | 193.5% | -0.1184% | -0.9% |  |
| 2019-08-05 | ALLK@2018-07-19 | ALLK | -0.00106 | 110.5% | -0.1167% | -0.9% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00057 | 199.7% | 0.1147% | 0.8% |  |
| 2019-12-03 | BOLD@2016-07-20 | BOLD | 0.00100 | 106.0% | 0.1056% | 0.8% |  |
| 2013-07-15 | LEAP@2005-06-29 | LEAP | -0.00092 | 112.4% | -0.1038% | -0.8% |  |
| 2019-02-25 | ONCE@2015-01-30 | ONCE | -0.00086 | 120.1% | -0.1035% | -0.8% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.07 | 0.10 | 0.33 |

## Trials

Trials in this window, every evaluation counted: **24,656**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
