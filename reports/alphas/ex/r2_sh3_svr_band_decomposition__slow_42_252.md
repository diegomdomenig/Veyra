# r2_sh3_svr_band_decomposition__slow_42_252

SH3: one frequency band of the off-exchange short ratio; E_h = exponentially weighted mean (truncated at min(6h, 1,000) sessions, 940 on dsv; valid days only) of q* = logit FINRA short ratio SV/TV minus its daily median; fast = E2 - E10, mid = E10 - E42, slow = E42 - E168, base = E168 ⟂ K (SH1's structural controls); raw = -band; FINRA files and bars through t-1; slow band with a slower base: -(E42 - E252).

Family SH, catalogue idea SH3; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **1.16** |
| Sharpe, gross, unsmoothed | 1.16 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 1.00 / 1.00 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 1.24 / 1.24 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 48% / 11% / 8% |
| rank IC (1 session ahead), mean | -0.0001 |
| IC information ratio, annualised | -0.05 |
| IC t-stat (Newey-West, 10 lags) | -0.16 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | -0.0001 / -0.16 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 3.49 |
| best-net smoothing half-life (sessions) | 20 |
| Sharpe, gross, best-net half-life | 1.10 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.63 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.39 |
| Sharpe, net, traded one session later | 0.61 |
| Sharpe, net of the cost model ($100M) | 0.22 |
| annual return, net of 5 bps | 0.76% |
| daily turnover | 2.6% |
| cost-model cost a year | 0.82% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.60% / 0.77% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.81.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.16 | 0.86 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 1.16 | 0.86 |
| residual Sharpe after momentum and reversal | 1.00 | 0.80 |
| Sharpe, gross, returns clipped at ±30% | 1.24 | 0.92 |
| rank IC x 100 | -0.01 | 0.06 |
| IC t-stat | -0.16 | 0.63 |
| P&L t-stat, gross, unsmoothed | 3.49 | 2.64 |
| Sharpe, gross, best-net half-life | 1.10 | 0.78 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.63 | 0.42 |
| best-net half-life | 20 | 20 |
| style R² | 0.11 | 0.19 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 1.16 | **1.00** | 0.03 | 0.06 | 0.04 |
| unsmoothed (h0) | 1.16 | 1.00 | 0.03 | 0.06 | 0.04 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.06 | -0.03 | 0.05 | -0.01 | 0.01 | 0.13 | 0.04 | -0.19 | -0.11 | 0.09 | -0.05 | 0.04 | -0.05 | 0.04 | 0.07 | 0.11 | 0.51 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.39 | 1.16 | 0.50% | 0.73% | 5.8% |
| 2 | 0.52 | 1.11 | 0.66% | 0.49% | 3.9% |
| 5 | 0.57 | 1.10 | 0.71% | 0.41% | 3.2% |
| 10 | 0.60 | 1.10 | 0.74% | 0.36% | 2.9% |
| 20 | 0.63 | 1.10 | 0.76% | 0.32% | 2.6% |
| 40 | 0.62 | 1.08 | 0.75% | 0.29% | 2.3% |
| 60 | 0.60 | 1.04 | 0.72% | 0.28% | 2.3% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.01 | -0.01 | -0.02 | -0.02 | -0.01 | -0.01 | -0.01 | -0.01 | -0.01 | -0.01 | -0.01 | -0.01 | -0.01 | -0.01 | -0.01 | -0.01 | -0.02 | -0.02 | -0.02 | -0.02 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=20).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.04 | 1.94 | 0.84 | 1.94 | 0.84 | 1.98 | 1.41 |
| 2013 | -0.03 | 0.59 | -0.60 | 0.59 | -0.60 | 0.02 | -0.61 |
| 2014 | 0.48 | 2.85 | 1.84 | 2.85 | 1.84 | 2.02 | 1.45 |
| 2015 | -0.39 | -0.84 | -1.78 | -0.84 | -1.78 | -1.16 | -1.73 |
| 2016 | 0.15 | 2.32 | 1.49 | 2.32 | 1.49 | 2.38 | 1.89 |
| 2017 | 0.11 | 2.53 | 1.68 | 2.53 | 1.68 | 2.50 | 2.00 |
| 2018 | -0.13 | 0.72 | -0.11 | 0.72 | -0.11 | 0.53 | 0.02 |
| 2019 | -0.13 | 0.71 | -0.09 | 0.71 | -0.09 | 1.26 | 0.75 |
| 2020 | 0.00 | 0.34 | -0.09 | 0.34 | -0.09 | 0.24 | -0.09 |
| 2021 | -0.22 | 1.79 | 1.11 | 1.79 | 1.11 | 1.99 | 1.56 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 1.16

- Top 1% of name-days: 48% of the gross P&L (11% of the absolute contributions); top 10 names: 8%.
- Returns clipped at ±30%: gross Sharpe 1.24 (return a year 1.55% against 1.48%).
- Against the market: long side 0.69% a year (Sharpe 0.99), short side 0.81% (Sharpe 1.16; positive = its names lagged the market); long share 46%. Raw: long 8.54%, short -7.06%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 6% | 0.08% | 0.10 | 0.35 |
| mid | 42% | 0.62% | 0.73 | 0.34 |
| high | 53% | 0.78% | 1.21 | 0.31 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| CWEI@2004-01-02 |  | 0.034% | 2.3% | 1340 |
| IMMU@2004-01-02 |  | 0.031% | 2.1% | 926 |
| CLR@2007-05-15 | CLR | -0.029% | -2.0% | 2517 |
| DDS@2004-01-02 | DDS | 0.029% | 2.0% | 2517 |
| CD@2004-01-02 | CAR | -0.028% | -1.9% | 2517 |
| APPY@2007-08-28 | RIOT | 0.026% | 1.8% | 439 |
| CROX@2006-02-08 | CROX | 0.026% | 1.8% | 2517 |
| MGNX@2013-10-10 | MGNX | 0.024% | 1.6% | 1742 |
| SSTK@2012-10-11 | SSTK | 0.023% | 1.6% | 2055 |
| ACAD@2004-05-27 | ACAD | -0.023% | -1.6% | 2245 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00099 | 193.5% | -0.1920% | -1.3% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00083 | 230.9% | 0.1919% | 1.3% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00049 | 295.4% | -0.1446% | -1.0% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | 0.00084 | 170.8% | 0.1441% | 1.0% |  |
| 2021-07-26 | DNJR@2018-03-20 | BTBT | -0.00126 | 109.7% | -0.1378% | -0.9% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | -0.00094 | 145.0% | -0.1364% | -0.9% |  |
| 2021-11-29 | KRYS@2017-09-20 | KRYS | -0.00109 | 121.7% | -0.1324% | -0.9% |  |
| 2019-08-05 | ALLK@2018-07-19 | ALLK | -0.00102 | 110.5% | -0.1132% | -0.8% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00053 | 199.7% | 0.1059% | 0.7% |  |
| 2014-10-06 | SOLR@2008-07-24 | GTAT | 0.00114 | -92.8% | -0.1054% | -0.7% | yes |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.18 | 0.01 | 0.14 |

## Trials

Trials in this window, every evaluation counted: **25,286**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
