# r2_pm33_hi52_recency__xboth

Recency with nearness and plain 12-1 momentum regressed out each day.

Family PM, catalogue idea PM33; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=5)** | **0.29** |
| Sharpe, gross, unsmoothed | 0.24 |
| Sharpe, gross, after momentum and reversal (h=5 / h0) | 0.22 / 0.14 |
| Sharpe, gross, returns clipped at ±30% (h=5 / h0) | 0.31 / 0.28 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 191% / 13% / 3% |
| rank IC (1 session ahead), mean | 0.0013 |
| IC information ratio, annualised | 0.54 |
| IC t-stat (Newey-West, 10 lags) | 1.59 |
| years with positive IC | 70% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0013 / 1.59 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.75 |
| best-net smoothing half-life (sessions) | 10 |
| Sharpe, gross, best-net half-life | 0.29 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.23 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.29 |
| Sharpe, net, traded one session later | -0.23 |
| Sharpe, net of the cost model ($100M) | -0.77 |
| annual return, net of 5 bps | -0.31% |
| daily turnover | 3.6% |
| cost-model cost a year | 1.17% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.16% / 0.24% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.69.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.29 | 0.26 |
| best-gross half-life | 5 | 10 |
| Sharpe, gross, unsmoothed | 0.24 | 0.14 |
| residual Sharpe after momentum and reversal | 0.22 | 0.27 |
| Sharpe, gross, returns clipped at ±30% | 0.31 | 0.30 |
| rank IC x 100 | 0.13 | 0.18 |
| IC t-stat | 1.59 | 1.89 |
| P&L t-stat, gross, unsmoothed | 0.75 | 0.43 |
| Sharpe, gross, best-net half-life | 0.29 | 0.18 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.23 | -0.17 |
| best-net half-life | 10 | 60 |
| style R² | 0.04 | 0.20 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=5) | 0.29 | **0.22** | 0.04 | 0.01 | 0.02 |
| unsmoothed (h0) | 0.24 | 0.14 | 0.04 | 0.02 | 0.02 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.09 | 0.08 | 0.01 | -0.03 | -0.01 | -0.06 | 0.05 | -0.02 | 0.05 | 0.07 | -0.08 | -0.01 | -0.03 | 0.05 | 0.05 | 0.04 | -0.35 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.80 | 0.24 | -1.05% | 1.11% | 8.8% |
| 2 | -0.41 | 0.27 | -0.55% | 0.66% | 5.2% |
| 5 | -0.29 | 0.29 | -0.39% | 0.53% | 4.2% |
| 10 | -0.23 | 0.29 | -0.31% | 0.45% | 3.6% |
| 20 | -0.24 | 0.23 | -0.33% | 0.40% | 3.2% |
| 40 | -0.28 | 0.16 | -0.39% | 0.36% | 2.8% |
| 60 | -0.25 | 0.16 | -0.35% | 0.34% | 2.7% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.13 | 0.15 | 0.14 | 0.14 | 0.14 | 0.15 | 0.16 | 0.17 | 0.18 | 0.19 | 0.19 | 0.20 | 0.20 | 0.21 | 0.21 | 0.21 | 0.22 | 0.21 | 0.22 | 0.22 |

## By year

Sharpe gross / net at the best-gross half-life (h=5), unsmoothed (h0) and at the best-net half-life (h=10).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.02 | -0.07 | -0.92 | -0.16 | -1.66 | 0.06 | -0.70 |
| 2013 | 0.02 | -0.98 | -1.73 | -0.77 | -2.17 | -0.92 | -1.58 |
| 2014 | 0.10 | 0.04 | -0.57 | -0.38 | -1.45 | 0.18 | -0.40 |
| 2015 | 0.49 | 0.54 | 0.01 | 0.47 | -0.44 | 0.65 | 0.17 |
| 2016 | -0.22 | -0.58 | -1.24 | -0.48 | -1.67 | -0.59 | -1.18 |
| 2017 | 0.06 | 1.31 | 0.66 | 0.88 | -0.27 | 1.42 | 0.85 |
| 2018 | 0.03 | -0.40 | -1.02 | -0.35 | -1.47 | -0.37 | -0.94 |
| 2019 | 0.21 | 0.42 | -0.21 | 0.07 | -1.10 | 0.38 | -0.17 |
| 2020 | -0.06 | -0.24 | -0.68 | -0.00 | -0.72 | -0.30 | -0.71 |
| 2021 | 0.67 | 2.26 | 1.77 | 2.32 | 1.44 | 1.91 | 1.48 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=5), gross Sharpe 0.29

- Top 1% of name-days: 191% of the gross P&L (13% of the absolute contributions); top 10 names: 3%.
- Returns clipped at ±30%: gross Sharpe 0.31 (return a year 0.39% against 0.39%).
- Against the market: long side 0.15% a year (Sharpe 0.16), short side 0.25% (Sharpe 0.25; positive = its names lagged the market); long share 37%. Raw: long 8.01%, short -7.62%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 106% | 0.41% | 0.48 | 0.35 |
| mid | -9% | -0.04% | -0.05 | 0.33 |
| high | 3% | 0.01% | 0.01 | 0.32 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| PBYI@2012-10-19 | PBYI | 0.051% | 13.2% | 1951 |
| TSLA@2010-06-29 | TSLA | -0.041% | -10.6% | 2517 |
| OSTK@2004-01-02 | OSTK | 0.032% | 8.2% | 2181 |
| HTI@2004-11-01 | HALO | 0.031% | 8.0% | 2517 |
| BCEI@2011-12-15 |  | -0.031% | -7.9% | 1586 |
| WFR@2004-01-02 | SUNE | -0.030% | -7.8% | 671 |
| SGY@2004-01-02 | SGY | -0.028% | -7.2% | 1027 |
| CDIS@2004-01-02 | HLX | -0.027% | -6.9% | 1968 |
| SRNE@2013-10-25 | SRNE | 0.027% | 6.9% | 885 |
| SM@2004-01-02 | SM | 0.027% | 6.9% | 2307 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2018-05-31 | SNTA@2007-02-06 | MDGL | -0.00173 | 145.0% | -0.2509% | -6.5% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00082 | 295.4% | 0.2419% | 6.2% |  |
| 2012-01-09 | INHX@2004-06-04 | INHX | -0.00153 | 140.1% | -0.2144% | -5.5% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | 0.00128 | 146.0% | 0.1870% | 4.8% |  |
| 2013-09-25 | MAKO@2008-02-14 | MAKO | -0.00181 | 82.2% | -0.1488% | -3.8% |  |
| 2021-07-26 | DNJR@2018-03-20 | BTBT | 0.00125 | 109.7% | 0.1376% | 3.6% |  |
| 2018-09-18 | VKTX@2015-04-29 | VKTX | -0.00156 | 87.3% | -0.1358% | -3.5% |  |
| 2020-03-19 | GES@2004-01-02 | GES | 0.00107 | 124.5% | 0.1336% | 3.4% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00068 | 193.5% | -0.1314% | -3.4% |  |
| 2019-06-06 | LJPC@2004-01-02 | LJPC | 0.00141 | 92.5% | 0.1306% | 3.4% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.24

- Top 1% of name-days: 242% of the gross P&L (13% of the absolute contributions); top 10 names: -12%.
- Returns clipped at ±30%: gross Sharpe 0.28 (return a year 0.35% against 0.32%).
- Against the market: long side 0.00% a year (Sharpe 0.00), short side 0.32% (Sharpe 0.31; positive = its names lagged the market); long share 1%. Raw: long 7.87%, short -7.56%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 141% | 0.44% | 0.52 | 0.35 |
| mid | -39% | -0.12% | -0.16 | 0.33 |
| high | -1% | -0.00% | -0.01 | 0.32 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| PBYI@2012-10-19 | PBYI | 0.052% | 16.5% | 1951 |
| TSLA@2010-06-29 | TSLA | -0.043% | -13.7% | 2517 |
| HTI@2004-11-01 | HALO | 0.033% | 10.4% | 2517 |
| WFR@2004-01-02 | SUNE | -0.031% | -9.9% | 671 |
| OSTK@2004-01-02 | OSTK | 0.031% | 9.8% | 2181 |
| CDIS@2004-01-02 | HLX | -0.030% | -9.6% | 1968 |
| SRNE@2013-10-25 | SRNE | 0.029% | 9.3% | 885 |
| ENPH@2012-03-30 | ENPH | -0.028% | -9.0% | 989 |
| BCEI@2011-12-15 |  | -0.026% | -8.2% | 1576 |
| SGY@2004-01-02 | SGY | -0.025% | -7.9% | 1027 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00081 | 295.4% | 0.2403% | 7.6% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | -0.00154 | 145.0% | -0.2235% | -7.1% |  |
| 2012-01-09 | INHX@2004-06-04 | INHX | -0.00150 | 140.1% | -0.2097% | -6.6% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00105 | 193.5% | -0.2040% | -6.5% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | 0.00125 | 146.0% | 0.1832% | 5.8% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | 0.00093 | 172.2% | 0.1608% | 5.1% |  |
| 2013-09-25 | MAKO@2008-02-14 | MAKO | -0.00191 | 82.2% | -0.1566% | -5.0% |  |
| 2020-03-19 | GES@2004-01-02 | GES | 0.00114 | 124.5% | 0.1419% | 4.5% |  |
| 2021-07-26 | DNJR@2018-03-20 | BTBT | 0.00124 | 109.7% | 0.1360% | 4.3% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00079 | 171.6% | 0.1353% | 4.3% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.19 | -0.07 | 0.26 |

## Trials

Trials in this window, every evaluation counted: **27,246**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
