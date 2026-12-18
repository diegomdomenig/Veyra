# r2_xs18_ea_drift_news_silence__rev_large_base

revenue_sue only, large half, no multiplier.

Family XS, catalogue idea XS18; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.77** |
| Sharpe, gross, unsmoothed | 0.36 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.66 / 0.12 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.80 / 0.37 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -5% / 15% / 32% |
| rank IC (1 session ahead), mean | 0.0025 |
| IC information ratio, annualised | 1.25 |
| IC t-stat (Newey-West, 10 lags) | 3.84 |
| years with positive IC | 100% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0063 / 3.92 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.15 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.77 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.58 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.58 |
| Sharpe, net, traded one session later | 0.58 |
| Sharpe, net of the cost model ($100M) | 0.56 |
| annual return, net of 5 bps | 1.72% |
| daily turnover | 2.4% |
| cost-model cost a year | 0.39% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 2.06% / 0.23% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.93.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.77 | 0.56 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | 0.36 | 0.28 |
| residual Sharpe after momentum and reversal | 0.66 | 0.55 |
| Sharpe, gross, returns clipped at ±30% | 0.80 | 0.57 |
| rank IC x 100 | 0.25 | 0.18 |
| IC t-stat | 3.84 | 2.67 |
| P&L t-stat, gross, unsmoothed | 1.15 | 0.92 |
| Sharpe, gross, best-net half-life | 0.77 | 0.56 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.58 | 0.43 |
| best-net half-life | 60 | 60 |
| style R² | 0.66 | 0.69 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.77 | **0.66** | 0.46 | 0.04 | 0.49 |
| unsmoothed (h0) | 0.36 | 0.12 | 0.45 | 0.03 | 0.42 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.06 | -0.12 | 0.25 | 0.02 | -0.04 | 0.09 | 0.64 | -0.06 | 0.51 | 0.04 | -0.44 | -0.42 | -0.33 | -0.35 | 0.49 | 0.66 | 0.61 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.45 | 0.36 | -1.43% | 2.33% | 18.5% |
| 2 | -0.04 | 0.52 | -0.12% | 1.48% | 11.7% |
| 5 | 0.20 | 0.62 | 0.60% | 0.99% | 7.9% |
| 10 | 0.35 | 0.66 | 1.04% | 0.65% | 5.2% |
| 20 | 0.48 | 0.72 | 1.42% | 0.44% | 3.5% |
| 40 | 0.57 | 0.77 | 1.68% | 0.34% | 2.7% |
| 60 | 0.58 | 0.77 | 1.72% | 0.30% | 2.4% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.25 | 0.23 | 0.23 | 0.25 | 0.24 | 0.28 | 0.29 | 0.28 | 0.27 | 0.26 | 0.27 | 0.24 | 0.21 | 0.19 | 0.19 | 0.18 | 0.19 | 0.17 | 0.19 | 0.16 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.08 | 0.82 | 0.55 | 0.35 | -0.85 | 0.82 | 0.55 |
| 2013 | 0.01 | -1.38 | -1.71 | -1.04 | -2.53 | -1.38 | -1.71 |
| 2014 | 0.28 | 0.90 | 0.60 | 0.64 | -0.65 | 0.90 | 0.60 |
| 2015 | 0.65 | 1.66 | 1.45 | 1.14 | 0.28 | 1.66 | 1.45 |
| 2016 | 0.14 | -1.21 | -1.40 | -1.67 | -2.52 | -1.21 | -1.40 |
| 2017 | 0.42 | 2.46 | 2.21 | 2.45 | 1.41 | 2.46 | 2.21 |
| 2018 | 0.14 | 2.66 | 2.46 | 0.31 | -0.66 | 2.66 | 2.46 |
| 2019 | 0.22 | 0.06 | -0.13 | 0.93 | 0.09 | 0.06 | -0.13 |
| 2020 | 0.11 | 0.89 | 0.76 | 0.25 | -0.23 | 0.89 | 0.76 |
| 2021 | 0.42 | 0.96 | 0.81 | 0.45 | -0.19 | 0.96 | 0.81 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.77

- Top 1% of name-days: -5% of the gross P&L (15% of the absolute contributions); top 10 names: 32%.
- Returns clipped at ±30%: gross Sharpe 0.80 (return a year 2.34% against 2.28%).
- Against the market: long side 2.06% a year (Sharpe 0.62), short side 0.23% (Sharpe 0.11; positive = its names lagged the market); long share 90%. Raw: long 9.92%, short -7.64%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 2% | 0.05% | 0.25 | 0.03 |
| mid | 36% | 0.83% | 0.85 | 0.31 |
| high | 62% | 1.40% | 0.58 | 0.66 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| FTNT@2009-11-18 | FTNT | 0.154% | 6.7% | 2372 |
| PANW@2012-07-20 | PANW | 0.144% | 6.3% | 2036 |
| HUBS@2014-10-09 | HUBS | 0.110% | 4.8% | 975 |
| VEEV@2013-10-16 | VEEV | 0.109% | 4.8% | 1784 |
| NOW@2012-06-29 | NOW | 0.107% | 4.7% | 2118 |
| CRM@2004-06-23 | CRM | 0.104% | 4.6% | 2517 |
| EPAM@2012-02-08 | EPAM | 0.089% | 3.9% | 1674 |
| CSC@2004-01-02 |  | -0.085% | -3.7% | 1340 |
| ANET@2014-06-06 | ANET | 0.079% | 3.5% | 1610 |
| ADSK@2004-01-02 | ADSK | -0.079% | -3.4% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-06-02 | KOSS@2004-01-02 | KOSS | -0.00781 | 68.6% | -0.5359% | -2.4% |  |
| 2020-09-14 | IMMU@2004-01-02 | IMMU | 0.00357 | 98.0% | 0.3497% | 1.5% |  |
| 2020-03-18 | ESNT@2013-10-31 | ESNT | 0.00609 | -42.9% | -0.2610% | -1.1% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | -0.00266 | 95.2% | -0.2534% | -1.1% |  |
| 2020-03-19 | ESNT@2013-10-31 | ESNT | 0.00611 | 38.8% | 0.2368% | 1.0% |  |
| 2017-12-13 | TACX@2004-01-27 | HMNY | -0.00684 | -32.6% | 0.2231% | 1.0% |  |
| 2018-01-10 | TACX@2004-01-27 | HMNY | -0.00789 | 28.1% | -0.2214% | -1.0% |  |
| 2017-12-28 | TACX@2004-01-27 | HMNY | -0.00784 | 28.0% | -0.2196% | -1.0% |  |
| 2016-06-13 | LNKD@2011-05-19 | LNKD | 0.00452 | 46.6% | 0.2106% | 0.9% |  |
| 2021-06-03 | KOSS@2004-01-02 | KOSS | -0.00800 | -24.3% | 0.1943% | 0.9% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.36

- Top 1% of name-days: 3% of the gross P&L (18% of the absolute contributions); top 10 names: 62%.
- Returns clipped at ±30%: gross Sharpe 0.37 (return a year 1.16% against 1.15%).
- Against the market: long side 1.01% a year (Sharpe 0.26), short side 0.15% (Sharpe 0.06; positive = its names lagged the market); long share 87%. Raw: long 8.88%, short -7.73%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -11% | -0.13% | -0.44 | 0.03 |
| mid | 48% | 0.55% | 0.44 | 0.29 |
| high | 63% | 0.73% | 0.27 | 0.68 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| LULU@2007-07-30 | LULU | 0.199% | 17.3% | 1594 |
| ZS@2018-03-16 | ZS | -0.142% | -12.3% | 419 |
| ORCL@2004-01-02 | ORCL | -0.132% | -11.4% | 1608 |
| PANW@2012-07-20 | PANW | 0.127% | 11.0% | 1306 |
| OKTA@2017-04-07 | OKTA | 0.123% | 10.7% | 578 |
| VEEV@2013-10-16 | VEEV | 0.111% | 9.7% | 1138 |
| APOL@2004-01-02 | APOL | 0.111% | 9.6% | 360 |
| FDS@2004-01-02 | FDS | 0.110% | 9.6% | 1235 |
| WDAY@2012-10-12 | WDAY | 0.102% | 8.9% | 1306 |
| CRM@2004-06-23 | CRM | 0.102% | 8.9% | 1593 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-09-14 | IMMU@2004-01-02 | IMMU | 0.00821 | 98.0% | 0.8041% | 7.0% |  |
| 2021-10-19 | RIMM@2004-01-02 | BB | -0.05005 | 14.1% | -0.7036% | -6.1% |  |
| 2020-07-15 | RCL@2004-01-02 | RCL | 0.02784 | 21.2% | 0.5904% | 5.1% |  |
| 2015-10-27 | RAD@2004-01-02 | RAD | 0.01063 | 42.6% | 0.4528% | 3.9% |  |
| 2020-07-15 | CCL@2004-01-02 | CCL | -0.02784 | 16.2% | -0.4517% | -3.9% |  |
| 2021-06-02 | KOSS@2004-01-02 | KOSS | -0.00619 | 68.6% | -0.4250% | -3.7% |  |
| 2014-10-10 | PANW@2012-07-20 | PANW | 0.05093 | -8.1% | -0.4150% | -3.6% |  |
| 2014-10-10 | AVGO@2009-08-06 | AVGO | 0.03594 | -11.5% | -0.4121% | -3.6% |  |
| 2018-01-22 | NUAN@2004-01-02 | NUAN | -0.03828 | 9.8% | -0.3758% | -3.3% |  |
| 2017-10-19 | ADBE@2004-01-02 | ADBE | 0.02944 | 12.2% | 0.3604% | 3.1% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.07 | 0.20 | 0.41 |

## Trials

Trials in this window, every evaluation counted: **27,862**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
