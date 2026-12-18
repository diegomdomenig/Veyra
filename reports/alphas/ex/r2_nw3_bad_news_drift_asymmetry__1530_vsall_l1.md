# r2_nw3_bad_news_drift_asymmetry__1530_vsall_l1

[1530] lambda = 1 against every other name at 0: -|z| on both signs (a short of every hard-news mover, sized by the move).

Family NW, catalogue idea NW3; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=5)** | **0.81** |
| Sharpe, gross, unsmoothed | 0.50 |
| Sharpe, gross, after momentum and reversal (h=5 / h0) | 0.76 / 0.47 |
| Sharpe, gross, returns clipped at ±30% (h=5 / h0) | 0.77 / 0.60 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -144% / 20% / -20% |
| rank IC (1 session ahead), mean | 0.0010 |
| IC information ratio, annualised | 0.19 |
| IC t-stat (Newey-West, 10 lags) | 0.67 |
| years with positive IC | 70% |
| share of names scored exactly 0 (sparse above 50%) | 93% |
| event IC (scored names only), mean / t-stat | 0.0033 / 1.68 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.65 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.64 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.18 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.24 |
| Sharpe, net, traded one session later | 0.13 |
| Sharpe, net of the cost model ($100M) | -0.26 |
| annual return, net of 5 bps | 0.28% |
| daily turnover | 3.8% |
| cost-model cost a year | 1.17% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.27% / 0.70% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.63.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.81 | 0.76 |
| best-gross half-life | 5 | 5 |
| Sharpe, gross, unsmoothed | 0.50 | 0.45 |
| residual Sharpe after momentum and reversal | 0.76 | 0.73 |
| Sharpe, gross, returns clipped at ±30% | 0.77 | 0.71 |
| rank IC x 100 | 0.10 | -0.08 |
| IC t-stat | 0.67 | -0.67 |
| P&L t-stat, gross, unsmoothed | 1.65 | 1.46 |
| Sharpe, gross, best-net half-life | 0.64 | 0.60 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.18 | 0.21 |
| best-net half-life | 60 | 40 |
| style R² | 0.18 | 0.51 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=5) | 0.81 | **0.76** | 0.01 | 0.03 | 0.00 |
| unsmoothed (h0) | 0.50 | 0.47 | -0.01 | 0.02 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.18 | 0.13 | 0.01 | 0.17 | -0.26 | -0.12 | 0.14 | -0.01 | 0.04 | -0.05 | -0.03 | 0.02 | 0.08 | 0.01 | -0.02 | 0.18 | 0.17 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.00 | 0.50 | -1.94% | 2.66% | 21.1% |
| 2 | -0.48 | 0.73 | -0.83% | 1.84% | 14.6% |
| 5 | -0.24 | 0.81 | -0.38% | 1.41% | 11.2% |
| 10 | -0.05 | 0.81 | -0.08% | 1.05% | 8.3% |
| 20 | 0.09 | 0.76 | 0.13% | 0.75% | 5.9% |
| 40 | 0.17 | 0.70 | 0.26% | 0.55% | 4.4% |
| 60 | 0.18 | 0.64 | 0.28% | 0.48% | 3.8% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.10 | 0.06 | 0.06 | 0.06 | 0.07 | 0.05 | 0.01 | 0.03 | 0.07 | 0.08 | 0.04 | 0.07 | 0.07 | 0.14 | 0.14 | 0.14 | 0.16 | 0.17 | 0.14 | 0.08 |

## By year

Sharpe gross / net at the best-gross half-life (h=5), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.10 | 0.42 | -0.74 | 0.69 | -0.93 | -0.17 | -0.65 |
| 2013 | -0.38 | 0.50 | -0.83 | 1.38 | -0.42 | -1.98 | -2.55 |
| 2014 | 0.70 | 1.51 | 0.08 | 1.80 | -0.29 | 0.28 | -0.30 |
| 2015 | 0.60 | 1.22 | 0.08 | 0.72 | -0.84 | 1.17 | 0.64 |
| 2016 | -0.61 | 0.25 | -0.78 | 0.80 | -0.70 | 0.94 | 0.53 |
| 2017 | 0.68 | 1.03 | -0.22 | 0.85 | -0.93 | 2.29 | 1.76 |
| 2018 | 0.46 | 0.87 | -0.24 | 1.18 | -0.41 | 1.21 | 0.72 |
| 2019 | 0.03 | -0.56 | -1.56 | -2.61 | -4.02 | 0.21 | -0.27 |
| 2020 | 0.22 | 2.01 | 1.24 | 0.77 | -0.43 | 1.79 | 1.40 |
| 2021 | -0.86 | 0.76 | -0.09 | 0.37 | -0.83 | 0.12 | -0.24 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=5), gross Sharpe 0.81

- Top 1% of name-days: -144% of the gross P&L (20% of the absolute contributions); top 10 names: -20%.
- Returns clipped at ±30%: gross Sharpe 0.77 (return a year 1.17% against 1.29%).
- Against the market: long side 0.01% a year (Sharpe 0.01), short side 1.25% (Sharpe 0.73; positive = its names lagged the market); long share 1%. Raw: long 7.88%, short -6.59%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -16% | -0.21% | -0.24 | 0.23 |
| mid | 81% | 1.04% | 1.03 | 0.31 |
| high | 35% | 0.46% | 0.42 | 0.46 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| TSLA@2010-06-29 | TSLA | -0.120% | -9.3% | 2517 |
| NKTR@2004-01-02 | NKTR | 0.086% | 6.6% | 2517 |
| MRNA@2018-12-07 | MRNA | -0.078% | -6.0% | 525 |
| ITCI@2014-01-31 | ITCI | 0.060% | 4.6% | 1595 |
| CSIQ@2006-11-09 | CSIQ | -0.055% | -4.3% | 2142 |
| OMER@2009-10-08 | OMER | -0.054% | -4.2% | 1742 |
| IMMU@2004-01-02 |  | -0.052% | -4.0% | 926 |
| TGTX@2013-05-30 | TGTX | -0.050% | -3.9% | 1579 |
| ARWR@2004-09-03 | ARWR | 0.048% | 3.7% | 1429 |
| ALNY@2004-05-28 | ALNY | -0.048% | -3.7% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-12-09 | ARQL@2004-01-02 | ARQL | -0.00414 | 103.9% | -0.4300% | -3.3% |  |
| 2012-12-05 | MMR@2004-01-02 | MMR | -0.00360 | 87.0% | -0.3132% | -2.4% |  |
| 2019-08-14 | MYGN@2004-01-02 | MYGN | -0.00613 | -42.8% | 0.2622% | 2.0% |  |
| 2019-08-01 | MYGN@2004-01-02 | MYGN | -0.00460 | 54.5% | -0.2505% | -1.9% |  |
| 2021-04-29 | AAVL@2014-07-31 | ADVM | -0.00389 | -62.3% | 0.2422% | 1.9% |  |
| 2021-11-29 | KRYS@2017-09-20 | KRYS | -0.00199 | 121.7% | -0.2416% | -1.9% |  |
| 2019-09-16 | ALDR@2014-05-08 | ALDR | -0.00286 | 83.9% | -0.2395% | -1.9% |  |
| 2013-10-31 | ARIA@2004-01-02 | ARIA | -0.00538 | -44.4% | 0.2390% | 1.9% |  |
| 2019-01-24 | PCG@2004-01-02 | PCG | -0.00293 | 74.6% | -0.2186% | -1.7% |  |
| 2021-12-22 | ALLK@2018-07-19 | ALLK | -0.00228 | -89.9% | 0.2048% | 1.6% | yes |

### Book at the unsmoothed (h=0), gross Sharpe 0.50

- Top 1% of name-days: -280% of the gross P&L (25% of the absolute contributions); top 10 names: -36%.
- Returns clipped at ±30%: gross Sharpe 0.60 (return a year 1.11% against 0.97%).
- Against the market: long side -0.11% a year (Sharpe -0.09), short side 1.06% (Sharpe 0.47; positive = its names lagged the market); long share -11%. Raw: long 7.76%, short -6.79%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -21% | -0.21% | -0.19 | 0.23 |
| mid | 78% | 0.76% | 0.60 | 0.31 |
| high | 43% | 0.42% | 0.33 | 0.47 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| TSLA@2010-06-29 | TSLA | -0.145% | -14.9% | 2517 |
| IMMU@2004-01-02 |  | -0.101% | -10.4% | 926 |
| NKTR@2004-01-02 | NKTR | 0.086% | 8.8% | 2517 |
| RETA@2016-05-26 | RETA | -0.079% | -8.1% | 838 |
| PTCT@2013-06-20 | PTCT | 0.079% | 8.1% | 1826 |
| NVAX@2004-01-02 | NVAX | -0.075% | -7.7% | 985 |
| CODX@2017-07-12 | CODX | 0.071% | 7.3% | 442 |
| AAPL@2004-01-02 | AAPL | -0.062% | -6.4% | 2517 |
| MRNA@2018-12-07 | MRNA | -0.061% | -6.3% | 525 |
| ALNY@2004-05-28 | ALNY | -0.061% | -6.3% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-12-09 | ARQL@2004-01-02 | ARQL | -0.00540 | 103.9% | -0.5609% | -5.8% |  |
| 2020-05-12 | NVAX@2004-01-02 | NVAX | -0.00889 | 62.5% | -0.5558% | -5.7% |  |
| 2021-01-27 | GME@2004-01-02 | GME | -0.00375 | 134.8% | -0.5057% | -5.2% |  |
| 2021-11-29 | KRYS@2017-09-20 | KRYS | -0.00389 | 121.7% | -0.4728% | -4.9% |  |
| 2020-03-19 | GES@2004-01-02 | GES | -0.00369 | 124.5% | -0.4596% | -4.7% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | -0.00445 | 95.2% | -0.4240% | -4.4% |  |
| 2012-12-05 | MMR@2004-01-02 | MMR | -0.00434 | 87.0% | -0.3776% | -3.9% |  |
| 2019-10-15 | RETA@2016-05-26 | RETA | -0.00638 | 57.0% | -0.3638% | -3.7% |  |
| 2012-02-23 | VVUS@2004-01-02 | VVUS | -0.00464 | 77.5% | -0.3601% | -3.7% |  |
| 2020-04-06 | IMMU@2004-01-02 | IMMU | -0.00354 | 99.8% | -0.3532% | -3.6% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.36 | -0.12 | 0.14 |

## Trials

Trials in this window, every evaluation counted: **34,386**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
