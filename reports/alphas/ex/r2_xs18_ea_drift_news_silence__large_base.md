# r2_xs18_ea_drift_news_silence__large_base

Large half only, no multiplier.

Family XS, catalogue idea XS18; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.68** |
| Sharpe, gross, unsmoothed | 0.47 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.54 / 0.28 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.70 / 0.48 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -27% / 15% / 29% |
| rank IC (1 session ahead), mean | 0.0027 |
| IC information ratio, annualised | 1.49 |
| IC t-stat (Newey-West, 10 lags) | 4.33 |
| years with positive IC | 80% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0067 / 4.50 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.46 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.68 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.46 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.46 |
| Sharpe, net, traded one session later | 0.46 |
| Sharpe, net of the cost model ($100M) | 0.43 |
| annual return, net of 5 bps | 1.23% |
| daily turnover | 2.5% |
| cost-model cost a year | 0.40% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.31% / 0.47% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.93.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.68 | 0.44 |
| best-gross half-life | 60 | 40 |
| Sharpe, gross, unsmoothed | 0.47 | 0.35 |
| residual Sharpe after momentum and reversal | 0.54 | 0.49 |
| Sharpe, gross, returns clipped at ±30% | 0.70 | 0.45 |
| rank IC x 100 | 0.27 | 0.27 |
| IC t-stat | 4.33 | 4.01 |
| P&L t-stat, gross, unsmoothed | 1.46 | 1.14 |
| Sharpe, gross, best-net half-life | 0.68 | 0.44 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.46 | 0.29 |
| best-net half-life | 60 | 60 |
| style R² | 0.63 | 0.66 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.68 | **0.54** | 0.42 | 0.03 | 0.53 |
| unsmoothed (h0) | 0.47 | 0.28 | 0.41 | 0.01 | 0.43 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.07 | -0.15 | 0.20 | 0.01 | -0.02 | 0.04 | 0.65 | -0.06 | 0.46 | 0.08 | -0.41 | -0.40 | -0.26 | -0.32 | 0.47 | 0.63 | 0.34 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.42 | 0.47 | -1.21% | 2.29% | 18.2% |
| 2 | -0.07 | 0.55 | -0.18% | 1.45% | 11.5% |
| 5 | 0.10 | 0.57 | 0.27% | 0.97% | 7.7% |
| 10 | 0.22 | 0.56 | 0.56% | 0.65% | 5.2% |
| 20 | 0.34 | 0.61 | 0.88% | 0.46% | 3.7% |
| 40 | 0.44 | 0.67 | 1.15% | 0.36% | 2.8% |
| 60 | 0.46 | 0.68 | 1.23% | 0.32% | 2.5% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.27 | 0.28 | 0.29 | 0.31 | 0.28 | 0.29 | 0.28 | 0.27 | 0.25 | 0.26 | 0.28 | 0.23 | 0.22 | 0.20 | 0.19 | 0.17 | 0.17 | 0.18 | 0.19 | 0.16 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.09 | 0.54 | 0.25 | 1.17 | -0.02 | 0.54 | 0.25 |
| 2013 | -0.08 | -1.58 | -1.96 | -0.43 | -2.06 | -1.58 | -1.96 |
| 2014 | 0.21 | 1.05 | 0.60 | 0.60 | -0.88 | 1.05 | 0.60 |
| 2015 | 0.64 | 1.98 | 1.74 | 1.74 | 0.75 | 1.98 | 1.74 |
| 2016 | 0.23 | -0.74 | -0.99 | -1.54 | -2.58 | -0.74 | -0.99 |
| 2017 | 0.52 | 1.91 | 1.61 | 1.83 | 0.62 | 1.91 | 1.61 |
| 2018 | 0.31 | 1.82 | 1.57 | -0.24 | -1.36 | 1.82 | 1.57 |
| 2019 | 0.36 | 0.08 | -0.12 | 1.12 | 0.22 | 0.08 | -0.12 |
| 2020 | -0.05 | 0.70 | 0.57 | -0.27 | -0.74 | 0.70 | 0.57 |
| 2021 | 0.50 | 1.14 | 0.96 | 1.57 | 0.78 | 1.14 | 0.96 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.68

- Top 1% of name-days: -27% of the gross P&L (15% of the absolute contributions); top 10 names: 29%.
- Returns clipped at ±30%: gross Sharpe 0.70 (return a year 1.84% against 1.80%).
- Against the market: long side 1.31% a year (Sharpe 0.46), short side 0.47% (Sharpe 0.25; positive = its names lagged the market); long share 73%. Raw: long 9.19%, short -7.39%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 2% | 0.04% | 0.20 | 0.03 |
| mid | 34% | 0.61% | 0.66 | 0.32 |
| high | 64% | 1.15% | 0.51 | 0.65 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| VEEV@2013-10-16 | VEEV | 0.099% | 5.5% | 1784 |
| FTNT@2009-11-18 | FTNT | 0.096% | 5.4% | 2372 |
| SQ@2015-11-19 | SQ | 0.086% | 4.8% | 1172 |
| DXCM@2005-04-14 | DXCM | 0.085% | 4.7% | 1978 |
| ANET@2014-06-06 | ANET | 0.082% | 4.6% | 1610 |
| HUBS@2014-10-09 | HUBS | 0.079% | 4.4% | 975 |
| EPAM@2012-02-08 | EPAM | 0.074% | 4.1% | 1674 |
| ZS@2018-03-16 | ZS | -0.071% | -4.0% | 651 |
| CSC@2004-01-02 |  | -0.061% | -3.4% | 1340 |
| NOW@2012-06-29 | NOW | 0.060% | 3.4% | 2118 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-06-02 | KOSS@2004-01-02 | KOSS | -0.00551 | 68.6% | -0.3780% | -2.1% |  |
| 2020-09-14 | IMMU@2004-01-02 | IMMU | 0.00374 | 98.0% | 0.3669% | 2.0% |  |
| 2020-03-18 | ESNT@2013-10-31 | ESNT | 0.00571 | -42.9% | -0.2449% | -1.4% |  |
| 2020-03-19 | ESNT@2013-10-31 | ESNT | 0.00571 | 38.8% | 0.2215% | 1.2% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | -0.00229 | 95.2% | -0.2184% | -1.2% |  |
| 2015-11-16 | CLVS@2011-11-16 | CLVS | -0.00306 | -69.6% | 0.2128% | 1.2% |  |
| 2018-01-10 | TACX@2004-01-27 | HMNY | -0.00686 | 28.1% | -0.1925% | -1.1% |  |
| 2017-12-13 | TACX@2004-01-27 | HMNY | -0.00580 | -32.6% | 0.1894% | 1.1% |  |
| 2017-12-28 | TACX@2004-01-27 | HMNY | -0.00653 | 28.0% | -0.1830% | -1.0% |  |
| 2021-11-02 | CD@2004-01-02 | CAR | -0.00165 | 108.3% | -0.1786% | -1.0% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.47

- Top 1% of name-days: -4% of the gross P&L (18% of the absolute contributions); top 10 names: 16%.
- Returns clipped at ±30%: gross Sharpe 0.48 (return a year 1.36% against 1.33%).
- Against the market: long side 0.80% a year (Sharpe 0.23), short side 0.51% (Sharpe 0.21; positive = its names lagged the market); long share 61%. Raw: long 8.68%, short -7.35%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -9% | -0.12% | -0.44 | 0.03 |
| mid | 37% | 0.50% | 0.41 | 0.30 |
| high | 72% | 0.95% | 0.40 | 0.67 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ADBE@2004-01-02 | ADBE | 0.136% | 10.2% | 1601 |
| ZS@2018-03-16 | ZS | -0.131% | -9.8% | 419 |
| IMMU@2004-01-02 | IMMU | 0.107% | 8.0% | 200 |
| W@2014-10-02 | W | -0.104% | -7.8% | 997 |
| VEEV@2013-10-16 | VEEV | 0.101% | 7.6% | 1138 |
| JCP@2004-01-02 | JCP | 0.099% | 7.5% | 410 |
| ULTA@2007-10-25 | ULTA | 0.091% | 6.8% | 1532 |
| APOL@2004-01-02 | APOL | 0.090% | 6.7% | 360 |
| ORCL@2004-01-02 | ORCL | -0.088% | -6.6% | 1608 |
| GWRE@2012-01-25 | GWRE | -0.086% | -6.5% | 1257 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-09-14 | IMMU@2004-01-02 | IMMU | 0.00748 | 98.0% | 0.7326% | 5.5% |  |
| 2021-10-19 | RIMM@2004-01-02 | BB | -0.04653 | 14.1% | -0.6542% | -4.9% |  |
| 2020-07-15 | RCL@2004-01-02 | RCL | 0.02722 | 21.2% | 0.5773% | 4.3% |  |
| 2017-10-19 | ADBE@2004-01-02 | ADBE | 0.04160 | 12.2% | 0.5092% | 3.8% |  |
| 2015-05-06 | GEVA@2011-11-04 | GEVA | -0.00405 | 112.2% | -0.4545% | -3.4% |  |
| 2020-07-15 | CCL@2004-01-02 | CCL | -0.02722 | 16.2% | -0.4417% | -3.3% |  |
| 2018-01-10 | TACX@2004-01-27 | HMNY | -0.01299 | 28.1% | -0.3647% | -2.7% |  |
| 2015-11-16 | CLVS@2011-11-16 | CLVS | -0.00456 | -69.6% | 0.3176% | 2.4% |  |
| 2018-10-16 | ADBE@2004-01-02 | ADBE | 0.03206 | 9.5% | 0.3052% | 2.3% |  |
| 2020-04-06 | W@2014-10-02 | W | -0.00729 | 41.2% | -0.3006% | -2.3% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.06 | 0.22 | 0.50 |

## Trials

Trials in this window, every evaluation counted: **27,302**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
