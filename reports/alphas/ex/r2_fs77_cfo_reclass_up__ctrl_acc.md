# r2_fs77_cfo_reclass_up__ctrl_acc

Control: -(net_income_ttm - cfo_ttm) / assets (clipped +-0.5), whole universe: low accruals long.

Family FU-S, catalogue idea FS77; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.98** |
| Sharpe, gross, unsmoothed | 0.98 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.95 / 0.95 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.95 / 0.95 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 39% / 13% / 1% |
| rank IC (1 session ahead), mean | 0.0019 |
| IC information ratio, annualised | 0.76 |
| IC t-stat (Newey-West, 10 lags) | 2.34 |
| years with positive IC | 70% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0019 / 2.34 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 3.11 |
| best-net smoothing half-life (sessions) | 0 |
| Sharpe, gross, best-net half-life | 0.98 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.56 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.56 |
| Sharpe, net, traded one session later | 0.42 |
| Sharpe, net of the cost model ($100M) | 0.05 |
| annual return, net of 5 bps | 0.89% |
| daily turnover | 3.3% |
| cost-model cost a year | 1.22% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.15% / 0.43% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 93% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.79.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.98 | 0.84 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.98 | 0.84 |
| residual Sharpe after momentum and reversal | 0.95 | 0.74 |
| Sharpe, gross, returns clipped at ±30% | 0.95 | 0.77 |
| rank IC x 100 | 0.19 | 0.04 |
| IC t-stat | 2.34 | 0.44 |
| P&L t-stat, gross, unsmoothed | 3.11 | 2.64 |
| Sharpe, gross, best-net half-life | 0.98 | 0.84 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.56 | 0.55 |
| best-net half-life | 0 | 0 |
| style R² | 0.18 | 0.46 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.98 | **0.95** | 0.08 | -0.02 | 0.05 |
| unsmoothed (h0) | 0.98 | 0.95 | 0.08 | -0.02 | 0.05 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.10 | -0.05 | 0.21 | -0.04 | -0.02 | 0.06 | 0.16 | 0.01 | -0.05 | 0.00 | -0.20 | -0.21 | -0.28 | -0.18 | 0.11 | 0.18 | 0.96 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.56 | 0.98 | 0.89% | 0.41% | 3.3% |
| 2 | 0.46 | 0.83 | 0.72% | 0.35% | 2.7% |
| 5 | 0.40 | 0.76 | 0.64% | 0.32% | 2.6% |
| 10 | 0.37 | 0.72 | 0.58% | 0.31% | 2.4% |
| 20 | 0.33 | 0.67 | 0.52% | 0.29% | 2.3% |
| 40 | 0.25 | 0.59 | 0.39% | 0.28% | 2.3% |
| 60 | 0.20 | 0.53 | 0.31% | 0.28% | 2.2% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.19 | 0.15 | 0.13 | 0.12 | 0.12 | 0.11 | 0.10 | 0.10 | 0.09 | 0.09 | 0.08 | 0.08 | 0.08 | 0.08 | 0.07 | 0.07 | 0.06 | 0.05 | 0.04 | 0.04 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=0).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.03 | 0.79 | 0.26 | 0.79 | 0.26 | 0.79 | 0.26 |
| 2013 | 0.10 | 1.33 | 0.76 | 1.33 | 0.76 | 1.33 | 0.76 |
| 2014 | 0.38 | 0.94 | 0.44 | 0.94 | 0.44 | 0.94 | 0.44 |
| 2015 | -0.02 | 0.68 | 0.21 | 0.68 | 0.21 | 0.68 | 0.21 |
| 2016 | 0.02 | 1.21 | 0.79 | 1.21 | 0.79 | 1.21 | 0.79 |
| 2017 | 0.34 | 1.65 | 1.21 | 1.65 | 1.21 | 1.65 | 1.21 |
| 2018 | 1.02 | 2.56 | 2.17 | 2.56 | 2.17 | 2.56 | 2.17 |
| 2019 | -0.24 | -0.33 | -0.77 | -0.33 | -0.77 | -0.33 | -0.77 |
| 2020 | -0.04 | -0.13 | -0.44 | -0.13 | -0.44 | -0.13 | -0.44 |
| 2021 | 0.32 | 1.86 | 1.47 | 1.86 | 1.47 | 1.86 | 1.47 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.98

- Top 1% of name-days: 39% of the gross P&L (13% of the absolute contributions); top 10 names: 1%.
- Returns clipped at ±30%: gross Sharpe 0.95 (return a year 1.46% against 1.55%).
- Against the market: long side 1.15% a year (Sharpe 0.85), short side 0.43% (Sharpe 0.37; positive = its names lagged the market); long share 73%. Raw: long 9.00%, short -7.45%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 20% | 0.31% | 0.36 | 0.34 |
| mid | 52% | 0.81% | 0.93 | 0.33 |
| high | 28% | 0.43% | 0.60 | 0.32 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| TSLA@2010-06-29 | TSLA | 0.057% | 3.7% | 2478 |
| NFLX@2004-01-02 | NFLX | -0.050% | -3.2% | 2517 |
| DXCM@2005-04-14 | DXCM | 0.046% | 3.0% | 2480 |
| ADPT@2014-06-25 | ADPT | 0.045% | 2.9% | 442 |
| TTD@2016-09-21 | TTD | -0.044% | -2.8% | 1070 |
| AMHC@2004-01-02 | TVTY | 0.043% | 2.7% | 2466 |
| ICPT@2012-10-11 | ICPT | 0.041% | 2.7% | 2014 |
| CVNA@2017-04-28 | CVNA | -0.040% | -2.6% | 903 |
| AMD@2004-01-02 | AMD | -0.040% | -2.6% | 1532 |
| RUN@2015-08-05 | RUN | -0.040% | -2.6% | 1300 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2012-10-11 | ICPT | 0.00131 | 281.1% | 0.3671% | 2.4% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | -0.00171 | 199.7% | -0.3416% | -2.2% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00142 | 171.6% | -0.2437% | -1.6% |  |
| 2012-06-22 | HNR@2004-01-02 | HNR | -0.00222 | 86.9% | -0.1932% | -1.2% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | 0.00098 | 168.1% | 0.1640% | 1.1% |  |
| 2013-11-12 | VNDA@2006-04-12 | VNDA | -0.00158 | 95.9% | -0.1512% | -1.0% |  |
| 2018-10-30 | ESIO@2004-01-02 | ESIO | -0.00165 | 91.1% | -0.1508% | -1.0% |  |
| 2014-03-21 | ECYT@2011-02-04 | ECYT | -0.00160 | 92.4% | -0.1475% | -1.0% |  |
| 2017-01-09 | ARIA@2004-01-02 | ARIA | -0.00179 | 72.9% | -0.1308% | -0.8% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | 0.00078 | 151.2% | 0.1183% | 0.8% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.04 | 0.35 | 0.13 |

## Trials

Trials in this window, every evaluation counted: **31,376**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
