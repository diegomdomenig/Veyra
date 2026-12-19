# r2_fq88_qmj_legs__ctrl_npu

Control (PAY component, FQ58b): (dividends + buybacks - equity issued) / market cap, TTM.

Family FU-Q, catalogue idea FQ88; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.02** |
| Sharpe, gross, unsmoothed | 0.02 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.35 / 0.35 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.04 / 0.04 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 757% / 12% / -327% |
| rank IC (1 session ahead), mean | 0.0008 |
| IC information ratio, annualised | 0.16 |
| IC t-stat (Newey-West, 10 lags) | 0.50 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 28% |
| event IC (scored names only), mean / t-stat | 0.0009 / 0.54 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.07 |
| best-net smoothing half-life (sessions) | 2 |
| Sharpe, gross, best-net half-life | -0.01 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.19 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.19 |
| Sharpe, net, traded one session later | -0.20 |
| Sharpe, net of the cost model ($100M) | -0.37 |
| annual return, net of 5 bps | -0.60% |
| daily turnover | 2.6% |
| cost-model cost a year | 0.89% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.62% / -0.65% |
| beta to the equal-weighted market | 0.02 |
| universe coverage | 77% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.75.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.02 | 0.02 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.02 | 0.02 |
| residual Sharpe after momentum and reversal | 0.35 | 0.20 |
| Sharpe, gross, returns clipped at ±30% | 0.04 | 0.10 |
| rank IC x 100 | 0.08 | 0.50 |
| IC t-stat | 0.50 | 2.43 |
| P&L t-stat, gross, unsmoothed | 0.07 | 0.05 |
| Sharpe, gross, best-net half-life | -0.01 | 0.00 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.19 | -0.13 |
| best-net half-life | 2 | 2 |
| style R² | 0.76 | 0.80 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.02 | **0.35** | -0.47 | 0.02 | 0.46 |
| unsmoothed (h0) | 0.02 | 0.35 | -0.47 | 0.02 | 0.46 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.11 | 0.13 | -0.38 | -0.01 | 0.03 | -0.12 | -0.63 | 0.03 | -0.49 | 0.01 | 0.53 | 0.43 | 0.53 | 0.41 | -0.43 | 0.76 | -0.40 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.19 | 0.02 | -0.61% | 0.43% | 3.4% |
| 2 | -0.19 | -0.01 | -0.60% | 0.33% | 2.6% |
| 5 | -0.20 | -0.03 | -0.64% | 0.31% | 2.4% |
| 10 | -0.21 | -0.04 | -0.67% | 0.29% | 2.3% |
| 20 | -0.23 | -0.06 | -0.73% | 0.28% | 2.2% |
| 40 | -0.26 | -0.09 | -0.79% | 0.28% | 2.2% |
| 60 | -0.26 | -0.09 | -0.80% | 0.27% | 2.2% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.08 | 0.07 | 0.07 | 0.07 | 0.07 | 0.07 | 0.08 | 0.07 | 0.08 | 0.07 | 0.07 | 0.07 | 0.07 | 0.07 | 0.07 | 0.08 | 0.07 | 0.08 | 0.08 | 0.08 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=2).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.38 | 0.33 | -0.14 | 0.33 | -0.14 | 0.26 | -0.15 |
| 2013 | 0.18 | -0.74 | -1.23 | -0.74 | -1.23 | -0.82 | -1.24 |
| 2014 | 0.57 | 0.41 | 0.04 | 0.41 | 0.04 | 0.33 | 0.01 |
| 2015 | -0.26 | -0.66 | -0.90 | -0.66 | -0.90 | -0.68 | -0.88 |
| 2016 | 1.01 | 2.43 | 2.22 | 2.43 | 2.22 | 2.37 | 2.18 |
| 2017 | -0.24 | -0.96 | -1.23 | -0.96 | -1.23 | -0.96 | -1.19 |
| 2018 | -0.31 | -0.42 | -0.69 | -0.42 | -0.69 | -0.43 | -0.66 |
| 2019 | -0.26 | -0.02 | -0.23 | -0.02 | -0.23 | 0.00 | -0.18 |
| 2020 | -1.13 | -1.12 | -1.25 | -1.12 | -1.25 | -1.21 | -1.33 |
| 2021 | 0.82 | 1.31 | 1.13 | 1.31 | 1.13 | 1.36 | 1.20 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.02

- Top 1% of name-days: 757% of the gross P&L (12% of the absolute contributions); top 10 names: -327%.
- Returns clipped at ±30%: gross Sharpe 0.04 (return a year 0.12% against 0.07%).
- Against the market: long side 0.70% a year (Sharpe 0.36), short side -0.63% (Sharpe -0.36; positive = its names lagged the market); long share 971%. Raw: long 8.59%, short -8.52%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 273% | 0.20% | 0.19 | 0.31 |
| mid | -429% | -0.31% | -0.23 | 0.34 |
| high | 256% | 0.18% | 0.13 | 0.35 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| TSLA@2010-06-29 | TSLA | -0.078% | -107.8% | 2478 |
| NFLX@2004-01-02 | NFLX | -0.057% | -79.6% | 2517 |
| AMZN@2004-01-02 | AMZN | -0.056% | -78.0% | 2517 |
| DXCM@2005-04-14 | DXCM | -0.054% | -74.5% | 2479 |
| DDS@2004-01-02 | DDS | 0.052% | 72.0% | 2517 |
| HEES@2006-01-31 | HEES | 0.047% | 65.3% | 2412 |
| KFRC@2004-01-02 | KFRC | 0.047% | 65.0% | 2470 |
| LSCC@2004-01-02 | LSCC | -0.047% | -64.9% | 1884 |
| BOOT@2014-10-30 | BOOT | -0.047% | -64.6% | 1471 |
| REGN@2004-01-02 | REGN | -0.043% | -59.7% | 2516 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00099 | 281.1% | -0.2772% | -38.5% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00081 | 230.9% | -0.1863% | -25.9% |  |
| 2020-03-19 | GES@2004-01-02 | GES | 0.00135 | 124.5% | 0.1677% | 23.3% |  |
| 2016-08-08 | MFRM@2011-11-18 | MFRM | -0.00128 | 114.4% | -0.1460% | -20.3% |  |
| 2016-01-29 | TMSTw@2014-06-19 | TMST | 0.00183 | 75.0% | 0.1371% | 19.0% |  |
| 2016-01-29 | GGC@2004-01-02 | AXLL | 0.00164 | 83.0% | 0.1362% | 18.9% |  |
| 2020-03-19 | NCMI@2007-02-08 | NCMI | 0.00218 | 62.4% | 0.1362% | 18.9% |  |
| 2020-03-13 | EXTN@2015-11-04 | EXTN | 0.00236 | 55.7% | 0.1316% | 18.3% |  |
| 2021-12-27 | BBIO@2019-06-27 | BBIO | 0.00182 | -72.0% | -0.1312% | -18.2% |  |
| 2015-12-07 | GMCR@2004-01-02 | GMCR | 0.00179 | 71.9% | 0.1291% | 17.9% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.18 | -0.06 | 0.04 |

## Trials

Trials in this window, every evaluation counted: **86,459**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
