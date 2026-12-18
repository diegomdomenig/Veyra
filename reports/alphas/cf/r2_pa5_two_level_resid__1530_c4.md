# r2_pa5_two_level_resid__1530_c4

PA5 (lambda 0.5) with the partial day t and clusters of about 4 names.

Family PX-A, catalogue idea PA5; neutralisation: industry+style; window cf (2022-01-03 to 2023-12-29); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=20)** | **1.04** |
| Sharpe, gross, unsmoothed | 0.48 |
| Sharpe, gross, after momentum and reversal (h=20 / h0) | 1.27 / 0.49 |
| Sharpe, gross, returns clipped at ±30% (h=20 / h0) | 1.10 / 0.48 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 91% / 13% / -29% |
| rank IC (1 session ahead), mean | -0.0019 |
| IC information ratio, annualised | -0.69 |
| IC t-stat (Newey-West, 10 lags) | -0.86 |
| years with positive IC | 0% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | -0.0019 / -0.86 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.60 |
| best-net smoothing half-life (sessions) | 20 |
| Sharpe, gross, best-net half-life | 1.04 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.07 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.07 |
| Sharpe, net, traded one session later | -0.15 |
| Sharpe, net of the cost model ($100M) | -1.00 |
| annual return, net of 5 bps | 0.14% |
| daily turnover | 13.1% |
| cost-model cost a year | 3.75% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 2.51% / -0.50% |
| beta to the equal-weighted market | 0.02 |
| universe coverage | 40% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.96.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.04 | 0.85 |
| best-gross half-life | 20 | 20 |
| Sharpe, gross, unsmoothed | 0.48 | 0.29 |
| residual Sharpe after momentum and reversal | 1.27 | 0.99 |
| Sharpe, gross, returns clipped at ±30% | 1.10 | 0.90 |
| rank IC x 100 | -0.19 | -0.22 |
| IC t-stat | -0.86 | -0.98 |
| P&L t-stat, gross, unsmoothed | 0.60 | 0.38 |
| Sharpe, gross, best-net half-life | 1.04 | 0.85 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.07 | -0.02 |
| best-net half-life | 20 | 20 |
| style R² | 0.32 | 0.41 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=20) | 1.04 | **1.27** | -0.15 | 0.15 | 0.28 |
| unsmoothed (h0) | 0.48 | 0.49 | -0.05 | 0.18 | 0.19 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.28 | 0.18 | -0.11 | -0.11 | -0.01 | 0.21 | -0.39 | -0.29 | -0.01 | -0.21 | 0.05 | 0.18 | 0.02 | 0.14 | -0.05 | 0.32 | -0.03 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -3.85 | 0.48 | -7.06% | 7.70% | 61.1% |
| 2 | -1.68 | 0.73 | -3.15% | 4.26% | 33.8% |
| 5 | -0.84 | 0.92 | -1.60% | 3.11% | 24.7% |
| 10 | -0.41 | 0.95 | -0.79% | 2.38% | 18.9% |
| 20 | 0.07 | 1.04 | 0.14% | 1.65% | 13.1% |
| 40 | -0.63 | 0.14 | -1.28% | 1.31% | 10.4% |
| 60 | -0.16 | 0.45 | -0.34% | 1.06% | 8.4% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.19 | -0.33 | -0.27 | -0.26 | -0.03 | -0.09 | 0.03 | 0.02 | -0.01 | 0.11 | 0.25 | 0.18 | 0.22 | 0.33 | 0.24 | -0.05 | -0.01 | -0.02 | -0.06 | -0.01 |

## By year

Sharpe gross / net at the best-gross half-life (h=20), unsmoothed (h0) and at the best-net half-life (h=20).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2022 | -0.11 | 1.73 | 0.79 | 0.86 | -3.26 | 1.73 | 0.79 |
| 2023 | -0.28 | 0.29 | -0.70 | 0.06 | -4.53 | 0.29 | -0.70 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=20), gross Sharpe 1.04

- Top 1% of name-days: 91% of the gross P&L (13% of the absolute contributions); top 10 names: -29%.
- Returns clipped at ±30%: gross Sharpe 1.10 (return a year 2.16% against 2.04%).
- Against the market: long side 2.51% a year (Sharpe 1.48), short side -0.50% (Sharpe -0.27; positive = its names lagged the market); long share 125%. Raw: long 3.47%, short -1.43%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -6% | -0.11% | -0.11 | 0.24 |
| mid | 76% | 1.56% | 1.38 | 0.32 |
| high | 29% | 0.60% | 0.51 | 0.44 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| TPIC@2016-07-22 | TPIC | 0.220% | 10.8% | 140 |
| TWOU@2014-03-28 | TWOU | -0.217% | -10.6% | 85 |
| LNTH@2015-06-25 | LNTH | -0.193% | -9.5% | 42 |
| AMC@2013-12-18 | AMC | 0.181% | 8.9% | 293 |
| SBNY@2004-03-23 |  | -0.153% | -7.5% | 209 |
| JRVR@2014-12-12 | JRVR | -0.141% | -6.9% | 144 |
| PEGA@2004-01-02 | PEGA | -0.140% | -6.9% | 354 |
| SKYW@2004-01-02 | SKYW | -0.140% | -6.9% | 438 |
| OSH@2020-08-06 | OSH | -0.139% | -6.8% | 329 |
| TBRG@2018-07-17 | RPAY | 0.138% | 6.8% | 190 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2022-02-24 | LNTH@2015-06-25 | LNTH | -0.00439 | 39.1% | -0.1719% | -4.2% |  |
| 2022-02-10 | TWOU@2014-03-28 | TWOU | 0.00334 | -47.9% | -0.1596% | -3.9% |  |
| 2023-03-13 | SBNY@2004-03-23 |  | 0.00285 | -55.0% | -0.1566% | -3.9% |  |
| 2023-04-06 | AMC@2013-12-18 | AMC | 0.00621 | 21.0% | 0.1302% | 3.2% |  |
| 2023-11-09 | JRVR@2014-12-12 | JRVR | 0.00395 | -32.8% | -0.1295% | -3.2% |  |
| 2023-11-13 | VERV@2021-06-17 | VERV | 0.00309 | -40.8% | -0.1262% | -3.1% |  |
| 2022-02-24 | RUBI@2014-04-02 | MGNI | 0.00668 | 18.4% | 0.1231% | 3.0% |  |
| 2023-05-02 | CHGG@2013-11-13 | CHGG | -0.00246 | -48.4% | 0.1193% | 2.9% |  |
| 2023-06-06 | GTLB@2021-10-14 | GTLB | 0.00376 | 31.2% | 0.1173% | 2.9% |  |
| 2022-08-03 | IPOE@2020-11-30 | SOFI | -0.00412 | 28.4% | -0.1170% | -2.9% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.48

- Top 1% of name-days: 199% of the gross P&L (10% of the absolute contributions); top 10 names: -67%.
- Returns clipped at ±30%: gross Sharpe 0.48 (return a year 0.85% against 0.89%).
- Against the market: long side 2.90% a year (Sharpe 1.44), short side -2.01% (Sharpe -0.96; positive = its names lagged the market); long share 327%. Raw: long 3.83%, short -2.94%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -69% | -0.61% | -0.67 | 0.21 |
| mid | 91% | 0.81% | 0.74 | 0.31 |
| high | 78% | 0.69% | 0.57 | 0.48 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| MARA@2014-07-28 | MARA | -0.179% | -20.1% | 437 |
| PBF@2012-12-13 | PBF | -0.162% | -18.2% | 501 |
| NBR@2004-01-02 | NBR | 0.157% | 17.7% | 373 |
| HLF@2004-12-16 | HLF | -0.146% | -16.4% | 440 |
| ADPT@2019-06-27 | ADPT | -0.145% | -16.4% | 411 |
| ENPH@2012-03-30 | ENPH | -0.140% | -15.8% | 501 |
| ZS@2018-03-16 | ZS | 0.137% | 15.4% | 501 |
| APPY@2007-08-28 | RIOT | -0.126% | -14.2% | 268 |
| W@2014-10-02 | W | 0.118% | 13.3% | 211 |
| PACB@2010-10-27 | PACB | -0.113% | -12.7% | 390 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2023-05-05 | FCBP@2004-01-02 | PACW | 0.00315 | 81.7% | 0.2573% | 14.6% |  |
| 2023-03-13 | SBNY@2004-03-23 |  | 0.00351 | -55.0% | -0.1928% | -10.9% |  |
| 2023-05-04 | FCBP@2004-01-02 | PACW | 0.00305 | -50.6% | -0.1542% | -8.7% |  |
| 2022-02-04 | SNAP@2017-03-02 | SNAP | 0.00250 | 58.8% | 0.1472% | 8.3% |  |
| 2023-03-10 | SIVB@2004-01-02 |  | 0.00261 | -55.0% | -0.1434% | -8.1% |  |
| 2023-05-05 | WAL@2005-06-30 | WAL | 0.00285 | 49.2% | 0.1403% | 7.9% |  |
| 2023-08-28 | HE@2004-01-02 | HE | 0.00299 | 44.6% | 0.1336% | 7.6% |  |
| 2023-03-13 | WAL@2005-06-30 | WAL | 0.00255 | -47.1% | -0.1198% | -6.8% |  |
| 2023-03-10 | FCBP@2004-01-02 | PACW | -0.00292 | -37.9% | 0.1105% | 6.3% |  |
| 2022-05-24 | SNAP@2017-03-02 | SNAP | 0.00242 | -43.1% | -0.1041% | -5.9% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.72 | -0.10 | -0.02 |

## Trials

Trials in this window, every evaluation counted: **806**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
