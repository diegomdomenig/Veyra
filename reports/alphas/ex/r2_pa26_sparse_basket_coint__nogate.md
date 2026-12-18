# r2_pa26_sparse_basket_coint__nogate

PA26 on every fitted basket (no ADF or half-life gate).

Family PX-A, catalogue idea PA26; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.93** |
| Sharpe, gross, unsmoothed | 0.93 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.90 / 0.90 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 1.01 / 1.01 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 79% / 13% / 7% |
| rank IC (1 session ahead), mean | -0.0007 |
| IC information ratio, annualised | -0.27 |
| IC t-stat (Newey-West, 10 lags) | -0.70 |
| years with positive IC | 30% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | -0.0007 / -0.70 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.33 |
| best-net smoothing half-life (sessions) | 10 |
| Sharpe, gross, best-net half-life | 0.42 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.09 |
| Sharpe, net of 5 bps/side, best-gross half-life | -1.19 |
| Sharpe, net, traded one session later | -0.14 |
| Sharpe, net of the cost model ($100M) | -0.62 |
| annual return, net of 5 bps | -0.19% |
| daily turnover | 6.3% |
| cost-model cost a year | 1.85% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.57% / 0.28% |
| beta to the equal-weighted market | 0.02 |
| universe coverage | 89% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.96.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.93 | 0.85 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.93 | 0.85 |
| residual Sharpe after momentum and reversal | 0.90 | 0.77 |
| Sharpe, gross, returns clipped at ±30% | 1.01 | 0.91 |
| rank IC x 100 | -0.07 | -0.14 |
| IC t-stat | -0.70 | -1.27 |
| P&L t-stat, gross, unsmoothed | 2.33 | 2.17 |
| Sharpe, gross, best-net half-life | 0.42 | 0.41 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.09 | -0.05 |
| best-net half-life | 10 | 10 |
| style R² | 0.56 | 0.61 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.93 | **0.90** | -0.17 | 0.27 | 0.47 |
| unsmoothed (h0) | 0.93 | 0.90 | -0.17 | 0.27 | 0.47 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.20 | 0.26 | -0.09 | -0.08 | 0.08 | 0.15 | -0.62 | -0.20 | -0.16 | -0.35 | 0.24 | 0.28 | 0.22 | 0.21 | -0.16 | 0.56 | -0.33 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.19 | 0.93 | -2.19% | 3.65% | 28.9% |
| 2 | -0.33 | 0.75 | -0.62% | 1.81% | 14.3% |
| 5 | -0.12 | 0.64 | -0.22% | 1.21% | 9.6% |
| 10 | -0.09 | 0.42 | -0.19% | 0.80% | 6.3% |
| 20 | -0.16 | 0.24 | -0.35% | 0.62% | 5.0% |
| 40 | -0.25 | 0.05 | -0.63% | 0.51% | 4.1% |
| 60 | -0.32 | -0.05 | -0.84% | 0.47% | 3.7% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.07 | -0.08 | -0.11 | -0.15 | -0.15 | -0.14 | -0.12 | -0.16 | -0.18 | -0.16 | -0.15 | -0.18 | -0.17 | -0.20 | -0.19 | -0.18 | -0.21 | -0.23 | -0.24 | -0.23 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=10).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.30 | 2.32 | 0.13 | 2.32 | 0.13 | 1.84 | 1.33 |
| 2013 | 0.00 | 1.01 | -2.56 | 1.01 | -2.56 | 0.65 | -0.14 |
| 2014 | -0.00 | 0.08 | -3.23 | 0.08 | -3.23 | 0.38 | -0.37 |
| 2015 | -0.55 | -1.37 | -4.57 | -1.37 | -4.57 | -1.58 | -2.29 |
| 2016 | 0.21 | 1.72 | -1.08 | 1.72 | -1.08 | 1.83 | 1.20 |
| 2017 | -0.09 | -0.15 | -3.28 | -0.15 | -3.28 | -0.44 | -1.20 |
| 2018 | -0.33 | -0.21 | -3.56 | -0.21 | -3.56 | -1.02 | -1.72 |
| 2019 | -0.02 | 0.07 | -2.41 | 0.07 | -2.41 | 0.36 | -0.22 |
| 2020 | -0.07 | 2.09 | 0.97 | 2.09 | 0.97 | 0.85 | 0.57 |
| 2021 | -0.17 | 1.73 | -0.04 | 1.73 | -0.04 | 0.47 | 0.01 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.93

- Top 1% of name-days: 79% of the gross P&L (13% of the absolute contributions); top 10 names: 7%.
- Returns clipped at ±30%: gross Sharpe 1.01 (return a year 1.82% against 1.71%).
- Against the market: long side 1.05% a year (Sharpe 1.03), short side 0.66% (Sharpe 0.64; positive = its names lagged the market); long share 61%. Raw: long 8.93%, short -7.22%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 26% | 0.44% | 0.51 | 0.33 |
| mid | 34% | 0.59% | 0.67 | 0.33 |
| high | 40% | 0.69% | 0.77 | 0.34 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GIII@2004-01-02 | GIII | 0.047% | 2.8% | 2353 |
| ICPT@2012-10-11 | ICPT | -0.040% | -2.4% | 1852 |
| CZR@2012-02-08 |  | 0.033% | 1.9% | 1662 |
| WDC@2004-01-02 | WDC | 0.031% | 1.8% | 2337 |
| ILMN@2004-01-02 | ILMN | -0.029% | -1.7% | 1971 |
| SQ@2015-11-19 | SQ | 0.028% | 1.7% | 1150 |
| TGI@2004-01-02 | TGI | 0.028% | 1.7% | 2321 |
| VRX@2004-01-02 | BHC | 0.027% | 1.6% | 2290 |
| PETQ@2017-07-21 | PETQ | 0.027% | 1.6% | 781 |
| TWLO@2016-06-23 | TWLO | -0.027% | -1.6% | 979 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00102 | 281.1% | -0.2872% | -1.7% |  |
| 2020-03-24 | DDS@2004-01-02 | DDS | -0.00670 | 32.3% | -0.2165% | -1.3% |  |
| 2020-03-24 | RNT@2004-01-02 | AAN | 0.00598 | 32.4% | 0.1935% | 1.1% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | -0.00105 | 172.2% | -0.1811% | -1.1% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00085 | 193.5% | -0.1651% | -1.0% |  |
| 2020-04-06 | ZUMZ@2005-05-06 | ZUMZ | 0.00921 | 17.7% | 0.1629% | 1.0% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00094 | 171.6% | 0.1612% | 0.9% |  |
| 2021-11-29 | KRYS@2017-09-20 | KRYS | 0.00130 | 121.7% | 0.1585% | 0.9% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | 0.00117 | 130.0% | 0.1519% | 0.9% |  |
| 2020-03-19 | RRR@2016-04-27 | RRR | -0.00281 | 53.7% | -0.1511% | -0.9% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.22 | -0.04 | -0.01 |

## Trials

Trials in this window, every evaluation counted: **58,326**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
