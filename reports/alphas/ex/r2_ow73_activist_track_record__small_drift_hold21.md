# r2_ow73_activist_track_record__small_drift_hold21

OW67 first 13D (non-index holder, pct >= 5, no pure deal 13D) by a filer with a point-in-time record: TR = sum AR(k, k + 126) / (n + 3) over its campaigns known 127-882 sessions before, percentile tr among filers with a record; value v (tr - 0.5) 2; less liquid half, drift record, HOLD 21.

Family OW, catalogue idea OW73; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.52** |
| Sharpe, gross, unsmoothed | 0.52 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.51 / 0.51 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.51 / 0.51 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 138% / 54% / 62% |
| rank IC (1 session ahead), mean | 0.0004 |
| IC information ratio, annualised | 0.05 |
| IC t-stat (Newey-West, 10 lags) | 0.12 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 100% |
| event IC (scored names only), mean / t-stat | n/a / n/a |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.67 |
| best-net smoothing half-life (sessions) | 0 |
| Sharpe, gross, best-net half-life | 0.52 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.36 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.36 |
| Sharpe, net, traded one session later | 0.26 |
| Sharpe, net of the cost model ($100M) | -1.26 |
| annual return, net of 5 bps | 2.75% |
| daily turnover | 8.2% |
| cost-model cost a year | 14.29% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 4.42% / -0.49% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 55% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.97.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.52 | 0.50 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.52 | 0.50 |
| residual Sharpe after momentum and reversal | 0.51 | 0.51 |
| Sharpe, gross, returns clipped at ±30% | 0.51 | 0.49 |
| rank IC x 100 | 0.04 | -0.35 |
| IC t-stat | 0.12 | -1.96 |
| P&L t-stat, gross, unsmoothed | 1.67 | 1.63 |
| Sharpe, gross, best-net half-life | 0.52 | 0.50 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.36 | 0.40 |
| best-net half-life | 0 | 0 |
| style R² | 0.01 | 0.01 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.52 | **0.51** | 0.07 | -0.01 | 0.00 |
| unsmoothed (h0) | 0.52 | 0.51 | 0.07 | -0.01 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.02 | -0.03 | 0.01 | 0.01 | 0.00 | 0.04 | 0.03 | -0.01 | 0.01 | 0.06 | 0.01 | -0.03 | -0.04 | -0.02 | -0.00 | 0.01 | 0.31 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.36 | 0.52 | 2.75% | 1.03% | 8.2% |
| 2 | 0.31 | 0.44 | 2.66% | 0.94% | 7.5% |
| 5 | 0.24 | 0.36 | 2.14% | 0.89% | 7.0% |
| 10 | 0.04 | 0.15 | 0.31% | 0.80% | 6.3% |
| 20 | 0.09 | 0.20 | 0.74% | 0.67% | 5.3% |
| 40 | 0.18 | 0.29 | 1.15% | 0.52% | 4.1% |
| 60 | 0.19 | 0.31 | 1.13% | 0.48% | 3.8% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.04 | 0.18 | 0.21 | 0.04 | 0.08 | 0.08 | -0.00 | 0.10 | -0.05 | -0.04 | -0.09 | -0.10 | -0.05 | 0.11 | 0.38 | 0.29 | 0.11 | -0.11 | -0.19 | -0.20 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=0).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.11 | -1.51 | -1.65 | -1.51 | -1.65 | -1.51 | -1.65 |
| 2013 | -1.30 | 1.30 | 1.20 | 1.30 | 1.20 | 1.30 | 1.20 |
| 2014 | 1.25 | -1.68 | -1.83 | -1.68 | -1.83 | -1.68 | -1.83 |
| 2015 | -0.09 | 1.39 | 1.20 | 1.39 | 1.20 | 1.39 | 1.20 |
| 2016 | -0.83 | 1.02 | 0.93 | 1.02 | 0.93 | 1.02 | 0.93 |
| 2017 | 0.33 | 0.89 | 0.72 | 0.89 | 0.72 | 0.89 | 0.72 |
| 2018 | 0.37 | 0.41 | 0.18 | 0.41 | 0.18 | 0.41 | 0.18 |
| 2019 | 0.30 | -0.42 | -0.65 | -0.42 | -0.65 | -0.42 | -0.65 |
| 2020 | -0.23 | 2.05 | 1.90 | 2.05 | 1.90 | 2.05 | 1.90 |
| 2021 | 0.57 | 0.61 | 0.46 | 0.61 | 0.46 | 0.61 | 0.46 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.52

- Top 1% of name-days: 138% of the gross P&L (54% of the absolute contributions); top 10 names: 62%.
- Returns clipped at ±30%: gross Sharpe 0.51 (return a year 3.88% against 3.92%).
- Against the market: long side 4.42% a year (Sharpe 0.68), short side -0.49% (Sharpe -0.11; positive = its names lagged the market); long share 113%. Raw: long 8.84%, short -4.92%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 42% | 1.65% | 0.28 | 0.21 |
| mid | 59% | 2.32% | 0.42 | 0.20 |
| high | -1% | -0.05% | -0.04 | 0.13 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| IDTI@2004-01-02 | IDTI | -0.714% | -18.2% | 992 |
| SWIR@2004-01-02 | SWIR | 0.709% | 18.1% | 1055 |
| TQNT@2004-01-02 |  | 0.682% | 17.4% | 304 |
| ASF@2004-01-02 | NSP | 0.646% | 16.5% | 1368 |
| PRSP@2018-06-01 |  | 0.638% | 16.3% | 296 |
| HAWK@2013-04-19 |  | -0.627% | -16.0% | 567 |
| DGIT@2004-01-02 |  | 0.557% | 14.2% | 268 |
| BLOX@2012-04-20 |  | 0.514% | 13.1% | 422 |
| EBIX@2004-01-02 | EBIX | 0.487% | 12.4% | 1368 |
| FMI@2013-09-25 |  | -0.449% | -11.5% | 479 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2016-05-12 | BLOX@2012-04-20 | BLOX | 0.33425 | 24.4% | 8.1434% | 20.8% |  |
| 2013-10-29 | NSI@2004-05-11 | NTRI | 0.29055 | 20.7% | 6.0160% | 15.4% |  |
| 2020-04-17 | SWIR@2004-01-02 | SWIR | 0.16451 | 22.6% | 3.7234% | 9.5% |  |
| 2020-11-16 | GMS@2016-05-26 | GMS | -0.21466 | 17.3% | -3.7093% | -9.5% |  |
| 2018-06-21 | WSPI@2005-11-02 | WEB | 0.31903 | 11.4% | 3.6441% | 9.3% |  |
| 2014-10-08 | HAWK@2013-04-19 | HAWK | -0.28118 | 12.0% | -3.3656% | -8.6% |  |
| 2012-05-01 | IDTI@2004-01-02 | IDTI | 0.34124 | -9.5% | -3.2487% | -8.3% |  |
| 2020-11-05 | TSAI@2004-01-02 | ACIW | 0.42374 | 6.3% | 2.6836% | 6.9% |  |
| 2014-09-25 | HAWK@2013-04-19 | HAWK | -0.31029 | 8.5% | -2.6516% | -6.8% |  |
| 2015-12-29 | PBY@2004-01-02 | PBY | 0.29960 | 8.8% | 2.6329% | 6.7% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.15 | 0.02 | -0.07 |

## Trials

Trials in this window, every evaluation counted: **66,061**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
