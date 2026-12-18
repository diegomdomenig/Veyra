# r2_xs18_ea_drift_news_silence__large

As main, large half only (market-cap rank <= 1,000 at the start row).

Family XS, catalogue idea XS18; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.71** |
| Sharpe, gross, unsmoothed | 0.49 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.59 / 0.30 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.73 / 0.50 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -26% / 15% / 28% |
| rank IC (1 session ahead), mean | 0.0027 |
| IC information ratio, annualised | 1.45 |
| IC t-stat (Newey-West, 10 lags) | 4.28 |
| years with positive IC | 80% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0067 / 4.60 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.53 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.71 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.49 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.49 |
| Sharpe, net, traded one session later | 0.48 |
| Sharpe, net of the cost model ($100M) | 0.45 |
| annual return, net of 5 bps | 1.26% |
| daily turnover | 2.5% |
| cost-model cost a year | 0.41% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.26% / 0.55% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.93.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.71 | 0.48 |
| best-gross half-life | 60 | 5 |
| Sharpe, gross, unsmoothed | 0.49 | 0.40 |
| residual Sharpe after momentum and reversal | 0.59 | 0.57 |
| Sharpe, gross, returns clipped at ±30% | 0.73 | 0.48 |
| rank IC x 100 | 0.27 | 0.27 |
| IC t-stat | 4.28 | 4.07 |
| P&L t-stat, gross, unsmoothed | 1.53 | 1.29 |
| Sharpe, gross, best-net half-life | 0.71 | 0.47 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.49 | 0.31 |
| best-net half-life | 60 | 60 |
| style R² | 0.62 | 0.65 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.71 | **0.59** | 0.41 | 0.03 | 0.52 |
| unsmoothed (h0) | 0.49 | 0.30 | 0.40 | 0.01 | 0.41 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.07 | -0.16 | 0.19 | 0.02 | -0.02 | 0.04 | 0.64 | -0.05 | 0.46 | 0.08 | -0.40 | -0.39 | -0.25 | -0.31 | 0.47 | 0.62 | 0.38 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.41 | 0.49 | -1.16% | 2.30% | 18.3% |
| 2 | -0.05 | 0.57 | -0.14% | 1.45% | 11.5% |
| 5 | 0.12 | 0.59 | 0.31% | 0.98% | 7.7% |
| 10 | 0.24 | 0.60 | 0.62% | 0.66% | 5.2% |
| 20 | 0.38 | 0.66 | 0.96% | 0.46% | 3.7% |
| 40 | 0.47 | 0.71 | 1.21% | 0.36% | 2.8% |
| 60 | 0.49 | 0.71 | 1.26% | 0.32% | 2.5% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.27 | 0.28 | 0.30 | 0.30 | 0.27 | 0.30 | 0.29 | 0.27 | 0.25 | 0.25 | 0.27 | 0.23 | 0.21 | 0.18 | 0.18 | 0.16 | 0.17 | 0.16 | 0.17 | 0.15 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.08 | 0.54 | 0.25 | 1.22 | 0.04 | 0.54 | 0.25 |
| 2013 | -0.11 | -1.49 | -1.89 | -0.42 | -2.05 | -1.49 | -1.89 |
| 2014 | 0.25 | 1.14 | 0.68 | 0.74 | -0.73 | 1.14 | 0.68 |
| 2015 | 0.63 | 1.94 | 1.69 | 1.54 | 0.55 | 1.94 | 1.69 |
| 2016 | 0.22 | -0.68 | -0.94 | -1.41 | -2.46 | -0.68 | -0.94 |
| 2017 | 0.57 | 1.98 | 1.68 | 1.92 | 0.68 | 1.98 | 1.68 |
| 2018 | 0.39 | 1.85 | 1.60 | -0.23 | -1.32 | 1.85 | 1.60 |
| 2019 | 0.28 | 0.04 | -0.17 | 1.13 | 0.20 | 0.04 | -0.17 |
| 2020 | -0.10 | 0.67 | 0.53 | -0.27 | -0.75 | 0.67 | 0.53 |
| 2021 | 0.45 | 1.23 | 1.04 | 1.62 | 0.85 | 1.23 | 1.04 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.71

- Top 1% of name-days: -26% of the gross P&L (15% of the absolute contributions); top 10 names: 28%.
- Returns clipped at ±30%: gross Sharpe 0.73 (return a year 1.87% against 1.83%).
- Against the market: long side 1.26% a year (Sharpe 0.46), short side 0.55% (Sharpe 0.29; positive = its names lagged the market); long share 70%. Raw: long 9.13%, short -7.31%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 5% | 0.08% | 0.37 | 0.04 |
| mid | 33% | 0.60% | 0.64 | 0.33 |
| high | 62% | 1.14% | 0.52 | 0.64 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| VEEV@2013-10-16 | VEEV | 0.098% | 5.4% | 1784 |
| FTNT@2009-11-18 | FTNT | 0.094% | 5.2% | 2372 |
| DXCM@2005-04-14 | DXCM | 0.085% | 4.7% | 1978 |
| SQ@2015-11-19 | SQ | 0.083% | 4.5% | 1172 |
| ANET@2014-06-06 | ANET | 0.079% | 4.3% | 1610 |
| HUBS@2014-10-09 | HUBS | 0.076% | 4.2% | 975 |
| EPAM@2012-02-08 | EPAM | 0.074% | 4.1% | 1674 |
| ZS@2018-03-16 | ZS | -0.068% | -3.7% | 651 |
| CSC@2004-01-02 |  | -0.058% | -3.2% | 1340 |
| GDDY@2015-04-01 | GDDY | 0.058% | 3.2% | 1423 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-06-02 | KOSS@2004-01-02 | KOSS | -0.00666 | 68.6% | -0.4573% | -2.5% |  |
| 2020-09-14 | IMMU@2004-01-02 | IMMU | 0.00374 | 98.0% | 0.3669% | 2.0% |  |
| 2019-01-07 | LOXO@2014-08-01 | LOXO | 0.00382 | 66.3% | 0.2534% | 1.4% |  |
| 2020-03-18 | ESNT@2013-10-31 | ESNT | 0.00558 | -42.9% | -0.2393% | -1.3% |  |
| 2017-12-13 | TACX@2004-01-27 | HMNY | -0.00695 | -32.6% | 0.2267% | 1.2% |  |
| 2018-01-10 | TACX@2004-01-27 | HMNY | -0.00783 | 28.1% | -0.2197% | -1.2% |  |
| 2020-03-19 | ESNT@2013-10-31 | ESNT | 0.00558 | 38.8% | 0.2163% | 1.2% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | -0.00226 | 95.2% | -0.2149% | -1.2% |  |
| 2017-12-28 | TACX@2004-01-27 | HMNY | -0.00748 | 28.0% | -0.2095% | -1.1% |  |
| 2015-05-06 | GEVA@2011-11-04 | GEVA | -0.00186 | 112.2% | -0.2086% | -1.1% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.49

- Top 1% of name-days: 2% of the gross P&L (19% of the absolute contributions); top 10 names: 28%.
- Returns clipped at ±30%: gross Sharpe 0.50 (return a year 1.41% against 1.39%).
- Against the market: long side 0.76% a year (Sharpe 0.22), short side 0.62% (Sharpe 0.25; positive = its names lagged the market); long share 55%. Raw: long 8.64%, short -7.25%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -10% | -0.14% | -0.45 | 0.03 |
| mid | 48% | 0.67% | 0.54 | 0.31 |
| high | 62% | 0.86% | 0.37 | 0.66 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ZS@2018-03-16 | ZS | -0.134% | -9.6% | 419 |
| ADBE@2004-01-02 | ADBE | 0.130% | 9.3% | 1601 |
| VEEV@2013-10-16 | VEEV | 0.108% | 7.8% | 1138 |
| IMMU@2004-01-02 | IMMU | 0.104% | 7.5% | 200 |
| W@2014-10-02 | W | -0.104% | -7.5% | 997 |
| JCP@2004-01-02 | JCP | 0.099% | 7.1% | 410 |
| ULTA@2007-10-25 | ULTA | 0.096% | 6.9% | 1532 |
| THO@2004-01-02 | THO | 0.094% | 6.8% | 1197 |
| APOL@2004-01-02 | APOL | 0.085% | 6.1% | 360 |
| ORCL@2004-01-02 | ORCL | -0.084% | -6.0% | 1608 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-09-14 | IMMU@2004-01-02 | IMMU | 0.00740 | 98.0% | 0.7250% | 5.2% |  |
| 2021-10-19 | RIMM@2004-01-02 | BB | -0.04653 | 14.1% | -0.6542% | -4.7% |  |
| 2018-01-10 | TACX@2004-01-27 | HMNY | -0.02175 | 28.1% | -0.6105% | -4.4% |  |
| 2020-07-15 | RCL@2004-01-02 | RCL | 0.02743 | 21.2% | 0.5816% | 4.2% |  |
| 2017-10-19 | ADBE@2004-01-02 | ADBE | 0.03765 | 12.2% | 0.4610% | 3.3% |  |
| 2020-07-15 | CCL@2004-01-02 | CCL | -0.02743 | 16.2% | -0.4450% | -3.2% |  |
| 2015-05-06 | GEVA@2011-11-04 | GEVA | -0.00380 | 112.2% | -0.4260% | -3.1% |  |
| 2019-01-07 | LOXO@2014-08-01 | LOXO | 0.00597 | 66.3% | 0.3958% | 2.8% |  |
| 2015-04-27 | AKN@2004-11-24 | AKRX | 0.01739 | -22.0% | -0.3822% | -2.7% |  |
| 2015-11-16 | CLVS@2011-11-16 | CLVS | -0.00526 | -69.6% | 0.3659% | 2.6% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.06 | 0.24 | 0.47 |

## Trials

Trials in this window, every evaluation counted: **26,350**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
