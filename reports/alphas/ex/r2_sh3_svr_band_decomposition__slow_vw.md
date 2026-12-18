# r2_sh3_svr_band_decomposition__slow_vw

SH3: one frequency band of the off-exchange short ratio; E_h = exponentially weighted mean (truncated at min(6h, 1,000) sessions, 940 on dsv; valid days only) of q* = logit FINRA short ratio SV/TV minus its daily median; fast = E2 - E10, mid = E10 - E42, slow = E42 - E168, base = E168 ⟂ K (SH1's structural controls); raw = -band; FINRA files and bars through t-1; slow band on volume-weighted means: -(Evw42 - Evw168), Evw_h = logit of the exponentially weighted SV over the exponentially weighted TV.

Family SH, catalogue idea SH3; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **1.19** |
| Sharpe, gross, unsmoothed | 1.19 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 1.04 / 1.04 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 1.31 / 1.31 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 31% / 11% / -1% |
| rank IC (1 session ahead), mean | 0.0006 |
| IC information ratio, annualised | 0.31 |
| IC t-stat (Newey-West, 10 lags) | 0.90 |
| years with positive IC | 60% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0006 / 0.90 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 3.58 |
| best-net smoothing half-life (sessions) | 2 |
| Sharpe, gross, best-net half-life | 1.07 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.43 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.36 |
| Sharpe, net, traded one session later | 0.38 |
| Sharpe, net of the cost model ($100M) | -0.17 |
| annual return, net of 5 bps | 0.53% |
| daily turnover | 4.2% |
| cost-model cost a year | 1.26% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.67% / 0.67% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.89.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.19 | 0.96 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 1.19 | 0.96 |
| residual Sharpe after momentum and reversal | 1.04 | 0.87 |
| Sharpe, gross, returns clipped at ±30% | 1.31 | 1.05 |
| rank IC x 100 | 0.06 | 0.08 |
| IC t-stat | 0.90 | 0.99 |
| P&L t-stat, gross, unsmoothed | 3.58 | 2.88 |
| Sharpe, gross, best-net half-life | 1.07 | 0.86 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.43 | 0.32 |
| best-net half-life | 2 | 2 |
| style R² | 0.15 | 0.21 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 1.19 | **1.04** | 0.02 | 0.06 | 0.04 |
| unsmoothed (h0) | 1.19 | 1.04 | 0.02 | 0.06 | 0.04 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.17 | -0.12 | -0.00 | 0.01 | 0.00 | 0.14 | 0.01 | -0.21 | -0.08 | 0.11 | -0.04 | 0.03 | -0.03 | 0.03 | 0.05 | 0.15 | 0.30 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.36 | 1.19 | 0.44% | 0.78% | 6.2% |
| 2 | 0.43 | 1.07 | 0.53% | 0.53% | 4.2% |
| 5 | 0.43 | 1.00 | 0.52% | 0.44% | 3.5% |
| 10 | 0.42 | 0.94 | 0.50% | 0.38% | 3.0% |
| 20 | 0.43 | 0.92 | 0.51% | 0.34% | 2.7% |
| 40 | 0.41 | 0.88 | 0.48% | 0.31% | 2.4% |
| 60 | 0.36 | 0.82 | 0.42% | 0.29% | 2.3% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.06 | 0.04 | 0.03 | 0.03 | 0.02 | 0.02 | 0.02 | 0.01 | 0.01 | 0.01 | 0.01 | -0.00 | -0.00 | -0.00 | 0.00 | -0.00 | -0.01 | -0.01 | -0.01 | -0.01 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=2).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.18 | 2.13 | 0.93 | 2.13 | 0.93 | 1.95 | 1.07 |
| 2013 | 0.12 | 1.02 | -0.21 | 1.02 | -0.21 | 0.71 | -0.19 |
| 2014 | 0.65 | 2.95 | 1.86 | 2.95 | 1.86 | 2.73 | 1.93 |
| 2015 | -0.18 | -0.11 | -1.16 | -0.11 | -1.16 | -0.54 | -1.34 |
| 2016 | 0.24 | 2.63 | 1.74 | 2.63 | 1.74 | 2.46 | 1.79 |
| 2017 | 0.10 | 2.23 | 1.29 | 2.23 | 1.29 | 1.98 | 1.27 |
| 2018 | -0.20 | 0.18 | -0.78 | 0.18 | -0.78 | 0.18 | -0.56 |
| 2019 | -0.13 | 0.55 | -0.30 | 0.55 | -0.30 | 0.63 | -0.03 |
| 2020 | 0.01 | 0.48 | -0.00 | 0.48 | -0.00 | 0.40 | 0.01 |
| 2021 | -0.22 | 1.27 | 0.55 | 1.27 | 0.55 | 1.35 | 0.78 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 1.19

- Top 1% of name-days: 31% of the gross P&L (11% of the absolute contributions); top 10 names: -1%.
- Returns clipped at ±30%: gross Sharpe 1.31 (return a year 1.58% against 1.47%).
- Against the market: long side 0.78% a year (Sharpe 1.12), short side 0.71% (Sharpe 1.06; positive = its names lagged the market); long share 52%. Raw: long 8.63%, short -7.16%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 10% | 0.15% | 0.20 | 0.35 |
| mid | 40% | 0.59% | 0.77 | 0.34 |
| high | 50% | 0.73% | 1.22 | 0.31 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| CLR@2007-05-15 | CLR | -0.041% | -2.8% | 2517 |
| ZGNX@2010-11-23 | ZGNX | -0.030% | -2.0% | 1574 |
| IMMU@2004-01-02 |  | 0.030% | 2.0% | 926 |
| DDS@2004-01-02 | DDS | 0.027% | 1.8% | 2517 |
| ACAD@2004-05-27 | ACAD | -0.026% | -1.8% | 2245 |
| OMI@2004-01-02 | OMI | 0.026% | 1.8% | 2367 |
| X@2004-01-02 | X | 0.026% | 1.7% | 2517 |
| ALLK@2018-07-19 | ALLK | -0.023% | -1.6% | 610 |
| CD@2004-01-02 | CAR | -0.023% | -1.6% | 2517 |
| SSTK@2012-10-11 | SSTK | 0.022% | 1.5% | 2055 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00076 | 281.1% | -0.2140% | -1.5% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00100 | 193.5% | -0.1941% | -1.3% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00077 | 230.9% | 0.1775% | 1.2% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | 0.00097 | 170.8% | 0.1662% | 1.1% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | -0.00102 | 145.0% | -0.1481% | -1.0% |  |
| 2021-11-29 | KRYS@2017-09-20 | KRYS | -0.00112 | 121.7% | -0.1367% | -0.9% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00044 | 295.4% | -0.1305% | -0.9% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | -0.00071 | 172.2% | -0.1221% | -0.8% |  |
| 2019-08-05 | ALLK@2018-07-19 | ALLK | -0.00097 | 110.5% | -0.1077% | -0.7% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | -0.00073 | 146.0% | -0.1066% | -0.7% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.10 | 0.06 | 0.21 |

## Trials

Trials in this window, every evaluation counted: **25,608**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
