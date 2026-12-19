# r2_ps2_rev_three_leg__1530_leg_b

Diagnostic: minus the open -> VWAP leg alone, 2^(-j/2) over the 3 newest days (d = t to 15:30).

Family PS, catalogue idea PS2; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=5)** | **0.79** |
| Sharpe, gross, unsmoothed | 0.52 |
| Sharpe, gross, after momentum and reversal (h=5 / h0) | 0.23 / 0.01 |
| Sharpe, gross, returns clipped at ±30% (h=5 / h0) | 0.82 / 0.56 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 63% / 13% / -3% |
| rank IC (1 session ahead), mean | 0.0031 |
| IC information ratio, annualised | 0.78 |
| IC t-stat (Newey-West, 10 lags) | 2.11 |
| years with positive IC | 90% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0031 / 2.11 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.51 |
| best-net smoothing half-life (sessions) | 20 |
| Sharpe, gross, best-net half-life | 0.60 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.07 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.38 |
| Sharpe, net, traded one session later | -0.19 |
| Sharpe, net of the cost model ($100M) | -0.96 |
| annual return, net of 5 bps | -0.24% |
| daily turnover | 16.5% |
| cost-model cost a year | 5.19% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.19% / 0.90% |
| beta to the equal-weighted market | 0.07 |
| universe coverage | 98% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.91.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.79 | 0.46 |
| best-gross half-life | 5 | 5 |
| Sharpe, gross, unsmoothed | 0.52 | 0.10 |
| residual Sharpe after momentum and reversal | 0.23 | -0.22 |
| Sharpe, gross, returns clipped at ±30% | 0.82 | 0.47 |
| rank IC x 100 | 0.31 | 0.28 |
| IC t-stat | 2.11 | 1.57 |
| P&L t-stat, gross, unsmoothed | 1.51 | 0.32 |
| Sharpe, gross, best-net half-life | 0.60 | 0.38 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.07 | -0.07 |
| best-net half-life | 20 | 20 |
| style R² | 0.61 | 0.65 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=5) | 0.79 | **0.23** | -0.02 | 0.83 | 0.76 |
| unsmoothed (h0) | 0.52 | 0.01 | 0.05 | 0.55 | 0.39 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.38 | 0.38 | 0.04 | -0.11 | 0.09 | 0.24 | -0.28 | -0.65 | -0.05 | -0.29 | 0.15 | 0.26 | 0.16 | 0.18 | -0.02 | 0.61 | -1.26 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -2.55 | 0.52 | -8.43% | 9.90% | 78.5% |
| 2 | -0.92 | 0.75 | -3.25% | 5.66% | 45.0% |
| 5 | -0.38 | 0.79 | -1.36% | 3.92% | 31.1% |
| 10 | -0.12 | 0.76 | -0.43% | 2.87% | 22.8% |
| 20 | -0.07 | 0.60 | -0.24% | 2.08% | 16.5% |
| 40 | -0.16 | 0.35 | -0.55% | 1.52% | 12.1% |
| 60 | -0.22 | 0.21 | -0.80% | 1.29% | 10.2% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.31 | -0.02 | 0.01 | -0.01 | -0.05 | 0.03 | 0.08 | -0.03 | -0.14 | -0.13 | 0.08 | 0.16 | 0.09 | -0.00 | -0.06 | -0.05 | 0.09 | 0.05 | 0.04 | -0.08 |

## By year

Sharpe gross / net at the best-gross half-life (h=5), unsmoothed (h0) and at the best-net half-life (h=20).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.68 | 2.21 | -0.11 | 2.81 | -3.89 | 2.07 | 1.06 |
| 2013 | 0.24 | 2.07 | -0.80 | 1.13 | -6.19 | 0.87 | -0.51 |
| 2014 | 0.02 | -0.40 | -2.04 | -0.98 | -5.64 | -0.87 | -1.65 |
| 2015 | 0.38 | 0.07 | -1.57 | 0.39 | -3.88 | -0.68 | -1.50 |
| 2016 | 0.35 | 0.48 | -1.13 | 1.10 | -2.96 | 0.83 | -0.06 |
| 2017 | 0.41 | 1.84 | -0.44 | 0.79 | -4.88 | 1.03 | -0.17 |
| 2018 | 0.56 | 1.09 | -0.98 | 2.15 | -3.13 | -0.43 | -1.46 |
| 2019 | -0.20 | -0.09 | -1.90 | -1.44 | -5.96 | 1.24 | 0.24 |
| 2020 | 0.48 | 1.42 | 0.90 | 0.98 | -0.39 | 1.06 | 0.75 |
| 2021 | 0.21 | 0.78 | -0.11 | 0.03 | -2.34 | 1.23 | 0.63 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=5), gross Sharpe 0.79

- Top 1% of name-days: 63% of the gross P&L (13% of the absolute contributions); top 10 names: -3%.
- Returns clipped at ±30%: gross Sharpe 0.82 (return a year 2.83% against 2.81%).
- Against the market: long side 1.49% a year (Sharpe 0.76), short side 1.33% (Sharpe 0.76; positive = its names lagged the market); long share 53%. Raw: long 9.35%, short -6.54%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 39% | 1.09% | 0.83 | 0.33 |
| mid | 37% | 1.04% | 0.74 | 0.34 |
| high | 24% | 0.68% | 0.46 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| AMC@2013-12-18 | AMC | -0.040% | -1.4% | 1491 |
| ICPT@2012-10-11 | ICPT | -0.039% | -1.4% | 2014 |
| X@2004-01-02 | X | -0.033% | -1.2% | 2517 |
| BZH@2004-01-02 | BZH | 0.032% | 1.1% | 2307 |
| GME@2004-01-02 | GME | -0.031% | -1.1% | 2285 |
| UNFI@2004-01-02 | UNFI | -0.031% | -1.1% | 2517 |
| INSM@2004-01-02 | INSM | 0.029% | 1.0% | 2055 |
| SUPN@2012-05-01 | SUPN | 0.029% | 1.0% | 1638 |
| INHX@2004-06-04 |  | 0.028% | 1.0% | 39 |
| CWEI@2004-01-02 |  | -0.028% | -1.0% | 1340 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00128 | 281.1% | -0.3600% | -1.3% |  |
| 2012-01-09 | INHX@2004-06-04 | INHX | 0.00204 | 140.1% | 0.2858% | 1.0% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00072 | 295.4% | 0.2116% | 0.8% |  |
| 2019-08-05 | ALLK@2018-07-19 | ALLK | 0.00176 | 110.5% | 0.1940% | 0.7% |  |
| 2021-01-27 | GME@2004-01-02 | GME | -0.00125 | 134.8% | -0.1684% | -0.6% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00101 | 145.0% | 0.1462% | 0.5% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | 0.00082 | 170.8% | 0.1395% | 0.5% |  |
| 2013-07-15 | LEAP@2005-06-29 | LEAP | -0.00116 | 112.4% | -0.1300% | -0.5% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | -0.00136 | 95.2% | -0.1295% | -0.5% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | 0.00098 | 130.0% | 0.1272% | 0.5% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.52

- Top 1% of name-days: 9% of the gross P&L (12% of the absolute contributions); top 10 names: -7%.
- Returns clipped at ±30%: gross Sharpe 0.56 (return a year 1.77% against 1.72%).
- Against the market: long side 0.59% a year (Sharpe 0.33), short side 1.12% (Sharpe 0.69; positive = its names lagged the market); long share 35%. Raw: long 8.48%, short -6.76%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 115% | 1.97% | 1.51 | 0.32 |
| mid | 11% | 0.20% | 0.14 | 0.34 |
| high | -26% | -0.45% | -0.35 | 0.34 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | -0.086% | -5.0% | 2285 |
| ICPT@2012-10-11 | ICPT | -0.039% | -2.3% | 2013 |
| NVAX@2004-01-02 | NVAX | -0.037% | -2.1% | 985 |
| SUPN@2012-05-01 | SUPN | 0.032% | 1.8% | 1638 |
| GES@2004-01-02 | GES | 0.032% | 1.8% | 2517 |
| HNI@2004-01-02 | HNI | 0.029% | 1.7% | 2517 |
| TWOU@2014-03-28 | TWOU | -0.028% | -1.6% | 1595 |
| TLRY@2018-07-19 | TLRY | 0.028% | 1.6% | 588 |
| GGC@2004-01-02 |  | -0.027% | -1.6% | 1174 |
| OCN@2004-01-02 | OCN | -0.027% | -1.6% | 1125 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00074 | 295.4% | 0.2186% | 1.3% |  |
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00076 | 281.1% | -0.2128% | -1.2% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00076 | 230.9% | -0.1752% | -1.0% |  |
| 2021-01-27 | GME@2004-01-02 | GME | -0.00122 | 134.8% | -0.1646% | -1.0% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00098 | 145.0% | 0.1420% | 0.8% |  |
| 2020-03-19 | GES@2004-01-02 | GES | 0.00105 | 124.5% | 0.1308% | 0.8% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | -0.00091 | 130.0% | -0.1181% | -0.7% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | 0.00065 | 170.8% | 0.1118% | 0.7% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | 0.00055 | 193.5% | 0.1065% | 0.6% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | 0.00087 | 119.6% | 0.1044% | 0.6% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.61 | 0.14 | 0.19 |

## Trials

Trials in this window, every evaluation counted: **76,932**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
