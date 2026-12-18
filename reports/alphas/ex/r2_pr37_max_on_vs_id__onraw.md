# r2_pr37_max_on_vs_id__onraw

Minus overnight MAX, not orthogonalised (the catalogue's doubt test).

Family PX-R, catalogue idea PR37; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=5)** | **0.90** |
| Sharpe, gross, unsmoothed | 0.82 |
| Sharpe, gross, after momentum and reversal (h=5 / h0) | 0.99 / 0.80 |
| Sharpe, gross, returns clipped at ±30% (h=5 / h0) | 0.86 / 0.83 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 46% / 12% / 3% |
| rank IC (1 session ahead), mean | 0.0012 |
| IC information ratio, annualised | 0.46 |
| IC t-stat (Newey-West, 10 lags) | 1.49 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0012 / 1.49 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.46 |
| best-net smoothing half-life (sessions) | 10 |
| Sharpe, gross, best-net half-life | 0.87 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.23 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.13 |
| Sharpe, net, traded one session later | 0.23 |
| Sharpe, net of the cost model ($100M) | -0.47 |
| annual return, net of 5 bps | 0.42% |
| daily turnover | 7.0% |
| cost-model cost a year | 2.14% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.79% / 0.81% |
| beta to the equal-weighted market | -0.02 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.81.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.90 | 0.31 |
| best-gross half-life | 5 | 5 |
| Sharpe, gross, unsmoothed | 0.82 | 0.28 |
| residual Sharpe after momentum and reversal | 0.99 | 0.31 |
| Sharpe, gross, returns clipped at ±30% | 0.86 | 0.26 |
| rank IC x 100 | 0.12 | -0.06 |
| IC t-stat | 1.49 | -0.63 |
| P&L t-stat, gross, unsmoothed | 2.46 | 0.91 |
| Sharpe, gross, best-net half-life | 0.87 | 0.29 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.23 | -0.14 |
| best-net half-life | 10 | 10 |
| style R² | 0.21 | 0.21 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=5) | 0.90 | **0.99** | -0.06 | -0.01 | 0.03 |
| unsmoothed (h0) | 0.82 | 0.80 | -0.04 | 0.04 | 0.02 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.22 | -0.15 | -0.09 | 0.10 | -0.04 | 0.13 | -0.23 | 0.08 | 0.06 | -0.16 | -0.04 | -0.06 | -0.01 | -0.05 | 0.05 | 0.21 | 0.48 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.70 | 0.82 | -1.12% | 2.19% | 17.4% |
| 2 | -0.10 | 0.87 | -0.16% | 1.32% | 10.5% |
| 5 | 0.13 | 0.90 | 0.21% | 1.06% | 8.4% |
| 10 | 0.23 | 0.87 | 0.42% | 0.89% | 7.0% |
| 20 | 0.22 | 0.73 | 0.42% | 0.72% | 5.7% |
| 40 | 0.14 | 0.56 | 0.29% | 0.58% | 4.6% |
| 60 | 0.08 | 0.46 | 0.17% | 0.51% | 4.1% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.12 | 0.11 | 0.09 | 0.09 | 0.08 | 0.09 | 0.09 | 0.13 | 0.14 | 0.07 | 0.07 | 0.04 | 0.04 | 0.05 | 0.05 | 0.04 | 0.03 | -0.00 | -0.01 | -0.02 |

## By year

Sharpe gross / net at the best-gross half-life (h=5), unsmoothed (h0) and at the best-net half-life (h=10).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.25 | 0.53 | -0.52 | 0.78 | -1.27 | 0.61 | -0.25 |
| 2013 | 0.13 | 0.95 | -0.20 | 0.77 | -1.50 | 0.72 | -0.22 |
| 2014 | 0.30 | 2.38 | 1.29 | 1.91 | -0.32 | 2.28 | 1.40 |
| 2015 | -0.08 | 0.74 | -0.29 | 0.80 | -1.20 | 0.55 | -0.31 |
| 2016 | -0.10 | 0.29 | -0.54 | 0.61 | -1.13 | 0.24 | -0.45 |
| 2017 | -0.02 | 0.19 | -0.83 | -0.19 | -2.17 | 0.35 | -0.48 |
| 2018 | 0.19 | 2.63 | 1.64 | 2.58 | 0.66 | 2.56 | 1.76 |
| 2019 | -0.13 | 0.64 | -0.32 | -0.62 | -2.47 | 1.31 | 0.50 |
| 2020 | 1.00 | 1.88 | 1.43 | 2.51 | 1.63 | 1.53 | 1.14 |
| 2021 | -0.40 | -0.50 | -1.06 | -1.04 | -2.17 | -0.40 | -0.85 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=5), gross Sharpe 0.90

- Top 1% of name-days: 46% of the gross P&L (12% of the absolute contributions); top 10 names: 3%.
- Returns clipped at ±30%: gross Sharpe 0.86 (return a year 1.43% against 1.52%).
- Against the market: long side 0.74% a year (Sharpe 0.70), short side 0.83% (Sharpe 0.81; positive = its names lagged the market); long share 47%. Raw: long 8.57%, short -7.05%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 15% | 0.23% | 0.25 | 0.34 |
| mid | 51% | 0.78% | 0.86 | 0.34 |
| high | 34% | 0.51% | 0.58 | 0.32 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | -0.060% | -4.0% | 2285 |
| STMP@2004-01-02 |  | 0.047% | 3.1% | 2475 |
| TDSC@2004-01-02 | DDD | -0.043% | -2.8% | 2434 |
| MGNX@2013-10-10 | MGNX | 0.036% | 2.4% | 1742 |
| AERI@2013-10-25 | AERI | 0.035% | 2.3% | 1723 |
| PBYI@2012-10-19 | PBYI | 0.031% | 2.1% | 1951 |
| WFR@2004-01-02 | SUNE | 0.029% | 1.9% | 671 |
| AVII@2004-01-02 | SRPT | 0.029% | 1.9% | 2328 |
| ARVN@2018-09-27 | ARVN | -0.029% | -1.9% | 525 |
| OCN@2004-01-02 | OCN | -0.028% | -1.8% | 1125 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00089 | 295.4% | 0.2622% | 1.7% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | -0.00139 | 172.2% | -0.2386% | -1.6% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00077 | 193.5% | -0.1499% | -1.0% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | 0.00096 | 151.2% | 0.1445% | 0.9% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | -0.00094 | 146.0% | -0.1375% | -0.9% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.00105 | 130.4% | 0.1366% | 0.9% |  |
| 2020-12-14 | ARVN@2018-09-27 | ARVN | -0.00139 | 95.1% | -0.1325% | -0.9% |  |
| 2021-11-29 | KRYS@2017-09-20 | KRYS | -0.00104 | 121.7% | -0.1262% | -0.8% |  |
| 2021-01-27 | GME@2004-01-02 | GME | -0.00088 | 134.8% | -0.1180% | -0.8% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00051 | 230.9% | 0.1175% | 0.8% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.82

- Top 1% of name-days: 27% of the gross P&L (12% of the absolute contributions); top 10 names: -5%.
- Returns clipped at ±30%: gross Sharpe 0.83 (return a year 1.32% against 1.32%).
- Against the market: long side 0.67% a year (Sharpe 0.67), short side 0.68% (Sharpe 0.66; positive = its names lagged the market); long share 49%. Raw: long 8.51%, short -7.19%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 10% | 0.13% | 0.14 | 0.34 |
| mid | 49% | 0.64% | 0.73 | 0.34 |
| high | 41% | 0.54% | 0.64 | 0.32 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | -0.047% | -3.6% | 2285 |
| TDSC@2004-01-02 | DDD | -0.040% | -3.1% | 2434 |
| STMP@2004-01-02 |  | 0.040% | 3.0% | 2469 |
| AERI@2013-10-25 | AERI | 0.032% | 2.4% | 1723 |
| PTCT@2013-06-20 | PTCT | 0.029% | 2.2% | 1826 |
| MGNX@2013-10-10 | MGNX | 0.028% | 2.1% | 1742 |
| ASF@2004-01-02 | NSP | -0.028% | -2.1% | 2517 |
| OSTK@2004-01-02 | OSTK | -0.027% | -2.1% | 2181 |
| OCN@2004-01-02 | OCN | -0.027% | -2.0% | 1125 |
| ARRY@2004-01-02 |  | -0.026% | -2.0% | 1023 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | -0.00138 | 172.2% | -0.2374% | -1.8% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00116 | 193.5% | -0.2253% | -1.7% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00062 | 295.4% | 0.1825% | 1.4% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | -0.00096 | 146.0% | -0.1400% | -1.1% |  |
| 2021-10-08 | CCXI@2012-02-08 | CCXI | -0.00139 | 96.0% | -0.1331% | -1.0% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | -0.00130 | 95.2% | -0.1235% | -0.9% |  |
| 2021-06-08 | IPOC@2020-06-12 | CLOV | -0.00138 | 85.8% | -0.1181% | -0.9% |  |
| 2021-02-24 | GME@2004-01-02 | GME | -0.00107 | 103.9% | -0.1113% | -0.8% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.00084 | 130.4% | 0.1090% | 0.8% |  |
| 2012-01-09 | INHX@2004-06-04 | INHX | 0.00078 | 140.1% | 0.1090% | 0.8% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.13 | 0.09 | 0.09 |

## Trials

Trials in this window, every evaluation counted: **18,132**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
