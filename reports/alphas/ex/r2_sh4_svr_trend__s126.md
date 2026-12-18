# r2_sh4_svr_trend__s126

SH4: a stock acquiring short sellers underperforms; raw = -T, T = the mean of the daily FINRA logit short ratio q* (minus its daily median over members) over the last s sessions against the mean of the l sessions before them, in units of their sd / sqrt s (sd floored at its 20th percentile across members), clipped to +-5; (s, l) = (21, 126) unless stated; FINRA files and bars through t-1; (s, l) = (126, 252) (window curve).

Family SH, catalogue idea SH4; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **1.15** |
| Sharpe, gross, unsmoothed | 1.15 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 1.01 / 1.01 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 1.20 / 1.20 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 50% / 11% / 8% |
| rank IC (1 session ahead), mean | 0.0004 |
| IC information ratio, annualised | 0.24 |
| IC t-stat (Newey-West, 10 lags) | 0.72 |
| years with positive IC | 60% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0004 / 0.72 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 3.55 |
| best-net smoothing half-life (sessions) | 5 |
| Sharpe, gross, best-net half-life | 1.10 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.55 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.41 |
| Sharpe, net, traded one session later | 0.53 |
| Sharpe, net of the cost model ($100M) | 0.09 |
| annual return, net of 5 bps | 0.63% |
| daily turnover | 3.0% |
| cost-model cost a year | 0.90% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.55% / 0.72% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 99% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.85.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.15 | 0.83 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 1.15 | 0.83 |
| residual Sharpe after momentum and reversal | 1.01 | 0.79 |
| Sharpe, gross, returns clipped at ±30% | 1.20 | 0.86 |
| rank IC x 100 | 0.04 | 0.08 |
| IC t-stat | 0.72 | 1.09 |
| P&L t-stat, gross, unsmoothed | 3.55 | 2.59 |
| Sharpe, gross, best-net half-life | 1.10 | 0.78 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.55 | 0.35 |
| best-net half-life | 5 | 5 |
| style R² | 0.11 | 0.19 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 1.15 | **1.01** | 0.04 | 0.04 | 0.04 |
| unsmoothed (h0) | 1.15 | 1.01 | 0.04 | 0.04 | 0.04 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.06 | -0.04 | 0.08 | -0.03 | 0.01 | 0.15 | 0.11 | -0.14 | -0.09 | 0.10 | -0.07 | 0.00 | -0.06 | 0.02 | 0.07 | 0.11 | 0.44 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.41 | 1.15 | 0.47% | 0.61% | 4.8% |
| 2 | 0.53 | 1.12 | 0.61% | 0.43% | 3.4% |
| 5 | 0.55 | 1.10 | 0.63% | 0.37% | 3.0% |
| 10 | 0.55 | 1.07 | 0.62% | 0.34% | 2.7% |
| 20 | 0.51 | 1.02 | 0.57% | 0.32% | 2.5% |
| 40 | 0.43 | 0.92 | 0.48% | 0.30% | 2.4% |
| 60 | 0.35 | 0.83 | 0.39% | 0.30% | 2.3% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.04 | 0.04 | 0.03 | 0.03 | 0.03 | 0.03 | 0.03 | 0.03 | 0.03 | 0.03 | 0.03 | 0.02 | 0.02 | 0.01 | 0.01 | 0.01 | 0.00 | 0.00 | -0.00 | -0.01 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=5).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.26 | 2.69 | 1.77 | 2.69 | 1.77 | 2.62 | 1.99 |
| 2013 | -0.01 | -0.52 | -1.51 | -0.52 | -1.51 | -0.64 | -1.32 |
| 2014 | 0.21 | 1.05 | 0.10 | 1.05 | 0.10 | 0.60 | -0.05 |
| 2015 | -0.31 | -0.73 | -1.69 | -0.73 | -1.69 | -0.59 | -1.30 |
| 2016 | 0.15 | 2.27 | 1.52 | 2.27 | 1.52 | 2.31 | 1.75 |
| 2017 | 0.07 | 2.82 | 1.98 | 2.82 | 1.98 | 2.69 | 2.09 |
| 2018 | -0.08 | 0.93 | 0.10 | 0.93 | 0.10 | 0.71 | 0.09 |
| 2019 | 0.03 | 1.33 | 0.52 | 1.33 | 0.52 | 1.20 | 0.59 |
| 2020 | 0.19 | 0.40 | -0.05 | 0.40 | -0.05 | 0.52 | 0.14 |
| 2021 | -0.11 | 1.91 | 1.25 | 1.91 | 1.25 | 1.88 | 1.38 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 1.15

- Top 1% of name-days: 50% of the gross P&L (11% of the absolute contributions); top 10 names: 8%.
- Returns clipped at ±30%: gross Sharpe 1.20 (return a year 1.34% against 1.33%).
- Against the market: long side 0.58% a year (Sharpe 0.89), short side 0.76% (Sharpe 1.23; positive = its names lagged the market); long share 43%. Raw: long 8.44%, short -7.11%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -3% | -0.05% | -0.06 | 0.32 |
| mid | 63% | 0.83% | 1.10 | 0.34 |
| high | 41% | 0.54% | 0.87 | 0.34 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| CWEI@2004-01-02 |  | 0.038% | 2.8% | 1340 |
| IMMU@2004-01-02 |  | 0.028% | 2.1% | 926 |
| CLR@2007-05-15 | CLR | -0.028% | -2.1% | 2517 |
| CDIS@2004-01-02 | HLX | -0.026% | -1.9% | 1968 |
| SSTK@2012-10-11 | SSTK | 0.024% | 1.8% | 2055 |
| X@2004-01-02 | X | 0.024% | 1.8% | 2517 |
| RDFN@2017-07-28 | RDFN | 0.023% | 1.8% | 861 |
| APPY@2007-08-28 | RIOT | 0.023% | 1.7% | 439 |
| ANF@2004-01-02 | ANF | -0.023% | -1.7% | 2517 |
| MGNX@2013-10-10 | MGNX | 0.023% | 1.7% | 1742 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00080 | 230.9% | 0.1853% | 1.4% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00071 | 193.5% | -0.1368% | -1.0% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | -0.00092 | 145.0% | -0.1330% | -1.0% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | 0.00066 | 170.8% | 0.1129% | 0.9% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00053 | 199.7% | 0.1061% | 0.8% |  |
| 2014-10-06 | SOLR@2008-07-24 | GTAT | 0.00114 | -92.8% | -0.1058% | -0.8% | yes |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | 0.00081 | 130.0% | 0.1049% | 0.8% |  |
| 2019-08-05 | ALLK@2018-07-19 | ALLK | -0.00095 | 110.5% | -0.1049% | -0.8% |  |
| 2021-07-26 | DNJR@2018-03-20 | BTBT | -0.00092 | 109.7% | -0.1006% | -0.8% |  |
| 2012-01-09 | INHX@2004-06-04 | INHX | 0.00071 | 140.1% | 0.0998% | 0.8% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.14 | 0.13 | 0.07 |

## Trials

Trials in this window, every evaluation counted: **60,790**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
