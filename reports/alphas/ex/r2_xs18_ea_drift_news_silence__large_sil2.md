# r2_xs18_ea_drift_news_silence__large_sil2

Large half only, times 1 + 2 SIL (a silent release by a large firm is unusual).

Family XS, catalogue idea XS18; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.71** |
| Sharpe, gross, unsmoothed | 0.47 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.59 / 0.29 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.73 / 0.48 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -29% / 15% / 28% |
| rank IC (1 session ahead), mean | 0.0025 |
| IC information ratio, annualised | 1.37 |
| IC t-stat (Newey-West, 10 lags) | 3.96 |
| years with positive IC | 80% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0066 / 4.48 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.49 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.71 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.49 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.49 |
| Sharpe, net, traded one session later | 0.48 |
| Sharpe, net of the cost model ($100M) | 0.45 |
| annual return, net of 5 bps | 1.24% |
| daily turnover | 2.5% |
| cost-model cost a year | 0.41% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.22% / 0.58% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.93.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.71 | 0.49 |
| best-gross half-life | 60 | 40 |
| Sharpe, gross, unsmoothed | 0.47 | 0.40 |
| residual Sharpe after momentum and reversal | 0.59 | 0.55 |
| Sharpe, gross, returns clipped at ±30% | 0.73 | 0.49 |
| rank IC x 100 | 0.25 | 0.27 |
| IC t-stat | 3.96 | 3.97 |
| P&L t-stat, gross, unsmoothed | 1.49 | 1.30 |
| Sharpe, gross, best-net half-life | 0.71 | 0.47 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.49 | 0.31 |
| best-net half-life | 60 | 60 |
| style R² | 0.61 | 0.65 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.71 | **0.59** | 0.41 | 0.02 | 0.52 |
| unsmoothed (h0) | 0.47 | 0.29 | 0.40 | 0.01 | 0.41 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.08 | -0.16 | 0.19 | 0.02 | -0.02 | 0.04 | 0.64 | -0.05 | 0.46 | 0.08 | -0.40 | -0.39 | -0.25 | -0.31 | 0.46 | 0.61 | 0.38 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.43 | 0.47 | -1.21% | 2.31% | 18.3% |
| 2 | -0.08 | 0.55 | -0.21% | 1.46% | 11.6% |
| 5 | 0.10 | 0.57 | 0.26% | 0.98% | 7.8% |
| 10 | 0.23 | 0.59 | 0.58% | 0.66% | 5.2% |
| 20 | 0.37 | 0.65 | 0.94% | 0.47% | 3.7% |
| 40 | 0.47 | 0.71 | 1.19% | 0.36% | 2.9% |
| 60 | 0.49 | 0.71 | 1.24% | 0.32% | 2.5% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.25 | 0.26 | 0.28 | 0.28 | 0.26 | 0.28 | 0.28 | 0.25 | 0.25 | 0.23 | 0.24 | 0.21 | 0.19 | 0.17 | 0.15 | 0.15 | 0.16 | 0.15 | 0.17 | 0.15 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.06 | 0.58 | 0.30 | 1.07 | -0.11 | 0.58 | 0.30 |
| 2013 | -0.16 | -1.42 | -1.82 | -0.31 | -1.94 | -1.42 | -1.82 |
| 2014 | 0.31 | 1.08 | 0.61 | 0.60 | -0.90 | 1.08 | 0.61 |
| 2015 | 0.62 | 1.96 | 1.70 | 1.61 | 0.59 | 1.96 | 1.70 |
| 2016 | 0.18 | -0.67 | -0.93 | -1.57 | -2.63 | -0.67 | -0.93 |
| 2017 | 0.57 | 1.88 | 1.57 | 1.98 | 0.73 | 1.88 | 1.57 |
| 2018 | 0.35 | 1.97 | 1.71 | -0.22 | -1.32 | 1.97 | 1.71 |
| 2019 | 0.25 | 0.04 | -0.18 | 1.12 | 0.19 | 0.04 | -0.18 |
| 2020 | -0.10 | 0.67 | 0.53 | -0.22 | -0.70 | 0.67 | 0.53 |
| 2021 | 0.44 | 1.20 | 1.01 | 1.58 | 0.79 | 1.20 | 1.01 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.71

- Top 1% of name-days: -29% of the gross P&L (15% of the absolute contributions); top 10 names: 28%.
- Returns clipped at ±30%: gross Sharpe 0.73 (return a year 1.84% against 1.81%).
- Against the market: long side 1.22% a year (Sharpe 0.44), short side 0.58% (Sharpe 0.30; positive = its names lagged the market); long share 68%. Raw: long 9.10%, short -7.28%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 5% | 0.09% | 0.37 | 0.04 |
| mid | 33% | 0.61% | 0.63 | 0.33 |
| high | 62% | 1.12% | 0.52 | 0.63 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| VEEV@2013-10-16 | VEEV | 0.098% | 5.4% | 1784 |
| FTNT@2009-11-18 | FTNT | 0.089% | 4.9% | 2372 |
| SQ@2015-11-19 | SQ | 0.083% | 4.6% | 1172 |
| DXCM@2005-04-14 | DXCM | 0.081% | 4.5% | 1978 |
| ANET@2014-06-06 | ANET | 0.078% | 4.3% | 1610 |
| HUBS@2014-10-09 | HUBS | 0.076% | 4.2% | 975 |
| EPAM@2012-02-08 | EPAM | 0.075% | 4.1% | 1674 |
| ZS@2018-03-16 | ZS | -0.067% | -3.7% | 651 |
| CSC@2004-01-02 |  | -0.058% | -3.2% | 1340 |
| GDDY@2015-04-01 | GDDY | 0.058% | 3.2% | 1423 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-06-02 | KOSS@2004-01-02 | KOSS | -0.00549 | 68.6% | -0.3769% | -2.1% |  |
| 2020-09-14 | IMMU@2004-01-02 | IMMU | 0.00370 | 98.0% | 0.3630% | 2.0% |  |
| 2019-01-07 | LOXO@2014-08-01 | LOXO | 0.00416 | 66.3% | 0.2761% | 1.5% |  |
| 2017-12-13 | TACX@2004-01-27 | HMNY | -0.00744 | -32.6% | 0.2428% | 1.3% |  |
| 2020-03-18 | ESNT@2013-10-31 | ESNT | 0.00556 | -42.9% | -0.2385% | -1.3% |  |
| 2018-01-10 | TACX@2004-01-27 | HMNY | -0.00839 | 28.1% | -0.2354% | -1.3% |  |
| 2017-12-28 | TACX@2004-01-27 | HMNY | -0.00808 | 28.0% | -0.2262% | -1.2% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | -0.00228 | 95.2% | -0.2174% | -1.2% |  |
| 2020-03-19 | ESNT@2013-10-31 | ESNT | 0.00556 | 38.8% | 0.2156% | 1.2% |  |
| 2021-01-29 | NVAX@2004-01-02 | NVAX | 0.00326 | 64.9% | 0.2114% | 1.2% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.47

- Top 1% of name-days: 1% of the gross P&L (19% of the absolute contributions); top 10 names: 42%.
- Returns clipped at ±30%: gross Sharpe 0.48 (return a year 1.34% against 1.34%).
- Against the market: long side 0.74% a year (Sharpe 0.22), short side 0.59% (Sharpe 0.23; positive = its names lagged the market); long share 56%. Raw: long 8.62%, short -7.28%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -11% | -0.15% | -0.48 | 0.03 |
| mid | 53% | 0.71% | 0.56 | 0.32 |
| high | 59% | 0.79% | 0.34 | 0.65 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ZS@2018-03-16 | ZS | -0.136% | -10.1% | 419 |
| ADBE@2004-01-02 | ADBE | 0.134% | 10.0% | 1601 |
| W@2014-10-02 | W | -0.109% | -8.1% | 997 |
| IMMU@2004-01-02 | IMMU | 0.104% | 7.7% | 200 |
| THO@2004-01-02 | THO | 0.104% | 7.7% | 1197 |
| JCP@2004-01-02 | JCP | 0.097% | 7.2% | 410 |
| VEEV@2013-10-16 | VEEV | 0.097% | 7.2% | 1138 |
| BF.B@2004-01-02 | BF.B | 0.097% | 7.2% | 1601 |
| ULTA@2007-10-25 | ULTA | 0.091% | 6.8% | 1532 |
| APOL@2004-01-02 | APOL | 0.086% | 6.4% | 360 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-09-14 | IMMU@2004-01-02 | IMMU | 0.00741 | 98.0% | 0.7263% | 5.4% |  |
| 2021-10-19 | RIMM@2004-01-02 | BB | -0.04653 | 14.1% | -0.6542% | -4.9% |  |
| 2018-01-10 | TACX@2004-01-27 | HMNY | -0.02176 | 28.1% | -0.6108% | -4.6% |  |
| 2020-07-15 | RCL@2004-01-02 | RCL | 0.02714 | 21.2% | 0.5754% | 4.3% |  |
| 2019-01-07 | LOXO@2014-08-01 | LOXO | 0.00859 | 66.3% | 0.5695% | 4.2% |  |
| 2017-10-19 | ADBE@2004-01-02 | ADBE | 0.03827 | 12.2% | 0.4685% | 3.5% |  |
| 2020-07-15 | CCL@2004-01-02 | CCL | -0.02714 | 16.2% | -0.4402% | -3.3% |  |
| 2015-05-06 | GEVA@2011-11-04 | GEVA | -0.00374 | 112.2% | -0.4196% | -3.1% |  |
| 2015-11-16 | CLVS@2011-11-16 | CLVS | -0.00544 | -69.6% | 0.3786% | 2.8% |  |
| 2015-04-27 | AKN@2004-11-24 | AKRX | 0.01717 | -22.0% | -0.3774% | -2.8% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.07 | 0.23 | 0.45 |

## Trials

Trials in this window, every evaluation counted: **27,344**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
