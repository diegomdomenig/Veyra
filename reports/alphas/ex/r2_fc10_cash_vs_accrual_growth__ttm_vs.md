# r2_fc10_cash_vs_accrual_growth__ttm_vs

__ttm sized by inverse volatility.

Family FU-C, catalogue idea FC10; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **1.11** |
| Sharpe, gross, unsmoothed | 1.11 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 1.06 / 1.06 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 1.18 / 1.18 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -29% / 11% / 2% |
| rank IC (1 session ahead), mean | 0.0056 |
| IC information ratio, annualised | 2.51 |
| IC t-stat (Newey-West, 10 lags) | 7.14 |
| years with positive IC | 100% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0056 / 7.14 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 3.52 |
| best-net smoothing half-life (sessions) | 2 |
| Sharpe, gross, best-net half-life | 0.90 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.10 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.09 |
| Sharpe, net, traded one session later | -0.01 |
| Sharpe, net of the cost model ($100M) | -0.75 |
| annual return, net of 5 bps | 0.13% |
| daily turnover | 5.7% |
| cost-model cost a year | 1.76% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.98% / 0.10% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 81% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.95.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.11 | 0.93 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 1.11 | 0.93 |
| residual Sharpe after momentum and reversal | 1.06 | 0.91 |
| Sharpe, gross, returns clipped at ±30% | 1.18 | 0.98 |
| rank IC x 100 | 0.56 | 0.54 |
| IC t-stat | 7.14 | 6.40 |
| P&L t-stat, gross, unsmoothed | 3.52 | 2.92 |
| Sharpe, gross, best-net half-life | 0.90 | 0.74 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.10 | 0.01 |
| best-net half-life | 2 | 2 |
| style R² | 0.19 | 0.20 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 1.11 | **1.06** | 0.11 | -0.00 | 0.16 |
| unsmoothed (h0) | 1.11 | 1.06 | 0.11 | -0.00 | 0.16 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.01 | -0.08 | 0.05 | -0.00 | -0.03 | -0.08 | 0.36 | -0.01 | 0.15 | 0.07 | -0.16 | -0.18 | -0.06 | -0.10 | 0.26 | 0.19 | 0.00 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.09 | 1.11 | 0.11% | 1.01% | 8.0% |
| 2 | 0.10 | 0.90 | 0.13% | 0.71% | 5.7% |
| 5 | 0.06 | 0.76 | 0.07% | 0.58% | 4.6% |
| 10 | 0.01 | 0.58 | 0.01% | 0.42% | 3.4% |
| 20 | -0.02 | 0.51 | -0.02% | 0.39% | 3.1% |
| 40 | -0.03 | 0.48 | -0.03% | 0.36% | 2.9% |
| 60 | -0.05 | 0.44 | -0.06% | 0.36% | 2.8% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.56 | 0.47 | 0.46 | 0.43 | 0.42 | 0.42 | 0.43 | 0.43 | 0.42 | 0.42 | 0.41 | 0.39 | 0.39 | 0.37 | 0.36 | 0.35 | 0.35 | 0.35 | 0.32 | 0.31 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=2).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.58 | 1.41 | 0.27 | 1.41 | 0.27 | 0.93 | 0.02 |
| 2013 | 0.35 | 1.40 | -0.07 | 1.40 | -0.07 | 0.91 | -0.22 |
| 2014 | 0.49 | 1.42 | 0.13 | 1.42 | 0.13 | 1.25 | 0.27 |
| 2015 | 0.45 | 1.17 | -0.10 | 1.17 | -0.10 | 1.10 | 0.13 |
| 2016 | 0.47 | 1.31 | -0.00 | 1.31 | -0.00 | 0.95 | -0.06 |
| 2017 | 0.84 | 1.15 | 0.02 | 1.15 | 0.02 | 0.84 | -0.02 |
| 2018 | 1.42 | 3.92 | 2.93 | 3.92 | 2.93 | 3.19 | 2.43 |
| 2019 | 0.12 | -1.05 | -2.25 | -1.05 | -2.25 | -1.36 | -2.29 |
| 2020 | 0.04 | -0.61 | -1.26 | -0.61 | -1.26 | -0.65 | -1.17 |
| 2021 | 0.82 | 2.21 | 1.34 | 2.21 | 1.34 | 2.41 | 1.77 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 1.11

- Top 1% of name-days: -29% of the gross P&L (11% of the absolute contributions); top 10 names: 2%.
- Returns clipped at ±30%: gross Sharpe 1.18 (return a year 1.42% against 1.36%).
- Against the market: long side 1.20% a year (Sharpe 0.95), short side 0.16% (Sharpe 0.14; positive = its names lagged the market); long share 88%. Raw: long 9.07%, short -7.70%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 21% | 0.28% | 0.39 | 0.31 |
| mid | 55% | 0.75% | 1.07 | 0.33 |
| high | 25% | 0.34% | 0.48 | 0.36 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ICPT@2012-10-11 | ICPT | 0.043% | 3.2% | 1831 |
| UBNT@2011-10-14 | UI | 0.034% | 2.5% | 2128 |
| BHVN@2017-05-04 | BHVN | -0.032% | -2.4% | 852 |
| NVAX@2004-01-02 | NVAX | 0.031% | 2.3% | 878 |
| ARVN@2018-09-27 | ARVN | -0.028% | -2.1% | 456 |
| EVR@2006-08-11 | EVR | 0.028% | 2.0% | 2204 |
| ITCI@2014-01-31 | ITCI | -0.027% | -2.0% | 1441 |
| GBX@2004-01-02 | GBX | 0.026% | 1.9% | 1726 |
| SLCA@2012-02-01 | SLCA | -0.025% | -1.8% | 1531 |
| DRI@2004-01-02 | DRI | -0.024% | -1.8% | 2308 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2018-02-12 | CSRA@2015-11-30 | CSRA | -0.00593 | 31.1% | -0.1840% | -1.4% |  |
| 2014-01-09 | ICPT@2012-10-11 | ICPT | 0.00062 | 281.1% | 0.1756% | 1.3% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00100 | 171.6% | -0.1712% | -1.3% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.00122 | 130.4% | 0.1596% | 1.2% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | 0.00113 | 130.0% | 0.1466% | 1.1% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00056 | 230.9% | 0.1288% | 0.9% |  |
| 2016-08-08 | MFRM@2011-11-18 | MFRM | 0.00086 | 114.4% | 0.0985% | 0.7% |  |
| 2016-02-04 | GRA@2004-01-02 | GRA | 0.00483 | -19.5% | -0.0940% | -0.7% |  |
| 2015-02-11 | PIR@2004-01-02 | PIR | -0.00350 | -24.3% | 0.0852% | 0.6% |  |
| 2020-09-14 | IMMU@2004-01-02 | IMMU | -0.00085 | 98.0% | -0.0836% | -0.6% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.55 | 0.59 | 0.55 |

## Trials

Trials in this window, every evaluation counted: **49,660**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
