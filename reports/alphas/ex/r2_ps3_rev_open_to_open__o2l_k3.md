# r2_ps3_rev_open_to_open__o2l_k3

Minus the residual move from the open of t-3 to 15:30 of t over sigma*sqrt(3): __k3 extended to the decision time.

Family PS, catalogue idea PS3; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=2)** | **0.95** |
| Sharpe, gross, unsmoothed | 0.90 |
| Sharpe, gross, after momentum and reversal (h=2 / h0) | 0.76 / 0.49 |
| Sharpe, gross, returns clipped at ±30% (h=2 / h0) | 0.99 / 0.94 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 58% / 12% / -1% |
| rank IC (1 session ahead), mean | 0.0044 |
| IC information ratio, annualised | 0.99 |
| IC t-stat (Newey-West, 10 lags) | 2.67 |
| years with positive IC | 80% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0044 / 2.67 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.45 |
| best-net smoothing half-life (sessions) | 10 |
| Sharpe, gross, best-net half-life | 0.83 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.13 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.35 |
| Sharpe, net, traded one session later | -0.05 |
| Sharpe, net of the cost model ($100M) | -0.82 |
| annual return, net of 5 bps | 0.52% |
| daily turnover | 20.7% |
| cost-model cost a year | 6.45% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.92% / 1.47% |
| beta to the equal-weighted market | 0.08 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.91.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.95 | 0.73 |
| best-gross half-life | 2 | 2 |
| Sharpe, gross, unsmoothed | 0.90 | 0.56 |
| residual Sharpe after momentum and reversal | 0.76 | 0.36 |
| Sharpe, gross, returns clipped at ±30% | 0.99 | 0.76 |
| rank IC x 100 | 0.44 | 0.53 |
| IC t-stat | 2.67 | 2.61 |
| P&L t-stat, gross, unsmoothed | 2.45 | 1.78 |
| Sharpe, gross, best-net half-life | 0.83 | 0.44 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.13 | 0.06 |
| best-net half-life | 10 | 20 |
| style R² | 0.68 | 0.65 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=2) | 0.95 | **0.76** | -0.02 | 1.00 | 0.89 |
| unsmoothed (h0) | 0.90 | 0.49 | 0.01 | 0.78 | 0.60 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.39 | 0.38 | 0.06 | -0.10 | 0.06 | 0.23 | -0.21 | -0.74 | -0.03 | -0.25 | 0.11 | 0.24 | 0.15 | 0.05 | -0.02 | 0.68 | -1.20 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.46 | 0.90 | -5.51% | 8.64% | 68.6% |
| 2 | -0.35 | 0.95 | -1.39% | 4.94% | 39.2% |
| 5 | -0.02 | 0.90 | -0.10% | 3.50% | 27.7% |
| 10 | 0.13 | 0.83 | 0.52% | 2.61% | 20.7% |
| 20 | 0.10 | 0.63 | 0.42% | 1.93% | 15.3% |
| 40 | -0.05 | 0.34 | -0.20% | 1.45% | 11.5% |
| 60 | -0.15 | 0.18 | -0.68% | 1.24% | 9.8% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.44 | 0.09 | 0.02 | 0.03 | -0.10 | -0.02 | -0.12 | -0.14 | -0.08 | -0.05 | 0.13 | 0.16 | 0.02 | -0.02 | -0.10 | -0.02 | 0.01 | 0.02 | -0.11 | -0.15 |

## By year

Sharpe gross / net at the best-gross half-life (h=2), unsmoothed (h0) and at the best-net half-life (h=10).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.55 | 2.30 | -0.58 | 2.82 | -2.46 | 2.15 | 0.89 |
| 2013 | 0.37 | 1.98 | -1.52 | 1.43 | -4.80 | 0.78 | -0.80 |
| 2014 | 0.35 | 0.03 | -1.97 | 0.07 | -3.57 | -0.54 | -1.47 |
| 2015 | 0.72 | 0.67 | -1.23 | 1.17 | -2.43 | -0.35 | -1.23 |
| 2016 | 0.29 | 0.33 | -1.65 | 1.03 | -2.36 | 1.14 | 0.13 |
| 2017 | 0.74 | 1.26 | -1.29 | 1.34 | -3.25 | 1.22 | -0.05 |
| 2018 | 0.44 | 1.67 | -0.71 | 1.80 | -2.38 | 0.48 | -0.69 |
| 2019 | -0.19 | -0.23 | -2.24 | -0.65 | -4.26 | 1.51 | 0.40 |
| 2020 | 1.16 | 2.06 | 1.50 | 1.86 | 0.84 | 1.48 | 1.17 |
| 2021 | -0.02 | 0.58 | -0.45 | -0.04 | -1.91 | 1.10 | 0.50 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=2), gross Sharpe 0.95

- Top 1% of name-days: 58% of the gross P&L (12% of the absolute contributions); top 10 names: -1%.
- Returns clipped at ±30%: gross Sharpe 0.99 (return a year 3.84% against 3.80%).
- Against the market: long side 2.11% a year (Sharpe 0.98), short side 1.69% (Sharpe 0.87; positive = its names lagged the market); long share 56%. Raw: long 9.96%, short -6.16%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 34% | 1.29% | 0.87 | 0.34 |
| mid | 39% | 1.48% | 0.96 | 0.34 |
| high | 27% | 1.03% | 0.66 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | -0.049% | -1.3% | 2285 |
| CWEI@2004-01-02 |  | -0.033% | -0.9% | 1340 |
| AMC@2013-12-18 | AMC | -0.033% | -0.9% | 1491 |
| GCO@2004-01-02 | GCO | 0.032% | 0.9% | 2517 |
| ICPT@2004-01-02 | ICPT | -0.029% | -0.8% | 2014 |
| INSM@2004-01-02 | INSM | 0.029% | 0.8% | 2055 |
| IPOA@2017-09-29 | SPCE | -0.028% | -0.7% | 545 |
| PLNT@2015-08-06 | PLNT | 0.026% | 0.7% | 1342 |
| SPPI@2004-01-02 | SPPI | 0.026% | 0.7% | 1592 |
| NAHC@2005-04-21 | HOLI | 0.025% | 0.7% | 2390 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2004-01-02 | ICPT | -0.00095 | 281.1% | -0.2663% | -0.7% |  |
| 2021-01-27 | GME@2004-01-02 | GME | -0.00157 | 134.8% | -0.2117% | -0.6% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | -0.00186 | 95.2% | -0.1772% | -0.5% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00060 | 295.4% | 0.1769% | 0.5% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00115 | 145.0% | 0.1673% | 0.4% |  |
| 2012-01-09 | INHX@2004-06-04 | INHX | 0.00106 | 140.1% | 0.1490% | 0.4% |  |
| 2013-07-15 | LEAP@2005-06-29 | LEAP | -0.00118 | 112.4% | -0.1321% | -0.3% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | 0.00110 | 119.6% | 0.1318% | 0.3% |  |
| 2021-01-26 | GME@2004-01-02 | GME | -0.00141 | 92.7% | -0.1308% | -0.3% |  |
| 2021-01-29 | GME@2004-01-02 | GME | -0.00186 | 67.9% | -0.1262% | -0.3% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.90

- Top 1% of name-days: 26% of the gross P&L (12% of the absolute contributions); top 10 names: -3%.
- Returns clipped at ±30%: gross Sharpe 0.94 (return a year 3.42% against 3.38%).
- Against the market: long side 1.48% a year (Sharpe 0.74), short side 1.91% (Sharpe 1.03; positive = its names lagged the market); long share 44%. Raw: long 9.33%, short -5.95%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 59% | 2.00% | 1.39 | 0.34 |
| mid | 31% | 1.05% | 0.69 | 0.34 |
| high | 10% | 0.34% | 0.24 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | -0.066% | -2.0% | 2285 |
| GCO@2004-01-02 | GCO | 0.032% | 1.0% | 2517 |
| ICPT@2004-01-02 | ICPT | -0.031% | -0.9% | 2010 |
| CWEI@2004-01-02 |  | -0.029% | -0.9% | 1336 |
| AMC@2013-12-18 | AMC | -0.029% | -0.9% | 1491 |
| KOP@2006-02-01 | KOP | 0.029% | 0.9% | 2496 |
| ZAGG@2009-11-10 | ZAGG | 0.028% | 0.8% | 1087 |
| EXAS@2004-01-02 | EXAS | -0.027% | -0.8% | 2513 |
| PBYI@2012-10-19 | PBYI | 0.027% | 0.8% | 1972 |
| MBI@2004-01-02 | MBI | -0.026% | -0.8% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00099 | 295.4% | 0.2918% | 0.9% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00097 | 230.9% | -0.2239% | -0.7% |  |
| 2014-01-09 | ICPT@2004-01-02 | ICPT | -0.00073 | 281.1% | -0.2051% | -0.6% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | -0.00189 | 95.2% | -0.1804% | -0.5% |  |
| 2021-01-27 | GME@2004-01-02 | GME | -0.00128 | 134.8% | -0.1723% | -0.5% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | 0.00085 | 193.5% | 0.1644% | 0.5% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00103 | 145.0% | 0.1497% | 0.4% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | 0.00109 | 119.6% | 0.1308% | 0.4% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | -0.00099 | 130.0% | -0.1291% | -0.4% |  |
| 2021-01-26 | GME@2004-01-02 | GME | -0.00129 | 92.7% | -0.1195% | -0.4% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.54 | 0.34 | 0.38 |

## Trials

Trials in this window, every evaluation counted: **1,206**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
