# r2_pm33_hi52_recency__xnear_w504_xrev

Recency of the 504-session high with its nearness and the last month's return regressed out.

Family PM, catalogue idea PM33; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=5)** | **0.65** |
| Sharpe, gross, unsmoothed | 0.60 |
| Sharpe, gross, after momentum and reversal (h=5 / h0) | 0.46 / 0.45 |
| Sharpe, gross, returns clipped at ±30% (h=5 / h0) | 0.58 / 0.53 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 92% / 13% / -2% |
| rank IC (1 session ahead), mean | 0.0028 |
| IC information ratio, annualised | 0.85 |
| IC t-stat (Newey-West, 10 lags) | 2.64 |
| years with positive IC | 90% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0028 / 2.64 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.80 |
| best-net smoothing half-life (sessions) | 5 |
| Sharpe, gross, best-net half-life | 0.65 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.28 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.28 |
| Sharpe, net, traded one session later | 0.29 |
| Sharpe, net of the cost model ($100M) | -0.10 |
| annual return, net of 5 bps | 0.49% |
| daily turnover | 3.2% |
| cost-model cost a year | 1.06% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.49% / 0.64% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 98% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.88.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.65 | 0.50 |
| best-gross half-life | 5 | 5 |
| Sharpe, gross, unsmoothed | 0.60 | 0.41 |
| residual Sharpe after momentum and reversal | 0.46 | 0.45 |
| Sharpe, gross, returns clipped at ±30% | 0.58 | 0.42 |
| rank IC x 100 | 0.28 | 0.22 |
| IC t-stat | 2.64 | 1.76 |
| P&L t-stat, gross, unsmoothed | 1.80 | 1.23 |
| Sharpe, gross, best-net half-life | 0.65 | 0.50 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.28 | 0.24 |
| best-net half-life | 5 | 5 |
| style R² | 0.44 | 0.56 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=5) | 0.65 | **0.46** | 0.21 | 0.04 | 0.29 |
| unsmoothed (h0) | 0.60 | 0.45 | 0.21 | 0.01 | 0.28 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.15 | 0.11 | 0.31 | -0.05 | -0.05 | 0.18 | 0.53 | -0.09 | 0.47 | -0.12 | -0.27 | -0.25 | -0.27 | -0.28 | 0.27 | 0.44 | -0.04 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.05 | 0.60 | -0.09% | 0.90% | 7.2% |
| 2 | 0.21 | 0.64 | 0.38% | 0.50% | 4.0% |
| 5 | 0.28 | 0.65 | 0.49% | 0.40% | 3.2% |
| 10 | 0.27 | 0.61 | 0.48% | 0.35% | 2.8% |
| 20 | 0.20 | 0.52 | 0.37% | 0.32% | 2.5% |
| 40 | 0.16 | 0.46 | 0.29% | 0.30% | 2.3% |
| 60 | 0.16 | 0.44 | 0.29% | 0.29% | 2.3% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.28 | 0.27 | 0.28 | 0.28 | 0.27 | 0.27 | 0.26 | 0.25 | 0.25 | 0.27 | 0.27 | 0.27 | 0.27 | 0.27 | 0.25 | 0.25 | 0.26 | 0.27 | 0.26 | 0.28 |

## By year

Sharpe gross / net at the best-gross half-life (h=5), unsmoothed (h0) and at the best-net half-life (h=5).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.12 | 0.26 | -0.23 | 0.36 | -0.49 | 0.26 | -0.23 |
| 2013 | 0.02 | 0.29 | -0.23 | 0.04 | -0.92 | 0.29 | -0.23 |
| 2014 | 0.01 | 0.20 | -0.26 | 0.22 | -0.74 | 0.20 | -0.26 |
| 2015 | 0.89 | 1.25 | 0.83 | 1.25 | 0.56 | 1.25 | 0.83 |
| 2016 | -0.38 | -0.97 | -1.30 | -0.72 | -1.27 | -0.97 | -1.30 |
| 2017 | 0.70 | 1.90 | 1.44 | 1.98 | 1.23 | 1.90 | 1.44 |
| 2018 | 0.30 | 0.06 | -0.29 | -0.06 | -0.75 | 0.06 | -0.29 |
| 2019 | 0.15 | -0.53 | -0.83 | -0.55 | -1.08 | -0.53 | -0.83 |
| 2020 | 0.37 | 1.95 | 1.61 | 1.49 | 0.94 | 1.95 | 1.61 |
| 2021 | 0.59 | 1.78 | 1.50 | 1.76 | 1.22 | 1.78 | 1.50 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=5), gross Sharpe 0.65

- Top 1% of name-days: 92% of the gross P&L (13% of the absolute contributions); top 10 names: -2%.
- Returns clipped at ±30%: gross Sharpe 0.58 (return a year 1.00% against 1.14%).
- Against the market: long side 0.49% a year (Sharpe 0.53), short side 0.64% (Sharpe 0.47; positive = its names lagged the market); long share 43%. Raw: long 8.36%, short -7.22%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 23% | 0.27% | 0.32 | 0.36 |
| mid | 43% | 0.49% | 0.51 | 0.34 |
| high | 34% | 0.39% | 0.45 | 0.30 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| BAS@2005-12-09 | BAS | -0.047% | -4.1% | 1383 |
| WLL@2004-01-02 | WLL | -0.042% | -3.7% | 2077 |
| PBYI@2012-10-19 | PBYI | 0.034% | 3.0% | 1842 |
| VVUS@2004-01-02 | VVUS | -0.033% | -2.9% | 628 |
| MGNX@2013-10-10 | MGNX | 0.032% | 2.8% | 1662 |
| CPE@2004-01-02 | CPE | 0.030% | 2.6% | 1426 |
| AXSM@2015-11-19 | AXSM | 0.029% | 2.5% | 695 |
| BCEI@2011-12-15 |  | -0.028% | -2.5% | 1418 |
| SGY@2004-01-02 | SGY | -0.028% | -2.5% | 1027 |
| CWEI@2004-01-02 |  | 0.028% | 2.5% | 1340 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | -0.00148 | 172.2% | -0.2549% | -2.2% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00076 | 295.4% | 0.2240% | 2.0% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00129 | 171.6% | 0.2214% | 1.9% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | 0.00113 | 146.0% | 0.1654% | 1.5% |  |
| 2012-02-23 | VVUS@2004-01-02 | VVUS | -0.00210 | 77.5% | -0.1625% | -1.4% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00066 | 230.9% | 0.1529% | 1.3% |  |
| 2020-12-14 | ARVN@2018-09-27 | ARVN | 0.00130 | 95.1% | 0.1237% | 1.1% |  |
| 2021-10-08 | CCXI@2012-02-08 | CCXI | 0.00126 | 96.0% | 0.1208% | 1.1% |  |
| 2014-01-07 | NBIX@2004-01-02 | NBIX | 0.00126 | 89.7% | 0.1133% | 1.0% |  |
| 2017-09-07 | NLNK@2011-11-11 | NLNK | 0.00145 | 74.6% | 0.1080% | 0.9% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.60

- Top 1% of name-days: 93% of the gross P&L (13% of the absolute contributions); top 10 names: 4%.
- Returns clipped at ±30%: gross Sharpe 0.53 (return a year 0.92% against 1.06%).
- Against the market: long side 0.44% a year (Sharpe 0.47), short side 0.62% (Sharpe 0.46; positive = its names lagged the market); long share 41%. Raw: long 8.31%, short -7.25%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 21% | 0.22% | 0.27 | 0.36 |
| mid | 46% | 0.48% | 0.51 | 0.34 |
| high | 33% | 0.35% | 0.42 | 0.30 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| BAS@2005-12-09 | BAS | -0.049% | -4.6% | 1383 |
| WLL@2004-01-02 | WLL | -0.041% | -3.8% | 2077 |
| PBYI@2012-10-19 | PBYI | 0.036% | 3.4% | 1842 |
| GME@2004-01-02 | GME | 0.033% | 3.1% | 2285 |
| VVUS@2004-01-02 | VVUS | -0.032% | -3.0% | 627 |
| MGNX@2013-10-10 | MGNX | 0.032% | 3.0% | 1662 |
| CWEI@2004-01-02 |  | 0.031% | 2.9% | 1340 |
| AXSM@2015-11-19 | AXSM | 0.029% | 2.8% | 695 |
| OLG@2004-01-02 | BRS | 0.028% | 2.7% | 1742 |
| SGY@2004-01-02 | SGY | -0.028% | -2.6% | 1027 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | -0.00170 | 172.2% | -0.2926% | -2.8% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00079 | 295.4% | 0.2343% | 2.2% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00129 | 171.6% | 0.2215% | 2.1% |  |
| 2012-02-23 | VVUS@2004-01-02 | VVUS | -0.00205 | 77.5% | -0.1587% | -1.5% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00061 | 230.9% | 0.1401% | 1.3% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | 0.00095 | 146.0% | 0.1387% | 1.3% |  |
| 2014-10-13 | SOLR@2008-07-24 | GTAT | -0.00258 | -51.9% | 0.1339% | 1.3% |  |
| 2020-03-19 | PCR@2004-01-02 | TPC | -0.00177 | 65.2% | -0.1154% | -1.1% |  |
| 2021-10-08 | CCXI@2012-02-08 | CCXI | 0.00119 | 96.0% | 0.1143% | 1.1% |  |
| 2014-01-07 | NBIX@2004-01-02 | NBIX | 0.00127 | 89.7% | 0.1139% | 1.1% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.13 | 0.28 | 0.49 |

## Trials

Trials in this window, every evaluation counted: **28,814**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
