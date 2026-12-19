# r2_pa50_share_class_z__1530_m21

__1530 with the mean and sd of the close ratio over 21 sessions.

Family PX-A, catalogue idea PA50; neutralisation: market; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **1.17** |
| Sharpe, gross, unsmoothed | 1.17 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 1.12 / 1.12 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 1.18 / 1.18 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 47% / 10% / 88% |
| rank IC (1 session ahead), mean | n/a |
| IC information ratio, annualised | n/a |
| IC t-stat (Newey-West, 10 lags) | n/a |
| years with positive IC | 0% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0258 / 3.34 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 3.86 |
| best-net smoothing half-life (sessions) | 0 |
| Sharpe, gross, best-net half-life | 1.17 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.41 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.41 |
| Sharpe, net, traded one session later | -0.33 |
| Sharpe, net of the cost model ($100M) | -4.47 |
| annual return, net of 5 bps | 4.09% |
| daily turnover | 59.6% |
| cost-model cost a year | 58.09% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 5.59% / 6.29% |
| beta to the equal-weighted market | 0.03 |
| universe coverage | 0% |

## Two neutralisations

Headline: **market** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: market+style. Correlation of their daily gross P&L: 0.46.

| metric | **market** (headline) | market+style |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.17 | 0.61 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 1.17 | 0.61 |
| residual Sharpe after momentum and reversal | 1.12 | 0.45 |
| Sharpe, gross, returns clipped at ±30% | 1.18 | 0.61 |
| rank IC x 100 | n/a | n/a |
| IC t-stat | n/a | n/a |
| P&L t-stat, gross, unsmoothed | 3.86 | 2.29 |
| Sharpe, gross, best-net half-life | 1.17 | 0.61 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.41 | 0.32 |
| best-net half-life | 0 | 0 |
| style R² | 0.02 | 0.08 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (market): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 1.17 | **1.12** | 0.09 | 0.13 | 0.01 |
| unsmoothed (h0) | 1.17 | 1.12 | 0.09 | 0.13 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.05 | 0.02 | 0.00 | 0.03 | -0.01 | -0.00 | 0.09 | -0.09 | 0.07 | -0.02 | 0.00 | -0.00 | -0.02 | 0.01 | 0.01 | 0.02 | 0.27 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.41 | 1.17 | 4.09% | 7.51% | 59.6% |
| 2 | 0.04 | 0.41 | 0.39% | 3.25% | 25.8% |
| 5 | -0.26 | -0.01 | -2.57% | 2.23% | 17.7% |
| 10 | -0.28 | -0.09 | -2.89% | 1.74% | 13.8% |
| 20 | -0.28 | -0.13 | -3.11% | 1.38% | 11.0% |
| 40 | -0.23 | -0.11 | -2.58% | 1.12% | 8.9% |
| 60 | -0.19 | -0.08 | -2.16% | 0.98% | 7.8% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | nan | nan | nan | nan | nan | nan | nan | nan | nan | nan | nan | nan | nan | nan | nan | nan | nan | nan | nan | nan |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=0).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | nan | 0.39 | -0.66 | 0.39 | -0.66 | 0.39 | -0.66 |
| 2013 | nan | 0.16 | -0.81 | 0.16 | -0.81 | 0.16 | -0.81 |
| 2014 | nan | 0.87 | -0.11 | 0.87 | -0.11 | 0.87 | -0.11 |
| 2015 | nan | 1.85 | 0.97 | 1.85 | 0.97 | 1.85 | 0.97 |
| 2016 | nan | 0.44 | -0.45 | 0.44 | -0.45 | 0.44 | -0.45 |
| 2017 | nan | 1.57 | 0.73 | 1.57 | 0.73 | 1.57 | 0.73 |
| 2018 | nan | 2.36 | 1.69 | 2.36 | 1.69 | 2.36 | 1.69 |
| 2019 | nan | 1.94 | 1.36 | 1.94 | 1.36 | 1.94 | 1.36 |
| 2020 | nan | 1.75 | 1.11 | 1.75 | 1.11 | 1.75 | 1.11 |
| 2021 | nan | -0.16 | -0.76 | -0.16 | -0.76 | -0.16 | -0.76 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 1.17

- Top 1% of name-days: 47% of the gross P&L (10% of the absolute contributions); top 10 names: 88%.
- Returns clipped at ±30%: gross Sharpe 1.18 (return a year 11.86% against 11.86%).
- Against the market: long side 5.59% a year (Sharpe 0.73), short side 6.29% (Sharpe 0.77; positive = its names lagged the market); long share 47%. Raw: long 13.45%, short -1.59%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 10% | 1.13% | 0.26 | 0.07 |
| mid | 10% | 1.24% | 0.25 | 0.23 |
| high | 80% | 9.49% | 1.05 | 0.70 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| Z@2011-07-20 | Z | 3.415% | 28.8% | 1365 |
| BRK.B@2004-01-02 | BRK.B | 1.066% | 9.0% | 2517 |
| DISCA@2005-07-21 | DISCA | 1.029% | 8.7% | 2427 |
| UAA@2016-12-07 | UAA | 0.954% | 8.1% | 1027 |
| NWS.A@2004-11-12 |  | 0.862% | 7.3% | 1566 |
| LBTYK@2005-09-07 | LBTYK | 0.653% | 5.5% | 1824 |
| LEN@2004-01-02 | LEN | 0.650% | 5.5% | 442 |
| NWSA@2013-07-01 | NWSA | 0.607% | 5.1% | 1868 |
| LILAK@2015-07-02 | LILAK | 0.582% | 4.9% | 1221 |
| LGF@2004-01-02 | LGF.A | 0.565% | 4.8% | 1006 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-11-04 | UAA@2016-12-07 | UAA | -0.24864 | -18.9% | 4.7046% | 4.0% |  |
| 2019-02-22 | Z@2011-07-20 | Z | 0.14408 | 26.4% | 3.7995% | 3.2% |  |
| 2017-02-16 | LILAK@2015-07-02 | LILAK | -0.20400 | 16.8% | -3.4296% | -2.9% |  |
| 2015-07-17 | GOOGL@2014-04-03 | GOOGL | 0.20806 | 16.3% | 3.3827% | 2.9% |  |
| 2020-02-20 | Z@2011-07-20 | Z | 0.19067 | 16.8% | 3.2065% | 2.7% |  |
| 2015-08-05 | DISCA@2005-07-21 | DISCA | -0.25350 | -12.1% | 3.0781% | 2.6% |  |
| 2019-08-08 | Z@2011-07-20 | Z | 0.19337 | -15.3% | -2.9579% | -2.5% |  |
| 2020-03-17 | LILAK@2015-07-02 | LILAK | 0.12730 | 22.9% | 2.9107% | 2.5% |  |
| 2020-08-06 | LILAK@2015-07-02 | LILAK | -0.16611 | -15.5% | 2.5702% | 2.2% |  |
| 2016-11-04 | LILAK@2015-07-02 | LILAK | 0.09460 | -26.9% | -2.5428% | -2.1% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| nan | nan | nan |

## Trials

Trials in this window, every evaluation counted: **84,576**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
