# r2_fl49_shelf_runup_hazard__shelf252_vol

FL49 shelf filer: -1 for a firm with a non-automatic shelf (S-3, F-3, known by 15:30) known in the last 252 sessions, whether or not it has sold from it since; others 0, sessions with none NaN; risk-equalised sizing (scale vol).

Family FL, catalogue idea FL49; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=5)** | **0.95** |
| Sharpe, gross, unsmoothed | 0.93 |
| Sharpe, gross, after momentum and reversal (h=5 / h0) | 1.05 / 1.00 |
| Sharpe, gross, returns clipped at ±30% (h=5 / h0) | 1.12 / 1.09 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -149% / 30% / -35% |
| rank IC (1 session ahead), mean | -0.0061 |
| IC information ratio, annualised | -0.78 |
| IC t-stat (Newey-West, 10 lags) | -2.51 |
| years with positive IC | 10% |
| share of names scored exactly 0 (sparse above 50%) | 96% |
| event IC (scored names only), mean / t-stat | -0.0199 / -4.73 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.93 |
| best-net smoothing half-life (sessions) | 5 |
| Sharpe, gross, best-net half-life | 0.95 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.69 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.69 |
| Sharpe, net, traded one session later | 0.68 |
| Sharpe, net of the cost model ($100M) | 0.25 |
| annual return, net of 5 bps | 1.90% |
| daily turnover | 3.5% |
| cost-model cost a year | 1.65% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.39% / 2.20% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 91% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.80.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.95 | 0.65 |
| best-gross half-life | 5 | 5 |
| Sharpe, gross, unsmoothed | 0.93 | 0.64 |
| residual Sharpe after momentum and reversal | 1.05 | 0.80 |
| Sharpe, gross, returns clipped at ±30% | 1.12 | 0.79 |
| rank IC x 100 | -0.61 | 0.00 |
| IC t-stat | -2.51 | 0.01 |
| P&L t-stat, gross, unsmoothed | 2.93 | 1.95 |
| Sharpe, gross, best-net half-life | 0.95 | 0.65 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.69 | 0.50 |
| best-net half-life | 5 | 5 |
| style R² | 0.25 | 0.60 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=5) | 0.95 | **1.05** | -0.13 | 0.01 | 0.05 |
| unsmoothed (h0) | 0.93 | 1.00 | -0.12 | 0.03 | 0.04 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.02 | -0.04 | -0.33 | 0.10 | 0.00 | -0.19 | -0.23 | -0.02 | -0.09 | 0.11 | 0.11 | 0.18 | 0.39 | 0.23 | -0.15 | 0.25 | 0.53 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.65 | 0.93 | 1.80% | 0.52% | 4.1% |
| 2 | 0.68 | 0.94 | 1.88% | 0.46% | 3.7% |
| 5 | 0.69 | 0.95 | 1.90% | 0.44% | 3.5% |
| 10 | 0.69 | 0.94 | 1.88% | 0.43% | 3.4% |
| 20 | 0.68 | 0.93 | 1.81% | 0.41% | 3.3% |
| 40 | 0.64 | 0.89 | 1.64% | 0.39% | 3.1% |
| 60 | 0.60 | 0.85 | 1.50% | 0.38% | 3.0% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.61 | -0.60 | -0.61 | -0.61 | -0.61 | -0.60 | -0.58 | -0.58 | -0.56 | -0.57 | -0.58 | -0.57 | -0.59 | -0.58 | -0.57 | -0.57 | -0.56 | -0.58 | -0.59 | -0.59 |

## By year

Sharpe gross / net at the best-gross half-life (h=5), unsmoothed (h0) and at the best-net half-life (h=5).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -1.06 | 0.61 | 0.26 | 0.64 | 0.24 | 0.61 | 0.26 |
| 2013 | -0.12 | 0.36 | 0.00 | 0.49 | 0.10 | 0.36 | 0.00 |
| 2014 | -1.11 | -0.65 | -0.93 | -0.37 | -0.67 | -0.65 | -0.93 |
| 2015 | -0.84 | 2.33 | 2.08 | 2.24 | 1.96 | 2.33 | 2.08 |
| 2016 | 0.13 | 2.36 | 2.07 | 2.10 | 1.79 | 2.36 | 2.07 |
| 2017 | -0.73 | 0.41 | 0.12 | 0.44 | 0.12 | 0.41 | 0.12 |
| 2018 | -0.25 | 0.77 | 0.51 | 0.76 | 0.47 | 0.77 | 0.51 |
| 2019 | -0.29 | 0.89 | 0.67 | 0.86 | 0.62 | 0.89 | 0.67 |
| 2020 | -0.33 | 0.24 | 0.03 | 0.23 | 0.01 | 0.24 | 0.03 |
| 2021 | -1.47 | 2.10 | 1.87 | 1.94 | 1.69 | 2.10 | 1.87 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=5), gross Sharpe 0.95

- Top 1% of name-days: -149% of the gross P&L (30% of the absolute contributions); top 10 names: -35%.
- Returns clipped at ±30%: gross Sharpe 1.12 (return a year 2.86% against 2.59%).
- Against the market: long side 0.39% a year (Sharpe 0.33), short side 2.20% (Sharpe 0.76; positive = its names lagged the market); long share 15%. Raw: long 8.26%, short -5.66%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 53% | 1.38% | 0.51 | 0.48 |
| mid | 53% | 1.38% | 0.71 | 0.28 |
| high | -7% | -0.17% | -0.18 | 0.24 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| CINF@2004-01-02 | CINF | -0.131% | -5.0% | 2517 |
| MGNX@2013-10-10 | MGNX | -0.125% | -4.8% | 1700 |
| MRVL@2004-01-02 | MRVL | -0.122% | -4.7% | 2517 |
| ITCI@2014-01-31 | ITCI | -0.120% | -4.6% | 1553 |
| JPM@2004-01-02 | JPM | -0.113% | -4.4% | 2517 |
| SPB@2010-03-18 | SPB | -0.113% | -4.3% | 2517 |
| CUBI@2013-05-16 | CUBI | -0.104% | -4.0% | 1429 |
| TPGE@2017-06-29 | MGY | 0.089% | 3.4% | 274 |
| NVAX@2004-01-02 | NVAX | -0.088% | -3.4% | 985 |
| LBIO@2015-02-26 | IOVA | -0.085% | -3.3% | 904 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00549 | 230.9% | -1.2686% | -4.9% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00521 | 193.5% | -1.0088% | -3.9% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00288 | 295.4% | -0.8520% | -3.3% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | -0.00383 | 145.0% | -0.5551% | -2.1% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | -0.00276 | 170.8% | -0.4716% | -1.8% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | -0.00300 | 151.2% | -0.4537% | -1.8% |  |
| 2019-03-18 | DERM@2014-10-03 | DERM | -0.00536 | 84.4% | -0.4525% | -1.7% |  |
| 2019-08-13 | DCPH@2017-09-28 | DCPH | -0.00562 | 79.9% | -0.4496% | -1.7% |  |
| 2019-06-06 | LJPC@2004-01-02 | LJPC | -0.00476 | 92.5% | -0.4398% | -1.7% |  |
| 2014-10-06 | CFN@2009-09-01 | CFN | -0.01842 | 22.9% | -0.4221% | -1.6% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.93

- Top 1% of name-days: -155% of the gross P&L (30% of the absolute contributions); top 10 names: -36%.
- Returns clipped at ±30%: gross Sharpe 1.09 (return a year 2.82% against 2.57%).
- Against the market: long side 0.38% a year (Sharpe 0.32), short side 2.18% (Sharpe 0.76; positive = its names lagged the market); long share 15%. Raw: long 8.25%, short -5.67%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 55% | 1.41% | 0.52 | 0.48 |
| mid | 54% | 1.39% | 0.71 | 0.28 |
| high | -9% | -0.23% | -0.23 | 0.24 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| MRVL@2004-01-02 | MRVL | -0.136% | -5.3% | 2517 |
| CINF@2004-01-02 | CINF | -0.136% | -5.3% | 2517 |
| MGNX@2013-10-10 | MGNX | -0.127% | -4.9% | 1700 |
| JPM@2004-01-02 | JPM | -0.112% | -4.4% | 2517 |
| SPB@2010-03-18 | SPB | -0.107% | -4.2% | 2517 |
| CUBI@2013-05-16 | CUBI | -0.106% | -4.1% | 1429 |
| ITCI@2014-01-31 | ITCI | -0.101% | -3.9% | 1553 |
| TPGE@2017-06-29 | MGY | 0.090% | 3.5% | 274 |
| REGI@2012-01-19 | REGI | -0.088% | -3.4% | 2056 |
| NVAX@2004-01-02 | NVAX | -0.088% | -3.4% | 985 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00554 | 230.9% | -1.2796% | -5.0% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00531 | 193.5% | -1.0279% | -4.0% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00293 | 295.4% | -0.8661% | -3.4% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | -0.00396 | 145.0% | -0.5735% | -2.2% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | -0.00279 | 170.8% | -0.4763% | -1.9% |  |
| 2019-08-13 | DCPH@2017-09-28 | DCPH | -0.00566 | 79.9% | -0.4526% | -1.8% |  |
| 2019-03-18 | DERM@2014-10-03 | DERM | -0.00535 | 84.4% | -0.4512% | -1.8% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | -0.00296 | 151.2% | -0.4469% | -1.7% |  |
| 2019-06-06 | LJPC@2004-01-02 | LJPC | -0.00465 | 92.5% | -0.4299% | -1.7% |  |
| 2014-10-06 | CFN@2009-09-01 | CFN | -0.01794 | 22.9% | -0.4112% | -1.6% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.29 | -0.50 | -0.72 |

## Trials

Trials in this window, every evaluation counted: **50,738**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
