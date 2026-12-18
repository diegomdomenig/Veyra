# r2_sh3_svr_band_decomposition__slow

SH3: one frequency band of the off-exchange short ratio; E_h = exponentially weighted mean (truncated at min(6h, 1,000) sessions, 940 on dsv; valid days only) of q* = logit FINRA short ratio SV/TV minus its daily median; fast = E2 - E10, mid = E10 - E42, slow = E42 - E168, base = E168 ⟂ K (SH1's structural controls); raw = -band; FINRA files and bars through t-1; the slow band -(E42 - E168).

Family SH, catalogue idea SH3; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **1.15** |
| Sharpe, gross, unsmoothed | 1.15 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 1.00 / 1.00 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 1.26 / 1.26 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 41% / 11% / 10% |
| rank IC (1 session ahead), mean | 0.0001 |
| IC information ratio, annualised | 0.06 |
| IC t-stat (Newey-West, 10 lags) | 0.17 |
| years with positive IC | 60% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0001 / 0.17 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 3.50 |
| best-net smoothing half-life (sessions) | 40 |
| Sharpe, gross, best-net half-life | 1.07 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.61 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.34 |
| Sharpe, net, traded one session later | 0.60 |
| Sharpe, net of the cost model ($100M) | 0.20 |
| annual return, net of 5 bps | 0.74% |
| daily turnover | 2.4% |
| cost-model cost a year | 0.79% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.53% / 0.78% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.80.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.15 | 0.85 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 1.15 | 0.85 |
| residual Sharpe after momentum and reversal | 1.00 | 0.80 |
| Sharpe, gross, returns clipped at ±30% | 1.26 | 0.94 |
| rank IC x 100 | 0.01 | 0.07 |
| IC t-stat | 0.17 | 0.79 |
| P&L t-stat, gross, unsmoothed | 3.50 | 2.64 |
| Sharpe, gross, best-net half-life | 1.07 | 0.76 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.61 | 0.39 |
| best-net half-life | 40 | 20 |
| style R² | 0.10 | 0.19 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 1.15 | **1.00** | 0.03 | 0.06 | 0.04 |
| unsmoothed (h0) | 1.15 | 1.00 | 0.03 | 0.06 | 0.04 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.03 | -0.00 | 0.05 | -0.01 | 0.01 | 0.13 | 0.05 | -0.18 | -0.10 | 0.08 | -0.06 | 0.03 | -0.05 | 0.04 | 0.07 | 0.10 | 0.48 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.34 | 1.15 | 0.43% | 0.78% | 6.2% |
| 2 | 0.48 | 1.09 | 0.61% | 0.51% | 4.1% |
| 5 | 0.54 | 1.09 | 0.67% | 0.43% | 3.4% |
| 10 | 0.57 | 1.08 | 0.70% | 0.38% | 3.0% |
| 20 | 0.61 | 1.09 | 0.74% | 0.33% | 2.7% |
| 40 | 0.61 | 1.07 | 0.74% | 0.30% | 2.4% |
| 60 | 0.58 | 1.03 | 0.70% | 0.29% | 2.3% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.01 | 0.01 | 0.00 | 0.00 | 0.01 | 0.01 | 0.01 | 0.01 | 0.01 | 0.02 | 0.02 | 0.01 | 0.01 | 0.01 | 0.01 | 0.01 | 0.01 | 0.00 | 0.00 | -0.00 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=40).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.05 | 1.91 | 0.75 | 1.91 | 0.75 | 1.92 | 1.39 |
| 2013 | 0.05 | 0.62 | -0.63 | 0.62 | -0.63 | -0.12 | -0.71 |
| 2014 | 0.50 | 2.45 | 1.41 | 2.45 | 1.41 | 1.41 | 0.87 |
| 2015 | -0.33 | -0.73 | -1.72 | -0.73 | -1.72 | -1.07 | -1.63 |
| 2016 | 0.13 | 2.17 | 1.31 | 2.17 | 1.31 | 2.32 | 1.85 |
| 2017 | 0.07 | 2.42 | 1.50 | 2.42 | 1.50 | 2.65 | 2.17 |
| 2018 | -0.12 | 0.78 | -0.11 | 0.78 | -0.11 | 0.46 | -0.03 |
| 2019 | -0.12 | 0.58 | -0.26 | 0.58 | -0.26 | 1.14 | 0.64 |
| 2020 | 0.06 | 0.48 | 0.03 | 0.48 | 0.03 | 0.33 | 0.00 |
| 2021 | -0.18 | 1.91 | 1.20 | 1.91 | 1.20 | 2.03 | 1.60 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 1.15

- Top 1% of name-days: 41% of the gross P&L (11% of the absolute contributions); top 10 names: 10%.
- Returns clipped at ±30%: gross Sharpe 1.26 (return a year 1.56% against 1.46%).
- Against the market: long side 0.68% a year (Sharpe 0.99), short side 0.79% (Sharpe 1.14; positive = its names lagged the market); long share 46%. Raw: long 8.53%, short -7.08%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -0% | -0.00% | -0.01 | 0.35 |
| mid | 47% | 0.68% | 0.83 | 0.34 |
| high | 53% | 0.78% | 1.22 | 0.31 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| CWEI@2004-01-02 |  | 0.033% | 2.3% | 1340 |
| CLR@2007-05-15 | CLR | -0.032% | -2.2% | 2517 |
| IMMU@2004-01-02 |  | 0.030% | 2.1% | 926 |
| DDS@2004-01-02 | DDS | 0.028% | 1.9% | 2517 |
| CD@2004-01-02 | CAR | -0.025% | -1.7% | 2517 |
| X@2004-01-02 | X | 0.024% | 1.7% | 2517 |
| APPY@2007-08-28 | RIOT | 0.024% | 1.6% | 439 |
| SSTK@2012-10-11 | SSTK | 0.023% | 1.6% | 2055 |
| AGIO@2013-07-24 | AGIO | 0.023% | 1.6% | 1868 |
| OMI@2004-01-02 | OMI | 0.023% | 1.6% | 2367 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00100 | 193.5% | -0.1943% | -1.3% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00077 | 230.9% | 0.1779% | 1.2% |  |
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00062 | 281.1% | -0.1736% | -1.2% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00052 | 295.4% | -0.1551% | -1.1% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | 0.00087 | 170.8% | 0.1483% | 1.0% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | -0.00096 | 145.0% | -0.1390% | -1.0% |  |
| 2021-11-29 | KRYS@2017-09-20 | KRYS | -0.00108 | 121.7% | -0.1318% | -0.9% |  |
| 2021-07-26 | DNJR@2018-03-20 | BTBT | -0.00117 | 109.7% | -0.1280% | -0.9% |  |
| 2019-08-05 | ALLK@2018-07-19 | ALLK | -0.00104 | 110.5% | -0.1148% | -0.8% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | 0.00081 | 130.0% | 0.1053% | 0.7% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.19 | 0.04 | 0.17 |

## Trials

Trials in this window, every evaluation counted: **24,362**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
