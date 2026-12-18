# r2_lc59_flow_twin_rev__w3_1530

As w3, plus today's close(t-1)->15:30 residual move for the stock and its twins.

Family LC, catalogue idea LC59; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **1.28** |
| Sharpe, gross, unsmoothed | 1.28 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 1.03 / 1.03 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 1.36 / 1.36 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 35% / 12% / 0% |
| rank IC (1 session ahead), mean | 0.0039 |
| IC information ratio, annualised | 1.24 |
| IC t-stat (Newey-West, 10 lags) | 2.94 |
| years with positive IC | 80% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0039 / 2.94 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 3.30 |
| best-net smoothing half-life (sessions) | 20 |
| Sharpe, gross, best-net half-life | 0.95 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.22 |
| Sharpe, net of 5 bps/side, best-gross half-life | -1.79 |
| Sharpe, net, traded one session later | 0.00 |
| Sharpe, net of the cost model ($100M) | -0.80 |
| annual return, net of 5 bps | 0.66% |
| daily turnover | 15.1% |
| cost-model cost a year | 4.92% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.54% / 1.28% |
| beta to the equal-weighted market | 0.05 |
| universe coverage | 86% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.96.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.28 | 1.06 |
| best-gross half-life | 0 | 2 |
| Sharpe, gross, unsmoothed | 1.28 | 1.04 |
| residual Sharpe after momentum and reversal | 1.03 | 0.90 |
| Sharpe, gross, returns clipped at ±30% | 1.36 | 1.11 |
| rank IC x 100 | 0.39 | 0.38 |
| IC t-stat | 2.94 | 2.70 |
| P&L t-stat, gross, unsmoothed | 3.30 | 2.87 |
| Sharpe, gross, best-net half-life | 0.95 | 0.84 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.22 | 0.25 |
| best-net half-life | 20 | 20 |
| style R² | 0.60 | 0.65 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 1.28 | **1.03** | 0.01 | 0.56 | 0.54 |
| unsmoothed (h0) | 1.28 | 1.03 | 0.01 | 0.56 | 0.54 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.35 | 0.36 | -0.02 | -0.09 | 0.07 | 0.25 | -0.39 | -0.55 | -0.04 | -0.35 | 0.18 | 0.27 | 0.17 | 0.20 | -0.05 | 0.60 | -0.66 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.79 | 1.28 | -5.07% | 8.46% | 67.2% |
| 2 | -0.45 | 1.21 | -1.38% | 4.82% | 38.3% |
| 5 | -0.01 | 1.20 | -0.02% | 3.43% | 27.2% |
| 10 | 0.20 | 1.15 | 0.59% | 2.57% | 20.4% |
| 20 | 0.22 | 0.95 | 0.66% | 1.90% | 15.1% |
| 40 | 0.10 | 0.64 | 0.29% | 1.43% | 11.4% |
| 60 | 0.02 | 0.48 | 0.07% | 1.23% | 9.8% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.39 | 0.01 | -0.08 | -0.02 | -0.01 | 0.02 | 0.07 | -0.03 | 0.01 | 0.06 | 0.06 | 0.07 | -0.01 | -0.02 | 0.00 | -0.02 | -0.06 | -0.08 | -0.19 | -0.23 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=20).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.52 | 2.77 | -3.23 | 2.77 | -3.23 | 2.97 | 1.91 |
| 2013 | 0.37 | 1.51 | -5.34 | 1.51 | -5.34 | 1.11 | -0.17 |
| 2014 | 0.18 | 1.33 | -4.06 | 1.33 | -4.06 | 0.49 | -0.65 |
| 2015 | 0.47 | 1.77 | -3.93 | 1.77 | -3.93 | -0.75 | -1.77 |
| 2016 | 0.39 | 2.19 | -2.71 | 2.19 | -2.71 | 1.52 | 0.50 |
| 2017 | 0.81 | 2.46 | -4.36 | 2.46 | -4.36 | 0.13 | -1.05 |
| 2018 | 0.62 | 2.78 | -2.52 | 2.78 | -2.52 | 0.17 | -0.77 |
| 2019 | -0.12 | -0.60 | -5.71 | -0.60 | -5.71 | 0.91 | -0.05 |
| 2020 | 0.68 | 1.69 | 0.44 | 1.69 | 0.44 | 1.46 | 1.13 |
| 2021 | -0.03 | 0.90 | -1.77 | 0.90 | -1.77 | 1.60 | 0.91 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 1.28

- Top 1% of name-days: 35% of the gross P&L (12% of the absolute contributions); top 10 names: 0%.
- Returns clipped at ±30%: gross Sharpe 1.36 (return a year 3.69% against 3.64%).
- Against the market: long side 1.87% a year (Sharpe 1.16), short side 1.77% (Sharpe 1.19; positive = its names lagged the market); long share 51%. Raw: long 9.75%, short -6.11%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 44% | 1.62% | 1.42 | 0.33 |
| mid | 38% | 1.37% | 1.12 | 0.34 |
| high | 18% | 0.65% | 0.60 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| PBYI@2012-10-19 | PBYI | 0.035% | 1.0% | 1176 |
| W@2014-10-02 | W | -0.028% | -0.8% | 1494 |
| SABR@2014-04-17 | SABR | 0.028% | 0.8% | 1620 |
| CWEI@2004-01-02 | CWEI | -0.027% | -0.8% | 1082 |
| HOLI@2008-08-01 | HOLI | 0.027% | 0.7% | 2390 |
| CVM@2004-01-02 | CVM | 0.026% | 0.7% | 469 |
| MRNA@2018-12-07 | MRNA | -0.026% | -0.7% | 444 |
| UNFI@2004-01-02 | UNFI | -0.025% | -0.7% | 2517 |
| RAD@2004-01-02 | RAD | -0.025% | -0.7% | 1439 |
| TIVO@2004-01-02 |  | 0.025% | 0.7% | 2116 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00088 | 295.4% | 0.2596% | 0.7% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00106 | 145.0% | 0.1535% | 0.4% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | -0.00114 | 130.0% | -0.1478% | -0.4% |  |
| 2021-11-29 | KRYS@2017-09-20 | KRYS | 0.00120 | 121.7% | 0.1466% | 0.4% |  |
| 2013-07-15 | LEAP@2005-06-29 | LEAP | -0.00114 | 112.4% | -0.1277% | -0.4% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.00093 | 130.4% | 0.1215% | 0.3% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00050 | 230.9% | -0.1144% | -0.3% |  |
| 2021-10-08 | CCXI@2012-02-08 | CCXI | -0.00118 | 96.0% | -0.1134% | -0.3% |  |
| 2021-07-26 | DNJR@2018-03-20 | BTBT | 0.00101 | 109.7% | 0.1113% | 0.3% |  |
| 2014-01-07 | NBIX@2004-01-02 | NBIX | -0.00123 | 89.7% | -0.1104% | -0.3% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.42 | 0.39 | 0.34 |

## Trials

Trials in this window, every evaluation counted: **8,822**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
