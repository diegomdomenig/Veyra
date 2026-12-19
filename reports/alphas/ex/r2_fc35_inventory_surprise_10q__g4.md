# r2_fc35_inventory_surprise_10q__g4

-(G4(inventory) - G4(revenue_q)), last year's values public by the 10-Q; SIC 20-39 or 50-59 and inventory / assets > 5%; DECAY 40; other names neutral; no position on sessions with fewer than 30 live names (FC35 c).

Family FU-C, catalogue idea FC35; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=40)** | **0.45** |
| Sharpe, gross, unsmoothed | 0.36 |
| Sharpe, gross, after momentum and reversal (h=40 / h0) | 0.28 / 0.19 |
| Sharpe, gross, returns clipped at ±30% (h=40 / h0) | 0.49 / 0.48 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -68% / 13% / 31% |
| rank IC (1 session ahead), mean | 0.0021 |
| IC information ratio, annualised | 1.24 |
| IC t-stat (Newey-West, 10 lags) | 3.72 |
| years with positive IC | 90% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0055 / 4.04 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.12 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.45 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.20 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.19 |
| Sharpe, net, traded one session later | 0.21 |
| Sharpe, net of the cost model ($100M) | -0.09 |
| annual return, net of 5 bps | 0.47% |
| daily turnover | 2.7% |
| cost-model cost a year | 1.02% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.50% / -0.46% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.94.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.45 | 0.45 |
| best-gross half-life | 40 | 0 |
| Sharpe, gross, unsmoothed | 0.36 | 0.45 |
| residual Sharpe after momentum and reversal | 0.28 | 0.45 |
| Sharpe, gross, returns clipped at ±30% | 0.49 | 0.51 |
| rank IC x 100 | 0.21 | 0.26 |
| IC t-stat | 3.72 | 4.31 |
| P&L t-stat, gross, unsmoothed | 1.12 | 1.38 |
| Sharpe, gross, best-net half-life | 0.45 | 0.40 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.20 | 0.19 |
| best-net half-life | 60 | 40 |
| style R² | 0.34 | 0.42 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=40) | 0.45 | **0.28** | 0.29 | 0.01 | 0.32 |
| unsmoothed (h0) | 0.36 | 0.19 | 0.30 | 0.01 | 0.27 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.02 | -0.09 | -0.00 | -0.01 | 0.01 | -0.04 | 0.49 | -0.02 | 0.06 | 0.18 | -0.17 | -0.16 | -0.00 | -0.03 | 0.24 | 0.34 | -0.10 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.42 | 0.36 | -1.09% | 1.79% | 14.2% |
| 2 | -0.27 | 0.31 | -0.67% | 1.20% | 9.5% |
| 5 | -0.08 | 0.39 | -0.19% | 0.88% | 7.0% |
| 10 | 0.08 | 0.45 | 0.18% | 0.62% | 4.9% |
| 20 | 0.15 | 0.44 | 0.35% | 0.45% | 3.6% |
| 40 | 0.19 | 0.45 | 0.45% | 0.37% | 2.9% |
| 60 | 0.20 | 0.45 | 0.47% | 0.34% | 2.7% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.21 | 0.19 | 0.16 | 0.16 | 0.18 | 0.19 | 0.20 | 0.20 | 0.21 | 0.21 | 0.18 | 0.19 | 0.21 | 0.22 | 0.23 | 0.22 | 0.24 | 0.24 | 0.24 | 0.24 |

## By year

Sharpe gross / net at the best-gross half-life (h=40), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.29 | 1.56 | 1.22 | 2.35 | 1.33 | 1.51 | 1.19 |
| 2013 | 0.02 | 0.71 | 0.29 | -0.63 | -1.79 | 0.89 | 0.50 |
| 2014 | 0.48 | 0.85 | 0.47 | 1.48 | 0.46 | 0.66 | 0.30 |
| 2015 | 0.33 | 1.11 | 0.78 | 1.67 | 0.69 | 1.09 | 0.79 |
| 2016 | 0.01 | -1.01 | -1.33 | -0.85 | -1.69 | -0.83 | -1.13 |
| 2017 | 0.49 | 1.61 | 1.27 | 1.78 | 0.65 | 1.67 | 1.36 |
| 2018 | 0.29 | 1.05 | 0.77 | 2.10 | 1.15 | 0.99 | 0.72 |
| 2019 | 0.00 | 0.01 | -0.24 | -1.22 | -2.07 | 0.01 | -0.22 |
| 2020 | -0.12 | -0.93 | -1.09 | -1.09 | -1.54 | -0.98 | -1.14 |
| 2021 | 0.35 | 1.69 | 1.46 | 0.78 | 0.11 | 1.46 | 1.25 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=40), gross Sharpe 0.45

- Top 1% of name-days: -68% of the gross P&L (13% of the absolute contributions); top 10 names: 31%.
- Returns clipped at ±30%: gross Sharpe 0.49 (return a year 1.15% against 1.06%).
- Against the market: long side 1.48% a year (Sharpe 0.68), short side -0.43% (Sharpe -0.22; positive = its names lagged the market); long share 141%. Raw: long 9.36%, short -8.30%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -6% | -0.06% | -0.05 | 0.37 |
| mid | 80% | 0.85% | 0.69 | 0.32 |
| high | 26% | 0.27% | 0.26 | 0.31 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | -0.111% | -10.5% | 2285 |
| SPWRA@2008-09-30 | SPWR | 0.103% | 9.7% | 2315 |
| UCTT@2004-03-25 | UCTT | 0.089% | 8.4% | 1196 |
| CPS@2013-10-17 | CPS | 0.089% | 8.4% | 1412 |
| TSLA@2010-06-29 | TSLA | 0.084% | 8.0% | 2478 |
| TNDM@2013-11-14 | TNDM | 0.080% | 7.5% | 903 |
| CENX@2004-01-02 | CENX | -0.077% | -7.3% | 1926 |
| NVCR@2015-10-02 | NVCR | 0.076% | 7.1% | 1113 |
| SOLR@2008-07-24 |  | 0.072% | 6.8% | 398 |
| KOP@2006-02-01 | KOP | -0.071% | -6.7% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-01-27 | GME@2004-01-02 | GME | -0.00231 | 134.8% | -0.3120% | -2.9% |  |
| 2014-10-06 | SOLR@2008-07-24 | GTAT | -0.00336 | -92.8% | 0.3112% | 2.9% | yes |
| 2021-02-24 | GME@2004-01-02 | GME | -0.00296 | 103.9% | -0.3078% | -2.9% |  |
| 2021-10-11 | FLXN@2014-02-12 | FLXN | 0.00477 | 58.7% | 0.2798% | 2.6% |  |
| 2020-09-03 | AKBA@2014-03-20 | AKBA | 0.00363 | -73.5% | -0.2669% | -2.5% |  |
| 2015-12-10 | BLT@2004-01-02 | BLT | -0.00269 | 84.2% | -0.2261% | -2.1% |  |
| 2020-03-19 | GES@2004-01-02 | GES | 0.00174 | 124.5% | 0.2160% | 2.0% |  |
| 2021-06-02 | KOSS@2004-01-02 | KOSS | -0.00304 | 68.6% | -0.2088% | -2.0% |  |
| 2020-01-31 | NAV@2004-01-02 | NAV | 0.00398 | 52.1% | 0.2073% | 2.0% |  |
| 2021-01-26 | GME@2004-01-02 | GME | -0.00215 | 92.7% | -0.1989% | -1.9% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.36

- Top 1% of name-days: -123% of the gross P&L (13% of the absolute contributions); top 10 names: -79%.
- Returns clipped at ±30%: gross Sharpe 0.48 (return a year 1.21% against 0.95%).
- Against the market: long side 0.79% a year (Sharpe 0.32), short side 0.15% (Sharpe 0.06; positive = its names lagged the market); long share 84%. Raw: long 8.67%, short -7.72%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 94% | 0.89% | 0.57 | 0.36 |
| mid | -15% | -0.14% | -0.10 | 0.32 |
| high | 21% | 0.20% | 0.13 | 0.31 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | -0.417% | -44.0% | 1458 |
| PLCE@2004-01-02 | PLCE | -0.127% | -13.4% | 1595 |
| FCEL@2004-01-02 | FCEL | 0.112% | 11.9% | 158 |
| SMTC@2004-01-02 | SMTC | -0.109% | -11.5% | 1607 |
| UNFI@2004-01-02 | UNFI | -0.105% | -11.1% | 1491 |
| FINL@2004-01-02 |  | -0.104% | -10.9% | 1023 |
| INVN@2011-11-16 | INVN | -0.098% | -10.4% | 679 |
| CONN@2004-01-02 | CONN | 0.096% | 10.1% | 1203 |
| SOLR@2008-07-24 | GTAT | 0.090% | 9.5% | 179 |
| TGI@2004-01-02 | TGI | -0.088% | -9.3% | 1599 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-01-27 | GME@2004-01-02 | GME | -0.01679 | 134.8% | -2.2644% | -23.9% |  |
| 2021-01-26 | GME@2004-01-02 | GME | -0.01383 | 92.7% | -1.2821% | -13.5% |  |
| 2021-01-29 | GME@2004-01-02 | GME | -0.01531 | 67.9% | -1.0390% | -11.0% |  |
| 2021-01-28 | GME@2004-01-02 | GME | -0.01842 | -44.3% | 0.8156% | 8.6% |  |
| 2021-02-02 | GME@2004-01-02 | GME | -0.01232 | -60.0% | 0.7392% | 7.8% |  |
| 2014-10-06 | SOLR@2008-07-24 | GTAT | -0.00647 | -92.8% | 0.6006% | 6.3% | yes |
| 2021-01-22 | GME@2004-01-02 | GME | -0.01159 | 51.1% | -0.5919% | -6.3% |  |
| 2020-01-31 | NAV@2004-01-02 | NAV | 0.01128 | 52.1% | 0.5884% | 6.2% |  |
| 2012-07-30 | SGR@2004-01-02 | SHAW | -0.01023 | 55.5% | -0.5674% | -6.0% |  |
| 2021-01-27 | BBBY@2004-01-02 | BBBY | 0.01024 | 43.4% | 0.4448% | 4.7% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.22 | 0.23 | 0.19 |

## Trials

Trials in this window, every evaluation counted: **84,912**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
