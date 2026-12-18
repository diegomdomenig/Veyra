# r2_pm33_hi52_recency__xnear_w756

__xnear on the 756-session high.

Family PM, catalogue idea PM33; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.85** |
| Sharpe, gross, unsmoothed | 0.85 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.63 / 0.63 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.83 / 0.83 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 89% / 13% / 8% |
| rank IC (1 session ahead), mean | 0.0029 |
| IC information ratio, annualised | 0.93 |
| IC t-stat (Newey-West, 10 lags) | 3.05 |
| years with positive IC | 80% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0029 / 3.05 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.56 |
| best-net smoothing half-life (sessions) | 2 |
| Sharpe, gross, best-net half-life | 0.83 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.47 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.36 |
| Sharpe, net, traded one session later | 0.45 |
| Sharpe, net of the cost model ($100M) | 0.08 |
| annual return, net of 5 bps | 0.85% |
| daily turnover | 3.3% |
| cost-model cost a year | 1.11% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.45% / 1.05% |
| beta to the equal-weighted market | 0.02 |
| universe coverage | 95% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.91.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.85 | 0.55 |
| best-gross half-life | 0 | 2 |
| Sharpe, gross, unsmoothed | 0.85 | 0.55 |
| residual Sharpe after momentum and reversal | 0.63 | 0.42 |
| Sharpe, gross, returns clipped at ±30% | 0.83 | 0.51 |
| rank IC x 100 | 0.29 | 0.25 |
| IC t-stat | 3.05 | 2.02 |
| P&L t-stat, gross, unsmoothed | 2.56 | 1.69 |
| Sharpe, gross, best-net half-life | 0.83 | 0.55 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.47 | 0.29 |
| best-net half-life | 2 | 2 |
| style R² | 0.50 | 0.56 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.85 | **0.63** | 0.14 | 0.09 | 0.15 |
| unsmoothed (h0) | 0.85 | 0.63 | 0.14 | 0.09 | 0.15 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.19 | 0.17 | 0.35 | -0.05 | -0.05 | 0.26 | 0.36 | -0.14 | 0.59 | -0.23 | -0.24 | -0.20 | -0.27 | -0.25 | 0.28 | 0.50 | 0.13 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.36 | 0.85 | 0.66% | 0.64% | 5.1% |
| 2 | 0.47 | 0.83 | 0.85% | 0.41% | 3.3% |
| 5 | 0.46 | 0.80 | 0.83% | 0.35% | 2.8% |
| 10 | 0.40 | 0.72 | 0.71% | 0.32% | 2.6% |
| 20 | 0.33 | 0.64 | 0.59% | 0.30% | 2.4% |
| 40 | 0.32 | 0.62 | 0.58% | 0.28% | 2.2% |
| 60 | 0.32 | 0.61 | 0.60% | 0.28% | 2.2% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.29 | 0.28 | 0.28 | 0.28 | 0.27 | 0.27 | 0.26 | 0.25 | 0.25 | 0.24 | 0.24 | 0.24 | 0.24 | 0.23 | 0.23 | 0.23 | 0.23 | 0.23 | 0.21 | 0.20 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=2).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.09 | 1.23 | 0.60 | 1.23 | 0.60 | 1.22 | 0.75 |
| 2013 | 0.16 | -0.28 | -1.06 | -0.28 | -1.06 | -0.33 | -0.90 |
| 2014 | -0.27 | -0.37 | -1.05 | -0.37 | -1.05 | -0.39 | -0.87 |
| 2015 | 0.81 | 1.83 | 1.24 | 1.83 | 1.24 | 1.78 | 1.35 |
| 2016 | -0.18 | -0.55 | -0.95 | -0.55 | -0.95 | -0.53 | -0.86 |
| 2017 | 0.78 | 1.61 | 0.98 | 1.61 | 0.98 | 1.57 | 1.10 |
| 2018 | 0.35 | 0.24 | -0.30 | 0.24 | -0.30 | 0.23 | -0.16 |
| 2019 | 0.31 | 0.08 | -0.37 | 0.08 | -0.37 | 0.09 | -0.25 |
| 2020 | 0.67 | 3.32 | 2.89 | 3.32 | 2.89 | 3.26 | 2.93 |
| 2021 | 0.20 | 0.85 | 0.51 | 0.85 | 0.51 | 0.92 | 0.67 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.85

- Top 1% of name-days: 89% of the gross P&L (13% of the absolute contributions); top 10 names: 8%.
- Returns clipped at ±30%: gross Sharpe 0.83 (return a year 1.49% against 1.56%).
- Against the market: long side 0.48% a year (Sharpe 0.50), short side 1.06% (Sharpe 0.72; positive = its names lagged the market); long share 31%. Raw: long 8.36%, short -6.80%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 33% | 0.51% | 0.56 | 0.37 |
| mid | 44% | 0.68% | 0.69 | 0.33 |
| high | 24% | 0.37% | 0.43 | 0.30 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| APA@2004-01-02 | APA | 0.040% | 2.6% | 2496 |
| BAS@2005-12-09 | BAS | -0.039% | -2.5% | 1383 |
| WLT@2004-01-02 | WLT | -0.037% | -2.4% | 670 |
| CVEw@2009-11-17 | CVE | 0.035% | 2.3% | 2225 |
| SGY@2004-01-02 | SGY | -0.034% | -2.2% | 1027 |
| OLG@2004-01-02 | BRS | 0.032% | 2.1% | 1742 |
| IMGN@2004-01-02 | IMGN | 0.031% | 2.0% | 1508 |
| APOL@2004-01-02 |  | 0.030% | 2.0% | 1286 |
| CVI@2007-10-23 | CVI | 0.030% | 1.9% | 2517 |
| CPE@2004-01-02 | CPE | 0.029% | 1.8% | 1426 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-06-13 | OPEN@2009-05-21 | OPEN | -0.00278 | 48.3% | -0.1342% | -0.9% |  |
| 2012-02-23 | VVUS@2004-01-02 | VVUS | -0.00161 | 77.5% | -0.1245% | -0.8% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | -0.00072 | 172.2% | -0.1245% | -0.8% |  |
| 2020-09-08 | CRBP@2015-04-16 | CRBP | -0.00162 | -75.9% | 0.1230% | 0.8% |  |
| 2021-10-08 | CCXI@2012-02-08 | CCXI | 0.00128 | 96.0% | 0.1226% | 0.8% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | 0.00082 | 146.0% | 0.1192% | 0.8% |  |
| 2020-03-19 | NCMI@2007-02-08 | NCMI | -0.00187 | 62.4% | -0.1169% | -0.8% |  |
| 2017-12-22 | RXDX@2014-03-14 | RXDX | -0.00159 | 72.7% | -0.1156% | -0.7% |  |
| 2015-12-10 | BLT@2004-01-02 | BLT | 0.00130 | 84.2% | 0.1096% | 0.7% |  |
| 2019-01-07 | LXFT@2013-06-26 | LXFT | -0.00131 | 82.0% | -0.1075% | -0.7% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.16 | 0.28 | 0.51 |

## Trials

Trials in this window, every evaluation counted: **28,604**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
