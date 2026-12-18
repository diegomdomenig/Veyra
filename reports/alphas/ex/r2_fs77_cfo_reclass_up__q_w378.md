# r2_fs77_cfo_reclass_up__q_w378

Interim periods, events of the last 378 sessions.

Family FU-S, catalogue idea FS77; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=5)** | **0.69** |
| Sharpe, gross, unsmoothed | 0.67 |
| Sharpe, gross, after momentum and reversal (h=5 / h0) | 0.66 / 0.62 |
| Sharpe, gross, returns clipped at ±30% (h=5 / h0) | 0.64 / 0.63 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 185% / 43% / 75% |
| rank IC (1 session ahead), mean | -0.0015 |
| IC information ratio, annualised | -0.28 |
| IC t-stat (Newey-West, 10 lags) | -0.90 |
| years with positive IC | 30% |
| share of names scored exactly 0 (sparse above 50%) | 97% |
| event IC (scored names only), mean / t-stat | 0.0011 / 0.39 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.19 |
| best-net smoothing half-life (sessions) | 5 |
| Sharpe, gross, best-net half-life | 0.69 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.48 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.48 |
| Sharpe, net, traded one session later | 0.45 |
| Sharpe, net of the cost model ($100M) | 0.20 |
| annual return, net of 5 bps | 1.31% |
| daily turnover | 2.6% |
| cost-model cost a year | 1.10% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.35% / 0.55% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 89% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.97.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.69 | 0.85 |
| best-gross half-life | 5 | 2 |
| Sharpe, gross, unsmoothed | 0.67 | 0.84 |
| residual Sharpe after momentum and reversal | 0.66 | 0.82 |
| Sharpe, gross, returns clipped at ±30% | 0.64 | 0.82 |
| rank IC x 100 | -0.15 | 0.01 |
| IC t-stat | -0.90 | 0.10 |
| P&L t-stat, gross, unsmoothed | 2.19 | 2.62 |
| Sharpe, gross, best-net half-life | 0.69 | 0.85 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.48 | 0.68 |
| best-net half-life | 5 | 5 |
| style R² | 0.02 | 0.05 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=5) | 0.69 | **0.66** | -0.01 | 0.03 | 0.00 |
| unsmoothed (h0) | 0.67 | 0.62 | -0.01 | 0.05 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.01 | 0.03 | -0.01 | -0.04 | 0.05 | 0.02 | 0.01 | -0.03 | -0.04 | 0.02 | 0.05 | 0.03 | 0.08 | -0.03 | -0.07 | 0.02 | 0.42 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.44 | 0.67 | 1.21% | 0.39% | 3.1% |
| 2 | 0.47 | 0.68 | 1.29% | 0.35% | 2.8% |
| 5 | 0.48 | 0.69 | 1.31% | 0.33% | 2.6% |
| 10 | 0.45 | 0.65 | 1.23% | 0.33% | 2.6% |
| 20 | 0.43 | 0.63 | 1.16% | 0.32% | 2.5% |
| 40 | 0.40 | 0.61 | 1.08% | 0.31% | 2.5% |
| 60 | 0.35 | 0.56 | 0.89% | 0.30% | 2.4% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.15 | -0.15 | -0.15 | -0.14 | -0.14 | -0.15 | -0.14 | -0.14 | -0.16 | -0.14 | -0.15 | -0.14 | -0.15 | -0.16 | -0.16 | -0.17 | -0.17 | -0.15 | -0.13 | -0.13 |

## By year

Sharpe gross / net at the best-gross half-life (h=5), unsmoothed (h0) and at the best-net half-life (h=5).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.59 | -1.29 | -1.55 | -1.07 | -1.36 | -1.29 | -1.55 |
| 2013 | 0.13 | 3.38 | 3.11 | 3.37 | 3.06 | 3.38 | 3.11 |
| 2014 | -0.57 | 1.42 | 1.14 | 1.39 | 1.07 | 1.42 | 1.14 |
| 2015 | -1.01 | 0.35 | 0.11 | 0.27 | 0.01 | 0.35 | 0.11 |
| 2016 | -0.08 | 1.65 | 1.41 | 1.77 | 1.51 | 1.65 | 1.41 |
| 2017 | 1.25 | 1.26 | 0.98 | 1.30 | 1.01 | 1.26 | 0.98 |
| 2018 | 0.98 | -0.13 | -0.39 | -0.33 | -0.63 | -0.13 | -0.39 |
| 2019 | -1.08 | 0.09 | -0.07 | -0.02 | -0.20 | 0.09 | -0.07 |
| 2020 | -0.42 | -0.36 | -0.51 | -0.51 | -0.67 | -0.36 | -0.51 |
| 2021 | -0.32 | 1.89 | 1.72 | 1.96 | 1.76 | 1.89 | 1.72 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=5), gross Sharpe 0.69

- Top 1% of name-days: 185% of the gross P&L (43% of the absolute contributions); top 10 names: 75%.
- Returns clipped at ±30%: gross Sharpe 0.64 (return a year 1.74% against 1.89%).
- Against the market: long side 1.35% a year (Sharpe 0.60), short side 0.55% (Sharpe 0.24; positive = its names lagged the market); long share 71%. Raw: long 8.05%, short -6.16%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 63% | 1.19% | 0.65 | 0.31 |
| mid | 45% | 0.86% | 0.48 | 0.31 |
| high | -8% | -0.16% | -0.09 | 0.34 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| UNT@2004-01-02 | UNT | 0.375% | 19.8% | 1836 |
| AMD@2004-01-02 | AMD | 0.267% | 14.1% | 1439 |
| RUN@2015-08-05 | RUN | -0.257% | -13.6% | 1207 |
| PETD@2004-01-02 | PDCE | 0.253% | 13.4% | 2382 |
| BCEI@2011-12-15 |  | 0.230% | 12.2% | 1349 |
| CWH@2016-10-07 | CWH | 0.224% | 11.8% | 977 |
| PZZA@2004-01-02 | PZZA | -0.209% | -11.1% | 2424 |
| EXAS@2004-01-02 | EXAS | 0.192% | 10.2% | 2376 |
| CATS@2017-04-26 | OTRK | 0.176% | 9.3% | 315 |
| MARA@2014-07-28 | MARA | 0.169% | 8.9% | 251 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-03-19 | PZZA@2004-01-02 | PZZA | -0.02103 | 38.8% | -0.8152% | -4.3% |  |
| 2020-03-09 | DVN@2004-01-02 | DVN | -0.02132 | -37.4% | 0.7974% | 4.2% |  |
| 2019-07-29 | ASF@2004-01-02 | NSP | -0.03112 | -24.7% | 0.7691% | 4.1% |  |
| 2021-07-29 | LC@2014-12-11 | LC | 0.01557 | 47.8% | 0.7447% | 3.9% |  |
| 2019-11-04 | ASF@2004-01-02 | NSP | -0.02115 | -33.7% | 0.7129% | 3.8% |  |
| 2020-03-18 | ASF@2004-01-02 | NSP | -0.02157 | -31.0% | 0.6696% | 3.5% |  |
| 2012-01-25 | ILMN@2004-01-02 | ILMN | -0.01441 | 46.3% | -0.6680% | -3.5% |  |
| 2020-03-18 | CWH@2016-10-07 | CWH | 0.01972 | -33.2% | -0.6541% | -3.5% |  |
| 2021-08-19 | CATS@2017-04-26 | OTRK | -0.01422 | -44.5% | 0.6330% | 3.4% |  |
| 2020-03-19 | PETQ@2017-07-21 | PETQ | -0.02068 | 28.0% | -0.5796% | -3.1% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.67

- Top 1% of name-days: 172% of the gross P&L (43% of the absolute contributions); top 10 names: 57%.
- Returns clipped at ±30%: gross Sharpe 0.63 (return a year 1.70% against 1.84%).
- Against the market: long side 1.29% a year (Sharpe 0.57), short side 0.56% (Sharpe 0.24; positive = its names lagged the market); long share 70%. Raw: long 8.62%, short -6.79%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 60% | 1.10% | 0.59 | 0.31 |
| mid | 51% | 0.94% | 0.52 | 0.31 |
| high | -11% | -0.20% | -0.12 | 0.34 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| UNT@2004-01-02 | UNT | 0.345% | 18.8% | 1826 |
| AMD@2004-01-02 | AMD | 0.268% | 14.6% | 1429 |
| PETD@2004-01-02 | PDCE | 0.263% | 14.3% | 2372 |
| RUN@2015-08-05 | RUN | -0.249% | -13.5% | 1197 |
| BCEI@2011-12-15 |  | 0.228% | 12.4% | 1349 |
| CWH@2016-10-07 | CWH | 0.220% | 12.0% | 967 |
| PZZA@2004-01-02 | PZZA | -0.218% | -11.8% | 2414 |
| EXAS@2004-01-02 | EXAS | 0.190% | 10.3% | 2366 |
| CATS@2017-04-26 | OTRK | 0.171% | 9.3% | 315 |
| CREE@2004-01-02 | WOLF | -0.163% | -8.9% | 2414 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-03-09 | DVN@2004-01-02 | DVN | -0.02136 | -37.4% | 0.7987% | 4.4% |  |
| 2020-03-19 | PZZA@2004-01-02 | PZZA | -0.02054 | 38.8% | -0.7960% | -4.3% |  |
| 2021-07-29 | LC@2014-12-11 | LC | 0.01558 | 47.8% | 0.7451% | 4.1% |  |
| 2019-11-04 | ASF@2004-01-02 | NSP | -0.02118 | -33.7% | 0.7139% | 3.9% |  |
| 2019-07-29 | ASF@2004-01-02 | NSP | -0.02830 | -24.7% | 0.6993% | 3.8% |  |
| 2012-01-25 | ILMN@2004-01-02 | ILMN | -0.01443 | 46.3% | -0.6689% | -3.6% |  |
| 2020-03-18 | CRMT@2004-01-02 | CRMT | 0.01879 | -35.2% | -0.6623% | -3.6% |  |
| 2020-03-18 | ASF@2004-01-02 | NSP | -0.02098 | -31.0% | 0.6510% | 3.5% |  |
| 2020-03-18 | CWH@2016-10-07 | CWH | 0.01865 | -33.2% | -0.6184% | -3.4% |  |
| 2021-02-08 | MARA@2014-07-28 | MARA | 0.01420 | 42.4% | 0.6023% | 3.3% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.10 | -0.14 | -0.08 |

## Trials

Trials in this window, every evaluation counted: **32,314**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
