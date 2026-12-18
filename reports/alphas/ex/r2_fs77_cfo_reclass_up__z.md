# r2_fs77_cfo_reclass_up__z

The main score with a winsorised z transform.

Family FU-S, catalogue idea FS77; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=40)** | **0.66** |
| Sharpe, gross, unsmoothed | 0.57 |
| Sharpe, gross, after momentum and reversal (h=40 / h0) | 0.71 / 0.57 |
| Sharpe, gross, returns clipped at ±30% (h=40 / h0) | 0.62 / 0.54 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 65% / 43% / 61% |
| rank IC (1 session ahead), mean | -0.0016 |
| IC information ratio, annualised | -0.28 |
| IC t-stat (Newey-West, 10 lags) | -0.90 |
| years with positive IC | 30% |
| share of names scored exactly 0 (sparse above 50%) | 97% |
| event IC (scored names only), mean / t-stat | 0.0004 / 0.12 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.82 |
| best-net smoothing half-life (sessions) | 40 |
| Sharpe, gross, best-net half-life | 0.66 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.47 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.47 |
| Sharpe, net, traded one session later | 0.43 |
| Sharpe, net of the cost model ($100M) | 0.20 |
| annual return, net of 5 bps | 1.33% |
| daily turnover | 2.5% |
| cost-model cost a year | 1.09% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.80% / 1.11% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 88% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.91.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.66 | 0.73 |
| best-gross half-life | 40 | 10 |
| Sharpe, gross, unsmoothed | 0.57 | 0.68 |
| residual Sharpe after momentum and reversal | 0.71 | 0.75 |
| Sharpe, gross, returns clipped at ±30% | 0.62 | 0.71 |
| rank IC x 100 | -0.16 | 0.10 |
| IC t-stat | -0.90 | 0.71 |
| P&L t-stat, gross, unsmoothed | 1.82 | 2.13 |
| Sharpe, gross, best-net half-life | 0.66 | 0.73 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.47 | 0.57 |
| best-net half-life | 40 | 10 |
| style R² | 0.02 | 0.04 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=40) | 0.66 | **0.71** | -0.05 | -0.01 | 0.01 |
| unsmoothed (h0) | 0.57 | 0.57 | -0.05 | 0.02 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.00 | 0.01 | -0.01 | -0.03 | 0.02 | -0.00 | -0.07 | 0.04 | -0.02 | 0.02 | 0.08 | 0.03 | 0.07 | -0.01 | -0.07 | 0.02 | 0.48 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.34 | 0.57 | 0.98% | 0.44% | 3.5% |
| 2 | 0.39 | 0.60 | 1.14% | 0.37% | 3.0% |
| 5 | 0.44 | 0.64 | 1.29% | 0.35% | 2.8% |
| 10 | 0.46 | 0.65 | 1.33% | 0.34% | 2.7% |
| 20 | 0.46 | 0.66 | 1.34% | 0.33% | 2.6% |
| 40 | 0.47 | 0.66 | 1.33% | 0.32% | 2.5% |
| 60 | 0.39 | 0.59 | 1.08% | 0.32% | 2.5% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.16 | -0.15 | -0.14 | -0.14 | -0.14 | -0.14 | -0.15 | -0.15 | -0.15 | -0.13 | -0.12 | -0.11 | -0.15 | -0.12 | -0.13 | -0.16 | -0.17 | -0.19 | -0.16 | -0.16 |

## By year

Sharpe gross / net at the best-gross half-life (h=40), unsmoothed (h0) and at the best-net half-life (h=40).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.28 | -1.21 | -1.44 | -0.69 | -0.98 | -1.21 | -1.44 |
| 2013 | -0.27 | 3.10 | 2.87 | 3.07 | 2.79 | 3.10 | 2.87 |
| 2014 | -0.33 | 1.54 | 1.30 | 1.32 | 1.02 | 1.54 | 1.30 |
| 2015 | -0.22 | 0.47 | 0.26 | 0.34 | 0.10 | 0.47 | 0.26 |
| 2016 | 0.30 | 0.98 | 0.76 | 1.24 | 0.98 | 0.98 | 0.76 |
| 2017 | 1.28 | 0.97 | 0.70 | 0.23 | -0.12 | 0.97 | 0.70 |
| 2018 | 0.75 | -1.23 | -1.48 | -0.97 | -1.26 | -1.23 | -1.48 |
| 2019 | -0.98 | 0.82 | 0.65 | 0.27 | 0.10 | 0.82 | 0.65 |
| 2020 | -0.81 | -0.14 | -0.30 | -0.36 | -0.55 | -0.14 | -0.30 |
| 2021 | -1.16 | 1.86 | 1.68 | 1.58 | 1.39 | 1.86 | 1.68 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=40), gross Sharpe 0.66

- Top 1% of name-days: 65% of the gross P&L (43% of the absolute contributions); top 10 names: 61%.
- Returns clipped at ±30%: gross Sharpe 0.62 (return a year 1.72% against 1.89%).
- Against the market: long side 0.80% a year (Sharpe 0.41), short side 1.11% (Sharpe 0.43; positive = its names lagged the market); long share 42%. Raw: long 8.68%, short -6.79%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 65% | 1.23% | 0.62 | 0.31 |
| mid | 31% | 0.58% | 0.29 | 0.32 |
| high | 4% | 0.08% | 0.04 | 0.35 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| UNT@2004-01-02 | UNT | 0.515% | 27.2% | 1877 |
| RUN@2015-08-05 | RUN | -0.389% | -20.5% | 1248 |
| DVN@2004-01-02 | DVN | 0.319% | 16.9% | 2465 |
| AMD@2004-01-02 | AMD | 0.308% | 16.3% | 1480 |
| BCEI@2011-12-15 |  | 0.286% | 15.1% | 1349 |
| PZZA@2004-01-02 | PZZA | -0.260% | -13.7% | 2465 |
| AAOI@2013-09-26 | AAOI | -0.206% | -10.9% | 1501 |
| LC@2014-12-11 | LC | 0.201% | 10.6% | 819 |
| MUR@2004-01-02 | MUR | 0.197% | 10.4% | 2465 |
| CATS@2017-04-26 | OTRK | 0.189% | 10.0% | 315 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-07-29 | ASF@2004-01-02 | NSP | -0.03938 | -24.7% | 0.9732% | 5.2% |  |
| 2019-11-04 | ASF@2004-01-02 | NSP | -0.02830 | -33.7% | 0.9539% | 5.0% |  |
| 2020-03-19 | PZZA@2004-01-02 | PZZA | -0.02413 | 38.8% | -0.9355% | -5.0% |  |
| 2020-05-11 | REPH@2014-03-07 | REPH | -0.02334 | -39.7% | 0.9260% | 4.9% |  |
| 2021-07-29 | LC@2014-12-11 | LC | 0.01819 | 47.8% | 0.8698% | 4.6% |  |
| 2019-08-13 | UNT@2004-01-02 | UNT | -0.03621 | -23.2% | 0.8412% | 4.5% |  |
| 2020-03-18 | ASF@2004-01-02 | NSP | -0.02604 | -31.0% | 0.8080% | 4.3% |  |
| 2019-08-05 | UNT@2004-01-02 | UNT | -0.03873 | -19.4% | 0.7533% | 4.0% |  |
| 2021-02-22 | EBIX@2004-01-02 | EBIX | 0.01887 | -39.9% | -0.7528% | -4.0% |  |
| 2012-05-03 | GMCR@2004-01-02 | GMCR | -0.01458 | -47.8% | 0.6963% | 3.7% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.57

- Top 1% of name-days: 46% of the gross P&L (45% of the absolute contributions); top 10 names: 66%.
- Returns clipped at ±30%: gross Sharpe 0.54 (return a year 1.54% against 1.66%).
- Against the market: long side 0.39% a year (Sharpe 0.19), short side 1.29% (Sharpe 0.49; positive = its names lagged the market); long share 23%. Raw: long 7.80%, short -6.14%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 87% | 1.45% | 0.71 | 0.30 |
| mid | 24% | 0.39% | 0.20 | 0.30 |
| high | -11% | -0.18% | -0.11 | 0.34 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| UNT@2004-01-02 | UNT | 0.444% | 26.8% | 1797 |
| RUN@2015-08-05 | RUN | -0.380% | -22.9% | 1168 |
| PZZA@2004-01-02 | PZZA | -0.319% | -19.2% | 2385 |
| LC@2014-12-11 | LC | 0.286% | 17.2% | 819 |
| AMD@2004-01-02 | AMD | 0.284% | 17.1% | 1400 |
| CATS@2017-04-26 | OTRK | 0.261% | 15.7% | 315 |
| TSLA@2010-06-29 | TSLA | 0.235% | 14.2% | 2346 |
| PETD@2004-01-02 | PDCE | 0.234% | 14.1% | 2343 |
| BCEI@2011-12-15 |  | 0.217% | 13.1% | 1349 |
| TTD@2016-09-21 | TTD | -0.174% | -10.5% | 938 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-05-11 | REPH@2014-03-07 | REPH | -0.02493 | -39.7% | 0.9889% | 6.0% |  |
| 2019-07-29 | ASF@2004-01-02 | NSP | -0.03834 | -24.7% | 0.9475% | 5.7% |  |
| 2021-08-19 | CATS@2017-04-26 | OTRK | -0.02116 | -44.5% | 0.9418% | 5.7% |  |
| 2021-07-29 | LC@2014-12-11 | LC | 0.01846 | 47.8% | 0.8825% | 5.3% |  |
| 2020-03-09 | MUR@2004-01-02 | MUR | 0.01977 | -42.5% | -0.8402% | -5.1% |  |
| 2019-11-04 | ASF@2004-01-02 | NSP | -0.02393 | -33.7% | 0.8065% | 4.9% |  |
| 2021-02-22 | EBIX@2004-01-02 | EBIX | 0.01914 | -39.9% | -0.7634% | -4.6% |  |
| 2020-03-19 | PZZA@2004-01-02 | PZZA | -0.01953 | 38.8% | -0.7572% | -4.6% |  |
| 2020-11-09 | EBIX@2004-01-02 | EBIX | 0.01985 | 35.8% | 0.7104% | 4.3% |  |
| 2012-05-03 | GMCR@2004-01-02 | GMCR | -0.01394 | -47.8% | 0.6659% | 4.0% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.04 | -0.25 | -0.05 |

## Trials

Trials in this window, every evaluation counted: **32,552**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
