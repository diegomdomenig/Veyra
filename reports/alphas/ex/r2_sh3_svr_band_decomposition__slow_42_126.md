# r2_sh3_svr_band_decomposition__slow_42_126

SH3: one frequency band of the off-exchange short ratio; E_h = exponentially weighted mean (truncated at min(6h, 1,000) sessions, 940 on dsv; valid days only) of q* = logit FINRA short ratio SV/TV minus its daily median; fast = E2 - E10, mid = E10 - E42, slow = E42 - E168, base = E168 ⟂ K (SH1's structural controls); raw = -band; FINRA files and bars through t-1; slow band with a faster base: -(E42 - E126).

Family SH, catalogue idea SH3; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **1.13** |
| Sharpe, gross, unsmoothed | 1.13 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.98 / 0.98 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 1.26 / 1.26 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 35% / 11% / 7% |
| rank IC (1 session ahead), mean | 0.0003 |
| IC information ratio, annualised | 0.16 |
| IC t-stat (Newey-West, 10 lags) | 0.47 |
| years with positive IC | 60% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0003 / 0.47 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 3.48 |
| best-net smoothing half-life (sessions) | 40 |
| Sharpe, gross, best-net half-life | 1.05 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.58 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.27 |
| Sharpe, net, traded one session later | 0.57 |
| Sharpe, net of the cost model ($100M) | 0.16 |
| annual return, net of 5 bps | 0.70% |
| daily turnover | 2.5% |
| cost-model cost a year | 0.81% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.52% / 0.77% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.81.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.13 | 0.84 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 1.13 | 0.84 |
| residual Sharpe after momentum and reversal | 0.98 | 0.78 |
| Sharpe, gross, returns clipped at ±30% | 1.26 | 0.94 |
| rank IC x 100 | 0.03 | 0.08 |
| IC t-stat | 0.47 | 0.93 |
| P&L t-stat, gross, unsmoothed | 3.48 | 2.61 |
| Sharpe, gross, best-net half-life | 1.05 | 0.74 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.58 | 0.36 |
| best-net half-life | 40 | 20 |
| style R² | 0.10 | 0.20 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 1.13 | **0.98** | 0.03 | 0.05 | 0.04 |
| unsmoothed (h0) | 1.13 | 0.98 | 0.03 | 0.05 | 0.04 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.05 | -0.02 | 0.05 | -0.01 | 0.01 | 0.13 | 0.06 | -0.16 | -0.10 | 0.09 | -0.07 | 0.02 | -0.05 | 0.04 | 0.07 | 0.10 | 0.45 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.27 | 1.13 | 0.34% | 0.82% | 6.5% |
| 2 | 0.43 | 1.07 | 0.53% | 0.54% | 4.3% |
| 5 | 0.49 | 1.06 | 0.60% | 0.45% | 3.5% |
| 10 | 0.53 | 1.06 | 0.64% | 0.39% | 3.1% |
| 20 | 0.57 | 1.06 | 0.69% | 0.35% | 2.7% |
| 40 | 0.58 | 1.05 | 0.70% | 0.31% | 2.5% |
| 60 | 0.55 | 1.00 | 0.67% | 0.30% | 2.4% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.03 | 0.03 | 0.02 | 0.02 | 0.03 | 0.03 | 0.03 | 0.03 | 0.03 | 0.04 | 0.04 | 0.03 | 0.03 | 0.03 | 0.03 | 0.03 | 0.02 | 0.02 | 0.02 | 0.02 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=40).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.05 | 1.87 | 0.66 | 1.87 | 0.66 | 1.92 | 1.38 |
| 2013 | 0.13 | 0.61 | -0.70 | 0.61 | -0.70 | -0.26 | -0.85 |
| 2014 | 0.51 | 2.27 | 1.17 | 2.27 | 1.17 | 1.03 | 0.49 |
| 2015 | -0.29 | -0.68 | -1.72 | -0.68 | -1.72 | -1.06 | -1.63 |
| 2016 | 0.11 | 2.03 | 1.13 | 2.03 | 1.13 | 2.26 | 1.78 |
| 2017 | 0.02 | 2.24 | 1.27 | 2.24 | 1.27 | 2.58 | 2.09 |
| 2018 | -0.11 | 0.81 | -0.13 | 0.81 | -0.13 | 0.49 | -0.02 |
| 2019 | -0.10 | 0.42 | -0.45 | 0.42 | -0.45 | 1.08 | 0.58 |
| 2020 | 0.11 | 0.60 | 0.12 | 0.60 | 0.12 | 0.48 | 0.14 |
| 2021 | -0.14 | 1.98 | 1.22 | 1.98 | 1.22 | 2.09 | 1.66 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 1.13

- Top 1% of name-days: 35% of the gross P&L (11% of the absolute contributions); top 10 names: 7%.
- Returns clipped at ±30%: gross Sharpe 1.26 (return a year 1.53% against 1.41%).
- Against the market: long side 0.68% a year (Sharpe 1.00), short side 0.75% (Sharpe 1.09; positive = its names lagged the market); long share 47%. Raw: long 8.53%, short -7.12%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -6% | -0.08% | -0.11 | 0.35 |
| mid | 52% | 0.74% | 0.93 | 0.34 |
| high | 54% | 0.76% | 1.21 | 0.31 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| CLR@2007-05-15 | CLR | -0.035% | -2.5% | 2517 |
| CWEI@2004-01-02 |  | 0.030% | 2.1% | 1340 |
| IMMU@2004-01-02 |  | 0.029% | 2.0% | 926 |
| DDS@2004-01-02 | DDS | 0.027% | 1.9% | 2517 |
| X@2004-01-02 | X | 0.026% | 1.8% | 2517 |
| OMI@2004-01-02 | OMI | 0.024% | 1.7% | 2367 |
| AGIO@2013-07-24 | AGIO | 0.023% | 1.6% | 1868 |
| CD@2004-01-02 | CAR | -0.023% | -1.6% | 2517 |
| ZGNX@2010-11-23 | ZGNX | -0.023% | -1.6% | 1574 |
| SSTK@2012-10-11 | SSTK | 0.022% | 1.6% | 2055 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00102 | 193.5% | -0.1966% | -1.4% |  |
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00064 | 281.1% | -0.1804% | -1.3% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00071 | 230.9% | 0.1646% | 1.2% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00056 | 295.4% | -0.1640% | -1.2% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | 0.00087 | 170.8% | 0.1481% | 1.1% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | -0.00097 | 145.0% | -0.1403% | -1.0% |  |
| 2021-11-29 | KRYS@2017-09-20 | KRYS | -0.00107 | 121.7% | -0.1301% | -0.9% |  |
| 2021-07-26 | DNJR@2018-03-20 | BTBT | -0.00106 | 109.7% | -0.1168% | -0.8% |  |
| 2019-08-05 | ALLK@2018-07-19 | ALLK | -0.00104 | 110.5% | -0.1149% | -0.8% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00065 | 171.6% | -0.1120% | -0.8% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.19 | 0.08 | 0.20 |

## Trials

Trials in this window, every evaluation counted: **25,244**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
