# r2_lc59_flow_twin_catchup__w3

Twins' 3-session move orthogonalised on own 3-session move (the peer half only).

Family LC, catalogue idea LC59; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.61** |
| Sharpe, gross, unsmoothed | 0.13 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.56 / 0.27 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.58 / 0.12 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 7% / 15% / 7% |
| rank IC (1 session ahead), mean | -0.0008 |
| IC information ratio, annualised | -0.23 |
| IC t-stat (Newey-West, 10 lags) | -0.74 |
| years with positive IC | 40% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | -0.0008 / -0.74 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.41 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.61 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.01 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.01 |
| Sharpe, net, traded one session later | -0.01 |
| Sharpe, net of the cost model ($100M) | -1.04 |
| annual return, net of 5 bps | -0.04% |
| daily turnover | 10.7% |
| cost-model cost a year | 3.96% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.62% / 0.92% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 87% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.80.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.61 | 0.28 |
| best-gross half-life | 60 | 20 |
| Sharpe, gross, unsmoothed | 0.13 | -0.02 |
| residual Sharpe after momentum and reversal | 0.56 | 0.56 |
| Sharpe, gross, returns clipped at ±30% | 0.58 | 0.27 |
| rank IC x 100 | -0.08 | -0.10 |
| IC t-stat | -0.74 | -0.62 |
| P&L t-stat, gross, unsmoothed | 0.41 | -0.05 |
| Sharpe, gross, best-net half-life | 0.61 | 0.23 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.01 | -0.20 |
| best-net half-life | 60 | 60 |
| style R² | 0.35 | 0.49 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.61 | **0.56** | 0.27 | -0.05 | 0.23 |
| unsmoothed (h0) | 0.13 | 0.27 | 0.04 | -0.12 | 0.05 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.08 | -0.14 | 0.11 | 0.04 | -0.01 | 0.08 | 0.42 | 0.06 | 0.41 | -0.01 | -0.31 | -0.33 | -0.32 | -0.27 | 0.27 | 0.35 | -0.14 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -4.51 | 0.13 | -9.97% | 10.02% | 79.5% |
| 2 | -2.48 | 0.21 | -5.51% | 5.71% | 45.3% |
| 5 | -1.51 | 0.39 | -3.34% | 3.96% | 31.4% |
| 10 | -0.99 | 0.43 | -2.21% | 2.93% | 23.2% |
| 20 | -0.53 | 0.51 | -1.22% | 2.14% | 17.0% |
| 40 | -0.16 | 0.59 | -0.39% | 1.58% | 12.6% |
| 60 | -0.01 | 0.61 | -0.04% | 1.34% | 10.7% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.08 | -0.10 | -0.09 | 0.10 | 0.06 | 0.15 | 0.27 | 0.08 | 0.16 | 0.05 | -0.02 | -0.07 | 0.08 | 0.15 | 0.17 | -0.06 | -0.18 | -0.34 | -0.15 | -0.20 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.07 | 0.99 | 0.00 | 0.60 | -6.94 | 0.99 | 0.00 |
| 2013 | -0.22 | 0.90 | 0.01 | -0.23 | -9.01 | 0.90 | 0.01 |
| 2014 | -0.24 | 1.46 | 0.58 | 0.38 | -6.74 | 1.46 | 0.58 |
| 2015 | -0.29 | 1.09 | 0.67 | -0.62 | -5.45 | 1.09 | 0.67 |
| 2016 | -0.02 | -0.53 | -1.30 | 0.34 | -4.77 | -0.53 | -1.30 |
| 2017 | 0.50 | 0.08 | -0.69 | 1.24 | -4.84 | 0.08 | -0.69 |
| 2018 | 0.26 | 0.47 | -0.41 | 1.07 | -4.99 | 0.47 | -0.41 |
| 2019 | -0.01 | -0.25 | -0.97 | 0.08 | -4.90 | -0.25 | -0.97 |
| 2020 | -1.06 | 1.74 | 1.36 | -1.47 | -4.16 | 1.74 | 1.36 |
| 2021 | 0.21 | -0.24 | -0.79 | 1.35 | -2.01 | -0.24 | -0.79 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.61

- Top 1% of name-days: 7% of the gross P&L (15% of the absolute contributions); top 10 names: 7%.
- Returns clipped at ±30%: gross Sharpe 0.58 (return a year 1.46% against 1.56%).
- Against the market: long side 0.62% a year (Sharpe 0.36), short side 0.92% (Sharpe 0.63; positive = its names lagged the market); long share 40%. Raw: long 8.49%, short -6.94%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 4% | 0.06% | 0.05 | 0.33 |
| mid | 53% | 0.82% | 0.70 | 0.34 |
| high | 44% | 0.68% | 0.53 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ZGNX@2010-11-23 | ZGNX | 0.059% | 3.8% | 1005 |
| SDRL@2010-04-15 | SDRL | 0.056% | 3.6% | 1135 |
| ARRY@2004-01-02 |  | -0.049% | -3.2% | 961 |
| TROX@2012-06-18 | TROX | 0.044% | 2.8% | 1542 |
| PBYI@2012-10-19 | PBYI | 0.042% | 2.7% | 1536 |
| BLNK@2018-02-14 | BLNK | -0.042% | -2.7% | 318 |
| SGRY@2015-10-01 | SGRY | 0.040% | 2.5% | 444 |
| MRTX@2013-07-15 | MRTX | 0.039% | 2.5% | 1077 |
| MRNA@2018-12-07 | MRNA | -0.038% | -2.5% | 444 |
| AVAN@2008-04-07 | CLDX | -0.036% | -2.3% | 906 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00152 | 295.4% | 0.4483% | 2.9% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | 0.00253 | 172.2% | 0.4363% | 2.8% |  |
| 2019-05-09 | SAIL@2017-11-17 | SAIL | 0.00813 | -29.6% | -0.2403% | -1.5% |  |
| 2015-04-29 | IG@2004-01-02 | IG | 0.00647 | -34.6% | -0.2239% | -1.4% |  |
| 2020-10-28 | TUP@2004-01-02 | TUP | 0.00598 | 35.1% | 0.2097% | 1.3% |  |
| 2021-06-02 | KOSS@2004-01-02 | KOSS | 0.00305 | 68.6% | 0.2095% | 1.3% |  |
| 2021-03-04 | VUZI@2015-01-28 | VUZI | -0.00905 | -22.9% | 0.2073% | 1.3% |  |
| 2018-04-23 | PRTA@2012-12-21 | PRTA | -0.00295 | -68.8% | 0.2029% | 1.3% |  |
| 2014-03-28 | HBY@2004-01-02 | IDRA | 0.01103 | 17.8% | 0.1962% | 1.3% |  |
| 2021-07-26 | DNJR@2018-03-20 | BTBT | 0.00176 | 109.7% | 0.1934% | 1.2% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.13

- Top 1% of name-days: 223% of the gross P&L (12% of the absolute contributions); top 10 names: 2%.
- Returns clipped at ±30%: gross Sharpe 0.12 (return a year 0.27% against 0.29%).
- Against the market: long side 0.11% a year (Sharpe 0.09), short side 0.19% (Sharpe 0.15; positive = its names lagged the market); long share 37%. Raw: long 7.99%, short -7.69%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 25% | 0.07% | 0.07 | 0.33 |
| mid | 176% | 0.52% | 0.51 | 0.34 |
| high | -101% | -0.30% | -0.28 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| NVAX@2004-01-02 | NVAX | 0.036% | 12.4% | 683 |
| CRR@2004-01-02 | CRR | -0.034% | -11.5% | 1721 |
| SA@2004-04-20 | SA | 0.032% | 10.8% | 2374 |
| CONN@2004-01-02 | CONN | -0.031% | -10.7% | 1955 |
| OMER@2009-10-08 | OMER | 0.031% | 10.5% | 1473 |
| BE@2018-07-25 | BE | 0.029% | 10.0% | 507 |
| ITCI@2014-01-31 | ITCI | -0.029% | -9.8% | 1263 |
| RSC@2004-01-02 | REX | -0.028% | -9.7% | 1598 |
| PLT@2004-01-02 | POLY | -0.027% | -9.2% | 2517 |
| APYw@2018-04-27 |  | 0.027% | 9.2% | 196 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00131 | 230.9% | 0.3016% | 10.3% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00134 | 193.5% | -0.2592% | -8.8% |  |
| 2021-01-27 | GME@2004-01-02 | GME | -0.00161 | 134.8% | -0.2173% | -7.4% |  |
| 2021-01-26 | GME@2004-01-02 | GME | -0.00216 | 92.7% | -0.1999% | -6.8% |  |
| 2012-12-05 | MMR@2004-01-02 | MMR | 0.00186 | 87.0% | 0.1619% | 5.5% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | 0.00094 | 168.1% | 0.1582% | 5.4% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | -0.00116 | 130.0% | -0.1503% | -5.1% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00083 | 145.0% | 0.1210% | 4.1% |  |
| 2019-12-09 | ARQL@2004-01-02 | ARQL | -0.00115 | 103.9% | -0.1195% | -4.1% |  |
| 2019-06-06 | LJPC@2004-01-02 | LJPC | 0.00129 | 92.5% | 0.1189% | 4.1% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.14 | 0.11 | -0.21 |

## Trials

Trials in this window, every evaluation counted: **8,528**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
