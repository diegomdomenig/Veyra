# r2_ma15_overnight_macro_gap__mon

Overnight macro gap: the move a stock's within-industry joint exposures to market-purged DUR, CRD, OIL, GLD and USD imply from today's overnight ETF moves, the part not in its own open: main only on Mondays and sessions after a holiday (more than one calendar day since the previous session); flat otherwise.

Family MA, catalogue idea MA15; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=2)** | **0.36** |
| Sharpe, gross, unsmoothed | 0.36 |
| Sharpe, gross, after momentum and reversal (h=2 / h0) | 0.32 / 0.37 |
| Sharpe, gross, returns clipped at ±30% (h=2 / h0) | 0.35 / 0.33 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -34% / 12% / -0% |
| rank IC (1 session ahead), mean | 0.0029 |
| IC information ratio, annualised | 0.92 |
| IC t-stat (Newey-West, 10 lags) | 1.29 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0032 / 1.26 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.18 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.36 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.05 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.89 |
| Sharpe, net, traded one session later | -0.11 |
| Sharpe, net of the cost model ($100M) | -0.50 |
| annual return, net of 5 bps | -0.09% |
| daily turnover | 4.2% |
| cost-model cost a year | 1.39% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.65% / 0.02% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 22% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.73.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.36 | 0.35 |
| best-gross half-life | 2 | 2 |
| Sharpe, gross, unsmoothed | 0.36 | 0.25 |
| residual Sharpe after momentum and reversal | 0.32 | 0.48 |
| Sharpe, gross, returns clipped at ±30% | 0.35 | 0.36 |
| rank IC x 100 | 0.29 | 0.33 |
| IC t-stat | 1.29 | 1.14 |
| P&L t-stat, gross, unsmoothed | 1.18 | 0.83 |
| Sharpe, gross, best-net half-life | 0.36 | 0.11 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.05 | -0.13 |
| best-net half-life | 60 | 60 |
| style R² | 0.36 | 0.62 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=2) | 0.36 | **0.32** | 0.07 | -0.01 | 0.03 |
| unsmoothed (h0) | 0.36 | 0.37 | -0.00 | -0.00 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.12 | -0.25 | 0.09 | -0.06 | 0.11 | -0.06 | 0.38 | 0.05 | 0.37 | -0.05 | -0.25 | -0.39 | -0.22 | -0.30 | 0.22 | 0.36 | -0.10 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -5.18 | 0.36 | -5.16% | 5.44% | 43.1% |
| 2 | -0.89 | 0.36 | -1.76% | 2.22% | 17.6% |
| 5 | -0.72 | 0.16 | -1.41% | 1.47% | 11.7% |
| 10 | -0.61 | 0.06 | -1.20% | 1.07% | 8.5% |
| 20 | -0.40 | 0.14 | -0.77% | 0.79% | 6.2% |
| 40 | -0.21 | 0.23 | -0.41% | 0.60% | 4.7% |
| 60 | -0.05 | 0.36 | -0.09% | 0.52% | 4.2% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.29 | -0.25 | 0.12 | 0.36 | 0.06 | -0.12 | 0.15 | 0.16 | -0.04 | -0.02 | 0.25 | 0.12 | 0.59 | -0.11 | 0.08 | -0.26 | -0.07 | 0.07 | -0.13 | -0.22 |

## By year

Sharpe gross / net at the best-gross half-life (h=2), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.15 | 1.97 | -0.40 | 0.85 | -7.94 | 0.86 | 0.19 |
| 2013 | -0.08 | 0.24 | -2.36 | 0.25 | -10.46 | -0.46 | -1.16 |
| 2014 | -0.09 | 1.60 | -0.49 | -0.07 | -10.63 | 1.51 | 0.96 |
| 2015 | 1.17 | 2.97 | 2.12 | 1.11 | -2.86 | 1.73 | 1.47 |
| 2016 | 1.15 | 0.75 | -0.31 | 0.70 | -3.59 | -0.64 | -0.85 |
| 2017 | -0.63 | -1.56 | -3.23 | -0.90 | -8.25 | 0.88 | 0.48 |
| 2018 | 0.95 | 0.83 | -1.18 | 0.59 | -6.69 | 0.01 | -0.50 |
| 2019 | -0.22 | -0.99 | -2.45 | -0.08 | -5.00 | -0.69 | -1.42 |
| 2020 | 0.96 | -0.01 | -0.67 | 1.03 | -3.17 | 0.63 | 0.27 |
| 2021 | -0.44 | -1.54 | -2.55 | -0.60 | -5.05 | -0.01 | -0.46 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=2), gross Sharpe 0.36

- Top 1% of name-days: -34% of the gross P&L (12% of the absolute contributions); top 10 names: -0%.
- Returns clipped at ±30%: gross Sharpe 0.35 (return a year 0.68% against 0.71%).
- Against the market: long side 0.90% a year (Sharpe 0.70), short side -0.20% (Sharpe -0.15; positive = its names lagged the market); long share 128%. Raw: long 8.78%, short -8.07%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -16% | -0.11% | -0.13 | 0.31 |
| mid | 53% | 0.37% | 0.38 | 0.33 |
| high | 63% | 0.45% | 0.46 | 0.37 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| SM@2004-01-02 | SM | -0.038% | -5.4% | 2307 |
| CJES@2011-07-29 | CJES | 0.032% | 4.5% | 498 |
| BLUE@2013-06-19 | BLUE | 0.031% | 4.4% | 1547 |
| GMS@2016-05-26 | GMS | -0.030% | -4.2% | 773 |
| SLB@2004-01-02 | SLB | 0.029% | 4.1% | 2517 |
| TTWO@2004-01-02 | TTWO | 0.028% | 4.0% | 2517 |
| ATW@2004-01-02 |  | 0.028% | 4.0% | 1469 |
| AXK@2004-01-02 | AXDX | -0.028% | -3.9% | 979 |
| PETD@2004-01-02 | PDCE | -0.027% | -3.8% | 2517 |
| NVDA@2004-01-02 | NVDA | -0.026% | -3.7% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2015-05-06 | GEVA@2011-11-04 | GEVA | 0.00140 | 112.2% | 0.1574% | 2.2% |  |
| 2016-09-16 | NVAX@2004-01-02 | NVAX | 0.00167 | -84.5% | -0.1415% | -2.0% | yes |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | 0.00096 | 146.0% | 0.1396% | 2.0% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00074 | 171.6% | 0.1270% | 1.8% |  |
| 2020-03-19 | NCMI@2007-02-08 | NCMI | -0.00195 | 62.4% | -0.1215% | -1.7% |  |
| 2020-03-09 | SM@2004-01-02 | SM | 0.00184 | -61.3% | -0.1127% | -1.6% |  |
| 2021-02-24 | GME@2004-01-02 | GME | -0.00108 | 103.9% | -0.1118% | -1.6% |  |
| 2021-11-18 | DRNA@2014-01-30 | DRNA | -0.00130 | 78.7% | -0.1021% | -1.4% |  |
| 2015-12-10 | BLT@2004-01-02 | BLT | -0.00121 | 84.2% | -0.1016% | -1.4% |  |
| 2012-06-22 | HNR@2004-01-02 | HNR | -0.00104 | 86.9% | -0.0904% | -1.3% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.36

- Top 1% of name-days: 18% of the gross P&L (10% of the absolute contributions); top 10 names: 10%.
- Returns clipped at ±30%: gross Sharpe 0.33 (return a year 0.31% against 0.33%).
- Against the market: long side 0.29% a year (Sharpe 0.50), short side 0.04% (Sharpe 0.07; positive = its names lagged the market); long share 88%. Raw: long 2.79%, short -2.46%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -5% | -0.02% | -0.04 | 0.07 |
| mid | 17% | 0.06% | 0.14 | 0.07 |
| high | 88% | 0.29% | 0.61 | 0.08 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| AMC@2013-12-18 | AMC | 0.016% | 4.9% | 256 |
| FOLD@2007-05-31 | FOLD | 0.014% | 4.2% | 317 |
| PTLA@2013-05-22 | PTLA | 0.013% | 3.9% | 242 |
| NKTR@2004-01-02 | NKTR | 0.012% | 3.8% | 548 |
| SNHY@2004-01-02 | HLIO | 0.012% | 3.7% | 548 |
| IMAX@2004-01-02 | IMAX | -0.012% | -3.7% | 548 |
| MTDR@2012-02-02 | MTDR | -0.012% | -3.6% | 362 |
| BYD@2004-01-02 | BYD | -0.012% | -3.5% | 548 |
| CNK@2007-04-24 | CNK | -0.011% | -3.4% | 548 |
| DOW@2004-01-02 | DD | 0.011% | 3.4% | 548 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-06-02 | AMC@2013-12-18 | AMC | 0.00149 | 95.2% | 0.1424% | 4.3% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | 0.00090 | 130.0% | 0.1168% | 3.5% |  |
| 2021-02-02 | GME@2004-01-02 | GME | -0.00133 | -60.0% | 0.0798% | 2.4% |  |
| 2013-11-12 | VNDA@2006-04-12 | VNDA | 0.00075 | 95.9% | 0.0723% | 2.2% |  |
| 2016-06-14 | DPII@2004-01-02 | INFI | 0.00099 | -69.2% | -0.0682% | -2.1% |  |
| 2017-04-04 | GNCMA@2004-01-02 | GNCMA | 0.00103 | 62.4% | 0.0644% | 1.9% |  |
| 2020-03-17 | PCR@2004-01-02 | TPC | 0.00132 | -45.4% | -0.0599% | -1.8% |  |
| 2021-06-02 | BBBY@2004-01-02 | BBBY | 0.00095 | 62.1% | 0.0591% | 1.8% |  |
| 2015-10-27 | RAD@2004-01-02 | RAD | 0.00129 | 42.6% | 0.0551% | 1.7% |  |
| 2021-07-20 | ARDX@2014-06-19 | ARDX | 0.00071 | -73.9% | -0.0522% | -1.6% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.13 | 0.29 | 0.37 |

## Trials

Trials in this window, every evaluation counted: **24,068**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
