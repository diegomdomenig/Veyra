# r2_ps18_lowvol_move_rev__1530_mirror

Mirror at 15:30.

Family PS, catalogue idea PS18; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=2)** | **0.96** |
| Sharpe, gross, unsmoothed | 0.74 |
| Sharpe, gross, after momentum and reversal (h=2 / h0) | 0.64 / 0.26 |
| Sharpe, gross, returns clipped at ±30% (h=2 / h0) | 1.01 / 0.80 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 50% / 13% / -5% |
| rank IC (1 session ahead), mean | 0.0044 |
| IC information ratio, annualised | 1.06 |
| IC t-stat (Newey-West, 10 lags) | 2.81 |
| years with positive IC | 80% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0044 / 2.80 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.05 |
| best-net smoothing half-life (sessions) | 10 |
| Sharpe, gross, best-net half-life | 0.84 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.02 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.59 |
| Sharpe, net, traded one session later | -0.13 |
| Sharpe, net of the cost model ($100M) | -1.11 |
| annual return, net of 5 bps | 0.09% |
| daily turnover | 23.9% |
| cost-model cost a year | 7.51% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.93% / 1.42% |
| beta to the equal-weighted market | 0.08 |
| universe coverage | 98% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.91.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.96 | 0.69 |
| best-gross half-life | 2 | 2 |
| Sharpe, gross, unsmoothed | 0.74 | 0.38 |
| residual Sharpe after momentum and reversal | 0.64 | 0.22 |
| Sharpe, gross, returns clipped at ±30% | 1.01 | 0.74 |
| rank IC x 100 | 0.44 | 0.51 |
| IC t-stat | 2.81 | 2.68 |
| P&L t-stat, gross, unsmoothed | 2.05 | 1.20 |
| Sharpe, gross, best-net half-life | 0.84 | 0.43 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.02 | -0.00 |
| best-net half-life | 10 | 20 |
| style R² | 0.71 | 0.65 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=2) | 0.96 | **0.64** | -0.02 | 0.96 | 0.86 |
| unsmoothed (h0) | 0.74 | 0.26 | 0.01 | 0.66 | 0.49 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.39 | 0.38 | 0.05 | -0.09 | 0.07 | 0.25 | -0.21 | -0.75 | -0.01 | -0.27 | 0.12 | 0.25 | 0.15 | 0.16 | 0.00 | 0.71 | -1.53 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -2.01 | 0.74 | -7.04% | 9.38% | 74.5% |
| 2 | -0.59 | 0.96 | -2.28% | 5.73% | 45.5% |
| 5 | -0.16 | 0.92 | -0.65% | 4.04% | 32.1% |
| 10 | 0.02 | 0.84 | 0.09% | 3.01% | 23.9% |
| 20 | 0.02 | 0.63 | 0.08% | 2.22% | 17.6% |
| 40 | -0.11 | 0.33 | -0.48% | 1.66% | 13.1% |
| 60 | -0.21 | 0.17 | -0.92% | 1.42% | 11.3% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.44 | 0.17 | 0.09 | -0.02 | -0.07 | -0.03 | 0.03 | -0.09 | -0.18 | -0.09 | 0.07 | 0.21 | 0.08 | -0.04 | -0.06 | -0.05 | 0.05 | 0.03 | 0.03 | -0.13 |

## By year

Sharpe gross / net at the best-gross half-life (h=2), unsmoothed (h0) and at the best-net half-life (h=10).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.54 | 2.79 | -0.74 | 2.41 | -3.84 | 2.40 | 0.93 |
| 2013 | 0.30 | 1.92 | -2.10 | 0.91 | -5.78 | 0.82 | -1.02 |
| 2014 | 0.46 | -0.05 | -2.44 | -0.21 | -4.42 | -0.53 | -1.60 |
| 2015 | 0.57 | 0.50 | -1.78 | 0.53 | -3.74 | -0.41 | -1.42 |
| 2016 | 0.41 | 0.61 | -1.76 | 1.45 | -2.36 | 1.14 | -0.08 |
| 2017 | 0.65 | 1.18 | -1.81 | 1.13 | -4.07 | 1.07 | -0.38 |
| 2018 | 0.49 | 1.99 | -0.80 | 1.83 | -2.98 | 0.81 | -0.57 |
| 2019 | -0.13 | -0.29 | -2.63 | -0.84 | -5.00 | 1.44 | 0.15 |
| 2020 | 1.30 | 2.13 | 1.46 | 1.85 | 0.65 | 1.59 | 1.23 |
| 2021 | -0.18 | 0.26 | -0.96 | -0.56 | -2.74 | 0.82 | 0.12 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=2), gross Sharpe 0.96

- Top 1% of name-days: 50% of the gross P&L (13% of the absolute contributions); top 10 names: -5%.
- Returns clipped at ±30%: gross Sharpe 1.01 (return a year 3.79% against 3.70%).
- Against the market: long side 1.97% a year (Sharpe 0.98), short side 1.72% (Sharpe 0.88; positive = its names lagged the market); long share 53%. Raw: long 9.85%, short -6.15%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 36% | 1.31% | 1.00 | 0.32 |
| mid | 38% | 1.39% | 0.88 | 0.34 |
| high | 27% | 0.99% | 0.62 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | -0.068% | -1.8% | 2285 |
| IPOA@2017-09-29 | SPCE | -0.033% | -0.9% | 545 |
| ICPT@2012-10-11 | ICPT | -0.033% | -0.9% | 2014 |
| CWEI@2004-01-02 |  | -0.032% | -0.9% | 1340 |
| AMC@2013-12-18 | AMC | -0.031% | -0.8% | 1491 |
| INSM@2004-01-02 | INSM | 0.028% | 0.8% | 2055 |
| AVII@2004-01-02 | SRPT | -0.028% | -0.8% | 2328 |
| CHRS@2014-11-06 | CHRS | 0.028% | 0.8% | 1491 |
| HOLI@2008-08-01 | HOLI | 0.027% | 0.7% | 2390 |
| SGMS@2004-01-02 | SGMS | -0.026% | -0.7% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00096 | 281.1% | -0.2694% | -0.7% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00087 | 295.4% | 0.2563% | 0.7% |  |
| 2021-01-27 | GME@2004-01-02 | GME | -0.00168 | 134.8% | -0.2259% | -0.6% |  |
| 2012-01-09 | INHX@2004-06-04 | INHX | 0.00150 | 140.1% | 0.2096% | 0.6% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | -0.00205 | 95.2% | -0.1948% | -0.5% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00120 | 145.0% | 0.1734% | 0.5% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | 0.00135 | 119.6% | 0.1612% | 0.4% |  |
| 2013-07-15 | LEAP@2005-06-29 | LEAP | -0.00141 | 112.4% | -0.1582% | -0.4% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.00110 | 130.4% | 0.1434% | 0.4% |  |
| 2021-01-26 | GME@2004-01-02 | GME | -0.00153 | 92.7% | -0.1417% | -0.4% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.74

- Top 1% of name-days: 6% of the gross P&L (12% of the absolute contributions); top 10 names: -7%.
- Returns clipped at ±30%: gross Sharpe 0.80 (return a year 2.71% against 2.59%).
- Against the market: long side 0.93% a year (Sharpe 0.51), short side 1.66% (Sharpe 0.92; positive = its names lagged the market); long share 36%. Raw: long 8.82%, short -6.23%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 68% | 1.75% | 1.39 | 0.33 |
| mid | 27% | 0.69% | 0.46 | 0.34 |
| high | 6% | 0.14% | 0.10 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | -0.082% | -3.2% | 2285 |
| ICPT@2012-10-11 | ICPT | -0.038% | -1.5% | 2013 |
| PBYI@2012-10-19 | PBYI | 0.030% | 1.1% | 1951 |
| IPOA@2017-09-29 | SPCE | -0.029% | -1.1% | 545 |
| AMC@2013-12-18 | AMC | -0.029% | -1.1% | 1491 |
| HNI@2004-01-02 | HNI | 0.028% | 1.1% | 2517 |
| HOLI@2008-08-01 | HOLI | 0.027% | 1.0% | 2390 |
| ZONA@2004-01-02 | RPRX | -0.027% | -1.0% | 674 |
| ASPS@2009-08-10 | ASPS | -0.026% | -1.0% | 2185 |
| AVII@2004-01-02 | SRPT | -0.026% | -1.0% | 2327 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00096 | 295.4% | 0.2848% | 1.1% |  |
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00088 | 281.1% | -0.2466% | -1.0% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00089 | 230.9% | -0.2062% | -0.8% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | 0.00092 | 193.5% | 0.1777% | 0.7% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | -0.00185 | 95.2% | -0.1764% | -0.7% |  |
| 2021-01-27 | GME@2004-01-02 | GME | -0.00127 | 134.8% | -0.1718% | -0.7% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00110 | 145.0% | 0.1591% | 0.6% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | 0.00111 | 119.6% | 0.1326% | 0.5% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | -0.00100 | 130.0% | -0.1305% | -0.5% |  |
| 2021-02-24 | GME@2004-01-02 | GME | -0.00121 | 103.9% | -0.1254% | -0.5% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.52 | 0.32 | 0.45 |

## Trials

Trials in this window, every evaluation counted: **17,642**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
