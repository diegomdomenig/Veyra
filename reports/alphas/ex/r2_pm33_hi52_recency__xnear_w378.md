# r2_pm33_hi52_recency__xnear_w378

__xnear on the 378-session high.

Family PM, catalogue idea PM33; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.75** |
| Sharpe, gross, unsmoothed | 0.75 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.48 / 0.48 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.71 / 0.71 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 69% / 13% / 7% |
| rank IC (1 session ahead), mean | 0.0036 |
| IC information ratio, annualised | 1.02 |
| IC t-stat (Newey-West, 10 lags) | 3.27 |
| years with positive IC | 90% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0036 / 3.27 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.52 |
| best-net smoothing half-life (sessions) | 2 |
| Sharpe, gross, best-net half-life | 0.71 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.33 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.23 |
| Sharpe, net, traded one session later | 0.32 |
| Sharpe, net of the cost model ($100M) | -0.09 |
| annual return, net of 5 bps | 0.65% |
| daily turnover | 4.0% |
| cost-model cost a year | 1.32% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.52% / 0.88% |
| beta to the equal-weighted market | 0.02 |
| universe coverage | 99% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.89.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.75 | 0.56 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.75 | 0.56 |
| residual Sharpe after momentum and reversal | 0.48 | 0.44 |
| Sharpe, gross, returns clipped at ±30% | 0.71 | 0.51 |
| rank IC x 100 | 0.36 | 0.31 |
| IC t-stat | 3.27 | 2.38 |
| P&L t-stat, gross, unsmoothed | 2.52 | 1.90 |
| Sharpe, gross, best-net half-life | 0.71 | 0.54 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.33 | 0.30 |
| best-net half-life | 2 | 5 |
| style R² | 0.50 | 0.58 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.75 | **0.48** | 0.28 | 0.10 | 0.44 |
| unsmoothed (h0) | 0.75 | 0.48 | 0.28 | 0.10 | 0.44 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.21 | 0.15 | 0.29 | -0.09 | -0.03 | 0.20 | 0.61 | -0.17 | 0.38 | -0.07 | -0.27 | -0.23 | -0.24 | -0.22 | 0.26 | 0.50 | -0.17 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.23 | 0.75 | 0.46% | 0.80% | 6.4% |
| 2 | 0.33 | 0.71 | 0.65% | 0.50% | 4.0% |
| 5 | 0.33 | 0.67 | 0.64% | 0.42% | 3.3% |
| 10 | 0.28 | 0.59 | 0.54% | 0.37% | 3.0% |
| 20 | 0.20 | 0.50 | 0.39% | 0.34% | 2.7% |
| 40 | 0.16 | 0.44 | 0.31% | 0.31% | 2.5% |
| 60 | 0.17 | 0.44 | 0.34% | 0.30% | 2.4% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.36 | 0.34 | 0.33 | 0.32 | 0.31 | 0.32 | 0.31 | 0.30 | 0.29 | 0.29 | 0.29 | 0.30 | 0.31 | 0.30 | 0.28 | 0.28 | 0.28 | 0.28 | 0.27 | 0.26 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=2).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.13 | 0.79 | 0.03 | 0.79 | 0.03 | 0.69 | 0.13 |
| 2013 | 0.20 | 0.37 | -0.50 | 0.37 | -0.50 | 0.41 | -0.17 |
| 2014 | 0.16 | -0.07 | -0.75 | -0.07 | -0.75 | -0.17 | -0.64 |
| 2015 | 0.98 | 1.71 | 1.18 | 1.71 | 1.18 | 1.69 | 1.30 |
| 2016 | -0.46 | -1.12 | -1.53 | -1.12 | -1.53 | -1.11 | -1.42 |
| 2017 | 0.54 | 2.21 | 1.51 | 2.21 | 1.51 | 2.09 | 1.61 |
| 2018 | 0.46 | 0.44 | -0.13 | 0.44 | -0.13 | 0.34 | -0.05 |
| 2019 | 0.35 | 0.08 | -0.35 | 0.08 | -0.35 | -0.04 | -0.35 |
| 2020 | 0.38 | 1.45 | 1.04 | 1.45 | 1.04 | 1.39 | 1.07 |
| 2021 | 0.82 | 1.69 | 1.25 | 1.69 | 1.25 | 1.81 | 1.49 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.75

- Top 1% of name-days: 69% of the gross P&L (13% of the absolute contributions); top 10 names: 7%.
- Returns clipped at ±30%: gross Sharpe 0.71 (return a year 1.40% against 1.51%).
- Against the market: long side 0.57% a year (Sharpe 0.56), short side 0.93% (Sharpe 0.66; positive = its names lagged the market); long share 38%. Raw: long 8.45%, short -6.94%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 30% | 0.45% | 0.50 | 0.36 |
| mid | 49% | 0.74% | 0.68 | 0.34 |
| high | 22% | 0.32% | 0.35 | 0.31 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| WLL@2004-01-02 | WLL | -0.032% | -2.1% | 2077 |
| SIG@2004-11-16 | SIG | 0.031% | 2.1% | 2517 |
| AXSM@2015-11-19 | AXSM | 0.030% | 2.0% | 695 |
| X@2004-01-02 | X | -0.028% | -1.9% | 2517 |
| PBYI@2012-10-19 | PBYI | 0.028% | 1.9% | 1943 |
| BCEI@2011-12-15 |  | -0.028% | -1.8% | 1509 |
| CONN@2004-01-02 | CONN | 0.028% | 1.8% | 1970 |
| OSTK@2004-01-02 | OSTK | 0.028% | 1.8% | 2181 |
| SEMG@2010-11-11 |  | 0.027% | 1.8% | 1979 |
| AXK@2004-01-02 | AXDX | 0.027% | 1.8% | 1302 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00126 | 171.6% | 0.2166% | 1.4% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00066 | 295.4% | 0.1956% | 1.3% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | -0.00118 | 151.2% | -0.1779% | -1.2% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | 0.00088 | 172.2% | 0.1516% | 1.0% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | 0.00099 | 146.0% | 0.1450% | 1.0% |  |
| 2020-03-19 | GES@2004-01-02 | GES | 0.00107 | 124.5% | 0.1336% | 0.9% |  |
| 2021-10-08 | CCXI@2012-02-08 | CCXI | 0.00136 | 96.0% | 0.1306% | 0.9% |  |
| 2014-01-07 | NBIX@2004-01-02 | NBIX | 0.00134 | 89.7% | 0.1206% | 0.8% |  |
| 2012-01-09 | INHX@2004-06-04 | INHX | 0.00083 | 140.1% | 0.1168% | 0.8% |  |
| 2015-01-20 | FXCM@2010-12-02 | FXCM | -0.00127 | -87.3% | 0.1113% | 0.7% | yes |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.23 | 0.33 | 0.58 |

## Trials

Trials in this window, every evaluation counted: **28,562**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
