# r2_xs18_ea_drift_news_silence__rev_large_a0

revenue_sue only, large half, entry at a, catalogue multiplier.

Family XS, catalogue idea XS18; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.78** |
| Sharpe, gross, unsmoothed | 0.43 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.68 / 0.24 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.81 / 0.45 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -0% / 15% / 38% |
| rank IC (1 session ahead), mean | 0.0024 |
| IC information ratio, annualised | 1.24 |
| IC t-stat (Newey-West, 10 lags) | 3.63 |
| years with positive IC | 90% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0061 / 3.72 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.34 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.78 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.59 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.59 |
| Sharpe, net, traded one session later | 0.59 |
| Sharpe, net of the cost model ($100M) | 0.56 |
| annual return, net of 5 bps | 1.70% |
| daily turnover | 2.4% |
| cost-model cost a year | 0.40% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.95% / 0.31% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.93.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.78 | 0.57 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | 0.43 | 0.29 |
| residual Sharpe after momentum and reversal | 0.68 | 0.57 |
| Sharpe, gross, returns clipped at ±30% | 0.81 | 0.58 |
| rank IC x 100 | 0.24 | 0.19 |
| IC t-stat | 3.63 | 2.68 |
| P&L t-stat, gross, unsmoothed | 1.34 | 0.95 |
| Sharpe, gross, best-net half-life | 0.78 | 0.57 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.59 | 0.44 |
| best-net half-life | 60 | 60 |
| style R² | 0.66 | 0.69 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.78 | **0.68** | 0.45 | 0.03 | 0.49 |
| unsmoothed (h0) | 0.43 | 0.24 | 0.44 | 0.01 | 0.38 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.06 | -0.12 | 0.25 | 0.03 | -0.04 | 0.08 | 0.64 | -0.05 | 0.50 | 0.04 | -0.44 | -0.41 | -0.33 | -0.34 | 0.49 | 0.66 | 0.63 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.39 | 0.43 | -1.24% | 2.36% | 18.7% |
| 2 | -0.09 | 0.48 | -0.26% | 1.48% | 11.8% |
| 5 | 0.14 | 0.57 | 0.42% | 0.99% | 7.9% |
| 10 | 0.32 | 0.63 | 0.93% | 0.65% | 5.2% |
| 20 | 0.46 | 0.70 | 1.35% | 0.45% | 3.5% |
| 40 | 0.57 | 0.77 | 1.64% | 0.34% | 2.7% |
| 60 | 0.59 | 0.78 | 1.70% | 0.31% | 2.4% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.24 | 0.24 | 0.24 | 0.23 | 0.23 | 0.25 | 0.26 | 0.28 | 0.28 | 0.26 | 0.24 | 0.26 | 0.27 | 0.23 | 0.21 | 0.21 | 0.20 | 0.19 | 0.21 | 0.19 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.06 | 0.75 | 0.48 | -0.66 | -1.87 | 0.75 | 0.48 |
| 2013 | -0.02 | -1.50 | -1.85 | -0.55 | -2.04 | -1.50 | -1.85 |
| 2014 | 0.27 | 0.93 | 0.63 | 0.17 | -1.07 | 0.93 | 0.63 |
| 2015 | 0.45 | 1.60 | 1.38 | 0.67 | -0.20 | 1.60 | 1.38 |
| 2016 | 0.10 | -1.12 | -1.33 | -1.22 | -2.12 | -1.12 | -1.33 |
| 2017 | 0.47 | 2.35 | 2.10 | 2.18 | 1.15 | 2.35 | 2.10 |
| 2018 | 0.08 | 2.62 | 2.42 | 0.77 | -0.15 | 2.62 | 2.42 |
| 2019 | 0.19 | 0.11 | -0.08 | -0.11 | -0.97 | 0.11 | -0.08 |
| 2020 | 0.16 | 0.90 | 0.77 | 1.07 | 0.58 | 0.90 | 0.77 |
| 2021 | 0.61 | 0.98 | 0.82 | 0.90 | 0.27 | 0.98 | 0.82 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.78

- Top 1% of name-days: -0% of the gross P&L (15% of the absolute contributions); top 10 names: 38%.
- Returns clipped at ±30%: gross Sharpe 0.81 (return a year 2.32% against 2.26%).
- Against the market: long side 1.95% a year (Sharpe 0.60), short side 0.31% (Sharpe 0.15; positive = its names lagged the market); long share 86%. Raw: long 9.81%, short -7.56%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 2% | 0.03% | 0.15 | 0.03 |
| mid | 39% | 0.89% | 0.88 | 0.31 |
| high | 59% | 1.33% | 0.57 | 0.65 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| FTNT@2009-11-18 | FTNT | 0.148% | 6.5% | 2374 |
| PANW@2012-07-20 | PANW | 0.139% | 6.2% | 2038 |
| VEEV@2013-10-16 | VEEV | 0.109% | 4.8% | 1786 |
| HUBS@2014-10-09 | HUBS | 0.108% | 4.8% | 977 |
| NOW@2012-06-29 | NOW | 0.100% | 4.4% | 2120 |
| CRM@2004-06-23 | CRM | 0.099% | 4.4% | 2517 |
| EPAM@2012-02-08 | EPAM | 0.092% | 4.1% | 1676 |
| CSC@2004-01-02 |  | -0.078% | -3.5% | 1340 |
| DXCM@2005-04-14 | DXCM | 0.077% | 3.4% | 1980 |
| ANET@2014-06-06 | ANET | 0.073% | 3.2% | 1612 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-06-02 | KOSS@2004-01-02 | KOSS | -0.00985 | 68.6% | -0.6757% | -3.0% |  |
| 2020-09-14 | IMMU@2004-01-02 | IMMU | 0.00389 | 98.0% | 0.3807% | 1.7% |  |
| 2017-12-13 | TACX@2004-01-27 | HMNY | -0.00836 | -32.6% | 0.2730% | 1.2% |  |
| 2018-01-10 | TACX@2004-01-27 | HMNY | -0.00959 | 28.1% | -0.2691% | -1.2% |  |
| 2020-03-18 | ESNT@2013-10-31 | ESNT | 0.00613 | -42.9% | -0.2627% | -1.2% |  |
| 2017-12-28 | TACX@2004-01-27 | HMNY | -0.00930 | 28.0% | -0.2606% | -1.2% |  |
| 2021-06-03 | KOSS@2004-01-02 | KOSS | -0.00998 | -24.3% | 0.2424% | 1.1% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | -0.00252 | 95.2% | -0.2404% | -1.1% |  |
| 2020-03-19 | ESNT@2013-10-31 | ESNT | 0.00615 | 38.8% | 0.2387% | 1.1% |  |
| 2018-02-13 | TACX@2004-01-27 | HMNY | -0.00676 | -32.0% | 0.2165% | 1.0% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.43

- Top 1% of name-days: -14% of the gross P&L (19% of the absolute contributions); top 10 names: 47%.
- Returns clipped at ±30%: gross Sharpe 0.45 (return a year 1.42% against 1.37%).
- Against the market: long side 0.86% a year (Sharpe 0.22), short side 0.51% (Sharpe 0.19; positive = its names lagged the market); long share 63%. Raw: long 8.73%, short -7.36%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -2% | -0.03% | -0.09 | 0.03 |
| mid | 65% | 0.89% | 0.67 | 0.30 |
| high | 37% | 0.51% | 0.19 | 0.67 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ZS@2018-03-16 | ZS | -0.191% | -13.9% | 421 |
| LULU@2007-07-30 | LULU | 0.152% | 11.1% | 1594 |
| ORCL@2004-01-02 | ORCL | -0.130% | -9.5% | 1608 |
| MDLA@2019-07-19 |  | 0.123% | 9.0% | 160 |
| ADBE@2004-01-02 | ADBE | 0.118% | 8.6% | 1601 |
| CRM@2004-06-23 | CRM | 0.116% | 8.5% | 1593 |
| APOL@2004-01-02 | APOL | 0.116% | 8.4% | 400 |
| VEEV@2013-10-16 | VEEV | 0.115% | 8.4% | 1140 |
| PANW@2012-07-20 | PANW | 0.113% | 8.2% | 1308 |
| WDAY@2012-10-12 | WDAY | 0.111% | 8.1% | 1308 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-09-14 | IMMU@2004-01-02 | IMMU | 0.00839 | 98.0% | 0.8216% | 6.0% |  |
| 2021-10-19 | RIMM@2004-01-02 | BB | -0.04887 | 14.1% | -0.6871% | -5.0% |  |
| 2018-01-10 | TACX@2004-01-27 | HMNY | -0.02396 | 28.1% | -0.6725% | -4.9% |  |
| 2020-07-15 | RCL@2004-01-02 | RCL | 0.03012 | 21.2% | 0.6386% | 4.7% |  |
| 2020-07-15 | CCL@2004-01-02 | CCL | -0.03012 | 16.2% | -0.4886% | -3.6% |  |
| 2014-09-29 | TIBX@2004-01-02 | TIBX | -0.02232 | 21.2% | -0.4737% | -3.5% |  |
| 2021-06-02 | KOSS@2004-01-02 | KOSS | -0.00686 | 68.6% | -0.4706% | -3.4% |  |
| 2014-10-10 | PANW@2012-07-20 | PANW | 0.05285 | -8.1% | -0.4306% | -3.1% |  |
| 2015-10-08 | AYI@2004-01-02 | AYI | 0.05247 | 7.2% | 0.3758% | 2.7% |  |
| 2014-10-10 | AVGO@2009-08-06 | AVGO | 0.03241 | -11.5% | -0.3715% | -2.7% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.12 | 0.27 | 0.37 |

## Trials

Trials in this window, every evaluation counted: **28,002**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
