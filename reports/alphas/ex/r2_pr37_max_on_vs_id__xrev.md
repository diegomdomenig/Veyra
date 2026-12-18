# r2_pr37_max_on_vs_id__xrev

Main score after removing the 5- and 21-session returns (through t-1).

Family PX-R, catalogue idea PR37; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=5)** | **-0.22** |
| Sharpe, gross, unsmoothed | -0.33 |
| Sharpe, gross, after momentum and reversal (h=5 / h0) | -0.46 / -0.65 |
| Sharpe, gross, returns clipped at ±30% (h=5 / h0) | -0.15 / -0.21 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 385% / 12% / 62% |
| rank IC (1 session ahead), mean | 0.0017 |
| IC information ratio, annualised | 0.81 |
| IC t-stat (Newey-West, 10 lags) | 2.47 |
| years with positive IC | 80% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0017 / 2.47 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.98 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | -0.33 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.84 |
| Sharpe, net of 5 bps/side, best-gross half-life | -1.25 |
| Sharpe, net, traded one session later | -0.81 |
| Sharpe, net of the cost model ($100M) | -1.48 |
| annual return, net of 5 bps | -1.53% |
| daily turnover | 5.5% |
| cost-model cost a year | 1.85% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -0.04% / -0.47% |
| beta to the equal-weighted market | -0.02 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.86.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | -0.22 | -0.22 |
| best-gross half-life | 5 | 60 |
| Sharpe, gross, unsmoothed | -0.33 | -0.30 |
| residual Sharpe after momentum and reversal | -0.46 | -0.30 |
| Sharpe, gross, returns clipped at ±30% | -0.15 | -0.27 |
| rank IC x 100 | 0.17 | 0.09 |
| IC t-stat | 2.47 | 1.21 |
| P&L t-stat, gross, unsmoothed | -0.98 | -0.88 |
| Sharpe, gross, best-net half-life | -0.33 | -0.22 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.84 | -0.68 |
| best-net half-life | 60 | 60 |
| style R² | 0.24 | 0.14 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=5) | -0.22 | **-0.46** | 0.09 | 0.06 | 0.10 |
| unsmoothed (h0) | -0.33 | -0.65 | 0.08 | 0.10 | 0.12 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.21 | -0.27 | 0.04 | -0.04 | 0.03 | 0.18 | 0.27 | -0.10 | 0.07 | 0.11 | -0.03 | -0.12 | 0.03 | -0.06 | 0.11 | 0.24 | -1.26 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -2.56 | -0.33 | -3.86% | 3.10% | 24.6% |
| 2 | -1.54 | -0.26 | -2.28% | 1.65% | 13.1% |
| 5 | -1.25 | -0.22 | -1.85% | 1.27% | 10.1% |
| 10 | -1.08 | -0.23 | -1.66% | 1.06% | 8.4% |
| 20 | -0.97 | -0.27 | -1.58% | 0.89% | 7.1% |
| 40 | -0.89 | -0.31 | -1.55% | 0.76% | 6.0% |
| 60 | -0.84 | -0.33 | -1.53% | 0.69% | 5.5% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.17 | 0.16 | 0.16 | 0.18 | 0.21 | 0.17 | 0.15 | 0.13 | 0.12 | 0.09 | 0.10 | 0.06 | 0.07 | 0.07 | 0.08 | 0.08 | 0.06 | 0.08 | 0.07 | 0.07 |

## By year

Sharpe gross / net at the best-gross half-life (h=5), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.22 | 0.08 | -1.46 | -0.25 | -3.38 | -1.06 | -1.72 |
| 2013 | 0.31 | 0.07 | -1.44 | 0.60 | -2.94 | 0.06 | -0.60 |
| 2014 | 0.54 | 1.41 | 0.17 | 1.03 | -1.67 | 0.69 | -0.01 |
| 2015 | 0.18 | 0.72 | -0.48 | -0.16 | -2.79 | 1.28 | 0.70 |
| 2016 | 0.28 | -0.98 | -2.02 | -0.89 | -3.29 | -1.98 | -2.50 |
| 2017 | 0.18 | -2.32 | -3.76 | -1.49 | -4.61 | -1.40 | -2.21 |
| 2018 | -0.43 | -2.34 | -3.47 | -3.22 | -5.90 | -1.93 | -2.54 |
| 2019 | 0.27 | 0.36 | -0.97 | -0.30 | -3.13 | -1.56 | -2.24 |
| 2020 | 0.17 | 0.17 | -0.39 | 0.17 | -1.04 | -0.16 | -0.50 |
| 2021 | -0.05 | -0.07 | -1.03 | 0.14 | -2.03 | 1.30 | 0.92 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=5), gross Sharpe -0.22

- Top 1% of name-days: 385% of the gross P&L (12% of the absolute contributions); top 10 names: 62%.
- Returns clipped at ±30%: gross Sharpe -0.15 (return a year -0.22% against -0.33%).
- Against the market: long side -0.03% a year (Sharpe -0.03), short side -0.27% (Sharpe -0.33; positive = its names lagged the market); long share 10%. Raw: long 7.81%, short -8.14%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -20% | 0.06% | 0.08 | 0.34 |
| mid | -11% | 0.03% | 0.04 | 0.34 |
| high | 130% | -0.43% | -0.48 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| MGNX@2013-10-10 | MGNX | -0.032% | 9.6% | 1742 |
| ZGNX@2010-11-23 | ZGNX | -0.027% | 8.3% | 1574 |
| FOSL@2004-01-02 | FOSL | -0.027% | 8.0% | 2053 |
| HCM@2004-01-02 | WAC | -0.026% | 7.7% | 1110 |
| STRP@2013-08-01 |  | 0.025% | -7.6% | 565 |
| ARCT@2017-11-16 | ARCT | -0.024% | 7.3% | 357 |
| OSTK@2004-01-02 | OSTK | -0.024% | 7.2% | 2181 |
| UNFI@2004-01-02 | UNFI | -0.024% | 7.2% | 2517 |
| ADS@2004-01-02 | ADS | -0.024% | 7.2% | 2517 |
| SHAK@2015-01-30 | SHAK | -0.024% | 7.2% | 1491 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00094 | 230.9% | -0.2182% | 6.6% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | -0.00125 | 170.8% | -0.2141% | 6.5% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | 0.00114 | 151.2% | 0.1728% | -5.2% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | -0.00116 | 146.0% | -0.1693% | 5.1% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | -0.00096 | 172.2% | -0.1651% | 5.0% |  |
| 2012-01-09 | INHX@2004-06-04 | INHX | -0.00116 | 140.1% | -0.1630% | 4.9% |  |
| 2013-11-12 | VNDA@2006-04-12 | VNDA | -0.00138 | 95.9% | -0.1327% | 4.0% |  |
| 2021-07-26 | DNJR@2018-03-20 | BTBT | -0.00118 | 109.7% | -0.1293% | 3.9% |  |
| 2018-02-14 | FOSL@2004-01-02 | FOSL | -0.00147 | 87.7% | -0.1287% | 3.9% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | -0.00097 | 130.0% | -0.1257% | 3.8% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.33

- Top 1% of name-days: 329% of the gross P&L (12% of the absolute contributions); top 10 names: 4%.
- Returns clipped at ±30%: gross Sharpe -0.21 (return a year -0.32% against -0.50%).
- Against the market: long side -0.05% a year (Sharpe -0.06), short side -0.45% (Sharpe -0.52; positive = its names lagged the market); long share 10%. Raw: long 7.82%, short -8.32%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 21% | -0.11% | -0.13 | 0.34 |
| mid | -18% | 0.09% | 0.11 | 0.34 |
| high | 97% | -0.48% | -0.52 | 0.32 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| MGNX@2013-10-10 | MGNX | -0.042% | 8.3% | 1742 |
| OSTK@2004-01-02 | OSTK | -0.031% | 6.2% | 2181 |
| VSTO@2015-02-10 | VSTO | 0.029% | -5.7% | 1491 |
| ARCT@2017-11-16 | ARCT | -0.028% | 5.5% | 357 |
| IPOA@2017-09-29 | SPCE | 0.028% | -5.5% | 545 |
| ZGNX@2010-11-23 | ZGNX | -0.027% | 5.5% | 1574 |
| ACAD@2004-05-27 | ACAD | 0.027% | -5.4% | 2245 |
| GME@2004-01-02 | GME | 0.027% | -5.4% | 2285 |
| SHAK@2015-01-30 | SHAK | -0.026% | 5.2% | 1491 |
| MARA@2014-07-28 | MARA | 0.025% | -5.0% | 251 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00098 | 230.9% | -0.2260% | 4.5% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | -0.00114 | 172.2% | -0.1967% | 3.9% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | -0.00109 | 170.8% | -0.1865% | 3.7% |  |
| 2012-01-09 | INHX@2004-06-04 | INHX | -0.00118 | 140.1% | -0.1651% | 3.3% |  |
| 2019-01-24 | PCG@2004-01-02 | PCG | -0.00205 | 74.6% | -0.1530% | 3.1% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | -0.00103 | 130.4% | -0.1341% | 2.7% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | -0.00092 | 146.0% | -0.1338% | 2.7% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | 0.00085 | 151.2% | 0.1278% | -2.6% |  |
| 2021-01-27 | GME@2004-01-02 | GME | 0.00093 | 134.8% | 0.1257% | -2.5% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | -0.00091 | 130.0% | -0.1180% | 2.4% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.25 | 0.23 | 0.01 |

## Trials

Trials in this window, every evaluation counted: **18,678**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
