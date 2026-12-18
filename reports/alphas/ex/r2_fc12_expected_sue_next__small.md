# r2_fc12_expected_sue_next__small

The main score in the less liquid half (63-session dollar volume, previous session) only; the catalogue predicts it is stronger there.

Family FU-C, catalogue idea FC12; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=2)** | **0.75** |
| Sharpe, gross, unsmoothed | 0.60 |
| Sharpe, gross, after momentum and reversal (h=2 / h0) | 0.64 / 0.54 |
| Sharpe, gross, returns clipped at ±30% (h=2 / h0) | 0.69 / 0.56 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 93% / 42% / 53% |
| rank IC (1 session ahead), mean | 0.0009 |
| IC information ratio, annualised | 0.58 |
| IC t-stat (Newey-West, 10 lags) | 1.67 |
| years with positive IC | 70% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0033 / 1.36 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.91 |
| best-net smoothing half-life (sessions) | 2 |
| Sharpe, gross, best-net half-life | 0.75 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.38 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.38 |
| Sharpe, net, traded one session later | 0.23 |
| Sharpe, net of the cost model ($100M) | -1.95 |
| annual return, net of 5 bps | 2.67% |
| daily turnover | 19.3% |
| cost-model cost a year | 19.39% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 2.71% / 2.61% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 86% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.80.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.75 | 0.52 |
| best-gross half-life | 2 | 2 |
| Sharpe, gross, unsmoothed | 0.60 | 0.31 |
| residual Sharpe after momentum and reversal | 0.64 | 0.49 |
| Sharpe, gross, returns clipped at ±30% | 0.69 | 0.48 |
| rank IC x 100 | 0.09 | 0.06 |
| IC t-stat | 1.67 | 1.09 |
| P&L t-stat, gross, unsmoothed | 1.91 | 0.95 |
| Sharpe, gross, best-net half-life | 0.75 | 0.52 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.38 | 0.21 |
| best-net half-life | 2 | 2 |
| style R² | 0.03 | 0.04 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=2) | 0.75 | **0.64** | 0.21 | 0.16 | 0.03 |
| unsmoothed (h0) | 0.60 | 0.54 | 0.18 | 0.07 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.00 | -0.03 | -0.00 | 0.02 | -0.01 | 0.02 | 0.11 | -0.07 | 0.03 | 0.03 | -0.07 | -0.04 | 0.01 | 0.00 | 0.11 | 0.03 | 0.23 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.07 | 0.60 | 0.64% | 4.31% | 34.2% |
| 2 | 0.38 | 0.75 | 2.67% | 2.44% | 19.3% |
| 5 | 0.17 | 0.63 | 0.62% | 1.41% | 11.2% |
| 10 | 0.05 | 0.51 | 0.11% | 0.83% | 6.6% |
| 20 | -0.06 | 0.34 | -0.12% | 0.57% | 4.5% |
| 40 | -0.20 | 0.15 | -0.39% | 0.45% | 3.6% |
| 60 | -0.23 | 0.10 | -0.46% | 0.41% | 3.3% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.09 | 0.11 | 0.06 | 0.07 | 0.07 | 0.07 | 0.06 | 0.04 | 0.04 | 0.06 | 0.08 | 0.10 | 0.09 | 0.06 | 0.05 | 0.04 | 0.05 | 0.11 | 0.07 | 0.07 |

## By year

Sharpe gross / net at the best-gross half-life (h=2), unsmoothed (h0) and at the best-net half-life (h=2).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.12 | 0.01 | -0.37 | 0.36 | -0.07 | 0.01 | -0.37 |
| 2013 | 0.13 | 1.14 | 0.46 | -0.18 | -1.25 | 1.14 | 0.46 |
| 2014 | 0.05 | 0.54 | -0.00 | 0.81 | 0.10 | 0.54 | -0.00 |
| 2015 | 0.31 | 1.30 | 0.93 | 1.40 | 0.88 | 1.30 | 0.93 |
| 2016 | -0.07 | 0.76 | 0.38 | 0.55 | -0.10 | 0.76 | 0.38 |
| 2017 | 0.30 | 1.35 | 0.98 | 1.51 | 1.00 | 1.35 | 0.98 |
| 2018 | -0.18 | 1.45 | 1.08 | 0.82 | 0.25 | 1.45 | 1.08 |
| 2019 | -0.28 | -0.43 | -0.76 | -0.15 | -0.54 | -0.43 | -0.76 |
| 2020 | 0.19 | -0.17 | -0.45 | -0.24 | -0.67 | -0.17 | -0.45 |
| 2021 | 0.30 | 2.10 | 1.67 | 1.22 | 0.73 | 2.10 | 1.67 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=2), gross Sharpe 0.75

- Top 1% of name-days: 93% of the gross P&L (42% of the absolute contributions); top 10 names: 53%.
- Returns clipped at ±30%: gross Sharpe 0.69 (return a year 4.79% against 5.33%).
- Against the market: long side 2.71% a year (Sharpe 0.46), short side 2.61% (Sharpe 0.42; positive = its names lagged the market); long share 51%. Raw: long 10.37%, short -5.03%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 61% | 3.28% | 0.56 | 0.59 |
| mid | 39% | 2.06% | 0.47 | 0.31 |
| high | -0% | -0.00% | -0.07 | 0.00 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ZUMZ@2005-05-06 | ZUMZ | 0.952% | 17.8% | 1589 |
| AMBA@2012-10-10 | AMBA | -0.491% | -9.2% | 404 |
| FNSR@2004-01-02 | FNSR | 0.469% | 8.8% | 596 |
| KFY@2004-01-02 | KFY | 0.463% | 8.7% | 1755 |
| NAV@2004-01-02 | NAV | 0.443% | 8.3% | 1118 |
| MOV@2004-01-02 | MOV | -0.411% | -7.7% | 1620 |
| LE@2014-04-07 | LE | 0.381% | 7.1% | 902 |
| CTRN@2005-05-18 | CTRN | 0.363% | 6.8% | 1306 |
| GIII@2004-01-02 | GIII | 0.331% | 6.2% | 1579 |
| GES@2004-01-02 | GES | 0.325% | 6.1% | 1520 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2015-09-11 | ZUMZ@2005-05-06 | ZUMZ | -0.09546 | -32.5% | 3.0983% | 5.8% |  |
| 2016-09-20 | DBRN@2004-01-02 | ASNA | 0.09046 | -29.9% | -2.7070% | -5.1% |  |
| 2017-09-08 | ZUMZ@2005-05-06 | ZUMZ | 0.11377 | 23.5% | 2.6720% | 5.0% |  |
| 2021-12-07 | AVAV@2007-01-23 | AVAV | -0.09299 | -27.5% | 2.5553% | 4.8% |  |
| 2020-03-19 | GES@2004-01-02 | GES | 0.02012 | 124.5% | 2.5047% | 4.7% |  |
| 2020-12-10 | CMTL@2004-01-02 | CMTL | -0.16204 | -15.0% | 2.4261% | 4.6% |  |
| 2018-03-26 | FINL@2004-01-02 | FINL | 0.07729 | 31.1% | 2.4030% | 4.5% |  |
| 2020-03-19 | DSW@2005-06-29 | DBI | 0.02705 | 85.2% | 2.3043% | 4.3% |  |
| 2018-09-07 | KFY@2004-01-02 | KFY | -0.09608 | -23.4% | 2.2528% | 4.2% |  |
| 2017-06-21 | WGO@2004-01-02 | WGO | 0.15246 | 14.2% | 2.1594% | 4.1% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.60

- Top 1% of name-days: 93% of the gross P&L (31% of the absolute contributions); top 10 names: 22%.
- Returns clipped at ±30%: gross Sharpe 0.56 (return a year 4.73% against 5.16%).
- Against the market: long side 1.13% a year (Sharpe 0.17), short side 4.02% (Sharpe 0.55; positive = its names lagged the market); long share 22%. Raw: long 8.24%, short -3.08%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 57% | 2.93% | 0.41 | 0.55 |
| mid | 43% | 2.23% | 0.42 | 0.28 |
| high | 0% | 0.00% | n/a | 0.00 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| DSW@2005-06-29 | DBI | -0.836% | -16.2% | 47 |
| LE@2014-04-07 | LE | 0.779% | 15.1% | 360 |
| ZUMZ@2005-05-06 | ZUMZ | 0.595% | 11.5% | 533 |
| NAV@2004-01-02 | NAV | 0.590% | 11.4% | 271 |
| AMBA@2012-10-10 | AMBA | -0.586% | -11.4% | 125 |
| GIII@2004-01-02 | GIII | 0.569% | 11.0% | 476 |
| MOV@2004-01-02 | MOV | -0.542% | -10.5% | 422 |
| ABM@2004-01-02 | ABM | 0.535% | 10.4% | 519 |
| FNSR@2004-01-02 | FNSR | 0.533% | 10.3% | 119 |
| HIBB@2004-01-02 | HIBB | -0.515% | -10.0% | 451 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-12-07 | AVAV@2007-01-23 | AVAV | -0.15697 | -27.5% | 4.3135% | 8.4% |  |
| 2020-03-17 | DSW@2005-06-29 | DBI | 0.10303 | -31.4% | -3.2380% | -6.3% |  |
| 2018-03-26 | FINL@2004-01-02 | FINL | 0.10239 | 31.1% | 3.1833% | 6.2% |  |
| 2020-03-16 | DSW@2005-06-29 | DBI | 0.07921 | -39.9% | -3.1606% | -6.1% |  |
| 2019-12-06 | GCO@2004-01-02 | GCO | -0.09288 | 32.3% | -2.9971% | -5.8% |  |
| 2019-09-05 | LE@2014-04-07 | LE | 0.08468 | 35.2% | 2.9774% | 5.8% |  |
| 2020-03-18 | RSC@2004-01-02 | REX | -0.08642 | -34.4% | 2.9686% | 5.8% |  |
| 2019-03-28 | MOV@2004-01-02 | MOV | 0.12549 | 22.8% | 2.8576% | 5.5% |  |
| 2020-03-17 | LE@2014-04-07 | LE | 0.04642 | 60.2% | 2.7955% | 5.4% |  |
| 2015-09-11 | ZUMZ@2005-05-06 | ZUMZ | -0.08393 | -32.5% | 2.7241% | 5.3% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.19 | -0.03 | -1.65 |

## Trials

Trials in this window, every evaluation counted: **61,882**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
