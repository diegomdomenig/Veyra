# r2_fl28_rare_item_reaction_drift__rare

FL28 rare leg only: sum of z0 over non-earnings 8-Ks whose item surprisal rank u is above 2/3 (rarity for the firm, see the main), held sessions t0+1 .. t0+10.

Family FL, catalogue idea FL28; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.38** |
| Sharpe, gross, unsmoothed | 0.19 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.39 / 0.41 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.28 / 0.25 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 7% / 15% / 40% |
| rank IC (1 session ahead), mean | -0.0004 |
| IC information ratio, annualised | -0.09 |
| IC t-stat (Newey-West, 10 lags) | -0.32 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 91% |
| event IC (scored names only), mean / t-stat | 0.0013 / 0.80 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.65 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.38 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.26 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.26 |
| Sharpe, net, traded one session later | -0.26 |
| Sharpe, net of the cost model ($100M) | -0.92 |
| annual return, net of 5 bps | -0.32% |
| daily turnover | 4.2% |
| cost-model cost a year | 1.34% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.20% / 0.27% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.97.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.38 | 0.34 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | 0.19 | 0.16 |
| residual Sharpe after momentum and reversal | 0.39 | 0.48 |
| Sharpe, gross, returns clipped at ±30% | 0.28 | 0.25 |
| rank IC x 100 | -0.04 | -0.08 |
| IC t-stat | -0.32 | -0.69 |
| P&L t-stat, gross, unsmoothed | 0.65 | 0.53 |
| Sharpe, gross, best-net half-life | 0.38 | 0.34 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.26 | -0.24 |
| best-net half-life | 60 | 60 |
| style R² | 0.14 | 0.19 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.38 | **0.39** | 0.09 | -0.05 | 0.13 |
| unsmoothed (h0) | 0.19 | 0.41 | 0.03 | -0.16 | 0.08 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.13 | -0.18 | 0.02 | 0.03 | -0.04 | -0.12 | 0.31 | 0.12 | 0.11 | 0.11 | -0.14 | -0.14 | -0.10 | -0.12 | 0.08 | 0.14 | -0.15 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.62 | 0.19 | -3.42% | 3.57% | 28.4% |
| 2 | -1.31 | 0.20 | -2.42% | 2.54% | 20.1% |
| 5 | -1.01 | 0.31 | -1.65% | 1.91% | 15.2% |
| 10 | -0.76 | 0.34 | -1.10% | 1.35% | 10.7% |
| 20 | -0.53 | 0.36 | -0.68% | 0.90% | 7.1% |
| 40 | -0.35 | 0.36 | -0.43% | 0.62% | 4.9% |
| 60 | -0.26 | 0.38 | -0.32% | 0.53% | 4.2% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.04 | -0.23 | -0.14 | -0.21 | -0.16 | -0.09 | -0.05 | 0.03 | -0.01 | -0.09 | -0.07 | -0.10 | -0.12 | -0.14 | -0.05 | -0.03 | -0.06 | 0.00 | 0.10 | 0.12 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.41 | -0.66 | -1.45 | -0.95 | -3.23 | -0.66 | -1.45 |
| 2013 | 0.28 | 1.25 | 0.36 | 1.55 | -1.05 | 1.25 | 0.36 |
| 2014 | -0.04 | 2.41 | 1.61 | 0.54 | -1.97 | 2.41 | 1.61 |
| 2015 | 0.07 | 0.66 | -0.00 | -0.18 | -2.09 | 0.66 | -0.00 |
| 2016 | 0.12 | -1.31 | -2.02 | 1.95 | -0.04 | -1.31 | -2.02 |
| 2017 | -0.00 | 0.68 | -0.01 | -1.64 | -3.60 | 0.68 | -0.01 |
| 2018 | -0.28 | 0.39 | -0.22 | 1.57 | -0.43 | 0.39 | -0.22 |
| 2019 | 0.53 | -2.12 | -2.90 | -0.17 | -2.00 | -2.12 | -2.90 |
| 2020 | 0.06 | 0.87 | 0.45 | -0.36 | -1.49 | 0.87 | 0.45 |
| 2021 | -0.74 | 1.23 | 0.64 | 0.44 | -1.22 | 1.23 | 0.64 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.38

- Top 1% of name-days: 7% of the gross P&L (15% of the absolute contributions); top 10 names: 40%.
- Returns clipped at ±30%: gross Sharpe 0.28 (return a year 0.34% against 0.46%).
- Against the market: long side 0.20% a year (Sharpe 0.24), short side 0.27% (Sharpe 0.30; positive = its names lagged the market); long share 43%. Raw: long 8.05%, short -7.58%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -16% | -0.07% | -0.10 | 0.33 |
| mid | 109% | 0.50% | 0.66 | 0.33 |
| high | 7% | 0.03% | 0.05 | 0.35 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | 0.093% | 20.2% | 2285 |
| STRP@2013-08-01 |  | 0.068% | 14.8% | 565 |
| APPY@2007-08-28 | RIOT | 0.060% | 13.0% | 439 |
| FUV@2017-09-21 | FUV | 0.048% | 10.3% | 232 |
| CWEI@2004-01-02 |  | 0.046% | 9.9% | 1340 |
| AMC@2013-12-18 | AMC | -0.045% | -9.7% | 1491 |
| RDFN@2017-07-28 | RDFN | -0.041% | -8.9% | 861 |
| MGNX@2013-10-10 | MGNX | -0.040% | -8.7% | 1742 |
| CRC@2014-12-01 | CRC | -0.039% | -8.5% | 943 |
| GPAC@2015-10-29 | PRPL | 0.035% | 7.5% | 442 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00136 | 230.9% | -0.3146% | -6.8% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | 0.00183 | 151.2% | 0.2761% | 6.0% |  |
| 2018-02-16 | APPY@2007-08-28 | RIOT | -0.00717 | -33.4% | 0.2392% | 5.2% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00074 | 295.4% | 0.2198% | 4.8% |  |
| 2021-01-27 | GME@2004-01-02 | GME | 0.00136 | 134.8% | 0.1832% | 4.0% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | 0.00117 | 146.0% | 0.1708% | 3.7% |  |
| 2019-12-09 | ARQL@2004-01-02 | ARQL | -0.00161 | 103.9% | -0.1670% | -3.6% |  |
| 2019-09-12 | AAVL@2014-07-31 | ADVM | -0.00303 | -50.3% | 0.1525% | 3.3% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | 0.00088 | 172.2% | 0.1523% | 3.3% |  |
| 2016-05-31 | CLF@2004-01-02 | CLF | -0.00384 | 39.4% | -0.1514% | -3.3% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.19

- Top 1% of name-days: 173% of the gross P&L (31% of the absolute contributions); top 10 names: -28%.
- Returns clipped at ±30%: gross Sharpe 0.25 (return a year 0.50% against 0.40%).
- Against the market: long side 0.79% a year (Sharpe 0.48), short side -0.40% (Sharpe -0.23; positive = its names lagged the market); long share 205%. Raw: long 8.59%, short -8.19%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 100% | 0.40% | 0.30 | 0.32 |
| mid | 79% | 0.32% | 0.24 | 0.33 |
| high | -79% | -0.32% | -0.27 | 0.36 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ZGNX@2010-11-23 | ZGNX | -0.102% | -25.2% | 1574 |
| CWEI@2004-01-02 |  | 0.090% | 22.3% | 1340 |
| HAL@2004-01-02 | HAL | 0.080% | 19.8% | 2517 |
| MWK@2019-06-12 | ATER | 0.074% | 18.3% | 169 |
| CRC@2014-12-01 | CRC | -0.072% | -17.7% | 943 |
| ARQL@2004-01-02 |  | -0.065% | -16.0% | 169 |
| FOSL@2004-01-02 | FOSL | -0.062% | -15.4% | 2053 |
| FSLR@2006-11-17 | FSLR | -0.056% | -13.7% | 2517 |
| RUTH@2005-08-09 | RUTH | -0.055% | -13.6% | 756 |
| RETA@2016-05-26 | RETA | 0.054% | 13.3% | 838 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | -0.00529 | 172.2% | -0.9103% | -22.5% |  |
| 2019-12-09 | ARQL@2004-01-02 | ARQL | -0.00545 | 103.9% | -0.5657% | -14.0% |  |
| 2019-01-24 | PCG@2004-01-02 | PCG | -0.00658 | 74.6% | -0.4911% | -12.2% |  |
| 2018-02-14 | FOSL@2004-01-02 | FOSL | -0.00493 | 87.7% | -0.4325% | -10.7% |  |
| 2012-12-05 | MMR@2004-01-02 | MMR | 0.00403 | 87.0% | 0.3509% | 8.7% |  |
| 2018-01-08 | AXON@2015-06-11 | AXON | -0.00585 | -57.0% | 0.3334% | 8.3% |  |
| 2021-12-27 | BBIO@2019-06-27 | BBIO | -0.00443 | -72.0% | 0.3190% | 7.9% |  |
| 2019-10-15 | RETA@2016-05-26 | RETA | 0.00551 | 57.0% | 0.3143% | 7.8% |  |
| 2019-07-22 | LCI@2004-01-02 | LCI | 0.00722 | 40.8% | 0.2948% | 7.3% |  |
| 2020-03-13 | EXTN@2015-11-04 | EXTN | 0.00528 | 55.7% | 0.2939% | 7.3% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.10 | -0.05 | -0.24 |

## Trials

Trials in this window, every evaluation counted: **21,996**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
