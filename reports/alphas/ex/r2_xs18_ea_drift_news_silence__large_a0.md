# r2_xs18_ea_drift_news_silence__large_a0

Large half, entry at a, catalogue multiplier (SIL by 15:30 of a).

Family XS, catalogue idea XS18; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.74** |
| Sharpe, gross, unsmoothed | 0.74 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.64 / 0.64 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.76 / 0.76 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 3% / 19% / 26% |
| rank IC (1 session ahead), mean | 0.0034 |
| IC information ratio, annualised | 1.87 |
| IC t-stat (Newey-West, 10 lags) | 5.30 |
| years with positive IC | 90% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0080 / 5.33 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.30 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.66 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.45 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.16 |
| Sharpe, net, traded one session later | 0.44 |
| Sharpe, net of the cost model ($100M) | 0.41 |
| annual return, net of 5 bps | 1.16% |
| daily turnover | 2.5% |
| cost-model cost a year | 0.41% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.20% / 0.52% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.93.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.74 | 0.59 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.74 | 0.59 |
| residual Sharpe after momentum and reversal | 0.64 | 0.71 |
| Sharpe, gross, returns clipped at ±30% | 0.76 | 0.61 |
| rank IC x 100 | 0.34 | 0.36 |
| IC t-stat | 5.30 | 5.43 |
| P&L t-stat, gross, unsmoothed | 2.30 | 1.93 |
| Sharpe, gross, best-net half-life | 0.66 | 0.43 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.45 | 0.28 |
| best-net half-life | 60 | 60 |
| style R² | 0.62 | 0.65 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.74 | **0.64** | 0.40 | 0.00 | 0.39 |
| unsmoothed (h0) | 0.74 | 0.64 | 0.40 | 0.00 | 0.39 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.08 | -0.16 | 0.19 | 0.02 | -0.03 | 0.04 | 0.65 | -0.04 | 0.45 | 0.09 | -0.41 | -0.39 | -0.25 | -0.31 | 0.46 | 0.62 | 0.34 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.16 | 0.74 | -0.45% | 2.31% | 18.4% |
| 2 | 0.06 | 0.68 | 0.17% | 1.46% | 11.6% |
| 5 | 0.18 | 0.65 | 0.47% | 0.98% | 7.8% |
| 10 | 0.26 | 0.61 | 0.66% | 0.65% | 5.2% |
| 20 | 0.35 | 0.63 | 0.91% | 0.46% | 3.7% |
| 40 | 0.43 | 0.66 | 1.12% | 0.36% | 2.8% |
| 60 | 0.45 | 0.66 | 1.16% | 0.32% | 2.5% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.34 | 0.30 | 0.26 | 0.26 | 0.30 | 0.31 | 0.28 | 0.31 | 0.27 | 0.26 | 0.25 | 0.25 | 0.26 | 0.22 | 0.18 | 0.18 | 0.17 | 0.15 | 0.15 | 0.15 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.13 | 0.20 | -0.98 | 0.20 | -0.98 | 0.53 | 0.25 |
| 2013 | -0.06 | 1.03 | -0.60 | 1.03 | -0.60 | -1.59 | -2.00 |
| 2014 | 0.30 | 0.56 | -0.89 | 0.56 | -0.89 | 0.74 | 0.30 |
| 2015 | 0.55 | 1.56 | 0.60 | 1.56 | 0.60 | 1.71 | 1.47 |
| 2016 | 0.40 | -0.68 | -1.76 | -0.68 | -1.76 | -0.71 | -0.96 |
| 2017 | 0.71 | 2.18 | 1.01 | 2.18 | 1.01 | 1.72 | 1.43 |
| 2018 | 0.45 | 0.60 | -0.50 | 0.60 | -0.50 | 1.80 | 1.55 |
| 2019 | 0.26 | 0.44 | -0.48 | 0.44 | -0.48 | 0.25 | 0.04 |
| 2020 | 0.04 | 0.35 | -0.14 | 0.35 | -0.14 | 0.67 | 0.53 |
| 2021 | 0.61 | 1.91 | 1.16 | 1.91 | 1.16 | 1.23 | 1.05 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.74

- Top 1% of name-days: 3% of the gross P&L (19% of the absolute contributions); top 10 names: 26%.
- Returns clipped at ±30%: gross Sharpe 0.76 (return a year 2.16% against 2.11%).
- Against the market: long side 0.98% a year (Sharpe 0.28), short side 1.12% (Sharpe 0.44; positive = its names lagged the market); long share 47%. Raw: long 8.86%, short -6.75%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -2% | -0.05% | -0.13 | 0.03 |
| mid | 41% | 0.86% | 0.69 | 0.31 |
| high | 62% | 1.30% | 0.55 | 0.66 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ZS@2018-03-16 | ZS | -0.159% | -7.5% | 421 |
| ADBE@2004-01-02 | ADBE | 0.150% | 7.1% | 1601 |
| APOL@2004-01-02 | APOL | 0.111% | 5.2% | 400 |
| STZ@2004-01-02 | STZ | -0.110% | -5.2% | 1600 |
| JCP@2004-01-02 | JCP | 0.103% | 4.9% | 448 |
| MDLA@2019-07-19 |  | 0.100% | 4.7% | 160 |
| VEEV@2013-10-16 | VEEV | 0.096% | 4.5% | 1140 |
| JBL@2004-01-02 | JBL | 0.090% | 4.3% | 1604 |
| BF.B@2004-01-02 | BF.B | 0.088% | 4.2% | 1601 |
| ADS@2004-01-02 | ADS | 0.084% | 4.0% | 1200 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2018-01-10 | TACX@2004-01-27 | HMNY | -0.02860 | 28.1% | -0.8028% | -3.8% |  |
| 2020-09-14 | IMMU@2004-01-02 | IMMU | 0.00767 | 98.0% | 0.7516% | 3.6% |  |
| 2021-10-19 | RIMM@2004-01-02 | BB | -0.04586 | 14.1% | -0.6448% | -3.1% |  |
| 2020-07-15 | RCL@2004-01-02 | RCL | 0.02920 | 21.2% | 0.6193% | 2.9% |  |
| 2020-07-15 | CCL@2004-01-02 | CCL | -0.02920 | 16.2% | -0.4738% | -2.2% |  |
| 2018-10-16 | ADBE@2004-01-02 | ADBE | 0.04010 | 9.5% | 0.3818% | 1.8% |  |
| 2015-05-06 | GEVA@2011-11-04 | GEVA | -0.00339 | 112.2% | -0.3805% | -1.8% |  |
| 2014-09-29 | TIBX@2004-01-02 | TIBX | -0.01748 | 21.2% | -0.3710% | -1.8% |  |
| 2015-07-21 | UNFI@2004-01-02 | UNFI | -0.02075 | -16.8% | 0.3480% | 1.6% |  |
| 2015-11-16 | CLVS@2011-11-16 | CLVS | -0.00492 | -69.6% | 0.3426% | 1.6% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.16 | 0.32 | 0.58 |

## Trials

Trials in this window, every evaluation counted: **27,960**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
