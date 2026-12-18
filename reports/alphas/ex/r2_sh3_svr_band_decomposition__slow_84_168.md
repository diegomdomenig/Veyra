# r2_sh3_svr_band_decomposition__slow_84_168

SH3: one frequency band of the off-exchange short ratio; E_h = exponentially weighted mean (truncated at min(6h, 1,000) sessions, 940 on dsv; valid days only) of q* = logit FINRA short ratio SV/TV minus its daily median; fast = E2 - E10, mid = E10 - E42, slow = E42 - E168, base = E168 ⟂ K (SH1's structural controls); raw = -band; FINRA files and bars through t-1; slow band with a slower edge: -(E84 - E168).

Family SH, catalogue idea SH3; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **1.13** |
| Sharpe, gross, unsmoothed | 1.13 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.97 / 0.97 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 1.19 / 1.19 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 57% / 11% / 13% |
| rank IC (1 session ahead), mean | -0.0004 |
| IC information ratio, annualised | -0.21 |
| IC t-stat (Newey-West, 10 lags) | -0.58 |
| years with positive IC | 40% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | -0.0004 / -0.58 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 3.35 |
| best-net smoothing half-life (sessions) | 20 |
| Sharpe, gross, best-net half-life | 1.06 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.60 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.47 |
| Sharpe, net, traded one session later | 0.59 |
| Sharpe, net of the cost model ($100M) | 0.21 |
| annual return, net of 5 bps | 0.71% |
| daily turnover | 2.3% |
| cost-model cost a year | 0.76% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.55% / 0.73% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.79.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.13 | 0.82 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 1.13 | 0.82 |
| residual Sharpe after momentum and reversal | 0.97 | 0.76 |
| Sharpe, gross, returns clipped at ±30% | 1.19 | 0.87 |
| rank IC x 100 | -0.04 | 0.03 |
| IC t-stat | -0.58 | 0.37 |
| P&L t-stat, gross, unsmoothed | 3.35 | 2.50 |
| Sharpe, gross, best-net half-life | 1.06 | 0.76 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.60 | 0.40 |
| best-net half-life | 20 | 10 |
| style R² | 0.10 | 0.18 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 1.13 | **0.97** | 0.02 | 0.06 | 0.04 |
| unsmoothed (h0) | 1.13 | 0.97 | 0.02 | 0.06 | 0.04 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.02 | 0.01 | 0.05 | -0.01 | 0.01 | 0.12 | 0.03 | -0.20 | -0.11 | 0.06 | -0.05 | 0.05 | -0.04 | 0.05 | 0.07 | 0.10 | 0.46 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.47 | 1.13 | 0.59% | 0.57% | 4.5% |
| 2 | 0.56 | 1.09 | 0.70% | 0.40% | 3.2% |
| 5 | 0.59 | 1.08 | 0.72% | 0.35% | 2.8% |
| 10 | 0.60 | 1.07 | 0.72% | 0.32% | 2.5% |
| 20 | 0.60 | 1.06 | 0.71% | 0.29% | 2.3% |
| 40 | 0.56 | 1.01 | 0.66% | 0.28% | 2.2% |
| 60 | 0.53 | 0.97 | 0.62% | 0.27% | 2.1% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.04 | -0.04 | -0.04 | -0.04 | -0.04 | -0.04 | -0.04 | -0.04 | -0.04 | -0.04 | -0.04 | -0.05 | -0.05 | -0.05 | -0.05 | -0.05 | -0.05 | -0.06 | -0.06 | -0.06 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=20).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.01 | 1.81 | 0.90 | 1.81 | 0.90 | 1.79 | 1.25 |
| 2013 | -0.14 | 0.52 | -0.46 | 0.52 | -0.46 | 0.12 | -0.48 |
| 2014 | 0.42 | 2.68 | 1.84 | 2.68 | 1.84 | 2.07 | 1.52 |
| 2015 | -0.47 | -0.93 | -1.73 | -0.93 | -1.73 | -1.15 | -1.70 |
| 2016 | 0.17 | 2.45 | 1.75 | 2.45 | 1.75 | 2.36 | 1.88 |
| 2017 | 0.20 | 2.70 | 1.98 | 2.70 | 1.98 | 2.63 | 2.16 |
| 2018 | -0.15 | 0.57 | -0.13 | 0.57 | -0.13 | 0.36 | -0.13 |
| 2019 | -0.13 | 0.91 | 0.23 | 0.91 | 0.23 | 1.21 | 0.72 |
| 2020 | -0.04 | 0.18 | -0.20 | 0.18 | -0.20 | 0.12 | -0.21 |
| 2021 | -0.26 | 1.70 | 1.11 | 1.70 | 1.11 | 1.82 | 1.39 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 1.13

- Top 1% of name-days: 57% of the gross P&L (11% of the absolute contributions); top 10 names: 13%.
- Returns clipped at ±30%: gross Sharpe 1.19 (return a year 1.46% against 1.41%).
- Against the market: long side 0.64% a year (Sharpe 0.94), short side 0.79% (Sharpe 1.16; positive = its names lagged the market); long share 45%. Raw: long 8.49%, short -7.08%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 12% | 0.17% | 0.21 | 0.35 |
| mid | 35% | 0.50% | 0.58 | 0.34 |
| high | 53% | 0.75% | 1.18 | 0.31 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| CWEI@2004-01-02 |  | 0.039% | 2.8% | 1340 |
| CD@2004-01-02 | CAR | -0.031% | -2.2% | 2517 |
| CROX@2006-02-08 | CROX | 0.030% | 2.2% | 2517 |
| IMMU@2004-01-02 |  | 0.030% | 2.1% | 926 |
| TSLA@2010-06-29 | TSLA | 0.030% | 2.1% | 2517 |
| DDS@2004-01-02 | DDS | 0.030% | 2.1% | 2517 |
| APPY@2007-08-28 | RIOT | 0.029% | 2.0% | 439 |
| MGNX@2013-10-10 | MGNX | 0.027% | 1.9% | 1742 |
| SSTK@2012-10-11 | SSTK | 0.025% | 1.7% | 2055 |
| FLGT@2016-09-29 | FLGT | -0.023% | -1.7% | 442 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00089 | 230.9% | 0.2044% | 1.4% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00096 | 193.5% | -0.1861% | -1.3% |  |
| 2021-07-26 | DNJR@2018-03-20 | BTBT | -0.00135 | 109.7% | -0.1483% | -1.1% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | -0.00094 | 145.0% | -0.1367% | -1.0% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | 0.00076 | 170.8% | 0.1298% | 0.9% |  |
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00045 | 281.1% | -0.1272% | -0.9% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00042 | 295.4% | -0.1251% | -0.9% |  |
| 2021-11-29 | KRYS@2017-09-20 | KRYS | -0.00102 | 121.7% | -0.1246% | -0.9% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00056 | 199.7% | 0.1121% | 0.8% |  |
| 2014-10-06 | SOLR@2008-07-24 | GTAT | 0.00116 | -92.8% | -0.1072% | -0.8% | yes |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.17 | -0.03 | 0.08 |

## Trials

Trials in this window, every evaluation counted: **25,202**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
