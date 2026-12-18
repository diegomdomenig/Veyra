# r2_pm33_hi52_recency__xnear_s21

__xnear as of t-22 (recency and nearness both skip a month).

Family PM, catalogue idea PM33; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.57** |
| Sharpe, gross, unsmoothed | 0.57 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.37 / 0.37 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.52 / 0.52 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 50% / 12% / 23% |
| rank IC (1 session ahead), mean | 0.0034 |
| IC information ratio, annualised | 0.97 |
| IC t-stat (Newey-West, 10 lags) | 3.12 |
| years with positive IC | 90% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0034 / 3.12 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.89 |
| best-net smoothing half-life (sessions) | 2 |
| Sharpe, gross, best-net half-life | 0.47 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.05 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.05 |
| Sharpe, net, traded one session later | 0.01 |
| Sharpe, net of the cost model ($100M) | -0.42 |
| annual return, net of 5 bps | 0.09% |
| daily turnover | 4.7% |
| cost-model cost a year | 1.53% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.48% / 0.47% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.89.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.57 | 0.42 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.57 | 0.42 |
| residual Sharpe after momentum and reversal | 0.37 | 0.36 |
| Sharpe, gross, returns clipped at ±30% | 0.52 | 0.36 |
| rank IC x 100 | 0.34 | 0.27 |
| IC t-stat | 3.12 | 2.16 |
| P&L t-stat, gross, unsmoothed | 1.89 | 1.44 |
| Sharpe, gross, best-net half-life | 0.47 | 0.35 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.05 | 0.05 |
| best-net half-life | 2 | 2 |
| style R² | 0.56 | 0.59 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.57 | **0.37** | 0.32 | 0.03 | 0.56 |
| unsmoothed (h0) | 0.57 | 0.37 | 0.32 | 0.03 | 0.56 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.12 | 0.04 | 0.28 | -0.08 | -0.03 | 0.13 | 0.71 | -0.07 | 0.30 | -0.01 | -0.28 | -0.27 | -0.26 | -0.23 | 0.24 | 0.56 | -0.31 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.05 | 0.57 | -0.09% | 0.95% | 7.6% |
| 2 | 0.05 | 0.47 | 0.09% | 0.59% | 4.7% |
| 5 | 0.01 | 0.37 | 0.02% | 0.49% | 3.9% |
| 10 | -0.04 | 0.29 | -0.08% | 0.43% | 3.4% |
| 20 | -0.10 | 0.20 | -0.20% | 0.38% | 3.0% |
| 40 | -0.11 | 0.16 | -0.24% | 0.34% | 2.7% |
| 60 | -0.08 | 0.17 | -0.19% | 0.32% | 2.5% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.34 | 0.34 | 0.32 | 0.32 | 0.31 | 0.31 | 0.31 | 0.30 | 0.29 | 0.28 | 0.27 | 0.28 | 0.27 | 0.27 | 0.26 | 0.26 | 0.25 | 0.25 | 0.25 | 0.23 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=2).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.22 | 1.20 | 0.31 | 1.20 | 0.31 | 1.28 | 0.64 |
| 2013 | 0.18 | -0.08 | -1.06 | -0.08 | -1.06 | -0.19 | -0.84 |
| 2014 | 0.05 | -0.50 | -1.28 | -0.50 | -1.28 | -0.34 | -0.87 |
| 2015 | 1.02 | 1.43 | 0.82 | 1.43 | 0.82 | 1.35 | 0.93 |
| 2016 | -0.29 | -1.23 | -1.79 | -1.23 | -1.79 | -1.30 | -1.72 |
| 2017 | 0.46 | 1.48 | 0.71 | 1.48 | 0.71 | 1.43 | 0.92 |
| 2018 | 0.59 | 0.33 | -0.33 | 0.33 | -0.33 | 0.20 | -0.24 |
| 2019 | 0.13 | -0.15 | -0.65 | -0.15 | -0.65 | -0.22 | -0.57 |
| 2020 | 0.29 | 0.77 | 0.33 | 0.77 | 0.33 | 0.50 | 0.19 |
| 2021 | 0.79 | 2.14 | 1.58 | 2.14 | 1.58 | 1.89 | 1.51 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.57

- Top 1% of name-days: 50% of the gross P&L (12% of the absolute contributions); top 10 names: 23%.
- Returns clipped at ±30%: gross Sharpe 0.52 (return a year 1.01% against 1.12%).
- Against the market: long side 0.63% a year (Sharpe 0.57), short side 0.50% (Sharpe 0.36; positive = its names lagged the market); long share 56%. Raw: long 8.48%, short -7.37%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 23% | 0.26% | 0.31 | 0.35 |
| mid | 38% | 0.42% | 0.43 | 0.34 |
| high | 39% | 0.44% | 0.44 | 0.32 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ACAD@2004-05-27 | ACAD | 0.035% | 3.1% | 2244 |
| ZONA@2004-01-02 | RPRX | 0.033% | 3.0% | 674 |
| AVII@2004-01-02 | SRPT | 0.033% | 3.0% | 2327 |
| TRGP@2010-12-07 | TRGP | 0.031% | 2.7% | 2517 |
| VSTO@2015-02-10 | VSTO | 0.030% | 2.7% | 1491 |
| PBYI@2012-10-19 | PBYI | 0.030% | 2.7% | 1951 |
| OLG@2004-01-02 | BRS | 0.029% | 2.6% | 1742 |
| ICPT@2012-10-11 | ICPT | 0.029% | 2.6% | 2013 |
| ARIA@2004-01-02 |  | 0.029% | 2.6% | 1257 |
| SGY@2004-01-02 | SGY | -0.027% | -2.4% | 1027 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00075 | 295.4% | 0.2214% | 2.0% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | 0.00120 | 146.0% | 0.1757% | 1.6% |  |
| 2013-10-09 | ARIA@2004-01-02 | ARIA | -0.00250 | -66.0% | 0.1651% | 1.5% |  |
| 2014-01-09 | ICPT@2012-10-11 | ICPT | 0.00059 | 281.1% | 0.1649% | 1.5% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00096 | 171.6% | 0.1639% | 1.5% |  |
| 2014-09-15 | AVN@2004-01-02 | AVNR | -0.00189 | 85.3% | -0.1613% | -1.4% |  |
| 2021-06-02 | KOSS@2004-01-02 | KOSS | 0.00229 | 68.6% | 0.1574% | 1.4% |  |
| 2013-09-25 | MAKO@2008-02-14 | MAKO | -0.00185 | 82.2% | -0.1525% | -1.4% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00073 | 193.5% | -0.1411% | -1.3% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00058 | 230.9% | -0.1339% | -1.2% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.30 | 0.21 | 0.55 |

## Trials

Trials in this window, every evaluation counted: **27,890**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
