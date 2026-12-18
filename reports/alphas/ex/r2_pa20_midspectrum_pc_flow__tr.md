# r2_pa20_midspectrum_pc_flow__tr

Transient baskets: continuation of the eigenportfolios of the last 63 sessions' PCA residual (top 15 out; components above the MP edge, at most 5, rebuilt every 5 sessions), 2-session factor moves over sd, own contribution removed; bars to t-1.

Family PX-A, catalogue idea PA20; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **-0.21** |
| Sharpe, gross, unsmoothed | -0.21 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.01 / 0.01 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | -0.26 / -0.26 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -1% / 12% / 17% |
| rank IC (1 session ahead), mean | -0.0007 |
| IC information ratio, annualised | -0.25 |
| IC t-stat (Newey-West, 10 lags) | -0.78 |
| years with positive IC | 40% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | -0.0007 / -0.78 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.81 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | -0.30 |
| Sharpe, net of 5 bps/side, best-net half-life | -1.36 |
| Sharpe, net of 5 bps/side, best-gross half-life | -6.15 |
| Sharpe, net, traded one session later | -1.33 |
| Sharpe, net of the cost model ($100M) | -3.46 |
| annual return, net of 5 bps | -2.72% |
| daily turnover | 14.9% |
| cost-model cost a year | 6.21% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -0.17% / -0.41% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 97% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.82.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | -0.21 | -0.22 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | -0.21 | -0.22 |
| residual Sharpe after momentum and reversal | 0.01 | -0.02 |
| Sharpe, gross, returns clipped at ±30% | -0.26 | -0.26 |
| rank IC x 100 | -0.07 | -0.08 |
| IC t-stat | -0.78 | -0.85 |
| P&L t-stat, gross, unsmoothed | -0.81 | -0.91 |
| Sharpe, gross, best-net half-life | -0.30 | -0.68 |
| Sharpe, net of 5 bps/side, best-net half-life | -1.36 | -1.46 |
| best-net half-life | 60 | 60 |
| style R² | 0.09 | 0.16 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | -0.21 | **0.01** | -0.05 | -0.13 | 0.07 |
| unsmoothed (h0) | -0.21 | 0.01 | -0.05 | -0.13 | 0.07 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.10 | -0.09 | -0.03 | 0.02 | -0.07 | -0.11 | 0.11 | 0.24 | -0.02 | 0.03 | -0.03 | -0.05 | 0.02 | -0.01 | 0.02 | 0.09 | -1.10 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -6.15 | -0.21 | -12.78% | 12.09% | 95.9% |
| 2 | -4.22 | -0.50 | -9.05% | 7.73% | 61.4% |
| 5 | -3.26 | -0.53 | -6.70% | 5.37% | 42.6% |
| 10 | -2.65 | -0.51 | -5.17% | 3.94% | 31.2% |
| 20 | -2.10 | -0.44 | -3.98% | 2.90% | 23.0% |
| 40 | -1.62 | -0.37 | -3.14% | 2.17% | 17.2% |
| 60 | -1.36 | -0.30 | -2.72% | 1.87% | 14.9% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.07 | -0.25 | -0.19 | 0.11 | 0.05 | -0.03 | 0.07 | 0.10 | -0.04 | -0.13 | -0.17 | -0.02 | 0.10 | 0.12 | 0.09 | -0.03 | -0.09 | 0.03 | -0.05 | 0.04 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.12 | 0.75 | -8.91 | 0.75 | -8.91 | -1.45 | -3.14 |
| 2013 | -0.13 | -0.40 | -10.27 | -0.40 | -10.27 | 0.74 | -1.07 |
| 2014 | 0.42 | 1.73 | -8.37 | 1.73 | -8.37 | -0.60 | -1.88 |
| 2015 | -0.26 | -1.30 | -8.72 | -1.30 | -8.72 | 0.52 | -0.87 |
| 2016 | 0.04 | -0.49 | -7.96 | -0.49 | -7.96 | -0.88 | -2.34 |
| 2017 | -0.14 | -1.04 | -9.40 | -1.04 | -9.40 | -0.85 | -2.22 |
| 2018 | -0.09 | -0.40 | -9.24 | -0.40 | -9.24 | -0.02 | -1.35 |
| 2019 | 0.14 | 0.02 | -8.24 | 0.02 | -8.24 | 0.22 | -1.02 |
| 2020 | -0.46 | -0.54 | -3.26 | -0.54 | -3.26 | -1.20 | -1.85 |
| 2021 | -0.31 | 0.16 | -4.76 | 0.16 | -4.76 | 0.57 | -0.15 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe -0.21

- Top 1% of name-days: -1% of the gross P&L (12% of the absolute contributions); top 10 names: 17%.
- Returns clipped at ±30%: gross Sharpe -0.26 (return a year -0.51% against -0.44%).
- Against the market: long side -0.50% a year (Sharpe -0.42), short side 0.06% (Sharpe 0.04; positive = its names lagged the market); long share 113%. Raw: long 7.38%, short -7.82%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 37% | -0.16% | -0.17 | 0.35 |
| mid | 37% | -0.16% | -0.15 | 0.34 |
| high | 26% | -0.12% | -0.12 | 0.32 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| CVNA@2017-04-28 | CVNA | -0.042% | 9.4% | 848 |
| LPSN@2004-01-02 | LPSN | -0.041% | 9.2% | 2508 |
| SPWRA@2008-09-30 | SPWR | 0.041% | -9.1% | 2221 |
| CNX@2004-01-02 | CNX | -0.033% | 7.3% | 1928 |
| PLAY@2014-10-10 | PLAY | 0.032% | -7.1% | 1518 |
| BAS@2005-12-09 | BAS | -0.031% | 6.9% | 1330 |
| MAXR@2017-10-10 | MAXR | -0.030% | 6.7% | 641 |
| TDCw@2007-09-12 | TDC | -0.030% | 6.7% | 2517 |
| ASPS@2009-08-10 | ASPS | 0.029% | -6.7% | 2150 |
| AVII@2004-01-02 | SRPT | 0.029% | -6.5% | 2248 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00109 | 295.4% | 0.3226% | -7.3% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | -0.00130 | 172.2% | -0.2237% | 5.1% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00101 | 171.6% | 0.1725% | -3.9% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00062 | 230.9% | 0.1425% | -3.2% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | 0.00080 | 168.1% | 0.1348% | -3.0% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | -0.00099 | 130.0% | -0.1289% | 2.9% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | -0.00089 | 145.0% | -0.1286% | 2.9% |  |
| 2019-10-10 | RARX@2016-10-26 | RARX | -0.00125 | 101.1% | -0.1267% | 2.9% |  |
| 2016-11-11 | PTCT@2013-06-20 | PTCT | -0.00138 | 88.3% | -0.1218% | 2.8% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | 0.00055 | 193.5% | 0.1056% | -2.4% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.09 | -0.04 | -0.13 |

## Trials

Trials in this window, every evaluation counted: **37,494**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
