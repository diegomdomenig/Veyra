# r2_fc82_early_reporter_nowcast__big

The main in the larger half by market cap (previous session); while the firm waits for its own release of that quarter (at most 10 sessions after its expected release date); other names neutral; no position on sessions with fewer than 30 live names.

Family FU-C, catalogue idea FC82; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=40)** | **0.60** |
| Sharpe, gross, unsmoothed | 0.13 |
| Sharpe, gross, after momentum and reversal (h=40 / h0) | 0.48 / 0.10 |
| Sharpe, gross, returns clipped at ±30% (h=40 / h0) | 0.63 / 0.13 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 58% / 21% / 37% |
| rank IC (1 session ahead), mean | 0.0012 |
| IC information ratio, annualised | 0.78 |
| IC t-stat (Newey-West, 10 lags) | 1.84 |
| years with positive IC | 70% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0054 / 1.93 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.40 |
| best-net smoothing half-life (sessions) | 40 |
| Sharpe, gross, best-net half-life | 0.60 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.34 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.34 |
| Sharpe, net, traded one session later | 0.33 |
| Sharpe, net of the cost model ($100M) | 0.28 |
| annual return, net of 5 bps | 0.82% |
| daily turnover | 3.0% |
| cost-model cost a year | 0.52% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.97% / 0.51% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 50% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.92.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.60 | 0.49 |
| best-gross half-life | 40 | 40 |
| Sharpe, gross, unsmoothed | 0.13 | 0.12 |
| residual Sharpe after momentum and reversal | 0.48 | 0.45 |
| Sharpe, gross, returns clipped at ±30% | 0.63 | 0.51 |
| rank IC x 100 | 0.12 | 0.10 |
| IC t-stat | 1.84 | 1.38 |
| P&L t-stat, gross, unsmoothed | 0.40 | 0.40 |
| Sharpe, gross, best-net half-life | 0.60 | 0.49 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.34 | 0.31 |
| best-net half-life | 40 | 40 |
| style R² | 0.31 | 0.42 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=40) | 0.60 | **0.48** | 0.22 | 0.00 | 0.16 |
| unsmoothed (h0) | 0.13 | 0.10 | 0.06 | 0.01 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.08 | -0.09 | 0.25 | 0.05 | -0.05 | 0.07 | 0.35 | -0.03 | 0.36 | -0.03 | -0.30 | -0.30 | -0.29 | -0.29 | 0.31 | 0.31 | 0.43 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.71 | 0.13 | -3.20% | 3.64% | 28.9% |
| 2 | -0.36 | 0.23 | -1.43% | 2.20% | 17.4% |
| 5 | -0.11 | 0.48 | -0.35% | 1.72% | 13.6% |
| 10 | -0.24 | 0.38 | -0.69% | 1.57% | 12.5% |
| 20 | 0.27 | 0.57 | 0.68% | 0.50% | 4.0% |
| 40 | 0.34 | 0.60 | 0.82% | 0.38% | 3.0% |
| 60 | 0.33 | 0.57 | 0.81% | 0.34% | 2.7% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.12 | 0.09 | 0.05 | -0.05 | 0.08 | 0.12 | 0.12 | 0.20 | 0.13 | 0.17 | 0.13 | 0.10 | 0.07 | 0.09 | 0.02 | 0.06 | 0.06 | 0.09 | 0.08 | 0.09 |

## By year

Sharpe gross / net at the best-gross half-life (h=40), unsmoothed (h0) and at the best-net half-life (h=40).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.09 | -0.04 | -0.38 | 2.06 | 1.15 | -0.04 | -0.38 |
| 2013 | 0.23 | 0.80 | 0.47 | 1.59 | 0.49 | 0.80 | 0.47 |
| 2014 | 0.35 | 1.53 | 1.19 | 0.34 | -0.52 | 1.53 | 1.19 |
| 2015 | -0.29 | 0.94 | 0.70 | -0.20 | -1.23 | 0.94 | 0.70 |
| 2016 | -0.08 | -1.56 | -1.81 | -1.23 | -2.00 | -1.56 | -1.81 |
| 2017 | 0.25 | 0.70 | 0.38 | 0.77 | -0.25 | 0.70 | 0.38 |
| 2018 | 0.11 | 1.53 | 1.21 | -0.46 | -1.29 | 1.53 | 1.21 |
| 2019 | 0.35 | 0.48 | 0.22 | -0.11 | -0.87 | 0.48 | 0.22 |
| 2020 | 0.25 | 1.75 | 1.56 | -0.39 | -1.09 | 1.75 | 1.56 |
| 2021 | -0.10 | -0.12 | -0.34 | -0.05 | -0.76 | -0.12 | -0.34 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=40), gross Sharpe 0.60

- Top 1% of name-days: 58% of the gross P&L (21% of the absolute contributions); top 10 names: 37%.
- Returns clipped at ±30%: gross Sharpe 0.63 (return a year 1.53% against 1.46%).
- Against the market: long side 0.97% a year (Sharpe 0.32), short side 0.51% (Sharpe 0.22; positive = its names lagged the market); long share 65%. Raw: long 8.83%, short -7.37%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -6% | -0.08% | -0.34 | 0.03 |
| mid | -7% | -0.11% | -0.09 | 0.33 |
| high | 113% | 1.65% | 0.78 | 0.64 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| PANW@2012-07-20 | PANW | 0.214% | 14.7% | 1874 |
| FIVE@2012-07-19 | FIVE | -0.203% | -13.9% | 1368 |
| SAI@2006-10-13 | LDOS | -0.153% | -10.5% | 2517 |
| CRM@2004-06-23 | CRM | 0.146% | 10.0% | 2517 |
| NTAP@2004-01-02 | NTAP | 0.139% | 9.5% | 2517 |
| WDAY@2012-10-12 | WDAY | 0.133% | 9.1% | 1870 |
| PSTG@2015-10-07 | PSTG | 0.130% | 8.9% | 1054 |
| ANET@2014-06-06 | ANET | 0.125% | 8.6% | 1623 |
| BRCD@2004-01-02 |  | 0.125% | 8.6% | 1384 |
| DE@2004-01-02 | DE | -0.119% | -8.2% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2015-12-07 | GMCR@2004-01-02 | GMCR | -0.00747 | 71.9% | -0.5374% | -3.7% |  |
| 2017-09-08 | SAIC@2013-09-30 | SAIC | -0.02744 | -18.2% | 0.4998% | 3.4% |  |
| 2013-07-25 | FB@2012-05-18 | FB | 0.01572 | 29.6% | 0.4653% | 3.2% |  |
| 2020-03-24 | DXC@2017-04-03 | DXC | -0.01134 | 40.2% | -0.4562% | -3.1% |  |
| 2013-12-03 | SAI@2006-10-13 | LDOS | -0.03093 | -14.7% | 0.4537% | 3.1% |  |
| 2019-06-06 | CIEN@2004-01-02 | CIEN | 0.01644 | 26.8% | 0.4402% | 3.0% |  |
| 2018-06-07 | FIVE@2012-07-19 | FIVE | -0.01954 | 21.9% | -0.4273% | -2.9% |  |
| 2015-11-02 | HPQ@2004-01-02 | HPQ | -0.00810 | -48.7% | 0.3946% | 2.7% |  |
| 2019-08-09 | DXC@2017-04-03 | DXC | -0.01284 | -30.5% | 0.3913% | 2.7% |  |
| 2020-03-19 | DXC@2017-04-03 | DXC | -0.01135 | 33.9% | -0.3851% | -2.6% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.13

- Top 1% of name-days: -32% of the gross P&L (22% of the absolute contributions); top 10 names: 97%.
- Returns clipped at ±30%: gross Sharpe 0.13 (return a year 0.57% against 0.56%).
- Against the market: long side 0.13% a year (Sharpe 0.03), short side 0.41% (Sharpe 0.10; positive = its names lagged the market); long share 24%. Raw: long 4.27%, short -3.71%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -25% | -0.14% | -0.25 | 0.01 |
| mid | 148% | 0.83% | 0.35 | 0.15 |
| high | -23% | -0.13% | -0.03 | 0.34 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| NTAP@2004-01-02 | NTAP | 0.408% | 72.5% | 735 |
| ESTC@2018-10-05 | ESTC | 0.328% | 58.3% | 120 |
| NUAN@2004-01-02 | NUAN | -0.328% | -58.3% | 459 |
| OLLI@2015-07-16 | OLLI | -0.300% | -53.3% | 295 |
| MRVL@2004-01-02 | MRVL | -0.221% | -39.3% | 784 |
| BURL@2013-10-02 | BURL | 0.220% | 39.1% | 413 |
| VEEV@2013-10-16 | VEEV | 0.214% | 38.1% | 488 |
| KMRT@2004-01-02 | SHLD | 0.210% | 37.3% | 245 |
| AVGO@2009-08-06 | AVGO | 0.207% | 36.8% | 934 |
| ZM@2019-04-18 | ZM | -0.193% | -34.4% | 125 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-09-01 | ZM@2019-04-18 | ZM | -0.06248 | 40.8% | -2.5480% | -45.3% |  |
| 2016-05-25 | CSC@2004-01-02 | CSC | 0.04998 | 42.1% | 2.1028% | 37.4% |  |
| 2019-08-09 | DXC@2017-04-03 | DXC | -0.05348 | -30.5% | 1.6297% | 29.0% |  |
| 2020-09-03 | CIEN@2004-01-02 | CIEN | 0.06563 | -24.3% | -1.5962% | -28.4% |  |
| 2019-08-29 | OLLI@2015-07-16 | OLLI | 0.05702 | -27.5% | -1.5698% | -27.9% |  |
| 2021-08-27 | BILL@2019-12-12 | BILL | -0.05073 | 29.6% | -1.5036% | -26.8% |  |
| 2012-11-16 | KMRT@2004-01-02 | SHLD | -0.07848 | -18.8% | 1.4748% | 26.2% |  |
| 2016-03-03 | CIEN@2004-01-02 | CIEN | -0.07805 | -18.0% | 1.4020% | 25.0% |  |
| 2016-07-21 | EBAY@2004-01-02 | EBAY | -0.12544 | 10.9% | -1.3664% | -24.3% |  |
| 2019-11-12 | DXC@2017-04-03 | DXC | -0.06792 | 19.9% | -1.3515% | -24.1% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.12 | 0.15 | 0.14 |

## Trials

Trials in this window, every evaluation counted: **89,959**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
