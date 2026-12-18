# r2_fs42_bb_price_anchor__above10

Leg: 1 where the close of t-1 is 0-10% above the anchor, 0 for other anchor names.

Family FU-S, catalogue idea FS42; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=2)** | **0.58** |
| Sharpe, gross, unsmoothed | 0.49 |
| Sharpe, gross, after momentum and reversal (h=2 / h0) | 0.83 / 0.70 |
| Sharpe, gross, returns clipped at ±30% (h=2 / h0) | 0.57 / 0.49 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 94% / 14% / 35% |
| rank IC (1 session ahead), mean | 0.0012 |
| IC information ratio, annualised | 0.26 |
| IC t-stat (Newey-West, 10 lags) | 0.80 |
| years with positive IC | 40% |
| share of names scored exactly 0 (sparse above 50%) | 74% |
| event IC (scored names only), mean / t-stat | -0.0042 / -1.18 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.57 |
| best-net smoothing half-life (sessions) | 5 |
| Sharpe, gross, best-net half-life | 0.55 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.15 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.36 |
| Sharpe, net, traded one session later | -0.17 |
| Sharpe, net of the cost model ($100M) | -1.21 |
| annual return, net of 5 bps | -0.37% |
| daily turnover | 11.2% |
| cost-model cost a year | 3.94% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 2.00% / -0.72% |
| beta to the equal-weighted market | -0.02 |
| universe coverage | 12% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.85.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.58 | 0.34 |
| best-gross half-life | 2 | 5 |
| Sharpe, gross, unsmoothed | 0.49 | 0.26 |
| residual Sharpe after momentum and reversal | 0.83 | 0.57 |
| Sharpe, gross, returns clipped at ±30% | 0.57 | 0.36 |
| rank IC x 100 | 0.12 | 0.25 |
| IC t-stat | 0.80 | 1.74 |
| P&L t-stat, gross, unsmoothed | 1.57 | 0.86 |
| Sharpe, gross, best-net half-life | 0.55 | 0.34 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.15 | -0.18 |
| best-net half-life | 5 | 5 |
| style R² | 0.09 | 0.28 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=2) | 0.58 | **0.83** | -0.04 | -0.17 | 0.07 |
| unsmoothed (h0) | 0.49 | 0.70 | -0.03 | -0.16 | 0.05 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.14 | -0.11 | -0.01 | 0.05 | -0.02 | -0.04 | -0.08 | 0.24 | -0.02 | -0.04 | 0.04 | -0.04 | -0.07 | -0.04 | 0.01 | 0.09 | 0.25 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.24 | 0.49 | -3.36% | 4.44% | 35.2% |
| 2 | -0.36 | 0.58 | -0.90% | 2.09% | 16.6% |
| 5 | -0.15 | 0.55 | -0.37% | 1.41% | 11.2% |
| 10 | -0.26 | 0.33 | -0.57% | 1.05% | 8.3% |
| 20 | -0.54 | 0.01 | -1.08% | 0.86% | 6.8% |
| 40 | -0.66 | -0.20 | -1.28% | 0.65% | 5.1% |
| 60 | -0.63 | -0.18 | -1.19% | 0.60% | 4.7% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.12 | 0.14 | 0.09 | 0.03 | -0.05 | 0.07 | -0.00 | 0.03 | 0.07 | 0.06 | 0.08 | 0.12 | 0.17 | 0.12 | 0.14 | 0.14 | 0.18 | 0.18 | 0.11 | 0.05 |

## By year

Sharpe gross / net at the best-gross half-life (h=2), unsmoothed (h0) and at the best-net half-life (h=5).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.34 | 0.51 | -0.67 | 0.86 | -1.26 | 0.35 | -0.53 |
| 2013 | -0.10 | 0.38 | -0.91 | 0.87 | -1.46 | -0.07 | -1.05 |
| 2014 | -0.47 | -0.28 | -1.69 | -0.28 | -2.73 | -0.27 | -1.33 |
| 2015 | 0.64 | 1.43 | 0.33 | 0.50 | -1.74 | 1.59 | 0.82 |
| 2016 | -0.04 | -0.57 | -1.79 | -1.17 | -3.59 | -0.15 | -1.06 |
| 2017 | -0.55 | -0.33 | -1.44 | -1.35 | -3.47 | -0.07 | -0.88 |
| 2018 | 1.45 | 2.88 | 1.83 | 3.18 | 1.04 | 2.25 | 1.53 |
| 2019 | -0.05 | -0.13 | -1.39 | 0.69 | -1.67 | -0.25 | -1.16 |
| 2020 | -0.24 | 0.76 | 0.17 | 0.35 | -0.82 | 0.98 | 0.53 |
| 2021 | 0.22 | 0.71 | -0.13 | 1.31 | -0.42 | 0.32 | -0.28 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=2), gross Sharpe 0.58

- Top 1% of name-days: 94% of the gross P&L (14% of the absolute contributions); top 10 names: 35%.
- Returns clipped at ±30%: gross Sharpe 0.57 (return a year 1.42% against 1.44%).
- Against the market: long side 1.97% a year (Sharpe 0.57), short side -0.53% (Sharpe -0.20; positive = its names lagged the market); long share 137%. Raw: long 9.86%, short -8.41%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 46% | 0.66% | 0.51 | 0.21 |
| mid | 19% | 0.27% | 0.19 | 0.30 |
| high | 36% | 0.52% | 0.27 | 0.49 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ALXN@2004-01-02 | ALXN | 0.206% | 14.3% | 1243 |
| LH@2004-01-02 | LH | -0.122% | -8.4% | 1110 |
| AVGO@2009-08-06 | AVGO | 0.117% | 8.1% | 755 |
| CSCO@2004-01-02 | CSCO | 0.109% | 7.6% | 2120 |
| TECD@2004-01-02 | TECD | 0.109% | 7.5% | 736 |
| MET@2004-01-02 | MET | -0.108% | -7.5% | 1489 |
| SNPS@2004-01-02 | SNPS | -0.106% | -7.3% | 1939 |
| IBOC@2004-01-02 | IBOC | 0.104% | 7.2% | 238 |
| SMG@2004-01-02 | SMG | 0.100% | 6.9% | 1101 |
| GY@2004-01-02 | AJRD | 0.100% | 6.9% | 134 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-12-14 | ALXN@2004-01-02 | ALXN | 0.05582 | 29.2% | 1.6301% | 11.3% |  |
| 2020-12-21 | GY@2004-01-02 | AJRD | 0.04694 | 25.5% | 1.1981% | 8.3% |  |
| 2021-01-06 | WFSL@2004-01-02 | WAFD | 0.06022 | 9.5% | 0.5696% | 4.0% |  |
| 2020-03-20 | JKHY@2004-01-02 | JKHY | 0.05585 | -9.6% | -0.5353% | -3.7% |  |
| 2021-01-27 | DBX@2018-03-23 | DBX | 0.05609 | 9.3% | 0.5205% | 3.6% |  |
| 2020-04-06 | NUAN@2004-01-02 | NUAN | 0.06136 | 8.0% | 0.4936% | 3.4% |  |
| 2020-03-24 | JKHY@2004-01-02 | JKHY | 0.05041 | 9.7% | 0.4908% | 3.4% |  |
| 2020-03-23 | PBCT@2007-05-14 | PBCT | 0.04966 | -9.4% | -0.4668% | -3.2% |  |
| 2020-11-09 | WAL@2005-06-30 | WAL | -0.01891 | 23.6% | -0.4470% | -3.1% |  |
| 2020-03-12 | CEVA@2004-01-02 | CEVA | 0.02585 | -17.1% | -0.4422% | -3.1% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.49

- Top 1% of name-days: 126% of the gross P&L (14% of the absolute contributions); top 10 names: -16%.
- Returns clipped at ±30%: gross Sharpe 0.49 (return a year 1.32% against 1.33%).
- Against the market: long side 1.66% a year (Sharpe 0.45), short side -0.33% (Sharpe -0.12; positive = its names lagged the market); long share 125%. Raw: long 9.55%, short -8.22%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 29% | 0.39% | 0.27 | 0.21 |
| mid | 22% | 0.29% | 0.19 | 0.30 |
| high | 49% | 0.66% | 0.34 | 0.49 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ADBE@2004-01-02 | ADBE | -0.229% | -17.2% | 1839 |
| PBCT@2007-05-14 | PBCT | -0.220% | -16.5% | 110 |
| LH@2004-01-02 | LH | -0.191% | -14.3% | 1073 |
| ALXN@2004-01-02 | ALXN | 0.181% | 13.6% | 1210 |
| FSS@2004-01-02 | FSS | 0.139% | 10.5% | 310 |
| AAPL@2004-01-02 | AAPL | -0.134% | -10.1% | 889 |
| DDS@2004-01-02 | DDS | -0.131% | -9.8% | 1392 |
| RMD@2004-01-02 | RMD | 0.127% | 9.5% | 1166 |
| MASI@2007-08-08 | MASI | 0.125% | 9.4% | 1050 |
| AVGO@2009-08-06 | AVGO | 0.121% | 9.1% | 727 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-12-14 | ALXN@2004-01-02 | ALXN | 0.05055 | 29.2% | 1.4763% | 11.1% |  |
| 2020-12-21 | GY@2004-01-02 | AJRD | 0.05394 | 25.5% | 1.3768% | 10.4% |  |
| 2020-03-16 | GPN@2004-01-02 | GPN | 0.06320 | -19.2% | -1.2115% | -9.1% |  |
| 2020-03-16 | ADBE@2004-01-02 | ADBE | 0.06214 | -14.7% | -0.9162% | -6.9% |  |
| 2020-03-27 | SWKS@2004-01-02 | SWKS | 0.13914 | -6.3% | -0.8786% | -6.6% |  |
| 2020-03-16 | AAPL@2004-01-02 | AAPL | 0.06663 | -12.9% | -0.8572% | -6.4% |  |
| 2020-03-18 | ADBE@2004-01-02 | ADBE | 0.14702 | -5.5% | -0.8110% | -6.1% |  |
| 2020-03-23 | PBCT@2007-05-14 | PBCT | 0.08501 | -9.4% | -0.7990% | -6.0% |  |
| 2020-03-16 | LOGM@2009-07-01 | LOGM | 0.05969 | -12.0% | -0.7135% | -5.4% |  |
| 2020-03-26 | SWKS@2004-01-02 | SWKS | 0.07317 | 8.9% | 0.6534% | 4.9% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.26 | 0.22 | 0.25 |

## Trials

Trials in this window, every evaluation counted: **21,786**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
