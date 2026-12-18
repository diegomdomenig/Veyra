# r2_fs77_cfo_reclass_up__q_w126

Interim periods, events of the last 126 sessions.

Family FU-S, catalogue idea FS77; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.49** |
| Sharpe, gross, unsmoothed | 0.15 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.45 / 0.05 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.49 / 0.15 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 178% / 45% / 119% |
| rank IC (1 session ahead), mean | -0.0016 |
| IC information ratio, annualised | -0.26 |
| IC t-stat (Newey-West, 10 lags) | -0.82 |
| years with positive IC | 20% |
| share of names scored exactly 0 (sparse above 50%) | 98% |
| event IC (scored names only), mean / t-stat | -0.0018 / -0.43 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.52 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.49 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.31 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.31 |
| Sharpe, net, traded one session later | 0.28 |
| Sharpe, net of the cost model ($100M) | 0.05 |
| annual return, net of 5 bps | 0.90% |
| daily turnover | 2.5% |
| cost-model cost a year | 1.07% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.40% / 1.05% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 80% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.95.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.49 | 0.66 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | 0.15 | 0.35 |
| residual Sharpe after momentum and reversal | 0.45 | 0.63 |
| Sharpe, gross, returns clipped at ±30% | 0.49 | 0.67 |
| rank IC x 100 | -0.16 | 0.09 |
| IC t-stat | -0.82 | 0.52 |
| P&L t-stat, gross, unsmoothed | 0.52 | 1.22 |
| Sharpe, gross, best-net half-life | 0.49 | 0.66 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.31 | 0.51 |
| best-net half-life | 60 | 60 |
| style R² | 0.03 | 0.04 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.49 | **0.45** | -0.02 | 0.05 | 0.01 |
| unsmoothed (h0) | 0.15 | 0.05 | -0.00 | 0.12 | 0.02 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.02 | 0.02 | -0.03 | -0.05 | 0.09 | 0.00 | -0.01 | -0.06 | -0.01 | 0.03 | 0.07 | 0.04 | 0.10 | -0.02 | -0.04 | 0.03 | 0.17 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.06 | 0.15 | -0.20% | 0.50% | 4.0% |
| 2 | 0.03 | 0.21 | 0.11% | 0.41% | 3.3% |
| 5 | 0.06 | 0.24 | 0.21% | 0.38% | 3.0% |
| 10 | 0.08 | 0.25 | 0.26% | 0.36% | 2.9% |
| 20 | 0.07 | 0.24 | 0.22% | 0.34% | 2.7% |
| 40 | 0.21 | 0.39 | 0.65% | 0.32% | 2.5% |
| 60 | 0.31 | 0.49 | 0.90% | 0.31% | 2.5% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.16 | -0.15 | -0.15 | -0.13 | -0.16 | -0.19 | -0.20 | -0.17 | -0.21 | -0.16 | -0.17 | -0.22 | -0.21 | -0.17 | -0.15 | -0.19 | -0.23 | -0.22 | -0.22 | -0.21 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.11 | -2.25 | -2.50 | -0.60 | -0.90 | -2.25 | -2.50 |
| 2013 | -0.36 | 2.96 | 2.72 | 0.63 | 0.33 | 2.96 | 2.72 |
| 2014 | -0.07 | 1.84 | 1.57 | 0.94 | 0.59 | 1.84 | 1.57 |
| 2015 | -0.07 | -0.11 | -0.32 | -0.67 | -0.91 | -0.11 | -0.32 |
| 2016 | 0.21 | 1.58 | 1.39 | 1.74 | 1.50 | 1.58 | 1.39 |
| 2017 | 1.11 | 1.59 | 1.34 | -0.14 | -0.45 | 1.59 | 1.34 |
| 2018 | nan | -0.38 | -0.61 | n/a | n/a | -0.38 | -0.61 |
| 2019 | -1.16 | 0.33 | 0.18 | -0.30 | -0.49 | 0.33 | 0.18 |
| 2020 | -0.84 | -1.05 | -1.20 | -0.72 | -0.87 | -1.05 | -1.20 |
| 2021 | -0.40 | 1.57 | 1.42 | 1.18 | 1.00 | 1.57 | 1.42 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.49

- Top 1% of name-days: 178% of the gross P&L (45% of the absolute contributions); top 10 names: 119%.
- Returns clipped at ±30%: gross Sharpe 0.49 (return a year 1.41% against 1.44%).
- Against the market: long side 0.40% a year (Sharpe 0.17), short side 1.05% (Sharpe 0.46; positive = its names lagged the market); long share 27%. Raw: long 8.30%, short -6.86%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 82% | 1.17% | 0.56 | 0.30 |
| mid | 44% | 0.64% | 0.34 | 0.29 |
| high | -26% | -0.37% | -0.22 | 0.32 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| UNT@2004-01-02 | UNT | 0.414% | 28.8% | 1698 |
| PETD@2004-01-02 | PDCE | 0.378% | 26.3% | 2244 |
| RUN@2015-08-05 | RUN | -0.349% | -24.3% | 1069 |
| AMD@2004-01-02 | AMD | 0.344% | 23.9% | 1301 |
| CATS@2017-04-26 | OTRK | 0.302% | 21.0% | 315 |
| BCEI@2011-12-15 |  | 0.230% | 16.0% | 1349 |
| EBIX@2004-01-02 | EBIX | 0.207% | 14.4% | 2234 |
| EXAS@2004-01-02 | EXAS | 0.206% | 14.3% | 2238 |
| CURO@2017-12-07 | CURO | -0.203% | -14.1% | 169 |
| VLY@2004-01-02 | VLY | 0.188% | 13.0% | 2286 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-02-22 | EBIX@2004-01-02 | EBIX | 0.02576 | -39.9% | -1.0277% | -7.2% |  |
| 2021-08-19 | CATS@2017-04-26 | OTRK | -0.02270 | -44.5% | 1.0103% | 7.0% |  |
| 2020-11-09 | EBIX@2004-01-02 | EBIX | 0.02719 | 35.8% | 0.9730% | 6.8% |  |
| 2012-01-25 | ILMN@2004-01-02 | ILMN | -0.02075 | 46.3% | -0.9614% | -6.7% |  |
| 2012-09-04 | MRX@2004-01-02 | MRX | -0.02352 | 38.3% | -0.9010% | -6.3% |  |
| 2019-07-29 | ASF@2004-01-02 | NSP | -0.03158 | -24.7% | 0.7804% | 5.4% |  |
| 2019-11-04 | ASF@2004-01-02 | NSP | -0.02249 | -33.7% | 0.7580% | 5.3% |  |
| 2020-05-07 | SERV@2014-06-26 | SERV | 0.03334 | -22.7% | -0.7565% | -5.3% |  |
| 2020-03-18 | SERV@2014-06-26 | SERV | 0.03164 | -23.6% | -0.7458% | -5.2% |  |
| 2020-03-19 | PZZA@2004-01-02 | PZZA | -0.01919 | 38.8% | -0.7439% | -5.2% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.15

- Top 1% of name-days: 204% of the gross P&L (51% of the absolute contributions); top 10 names: 274%.
- Returns clipped at ±30%: gross Sharpe 0.15 (return a year 0.51% against 0.52%).
- Against the market: long side -0.13% a year (Sharpe -0.05), short side 0.68% (Sharpe 0.24; positive = its names lagged the market); long share -24%. Raw: long 7.29%, short -6.77%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 111% | 0.58% | 0.23 | 0.28 |
| mid | 112% | 0.58% | 0.21 | 0.27 |
| high | -122% | -0.64% | -0.28 | 0.31 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| PETD@2004-01-02 | PDCE | 0.442% | 85.0% | 2124 |
| UNT@2004-01-02 | UNT | 0.348% | 66.9% | 1578 |
| CATS@2017-04-26 | OTRK | 0.309% | 59.5% | 315 |
| VLY@2004-01-02 | VLY | 0.250% | 48.2% | 2166 |
| EXAS@2004-01-02 | EXAS | 0.248% | 47.8% | 2118 |
| AMD@2004-01-02 | AMD | 0.227% | 43.6% | 1181 |
| EBIX@2004-01-02 | EBIX | 0.224% | 43.1% | 2114 |
| UHS@2004-01-02 | UHS | -0.222% | -42.7% | 2166 |
| TTD@2016-09-21 | TTD | -0.202% | -38.9% | 719 |
| AREX@2007-11-08 | AREX | -0.202% | -38.9% | 852 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-03-09 | DVN@2004-01-02 | DVN | 0.04420 | -37.4% | -1.6528% | -31.8% |  |
| 2020-03-18 | CRMT@2004-01-02 | CRMT | 0.04346 | -35.2% | -1.5316% | -29.5% |  |
| 2021-08-19 | CATS@2017-04-26 | OTRK | -0.03260 | -44.5% | 1.4510% | 28.0% |  |
| 2021-02-22 | EBIX@2004-01-02 | EBIX | 0.03027 | -39.9% | -1.2076% | -23.3% |  |
| 2020-03-19 | PETQ@2017-07-21 | PETQ | -0.04154 | 28.0% | -1.1642% | -22.4% |  |
| 2020-03-24 | CRMT@2004-01-02 | CRMT | 0.04282 | 25.6% | 1.0967% | 21.1% |  |
| 2020-05-07 | SERV@2014-06-26 | SERV | 0.04727 | -22.7% | -1.0724% | -20.7% |  |
| 2020-11-09 | EBIX@2004-01-02 | EBIX | 0.02913 | 35.8% | 1.0426% | 20.1% |  |
| 2015-07-01 | WPO@2004-01-02 | GHC | -0.02781 | -35.5% | 0.9868% | 19.0% |  |
| 2020-03-18 | SERV@2014-06-26 | SERV | 0.04181 | -23.6% | -0.9856% | -19.0% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.01 | -0.21 | -0.18 |

## Trials

Trials in this window, every evaluation counted: **32,272**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
