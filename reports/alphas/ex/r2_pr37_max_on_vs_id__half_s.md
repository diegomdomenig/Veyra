# r2_pr37_max_on_vs_id__half_s

Main score in the less liquid half only (ranks 1,001-2,000).

Family PX-R, catalogue idea PR37; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=2)** | **0.48** |
| Sharpe, gross, unsmoothed | 0.38 |
| Sharpe, gross, after momentum and reversal (h=2 / h0) | 0.08 / -0.18 |
| Sharpe, gross, returns clipped at ±30% (h=2 / h0) | 0.61 / 0.51 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -8% / 13% / 16% |
| rank IC (1 session ahead), mean | 0.0010 |
| IC information ratio, annualised | 0.48 |
| IC t-stat (Newey-West, 10 lags) | 1.32 |
| years with positive IC | 70% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0014 / 1.33 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.93 |
| best-net smoothing half-life (sessions) | 5 |
| Sharpe, gross, best-net half-life | 0.47 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.26 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.36 |
| Sharpe, net, traded one session later | -0.28 |
| Sharpe, net of the cost model ($100M) | -1.96 |
| annual return, net of 5 bps | -0.54% |
| daily turnover | 10.3% |
| cost-model cost a year | 4.87% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.72% / 0.30% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.94.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.48 | 0.45 |
| best-gross half-life | 2 | 2 |
| Sharpe, gross, unsmoothed | 0.38 | 0.38 |
| residual Sharpe after momentum and reversal | 0.08 | 0.11 |
| Sharpe, gross, returns clipped at ±30% | 0.61 | 0.53 |
| rank IC x 100 | 0.10 | 0.05 |
| IC t-stat | 1.32 | 0.67 |
| P&L t-stat, gross, unsmoothed | 0.93 | 0.96 |
| Sharpe, gross, best-net half-life | 0.47 | 0.42 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.26 | -0.17 |
| best-net half-life | 5 | 5 |
| style R² | 0.25 | 0.32 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=2) | 0.48 | **0.08** | -0.00 | 0.32 | 0.28 |
| unsmoothed (h0) | 0.38 | -0.18 | 0.02 | 0.44 | 0.41 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.08 | 0.07 | -0.05 | -0.05 | 0.04 | 0.20 | -0.04 | -0.38 | 0.01 | -0.16 | 0.09 | 0.15 | 0.13 | 0.14 | 0.04 | 0.25 | -0.85 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.88 | 0.38 | -2.29% | 3.02% | 24.0% |
| 2 | -0.36 | 0.48 | -0.83% | 1.67% | 13.3% |
| 5 | -0.26 | 0.47 | -0.54% | 1.29% | 10.3% |
| 10 | -0.32 | 0.32 | -0.66% | 1.07% | 8.5% |
| 20 | -0.49 | 0.04 | -1.05% | 0.88% | 7.0% |
| 40 | -0.69 | -0.26 | -1.57% | 0.73% | 5.8% |
| 60 | -0.80 | -0.42 | -1.92% | 0.66% | 5.2% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.10 | 0.11 | 0.11 | 0.09 | 0.11 | 0.09 | 0.08 | 0.09 | 0.08 | 0.07 | 0.08 | 0.02 | 0.02 | 0.00 | -0.02 | -0.01 | -0.03 | -0.05 | -0.10 | -0.13 |

## By year

Sharpe gross / net at the best-gross half-life (h=2), unsmoothed (h0) and at the best-net half-life (h=5).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.17 | 1.64 | 0.30 | 1.62 | -0.58 | 1.79 | 0.72 |
| 2013 | -0.11 | -1.70 | -3.04 | -1.49 | -3.74 | -1.95 | -3.04 |
| 2014 | 0.46 | 1.11 | -0.14 | 0.91 | -1.10 | 0.86 | -0.15 |
| 2015 | 0.02 | 1.12 | 0.01 | 0.66 | -1.19 | 1.17 | 0.30 |
| 2016 | 0.18 | 0.05 | -0.98 | -0.14 | -1.89 | 0.02 | -0.82 |
| 2017 | 0.21 | -0.45 | -1.53 | -0.13 | -1.91 | -0.61 | -1.48 |
| 2018 | -0.30 | -2.24 | -3.35 | -2.22 | -4.13 | -1.77 | -2.61 |
| 2019 | 0.23 | 0.75 | -0.33 | 0.05 | -1.76 | 0.41 | -0.47 |
| 2020 | 0.17 | 1.42 | 1.01 | 1.45 | 0.89 | 1.55 | 1.16 |
| 2021 | -0.05 | 1.57 | 0.66 | 0.85 | -0.60 | 1.78 | 1.01 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=2), gross Sharpe 0.48

- Top 1% of name-days: -8% of the gross P&L (13% of the absolute contributions); top 10 names: 16%.
- Returns clipped at ±30%: gross Sharpe 0.61 (return a year 1.34% against 1.10%).
- Against the market: long side 0.79% a year (Sharpe 0.41), short side 0.33% (Sharpe 0.17; positive = its names lagged the market); long share 71%. Raw: long 8.65%, short -7.55%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 31% | 0.34% | 0.20 | 0.66 |
| mid | 68% | 0.75% | 0.59 | 0.34 |
| high | 1% | 0.01% | 0.22 | 0.00 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| LXU@2004-01-02 | LXU | -0.053% | -4.8% | 1592 |
| TGI@2004-01-02 | TGI | 0.053% | 4.8% | 1968 |
| MGNX@2013-10-10 | MGNX | -0.048% | -4.4% | 1741 |
| DAN@2008-02-01 | DAN | 0.046% | 4.2% | 1487 |
| ECYT@2011-02-04 |  | 0.046% | 4.2% | 983 |
| ECPG@2004-01-02 | ECPG | 0.046% | 4.2% | 2517 |
| ICPT@2012-10-11 | ICPT | -0.042% | -3.9% | 599 |
| ABH@2010-12-20 | RFP | 0.042% | 3.8% | 1175 |
| CVM@2004-01-02 | CVM | 0.041% | 3.8% | 587 |
| VECO@2004-01-02 | VECO | 0.041% | 3.7% | 2248 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00156 | 281.1% | -0.4380% | -4.0% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00166 | 230.9% | -0.3834% | -3.5% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | -0.00196 | 172.2% | -0.3372% | -3.1% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00182 | 171.6% | 0.3125% | 2.9% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00148 | 193.5% | -0.2863% | -2.6% |  |
| 2013-07-15 | LEAP@2005-06-29 | LEAP | -0.00226 | 112.4% | -0.2536% | -2.3% |  |
| 2018-02-14 | FOSL@2004-01-02 | FOSL | -0.00256 | 87.7% | -0.2244% | -2.1% |  |
| 2020-03-18 | PCR@2004-01-02 | TPC | -0.00366 | 60.8% | -0.2226% | -2.0% |  |
| 2020-03-13 | EXTN@2015-11-04 | EXTN | -0.00380 | 55.7% | -0.2116% | -1.9% |  |
| 2020-03-19 | PCR@2004-01-02 | TPC | -0.00312 | 65.2% | -0.2036% | -1.9% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.38

- Top 1% of name-days: -23% of the gross P&L (12% of the absolute contributions); top 10 names: -13%.
- Returns clipped at ±30%: gross Sharpe 0.51 (return a year 1.27% against 0.99%).
- Against the market: long side 0.68% a year (Sharpe 0.34), short side 0.33% (Sharpe 0.16; positive = its names lagged the market); long share 67%. Raw: long 8.54%, short -7.55%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 15% | 0.15% | 0.08 | 0.66 |
| mid | 83% | 0.82% | 0.58 | 0.34 |
| high | 1% | 0.01% | 0.28 | 0.00 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| MGNX@2013-10-10 | MGNX | -0.064% | -6.5% | 1658 |
| ICPT@2012-10-11 | ICPT | -0.057% | -5.8% | 302 |
| ZGNX@2010-11-23 | ZGNX | -0.051% | -5.2% | 1335 |
| LXU@2004-01-02 | LXU | -0.044% | -4.4% | 1592 |
| SFL@2004-06-17 | SFL | 0.043% | 4.4% | 2517 |
| COLL@2015-05-07 | COLL | 0.043% | 4.4% | 1006 |
| OSTK@2004-01-02 | OSTK | -0.042% | -4.3% | 1304 |
| ECPG@2004-01-02 | ECPG | 0.042% | 4.3% | 2517 |
| MWK@2019-06-12 | ATER | -0.041% | -4.1% | 115 |
| SNTA@2007-02-06 | MDGL | 0.041% | 4.1% | 1129 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00183 | 281.1% | -0.5134% | -5.2% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | -0.00234 | 172.2% | -0.4030% | -4.1% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00156 | 230.9% | -0.3594% | -3.7% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00151 | 193.5% | -0.2916% | -3.0% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00168 | 171.6% | 0.2889% | 2.9% |  |
| 2021-11-29 | KRYS@2017-09-20 | KRYS | 0.00198 | 121.7% | 0.2406% | 2.4% |  |
| 2013-07-15 | LEAP@2005-06-29 | LEAP | -0.00212 | 112.4% | -0.2387% | -2.4% |  |
| 2021-01-26 | VIR@2019-10-11 | VIR | -0.00291 | 74.3% | -0.2159% | -2.2% |  |
| 2013-02-25 | AFFY@2006-12-15 | AFFY | -0.00244 | -85.4% | 0.2082% | 2.1% | yes |
| 2020-03-13 | EXTN@2015-11-04 | EXTN | -0.00373 | 55.7% | -0.2078% | -2.1% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.11 | 0.15 | -0.31 |

## Trials

Trials in this window, every evaluation counted: **18,636**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
