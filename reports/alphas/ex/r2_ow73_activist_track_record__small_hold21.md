# r2_ow73_activist_track_record__small_hold21

OW67 first 13D (non-index holder, pct >= 5, no pure deal 13D) by a filer with a point-in-time record: TR = sum AR(k, k + 126) / (n + 3) over its campaigns known 127-882 sessions before, percentile tr among filers with a record; value v (tr - 0.5) 2; less liquid half, HOLD 21.

Family OW, catalogue idea OW73; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=2)** | **0.42** |
| Sharpe, gross, unsmoothed | 0.42 |
| Sharpe, gross, after momentum and reversal (h=2 / h0) | 0.43 / 0.44 |
| Sharpe, gross, returns clipped at ±30% (h=2 / h0) | 0.43 / 0.41 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 127% / 55% / -26% |
| rank IC (1 session ahead), mean | 0.0037 |
| IC information ratio, annualised | 0.50 |
| IC t-stat (Newey-West, 10 lags) | 1.22 |
| years with positive IC | 60% |
| share of names scored exactly 0 (sparse above 50%) | 100% |
| event IC (scored names only), mean / t-stat | n/a / n/a |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.38 |
| best-net smoothing half-life (sessions) | 2 |
| Sharpe, gross, best-net half-life | 0.42 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.29 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.29 |
| Sharpe, net, traded one session later | 0.27 |
| Sharpe, net of the cost model ($100M) | -0.91 |
| annual return, net of 5 bps | 2.40% |
| daily turnover | 7.5% |
| cost-model cost a year | 11.29% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 3.79% / -0.29% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 55% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.97.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.42 | 0.37 |
| best-gross half-life | 2 | 2 |
| Sharpe, gross, unsmoothed | 0.42 | 0.36 |
| residual Sharpe after momentum and reversal | 0.43 | 0.36 |
| Sharpe, gross, returns clipped at ±30% | 0.43 | 0.36 |
| rank IC x 100 | 0.37 | -0.39 |
| IC t-stat | 1.22 | -2.16 |
| P&L t-stat, gross, unsmoothed | 1.38 | 1.21 |
| Sharpe, gross, best-net half-life | 0.42 | 0.37 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.29 | 0.29 |
| best-net half-life | 2 | 2 |
| style R² | 0.02 | 0.02 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=2) | 0.42 | **0.43** | -0.05 | 0.03 | 0.00 |
| unsmoothed (h0) | 0.42 | 0.44 | -0.07 | -0.01 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.03 | -0.01 | -0.06 | -0.02 | 0.06 | 0.04 | -0.04 | -0.03 | -0.04 | 0.05 | 0.04 | 0.02 | 0.05 | -0.01 | -0.08 | 0.02 | 0.22 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.27 | 0.42 | 2.09% | 1.04% | 8.3% |
| 2 | 0.29 | 0.42 | 2.40% | 0.95% | 7.5% |
| 5 | 0.21 | 0.33 | 1.82% | 0.89% | 7.1% |
| 10 | -0.11 | 0.01 | -0.96% | 0.80% | 6.3% |
| 20 | 0.02 | 0.14 | 0.19% | 0.67% | 5.3% |
| 40 | 0.08 | 0.20 | 0.52% | 0.52% | 4.1% |
| 60 | 0.11 | 0.23 | 0.66% | 0.48% | 3.8% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.37 | 0.49 | 0.56 | 0.42 | 0.45 | 0.42 | 0.26 | 0.32 | 0.26 | 0.22 | 0.25 | 0.24 | 0.31 | 0.40 | 0.55 | 0.42 | 0.12 | -0.03 | -0.12 | -0.05 |

## By year

Sharpe gross / net at the best-gross half-life (h=2), unsmoothed (h0) and at the best-net half-life (h=2).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.11 | -1.58 | -1.72 | -1.51 | -1.65 | -1.58 | -1.72 |
| 2013 | -1.42 | 2.04 | 1.95 | 1.51 | 1.40 | 2.04 | 1.95 |
| 2014 | 1.25 | -1.27 | -1.40 | -1.68 | -1.83 | -1.27 | -1.40 |
| 2015 | -0.09 | 1.48 | 1.31 | 1.39 | 1.20 | 1.48 | 1.31 |
| 2016 | -0.83 | 1.17 | 1.09 | 1.02 | 0.93 | 1.17 | 1.09 |
| 2017 | 0.33 | 0.20 | 0.04 | 0.89 | 0.72 | 0.20 | 0.04 |
| 2018 | 0.26 | 0.58 | 0.37 | 0.70 | 0.47 | 0.58 | 0.37 |
| 2019 | 0.30 | -0.48 | -0.68 | -0.42 | -0.65 | -0.48 | -0.68 |
| 2020 | 1.39 | -0.55 | -0.65 | 0.05 | -0.08 | -0.55 | -0.65 |
| 2021 | 2.46 | 2.40 | 2.26 | 1.74 | 1.58 | 2.40 | 2.26 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=2), gross Sharpe 0.42

- Top 1% of name-days: 127% of the gross P&L (55% of the absolute contributions); top 10 names: -26%.
- Returns clipped at ±30%: gross Sharpe 0.43 (return a year 3.52% against 3.51%).
- Against the market: long side 3.79% a year (Sharpe 0.52), short side -0.29% (Sharpe -0.06; positive = its names lagged the market); long share 108%. Raw: long 7.39%, short -3.88%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 97% | 3.41% | 0.53 | 0.24 |
| mid | 5% | 0.19% | 0.03 | 0.24 |
| high | -3% | -0.10% | -0.07 | 0.14 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| PDX@2004-01-02 | MD | -1.679% | -47.9% | 1561 |
| DGIT@2004-01-02 |  | 0.823% | 23.5% | 312 |
| ASF@2004-01-02 | NSP | 0.703% | 20.0% | 1561 |
| FMI@2013-09-25 |  | -0.696% | -19.9% | 536 |
| IDTI@2004-01-02 | IDTI | -0.694% | -19.8% | 1126 |
| TQNT@2004-01-02 |  | 0.593% | 16.9% | 356 |
| NSI@2004-05-11 |  | 0.589% | 16.8% | 1126 |
| BLOX@2012-04-20 |  | 0.562% | 16.0% | 495 |
| HAWK@2013-04-19 |  | -0.557% | -15.9% | 644 |
| GBX@2004-01-02 | GBX | -0.557% | -15.9% | 1561 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2016-05-12 | BLOX@2012-04-20 | BLOX | 0.33423 | 24.4% | 8.1429% | 23.3% |  |
| 2020-03-18 | PDX@2004-01-02 | MD | 0.34896 | -22.2% | -7.7432% | -22.1% |  |
| 2013-10-29 | NSI@2004-05-11 | NTRI | 0.29030 | 20.7% | 6.0108% | 17.2% |  |
| 2020-03-19 | PDX@2004-01-02 | MD | 0.33575 | 11.2% | 3.7447% | 10.7% |  |
| 2020-04-17 | SWIR@2004-01-02 | SWIR | 0.15873 | 22.6% | 3.5925% | 10.3% |  |
| 2020-03-12 | PDX@2004-01-02 | MD | 0.26350 | -13.3% | -3.5033% | -10.0% |  |
| 2014-10-08 | HAWK@2013-04-19 | HAWK | -0.28056 | 12.0% | -3.3581% | -9.6% |  |
| 2020-03-16 | PDX@2004-01-02 | MD | 0.30427 | -11.0% | -3.3378% | -9.5% |  |
| 2020-11-16 | GMS@2016-05-26 | GMS | -0.19085 | 17.3% | -3.2979% | -9.4% |  |
| 2012-05-01 | IDTI@2004-01-02 | IDTI | 0.33998 | -9.5% | -3.2367% | -9.2% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.42

- Top 1% of name-days: 137% of the gross P&L (55% of the absolute contributions); top 10 names: -15%.
- Returns clipped at ±30%: gross Sharpe 0.41 (return a year 3.21% against 3.27%).
- Against the market: long side 3.06% a year (Sharpe 0.44), short side 0.19% (Sharpe 0.04; positive = its names lagged the market); long share 94%. Raw: long 6.34%, short -3.07%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 97% | 3.16% | 0.52 | 0.21 |
| mid | 1% | 0.02% | 0.00 | 0.21 |
| high | 3% | 0.09% | 0.07 | 0.13 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| PDX@2004-01-02 | MD | -2.150% | -65.8% | 1378 |
| IDTI@2004-01-02 | IDTI | -0.715% | -21.9% | 992 |
| SWIR@2004-01-02 | SWIR | 0.709% | 21.7% | 1062 |
| TQNT@2004-01-02 |  | 0.682% | 20.9% | 304 |
| PRSP@2018-06-01 |  | -0.647% | -19.8% | 303 |
| ASF@2004-01-02 | NSP | 0.641% | 19.6% | 1378 |
| HAWK@2013-04-19 |  | -0.627% | -19.2% | 567 |
| DGIT@2004-01-02 |  | 0.557% | 17.0% | 268 |
| AMHC@2004-01-02 | TVTY | 0.552% | 16.9% | 1378 |
| BLOX@2012-04-20 |  | 0.514% | 15.7% | 422 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2016-05-12 | BLOX@2012-04-20 | BLOX | 0.33425 | 24.4% | 8.1434% | 24.9% |  |
| 2013-10-29 | NSI@2004-05-11 | NTRI | 0.29055 | 20.7% | 6.0160% | 18.4% |  |
| 2020-03-12 | PDX@2004-01-02 | MD | 0.34786 | -13.3% | -4.6249% | -14.2% |  |
| 2020-03-16 | PDX@2004-01-02 | MD | 0.36851 | -11.0% | -4.0425% | -12.4% |  |
| 2020-04-17 | SWIR@2004-01-02 | SWIR | 0.16451 | 22.6% | 3.7234% | 11.4% |  |
| 2020-11-16 | GMS@2016-05-26 | GMS | -0.21466 | 17.3% | -3.7093% | -11.4% |  |
| 2020-03-09 | PDX@2004-01-02 | MD | 0.33885 | -10.9% | -3.6993% | -11.3% |  |
| 2018-06-21 | WSPI@2005-11-02 | WEB | 0.31903 | 11.4% | 3.6441% | 11.2% |  |
| 2020-03-17 | PDX@2004-01-02 | MD | 0.38274 | -9.5% | -3.6224% | -11.1% |  |
| 2014-10-08 | HAWK@2013-04-19 | HAWK | -0.28118 | 12.0% | -3.3656% | -10.3% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.12 | 0.38 | 0.42 |

## Trials

Trials in this window, every evaluation counted: **65,550**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
