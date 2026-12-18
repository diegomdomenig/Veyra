# r2_in27_stake_depletion__any

IN27 control: -1 where a counted owner sold in the last 252 sessions (DEP > 0), 0 where none did; the same names as the main.

Family IN, catalogue idea IN27; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **-0.31** |
| Sharpe, gross, unsmoothed | -0.36 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | -0.15 / -0.16 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | -0.42 / -0.47 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -380% / 17% / -59% |
| rank IC (1 session ahead), mean | 0.0042 |
| IC information ratio, annualised | 0.91 |
| IC t-stat (Newey-West, 10 lags) | 3.07 |
| years with positive IC | 90% |
| share of names scored exactly 0 (sparse above 50%) | 12% |
| event IC (scored names only), mean / t-stat | 0.0092 / 3.95 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -1.11 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | -0.31 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.59 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.59 |
| Sharpe, net, traded one session later | -0.59 |
| Sharpe, net of the cost model ($100M) | -0.96 |
| annual return, net of 5 bps | -1.16% |
| daily turnover | 2.3% |
| cost-model cost a year | 1.02% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -0.43% / -0.15% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 93% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.79.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | -0.31 | -0.15 |
| best-gross half-life | 60 | 0 |
| Sharpe, gross, unsmoothed | -0.36 | -0.15 |
| residual Sharpe after momentum and reversal | -0.15 | -0.23 |
| Sharpe, gross, returns clipped at ±30% | -0.42 | -0.26 |
| rank IC x 100 | 0.42 | 0.05 |
| IC t-stat | 3.07 | 0.45 |
| P&L t-stat, gross, unsmoothed | -1.11 | -0.44 |
| Sharpe, gross, best-net half-life | -0.31 | -0.15 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.59 | -0.34 |
| best-net half-life | 60 | 60 |
| style R² | 0.39 | 0.66 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | -0.31 | **-0.15** | -0.19 | -0.01 | 0.18 |
| unsmoothed (h0) | -0.36 | -0.16 | -0.22 | -0.02 | 0.26 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.07 | 0.14 | -0.01 | -0.04 | -0.03 | 0.04 | -0.36 | 0.03 | -0.44 | -0.07 | 0.35 | 0.36 | 0.15 | 0.33 | -0.29 | 0.39 | -0.41 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.70 | -0.36 | -1.38% | 0.42% | 3.3% |
| 2 | -0.71 | -0.39 | -1.38% | 0.36% | 2.9% |
| 5 | -0.70 | -0.40 | -1.38% | 0.34% | 2.7% |
| 10 | -0.70 | -0.40 | -1.36% | 0.33% | 2.6% |
| 20 | -0.67 | -0.39 | -1.31% | 0.31% | 2.5% |
| 40 | -0.61 | -0.32 | -1.18% | 0.30% | 2.4% |
| 60 | -0.59 | -0.31 | -1.16% | 0.29% | 2.3% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.42 | 0.42 | 0.42 | 0.42 | 0.42 | 0.42 | 0.42 | 0.41 | 0.42 | 0.42 | 0.41 | 0.42 | 0.41 | 0.41 | 0.40 | 0.40 | 0.39 | 0.41 | 0.41 | 0.41 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.59 | 0.41 | 0.06 | -0.04 | -0.46 | 0.41 | 0.06 |
| 2013 | 0.47 | 1.15 | 0.80 | 0.76 | 0.33 | 1.15 | 0.80 |
| 2014 | 0.39 | -0.79 | -1.06 | -1.27 | -1.61 | -0.79 | -1.06 |
| 2015 | 0.33 | -2.31 | -2.59 | -2.20 | -2.52 | -2.31 | -2.59 |
| 2016 | -0.24 | 1.11 | 0.84 | 1.57 | 1.24 | 1.11 | 0.84 |
| 2017 | 0.59 | -0.84 | -1.18 | -1.22 | -1.62 | -0.84 | -1.18 |
| 2018 | 0.30 | -0.68 | -0.97 | -0.36 | -0.72 | -0.68 | -0.97 |
| 2019 | 1.07 | 1.20 | 0.88 | 1.58 | 1.19 | 1.20 | 0.88 |
| 2020 | 0.52 | -0.94 | -1.17 | -0.61 | -0.89 | -0.94 | -1.17 |
| 2021 | 0.16 | -0.53 | -0.77 | -1.19 | -1.50 | -0.53 | -0.77 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe -0.31

- Top 1% of name-days: -380% of the gross P&L (17% of the absolute contributions); top 10 names: -59%.
- Returns clipped at ±30%: gross Sharpe -0.42 (return a year -0.77% against -0.61%).
- Against the market: long side -0.43% a year (Sharpe -0.19), short side -0.15% (Sharpe -0.13; positive = its names lagged the market); long share 74%. Raw: long 7.41%, short -8.02%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -23% | 0.14% | 0.12 | 0.43 |
| mid | 129% | -0.79% | -0.65 | 0.34 |
| high | -6% | 0.04% | 0.06 | 0.23 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| PBYI@2012-10-19 | PBYI | 0.085% | -14.0% | 1950 |
| GME@2004-01-02 | GME | -0.064% | 10.4% | 2285 |
| MELI@2007-08-10 | MELI | 0.061% | -10.0% | 2517 |
| WFR@2004-01-02 | SUNE | 0.061% | -10.0% | 671 |
| SZI@2004-05-12 | XPO | 0.060% | -9.7% | 2370 |
| ZGNX@2010-11-23 | ZGNX | 0.055% | -9.1% | 1574 |
| MNK@2013-07-01 | MNK | -0.054% | 8.9% | 1302 |
| AMHC@2004-01-02 | TVTY | 0.054% | -8.8% | 2517 |
| MSTR@2004-01-02 | MSTR | 0.052% | -8.5% | 2517 |
| SAI@2006-10-13 | LDOS | 0.049% | -8.0% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00379 | 295.4% | 1.1203% | -18.4% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | 0.00239 | 172.2% | 0.4115% | -6.7% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00260 | 145.0% | 0.3766% | -6.2% |  |
| 2013-11-12 | VNDA@2006-04-12 | VNDA | 0.00304 | 95.9% | 0.2913% | -4.8% |  |
| 2020-04-06 | IMMU@2004-01-02 | IMMU | 0.00223 | 99.8% | 0.2223% | -3.6% |  |
| 2019-12-09 | ARQL@2004-01-02 | ARQL | 0.00214 | 103.9% | 0.2223% | -3.6% |  |
| 2020-09-14 | IMMU@2004-01-02 | IMMU | 0.00211 | 98.0% | 0.2069% | -3.4% |  |
| 2017-09-26 | AXON@2015-06-11 | AXON | 0.00263 | -73.9% | -0.1946% | 3.2% |  |
| 2017-08-10 | BW@2015-07-01 | BW | 0.00261 | -72.3% | -0.1888% | 3.1% |  |
| 2014-11-07 | ZONA@2004-01-02 | RPRX | 0.00323 | 56.9% | 0.1839% | -3.0% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.36

- Top 1% of name-days: -355% of the gross P&L (17% of the absolute contributions); top 10 names: -17%.
- Returns clipped at ±30%: gross Sharpe -0.47 (return a year -0.87% against -0.71%).
- Against the market: long side -0.49% a year (Sharpe -0.20), short side -0.18% (Sharpe -0.14; positive = its names lagged the market); long share 73%. Raw: long 7.35%, short -8.06%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -23% | 0.17% | 0.14 | 0.44 |
| mid | 113% | -0.80% | -0.67 | 0.33 |
| high | 11% | -0.08% | -0.11 | 0.23 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| PBYI@2012-10-19 | PBYI | 0.074% | -10.4% | 1830 |
| GME@2004-01-02 | GME | -0.073% | 10.2% | 2285 |
| WFR@2004-01-02 | SUNE | 0.058% | -8.1% | 671 |
| AVAN@2008-04-07 | CLDX | 0.056% | -7.9% | 921 |
| SZI@2004-05-12 | XPO | 0.053% | -7.5% | 2370 |
| ADPT@2014-06-25 | ADPT | -0.050% | 7.1% | 442 |
| BAC@2004-01-02 | BAC | 0.050% | -7.0% | 2517 |
| EXXI@2007-08-01 | EXXI | -0.050% | 7.0% | 733 |
| MNK@2013-07-01 | MNK | -0.049% | 7.0% | 1302 |
| HEES@2006-01-31 | HEES | 0.048% | -6.7% | 2412 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00330 | 295.4% | 0.9760% | -13.7% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | 0.00206 | 172.2% | 0.3550% | -5.0% |  |
| 2021-11-29 | KRYS@2017-09-20 | KRYS | 0.00281 | 121.7% | 0.3415% | -4.8% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00215 | 145.0% | 0.3120% | -4.4% |  |
| 2013-11-12 | VNDA@2006-04-12 | VNDA | 0.00307 | 95.9% | 0.2945% | -4.1% |  |
| 2013-09-25 | MAKO@2008-02-14 | MAKO | 0.00284 | 82.2% | 0.2330% | -3.3% |  |
| 2020-04-06 | IMMU@2004-01-02 | IMMU | 0.00194 | 99.8% | 0.1933% | -2.7% |  |
| 2017-09-26 | AXON@2015-06-11 | AXON | 0.00256 | -73.9% | -0.1889% | 2.7% |  |
| 2019-12-09 | ARQL@2004-01-02 | ARQL | 0.00178 | 103.9% | 0.1846% | -2.6% |  |
| 2013-01-31 | CLN@2004-01-02 | CLSN | 0.00222 | -81.2% | -0.1799% | 2.5% | yes |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.13 | 0.24 | 0.71 |

## Trials

Trials in this window, every evaluation counted: **64,822**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
