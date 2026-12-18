# r2_ow23_forced_vs_chosen_selling__mf_rank

13F implied flows of active filers (10-500 positions): forced sellers (outflow <= -15%, cut >= 60% of positions) vs chosen sales (flow >= -5%, cut <= 40%); mutual-fund advisers, rank transform.

Family OW, catalogue idea OW23; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=5)** | **0.50** |
| Sharpe, gross, unsmoothed | 0.38 |
| Sharpe, gross, after momentum and reversal (h=5 / h0) | 0.51 / 0.39 |
| Sharpe, gross, returns clipped at ±30% (h=5 / h0) | 0.48 / 0.38 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 34% / 12% / -9% |
| rank IC (1 session ahead), mean | 0.0005 |
| IC information ratio, annualised | 0.30 |
| IC t-stat (Newey-West, 10 lags) | 0.91 |
| years with positive IC | 70% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0005 / 0.90 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.17 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.41 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.09 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.19 |
| Sharpe, net, traded one session later | -0.10 |
| Sharpe, net of the cost model ($100M) | -0.46 |
| annual return, net of 5 bps | -0.10% |
| daily turnover | 2.6% |
| cost-model cost a year | 0.76% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.23% / 0.25% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.89.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.50 | 0.45 |
| best-gross half-life | 5 | 5 |
| Sharpe, gross, unsmoothed | 0.38 | 0.37 |
| residual Sharpe after momentum and reversal | 0.51 | 0.45 |
| Sharpe, gross, returns clipped at ±30% | 0.48 | 0.43 |
| rank IC x 100 | 0.05 | -0.03 |
| IC t-stat | 0.91 | -0.43 |
| P&L t-stat, gross, unsmoothed | 1.17 | 1.16 |
| Sharpe, gross, best-net half-life | 0.41 | 0.33 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.09 | -0.09 |
| best-net half-life | 60 | 60 |
| style R² | 0.05 | 0.13 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=5) | 0.50 | **0.51** | -0.01 | -0.00 | 0.00 |
| unsmoothed (h0) | 0.38 | 0.39 | -0.00 | -0.00 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.00 | 0.01 | -0.10 | -0.09 | 0.09 | -0.03 | -0.05 | 0.04 | -0.12 | 0.01 | 0.12 | 0.03 | 0.05 | 0.04 | -0.09 | 0.05 | -0.04 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.57 | 0.38 | -0.62% | 0.79% | 6.3% |
| 2 | -0.31 | 0.46 | -0.34% | 0.60% | 4.8% |
| 5 | -0.19 | 0.50 | -0.21% | 0.52% | 4.1% |
| 10 | -0.16 | 0.48 | -0.17% | 0.46% | 3.6% |
| 20 | -0.16 | 0.42 | -0.18% | 0.40% | 3.2% |
| 40 | -0.15 | 0.38 | -0.17% | 0.35% | 2.8% |
| 60 | -0.09 | 0.41 | -0.10% | 0.33% | 2.6% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.05 | 0.05 | 0.07 | 0.06 | 0.07 | 0.05 | 0.05 | 0.05 | 0.07 | 0.06 | 0.06 | 0.06 | 0.08 | 0.08 | 0.09 | 0.07 | 0.06 | 0.06 | 0.05 | 0.04 |

## By year

Sharpe gross / net at the best-gross half-life (h=5), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.07 | -0.25 | -1.04 | -0.01 | -1.09 | 0.30 | -0.30 |
| 2013 | 0.01 | 1.27 | 0.41 | 0.94 | -0.26 | 0.78 | 0.15 |
| 2014 | 0.14 | 1.41 | 0.56 | 1.48 | 0.36 | 1.27 | 0.71 |
| 2015 | -0.18 | 0.73 | -0.01 | 0.27 | -0.73 | 1.15 | 0.61 |
| 2016 | 0.25 | 0.37 | -0.41 | 0.83 | -0.21 | -0.77 | -1.27 |
| 2017 | 0.30 | 1.06 | 0.28 | 1.01 | -0.04 | 0.94 | 0.32 |
| 2018 | 0.03 | 0.02 | -0.79 | 0.11 | -1.01 | -0.08 | -0.68 |
| 2019 | 0.10 | 1.27 | 0.61 | 1.17 | 0.26 | 1.24 | 0.74 |
| 2020 | -0.21 | -1.45 | -2.06 | -2.07 | -2.88 | -0.63 | -1.06 |
| 2021 | 0.13 | 1.26 | 0.79 | 1.07 | 0.39 | 0.58 | 0.25 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=5), gross Sharpe 0.50

- Top 1% of name-days: 34% of the gross P&L (12% of the absolute contributions); top 10 names: -9%.
- Returns clipped at ±30%: gross Sharpe 0.48 (return a year 0.51% against 0.55%).
- Against the market: long side 0.19% a year (Sharpe 0.26), short side 0.35% (Sharpe 0.43; positive = its names lagged the market); long share 36%. Raw: long 8.06%, short -7.51%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 39% | 0.21% | 0.23 | 0.28 |
| mid | 50% | 0.28% | 0.27 | 0.34 |
| high | 11% | 0.06% | 0.09 | 0.38 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| MU@2004-01-02 | MU | 0.035% | 6.3% | 2517 |
| RNG@2013-09-27 | RNG | 0.035% | 6.3% | 1616 |
| SAVE@2011-05-26 | SAVE | -0.034% | -6.1% | 2412 |
| WLL@2004-01-02 | WLL | 0.030% | 5.4% | 2077 |
| TTD@2016-09-21 | TTD | -0.029% | -5.3% | 1070 |
| SAGE@2014-07-18 | SAGE | -0.029% | -5.3% | 1638 |
| ENDP@2004-01-02 | ENDP | -0.029% | -5.2% | 1948 |
| CCXI@2012-02-08 | CCXI | -0.029% | -5.2% | 483 |
| TWOU@2014-03-28 | TWOU | -0.026% | -4.7% | 1595 |
| CATM@2007-12-11 |  | 0.026% | 4.6% | 2390 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00120 | 230.9% | 0.2770% | 5.0% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | 0.00107 | 193.5% | 0.2075% | 3.8% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00055 | 295.4% | 0.1627% | 2.9% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00091 | 145.0% | 0.1325% | 2.4% |  |
| 2014-01-09 | ICPT@2012-10-11 | ICPT | 0.00043 | 281.1% | 0.1201% | 2.2% |  |
| 2021-10-08 | CCXI@2012-02-08 | CCXI | -0.00122 | 96.0% | -0.1174% | -2.1% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00068 | 171.6% | -0.1167% | -2.1% |  |
| 2013-11-12 | VNDA@2006-04-12 | VNDA | -0.00113 | 95.9% | -0.1085% | -2.0% |  |
| 2018-02-14 | FOSL@2004-01-02 | FOSL | -0.00119 | 87.7% | -0.1046% | -1.9% |  |
| 2020-12-09 | ITEK@2015-02-18 | RCKT | -0.00115 | 83.4% | -0.0961% | -1.7% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.38

- Top 1% of name-days: 55% of the gross P&L (12% of the absolute contributions); top 10 names: -27%.
- Returns clipped at ±30%: gross Sharpe 0.38 (return a year 0.40% against 0.42%).
- Against the market: long side 0.09% a year (Sharpe 0.11), short side 0.32% (Sharpe 0.40; positive = its names lagged the market); long share 21%. Raw: long 7.95%, short -7.54%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 5% | 0.02% | 0.02 | 0.27 |
| mid | 75% | 0.31% | 0.31 | 0.34 |
| high | 20% | 0.08% | 0.12 | 0.39 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| MU@2004-01-02 | MU | 0.036% | 8.7% | 2517 |
| CLVS@2011-11-16 | CLVS | -0.034% | -8.2% | 1913 |
| RNG@2013-09-27 | RNG | 0.033% | 8.0% | 1616 |
| SAVE@2011-05-26 | SAVE | -0.032% | -7.7% | 2412 |
| ENDP@2004-01-02 | ENDP | -0.032% | -7.6% | 1948 |
| CCXI@2012-02-08 | CCXI | -0.028% | -6.8% | 483 |
| TWOU@2014-03-28 | TWOU | -0.027% | -6.5% | 1595 |
| MELI@2007-08-10 | MELI | -0.027% | -6.4% | 2517 |
| TTD@2016-09-21 | TTD | -0.026% | -6.4% | 1070 |
| WLL@2004-01-02 | WLL | 0.026% | 6.3% | 2077 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00116 | 230.9% | 0.2689% | 6.5% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | 0.00107 | 193.5% | 0.2065% | 5.0% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00109 | 171.6% | -0.1876% | -4.5% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00053 | 295.4% | 0.1554% | 3.7% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00102 | 145.0% | 0.1479% | 3.6% |  |
| 2014-01-09 | ICPT@2012-10-11 | ICPT | 0.00042 | 281.1% | 0.1191% | 2.9% |  |
| 2021-10-08 | CCXI@2012-02-08 | CCXI | -0.00122 | 96.0% | -0.1174% | -2.8% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | -0.00076 | 130.4% | -0.0995% | -2.4% |  |
| 2020-12-09 | ITEK@2015-02-18 | RCKT | -0.00117 | 83.4% | -0.0972% | -2.3% |  |
| 2014-10-06 | SOLR@2008-07-24 | GTAT | -0.00102 | -92.8% | 0.0945% | 2.3% | yes |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.04 | 0.01 | 0.10 |

## Trials

Trials in this window, every evaluation counted: **25,370**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
