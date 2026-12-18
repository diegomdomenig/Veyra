# r2_nw3_bad_news_drift_asymmetry__1530_pos

[1530] positive leg only (-z, z1530[t] >= 1), against every other name at 0.

Family NW, catalogue idea NW3; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=10)** | **0.74** |
| Sharpe, gross, unsmoothed | 0.15 |
| Sharpe, gross, after momentum and reversal (h=10 / h0) | 0.60 / -0.08 |
| Sharpe, gross, returns clipped at ±30% (h=10 / h0) | 0.70 / 0.26 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -151% / 20% / -26% |
| rank IC (1 session ahead), mean | 0.0016 |
| IC information ratio, annualised | 0.30 |
| IC t-stat (Newey-West, 10 lags) | 1.04 |
| years with positive IC | 70% |
| share of names scored exactly 0 (sparse above 50%) | 96% |
| event IC (scored names only), mean / t-stat | 0.0022 / 0.82 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.48 |
| best-net smoothing half-life (sessions) | 20 |
| Sharpe, gross, best-net half-life | 0.65 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.01 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.04 |
| Sharpe, net, traded one session later | 0.01 |
| Sharpe, net of the cost model ($100M) | -0.58 |
| annual return, net of 5 bps | 0.02% |
| daily turnover | 5.7% |
| cost-model cost a year | 1.62% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.03% / 0.92% |
| beta to the equal-weighted market | 0.03 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.77.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.74 | 0.64 |
| best-gross half-life | 10 | 10 |
| Sharpe, gross, unsmoothed | 0.15 | 0.09 |
| residual Sharpe after momentum and reversal | 0.60 | 0.50 |
| Sharpe, gross, returns clipped at ±30% | 0.70 | 0.59 |
| rank IC x 100 | 0.16 | -0.03 |
| IC t-stat | 1.04 | -0.20 |
| P&L t-stat, gross, unsmoothed | 0.48 | 0.29 |
| Sharpe, gross, best-net half-life | 0.65 | 0.59 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.01 | 0.12 |
| best-net half-life | 20 | 20 |
| style R² | 0.17 | 0.48 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=10) | 0.74 | **0.60** | -0.02 | 0.10 | 0.06 |
| unsmoothed (h0) | 0.15 | -0.08 | -0.01 | 0.20 | 0.09 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.35 | 0.30 | 0.07 | 0.03 | -0.12 | 0.02 | -0.05 | -0.18 | -0.02 | -0.18 | 0.04 | 0.10 | 0.08 | 0.06 | -0.03 | 0.17 | -0.24 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.11 | 0.15 | -2.68% | 2.80% | 22.3% |
| 2 | -0.55 | 0.49 | -1.13% | 1.88% | 14.9% |
| 5 | -0.22 | 0.70 | -0.40% | 1.42% | 11.2% |
| 10 | -0.04 | 0.74 | -0.06% | 1.02% | 8.1% |
| 20 | 0.01 | 0.65 | 0.02% | 0.71% | 5.7% |
| 40 | -0.02 | 0.49 | -0.03% | 0.52% | 4.1% |
| 60 | -0.04 | 0.41 | -0.06% | 0.45% | 3.6% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.16 | 0.11 | 0.12 | 0.12 | 0.16 | 0.15 | 0.11 | 0.12 | 0.12 | 0.12 | 0.07 | 0.01 | 0.06 | 0.07 | 0.12 | 0.08 | 0.07 | 0.13 | 0.07 | 0.02 |

## By year

Sharpe gross / net at the best-gross half-life (h=10), unsmoothed (h0) and at the best-net half-life (h=20).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.16 | 0.38 | -0.53 | 0.88 | -0.65 | 0.20 | -0.49 |
| 2013 | -0.51 | 0.37 | -0.59 | 0.52 | -1.21 | -0.35 | -1.12 |
| 2014 | 0.91 | 1.78 | 0.80 | 2.68 | 1.03 | 0.82 | 0.05 |
| 2015 | 0.30 | 0.88 | 0.03 | 0.54 | -0.85 | 0.84 | 0.16 |
| 2016 | 0.09 | 1.10 | 0.36 | 1.16 | -0.05 | 1.29 | 0.72 |
| 2017 | 0.68 | 0.98 | 0.04 | 0.04 | -1.58 | 1.22 | 0.45 |
| 2018 | 0.33 | 0.37 | -0.46 | 0.40 | -0.94 | 0.36 | -0.32 |
| 2019 | -0.04 | -0.05 | -0.83 | -2.29 | -3.59 | 0.15 | -0.50 |
| 2020 | 0.03 | 1.52 | 0.97 | -0.62 | -1.53 | 1.95 | 1.46 |
| 2021 | -0.37 | 0.03 | -0.64 | -0.38 | -1.35 | -0.40 | -0.94 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=10), gross Sharpe 0.74

- Top 1% of name-days: -151% of the gross P&L (20% of the absolute contributions); top 10 names: -26%.
- Returns clipped at ±30%: gross Sharpe 0.70 (return a year 1.11% against 1.21%).
- Against the market: long side 0.06% a year (Sharpe 0.06), short side 1.11% (Sharpe 0.62; positive = its names lagged the market); long share 6%. Raw: long 7.94%, short -6.73%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -31% | -0.38% | -0.45 | 0.23 |
| mid | 89% | 1.07% | 1.04 | 0.31 |
| high | 43% | 0.51% | 0.45 | 0.46 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| TSLA@2010-06-29 | TSLA | -0.126% | -10.4% | 2517 |
| MRNA@2018-12-07 | MRNA | -0.087% | -7.2% | 525 |
| IMMU@2004-01-02 |  | -0.066% | -5.5% | 926 |
| ARWR@2004-09-03 | ARWR | 0.058% | 4.8% | 1429 |
| ITCI@2014-01-31 | ITCI | 0.054% | 4.5% | 1595 |
| SSYS@2004-01-02 | SSYS | -0.050% | -4.1% | 2517 |
| FB@2012-05-18 | FB | -0.050% | -4.1% | 2162 |
| OMER@2009-10-08 | OMER | -0.048% | -4.0% | 1742 |
| RCII@2004-01-02 | RCII | -0.047% | -3.9% | 2517 |
| NKTR@2004-01-02 | NKTR | 0.047% | 3.9% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-12-09 | ARQL@2004-01-02 | ARQL | -0.00438 | 103.9% | -0.4547% | -3.8% |  |
| 2019-08-14 | MYGN@2004-01-02 | MYGN | -0.00725 | -42.8% | 0.3099% | 2.6% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | -0.00283 | 95.2% | -0.2695% | -2.2% |  |
| 2020-09-14 | IMMU@2004-01-02 | IMMU | -0.00273 | 98.0% | -0.2675% | -2.2% |  |
| 2019-08-01 | MYGN@2004-01-02 | MYGN | -0.00483 | 54.5% | -0.2629% | -2.2% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00086 | 295.4% | 0.2526% | 2.1% |  |
| 2018-08-20 | LCI@2004-01-02 | LCI | -0.00409 | -60.4% | 0.2469% | 2.0% |  |
| 2021-11-29 | KRYS@2017-09-20 | KRYS | -0.00181 | 121.7% | -0.2204% | -1.8% |  |
| 2018-12-03 | TSRO@2012-06-28 | TSRO | -0.00376 | 58.5% | -0.2196% | -1.8% |  |
| 2020-09-08 | TSLA@2010-06-29 | TSLA | -0.00986 | -21.1% | 0.2077% | 1.7% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.15

- Top 1% of name-days: -1194% of the gross P&L (31% of the absolute contributions); top 10 names: -134%.
- Returns clipped at ±30%: gross Sharpe 0.26 (return a year 0.59% against 0.37%).
- Against the market: long side 0.22% a year (Sharpe 0.17), short side 0.13% (Sharpe 0.05; positive = its names lagged the market); long share 63%. Raw: long 7.85%, short -7.47%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -196% | -0.73% | -0.57 | 0.23 |
| mid | 195% | 0.73% | 0.48 | 0.30 |
| high | 102% | 0.38% | 0.24 | 0.47 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| RETA@2016-05-26 | RETA | -0.153% | -41.0% | 833 |
| AMC@2013-12-18 | AMC | -0.142% | -38.1% | 1491 |
| TSLA@2010-06-29 | TSLA | -0.136% | -36.5% | 2512 |
| PTCT@2013-06-20 | PTCT | 0.116% | 31.2% | 1821 |
| CIR@2004-01-02 | CIR | -0.109% | -29.1% | 2449 |
| CODX@2017-07-12 | CODX | 0.105% | 28.1% | 437 |
| NVAX@2004-01-02 | NVAX | -0.094% | -25.1% | 980 |
| NKTR@2004-01-02 | NKTR | 0.092% | 24.8% | 2512 |
| ARQL@2004-01-02 |  | -0.091% | -24.5% | 169 |
| MRNA@2018-12-07 | MRNA | -0.089% | -23.8% | 520 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-05-12 | NVAX@2004-01-02 | NVAX | -0.01561 | 62.5% | -0.9761% | -26.2% |  |
| 2019-12-09 | ARQL@2004-01-02 | ARQL | -0.00815 | 103.9% | -0.8465% | -22.7% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | -0.00736 | 95.2% | -0.7011% | -18.8% |  |
| 2021-01-27 | GME@2004-01-02 | GME | -0.00505 | 134.8% | -0.6809% | -18.3% |  |
| 2021-11-29 | KRYS@2017-09-20 | KRYS | -0.00529 | 121.7% | -0.6435% | -17.3% |  |
| 2019-10-15 | RETA@2016-05-26 | RETA | -0.01035 | 57.0% | -0.5899% | -15.8% |  |
| 2015-08-18 | OMER@2009-10-08 | OMER | -0.00733 | 72.0% | -0.5278% | -14.2% |  |
| 2020-12-09 | ITEK@2015-02-18 | RCKT | -0.00622 | 83.4% | -0.5186% | -13.9% |  |
| 2019-08-01 | MYGN@2004-01-02 | MYGN | -0.00922 | 54.5% | -0.5022% | -13.5% |  |
| 2021-08-03 | ARCT@2017-11-16 | ARCT | -0.00733 | 68.1% | -0.4991% | -13.4% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.28 | -0.08 | 0.26 |

## Trials

Trials in this window, every evaluation counted: **33,756**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
