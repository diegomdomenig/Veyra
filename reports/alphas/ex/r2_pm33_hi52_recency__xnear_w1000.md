# r2_pm33_hi52_recency__xnear_w1000

__xnear on the 1000-session high (the longest window under the cap).

Family PM, catalogue idea PM33; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.87** |
| Sharpe, gross, unsmoothed | 0.87 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.66 / 0.66 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.87 / 0.87 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 64% / 14% / -1% |
| rank IC (1 session ahead), mean | 0.0027 |
| IC information ratio, annualised | 0.92 |
| IC t-stat (Newey-West, 10 lags) | 3.00 |
| years with positive IC | 80% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0027 / 3.00 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.60 |
| best-net smoothing half-life (sessions) | 2 |
| Sharpe, gross, best-net half-life | 0.81 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.44 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.39 |
| Sharpe, net, traded one session later | 0.40 |
| Sharpe, net of the cost model ($100M) | 0.06 |
| annual return, net of 5 bps | 0.78% |
| daily turnover | 3.1% |
| cost-model cost a year | 1.07% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.34% / 1.07% |
| beta to the equal-weighted market | 0.02 |
| universe coverage | 92% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.91.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.87 | 0.58 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.87 | 0.58 |
| residual Sharpe after momentum and reversal | 0.66 | 0.42 |
| Sharpe, gross, returns clipped at ±30% | 0.87 | 0.57 |
| rank IC x 100 | 0.27 | 0.24 |
| IC t-stat | 3.00 | 2.10 |
| P&L t-stat, gross, unsmoothed | 2.60 | 1.79 |
| Sharpe, gross, best-net half-life | 0.81 | 0.56 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.44 | 0.30 |
| best-net half-life | 2 | 2 |
| style R² | 0.50 | 0.56 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.87 | **0.66** | 0.10 | 0.09 | 0.10 |
| unsmoothed (h0) | 0.87 | 0.66 | 0.10 | 0.09 | 0.10 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.19 | 0.18 | 0.33 | -0.03 | -0.06 | 0.26 | 0.28 | -0.14 | 0.59 | -0.26 | -0.22 | -0.22 | -0.28 | -0.24 | 0.29 | 0.50 | 0.16 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.39 | 0.87 | 0.69% | 0.60% | 4.8% |
| 2 | 0.44 | 0.81 | 0.78% | 0.39% | 3.1% |
| 5 | 0.43 | 0.76 | 0.75% | 0.34% | 2.7% |
| 10 | 0.39 | 0.71 | 0.69% | 0.31% | 2.5% |
| 20 | 0.35 | 0.65 | 0.60% | 0.29% | 2.3% |
| 40 | 0.29 | 0.59 | 0.52% | 0.28% | 2.2% |
| 60 | 0.25 | 0.54 | 0.46% | 0.27% | 2.1% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.27 | 0.26 | 0.25 | 0.24 | 0.23 | 0.24 | 0.23 | 0.22 | 0.21 | 0.21 | 0.21 | 0.21 | 0.21 | 0.21 | 0.20 | 0.20 | 0.20 | 0.21 | 0.19 | 0.19 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=2).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.08 | 0.93 | 0.27 | 0.93 | 0.27 | 0.89 | 0.39 |
| 2013 | 0.05 | -0.85 | -1.58 | -0.85 | -1.58 | -0.90 | -1.45 |
| 2014 | -0.29 | -0.22 | -0.95 | -0.22 | -0.95 | -0.34 | -0.86 |
| 2015 | 0.54 | 1.73 | 1.12 | 1.73 | 1.12 | 1.69 | 1.24 |
| 2016 | -0.07 | -0.09 | -0.52 | -0.09 | -0.52 | -0.05 | -0.39 |
| 2017 | 0.73 | 2.01 | 1.38 | 2.01 | 1.38 | 1.96 | 1.48 |
| 2018 | 0.33 | 0.73 | 0.17 | 0.73 | 0.17 | 0.66 | 0.25 |
| 2019 | 0.42 | 0.58 | 0.06 | 0.58 | 0.06 | 0.58 | 0.19 |
| 2020 | 0.75 | 3.41 | 3.00 | 3.41 | 3.00 | 3.27 | 2.95 |
| 2021 | 0.18 | 0.14 | -0.16 | 0.14 | -0.16 | 0.07 | -0.15 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.87

- Top 1% of name-days: 64% of the gross P&L (14% of the absolute contributions); top 10 names: -1%.
- Returns clipped at ±30%: gross Sharpe 0.87 (return a year 1.53% against 1.55%).
- Against the market: long side 0.40% a year (Sharpe 0.41), short side 1.14% (Sharpe 0.72; positive = its names lagged the market); long share 26%. Raw: long 8.28%, short -6.73%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 32% | 0.49% | 0.55 | 0.37 |
| mid | 34% | 0.52% | 0.52 | 0.33 |
| high | 35% | 0.54% | 0.62 | 0.30 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ATI@2004-01-02 | ATI | 0.042% | 2.7% | 2517 |
| WLT@2004-01-02 | WLT | -0.040% | -2.6% | 670 |
| SGY@2004-01-02 | SGY | -0.039% | -2.5% | 1027 |
| WFR@2004-01-02 | SUNE | -0.037% | -2.4% | 671 |
| SNTA@2007-02-06 | MDGL | -0.036% | -2.3% | 1319 |
| SDRL@2010-04-15 | SDRL | -0.035% | -2.3% | 779 |
| ESPR@2013-06-26 | ESPR | 0.035% | 2.2% | 1340 |
| IMGN@2004-01-02 | IMGN | 0.035% | 2.2% | 1508 |
| RAD@2004-01-02 | RAD | 0.033% | 2.2% | 1488 |
| FOSL@2004-01-02 | FOSL | 0.029% | 1.9% | 2053 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2018-05-31 | SNTA@2007-02-06 | MDGL | -0.00207 | 145.0% | -0.2994% | -1.9% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | 0.00103 | 146.0% | 0.1500% | 1.0% |  |
| 2019-09-09 | ACAD@2004-05-27 | ACAD | -0.00235 | 63.2% | -0.1484% | -1.0% |  |
| 2020-09-08 | CRBP@2015-04-16 | CRBP | -0.00189 | -75.9% | 0.1435% | 0.9% |  |
| 2021-10-08 | CCXI@2012-02-08 | CCXI | 0.00128 | 96.0% | 0.1229% | 0.8% |  |
| 2015-12-10 | BLT@2004-01-02 | BLT | 0.00142 | 84.2% | 0.1198% | 0.8% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00051 | 230.9% | 0.1186% | 0.8% |  |
| 2014-09-26 | JNS@2004-01-02 | JNS | -0.00269 | 43.0% | -0.1157% | -0.7% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00059 | 193.5% | -0.1145% | -0.7% |  |
| 2017-10-30 | CAND@2004-01-02 | ICON | 0.00184 | -62.3% | -0.1144% | -0.7% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.17 | 0.27 | 0.46 |

## Trials

Trials in this window, every evaluation counted: **28,646**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
