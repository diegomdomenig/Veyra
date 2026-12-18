# r2_fs90_fourteen_week_quarter__ctrl_fil63

Control for __known63: +1 for 63 sessions from the first filing of every other quarter (80-95 days) of 52/53-week filers (annual periods of 363 or 370 days).

Family FU-S, catalogue idea FS90; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.72** |
| Sharpe, gross, unsmoothed | 0.64 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.77 / 0.74 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.66 / 0.62 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 124% / 19% / 70% |
| rank IC (1 session ahead), mean | -0.0035 |
| IC information ratio, annualised | -0.87 |
| IC t-stat (Newey-West, 10 lags) | -2.97 |
| years with positive IC | 10% |
| share of names scored exactly 0 (sparse above 50%) | 89% |
| event IC (scored names only), mean / t-stat | 0.0042 / 1.30 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.01 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.72 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.40 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.40 |
| Sharpe, net, traded one session later | 0.40 |
| Sharpe, net of the cost model ($100M) | 0.16 |
| annual return, net of 5 bps | 0.63% |
| daily turnover | 1.9% |
| cost-model cost a year | 0.62% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.54% / -0.40% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.94.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.72 | 0.74 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | 0.64 | 0.61 |
| residual Sharpe after momentum and reversal | 0.77 | 0.78 |
| Sharpe, gross, returns clipped at ±30% | 0.66 | 0.71 |
| rank IC x 100 | -0.35 | -0.13 |
| IC t-stat | -2.97 | -1.05 |
| P&L t-stat, gross, unsmoothed | 2.01 | 1.94 |
| Sharpe, gross, best-net half-life | 0.72 | 0.74 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.40 | 0.47 |
| best-net half-life | 60 | 60 |
| style R² | 0.11 | 0.19 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.72 | **0.77** | -0.01 | -0.02 | 0.00 |
| unsmoothed (h0) | 0.64 | 0.74 | -0.01 | -0.05 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.01 | -0.10 | -0.16 | -0.03 | 0.12 | -0.04 | -0.04 | 0.06 | -0.04 | 0.01 | 0.04 | -0.10 | 0.14 | -0.09 | -0.07 | 0.11 | 0.30 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.12 | 0.64 | 0.19% | 0.57% | 4.5% |
| 2 | 0.21 | 0.62 | 0.33% | 0.40% | 3.2% |
| 5 | 0.28 | 0.65 | 0.44% | 0.34% | 2.7% |
| 10 | 0.32 | 0.67 | 0.51% | 0.30% | 2.4% |
| 20 | 0.34 | 0.67 | 0.55% | 0.27% | 2.2% |
| 40 | 0.38 | 0.70 | 0.60% | 0.25% | 2.0% |
| 60 | 0.40 | 0.72 | 0.63% | 0.24% | 1.9% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.35 | -0.35 | -0.36 | -0.38 | -0.37 | -0.35 | -0.34 | -0.34 | -0.34 | -0.34 | -0.34 | -0.34 | -0.36 | -0.34 | -0.35 | -0.33 | -0.33 | -0.34 | -0.34 | -0.32 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.28 | 0.32 | -0.04 | 0.74 | 0.20 | 0.32 | -0.04 |
| 2013 | -0.01 | 0.06 | -0.32 | 0.32 | -0.33 | 0.06 | -0.32 |
| 2014 | -0.05 | 2.21 | 1.88 | 2.14 | 1.57 | 2.21 | 1.88 |
| 2015 | -0.26 | 0.04 | -0.27 | 0.48 | -0.07 | 0.04 | -0.27 |
| 2016 | -0.17 | 1.65 | 1.34 | 1.14 | 0.60 | 1.65 | 1.34 |
| 2017 | -1.00 | -0.97 | -1.30 | -1.37 | -1.93 | -0.97 | -1.30 |
| 2018 | 0.13 | 1.79 | 1.47 | 1.22 | 0.72 | 1.79 | 1.47 |
| 2019 | -0.49 | -0.15 | -0.46 | -0.04 | -0.55 | -0.15 | -0.46 |
| 2020 | -0.99 | 0.24 | -0.06 | 0.34 | -0.10 | 0.24 | -0.06 |
| 2021 | -0.35 | 1.82 | 1.54 | 1.42 | 0.96 | 1.82 | 1.54 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.72

- Top 1% of name-days: 124% of the gross P&L (19% of the absolute contributions); top 10 names: 70%.
- Returns clipped at ±30%: gross Sharpe 0.66 (return a year 1.01% against 1.12%).
- Against the market: long side 1.54% a year (Sharpe 0.75), short side -0.40% (Sharpe -0.32; positive = its names lagged the market); long share 136%. Raw: long 9.40%, short -8.27%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 32% | 0.35% | 0.41 | 0.30 |
| mid | 24% | 0.27% | 0.32 | 0.32 |
| high | 44% | 0.50% | 0.55 | 0.37 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| NVDA@2004-01-02 | NVDA | 0.114% | 10.2% | 2517 |
| ADBE@2004-01-02 | ADBE | 0.108% | 9.6% | 2517 |
| AMD@2004-01-02 | AMD | 0.102% | 9.1% | 1532 |
| ILMN@2004-01-02 | ILMN | 0.098% | 8.7% | 2517 |
| MASI@2007-08-08 | MASI | 0.094% | 8.4% | 2517 |
| CRL@2004-01-02 | CRL | 0.094% | 8.3% | 2517 |
| AAPL@2004-01-02 | AAPL | 0.092% | 8.2% | 2517 |
| DY@2004-01-02 | DY | 0.089% | 8.0% | 2517 |
| MNK@2013-07-01 | MNK | -0.089% | -7.9% | 1302 |
| CDN@2004-01-02 | CDNS | 0.087% | 7.8% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2018-02-14 | FOSL@2004-01-02 | FOSL | 0.00293 | 87.7% | 0.2572% | 2.3% |  |
| 2018-10-30 | ESIO@2004-01-02 | ESIO | 0.00243 | 91.1% | 0.2214% | 2.0% |  |
| 2020-03-19 | NCMI@2007-02-08 | NCMI | 0.00354 | 62.4% | 0.2205% | 2.0% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | -0.00115 | 168.1% | -0.1929% | -1.7% |  |
| 2012-04-30 | BKS@2004-01-02 | BKS | 0.00331 | 51.7% | 0.1713% | 1.5% |  |
| 2019-08-15 | PVTL@2018-04-20 | PVTL | 0.00240 | 68.7% | 0.1649% | 1.5% |  |
| 2020-03-19 | GES@2004-01-02 | GES | 0.00130 | 124.5% | 0.1621% | 1.4% |  |
| 2021-01-26 | PRTS@2007-02-09 | PRTS | 0.00330 | 48.2% | 0.1588% | 1.4% |  |
| 2020-03-19 | GIII@2004-01-02 | GIII | -0.00228 | 69.1% | -0.1579% | -1.4% |  |
| 2016-08-08 | MFRM@2011-11-18 | MFRM | 0.00137 | 114.4% | 0.1570% | 1.4% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.64

- Top 1% of name-days: 200% of the gross P&L (20% of the absolute contributions); top 10 names: 80%.
- Returns clipped at ±30%: gross Sharpe 0.62 (return a year 0.96% against 1.01%).
- Against the market: long side 1.36% a year (Sharpe 0.65), short side -0.33% (Sharpe -0.25; positive = its names lagged the market); long share 133%. Raw: long 9.21%, short -8.20%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 27% | 0.27% | 0.30 | 0.30 |
| mid | 13% | 0.13% | 0.16 | 0.32 |
| high | 60% | 0.61% | 0.66 | 0.37 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| NVDA@2004-01-02 | NVDA | 0.137% | 13.5% | 2517 |
| GME@2004-01-02 | GME | 0.109% | 10.8% | 2285 |
| ADBE@2004-01-02 | ADBE | 0.105% | 10.4% | 2517 |
| ILMN@2004-01-02 | ILMN | 0.100% | 9.9% | 2517 |
| AMD@2004-01-02 | AMD | 0.096% | 9.5% | 1532 |
| MASI@2007-08-08 | MASI | 0.092% | 9.1% | 2517 |
| MNK@2013-07-01 | MNK | -0.088% | -8.8% | 1302 |
| USNA@2004-01-02 | USNA | 0.088% | 8.7% | 2517 |
| AVGO@2009-08-06 | AVGO | 0.086% | 8.5% | 2517 |
| CRL@2004-01-02 | CRL | 0.081% | 8.0% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-03-19 | NCMI@2007-02-08 | NCMI | 0.00379 | 62.4% | 0.2364% | 2.3% |  |
| 2018-10-30 | ESIO@2004-01-02 | ESIO | 0.00250 | 91.1% | 0.2276% | 2.3% |  |
| 2019-08-15 | PVTL@2018-04-20 | PVTL | 0.00324 | 68.7% | 0.2227% | 2.2% |  |
| 2016-02-16 | ADT@2012-10-01 | ADT | 0.00419 | 47.5% | 0.1992% | 2.0% |  |
| 2020-03-19 | PLAY@2014-10-10 | PLAY | -0.00239 | 76.6% | -0.1834% | -1.8% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | -0.00106 | 168.1% | -0.1779% | -1.8% |  |
| 2021-03-25 | GME@2004-01-02 | GME | 0.00323 | 52.7% | 0.1703% | 1.7% |  |
| 2016-08-08 | MFRM@2011-11-18 | MFRM | 0.00142 | 114.4% | 0.1626% | 1.6% |  |
| 2021-01-26 | PRTS@2007-02-09 | PRTS | 0.00320 | 48.2% | 0.1539% | 1.5% |  |
| 2021-04-19 | HAE@2004-01-02 | HAE | 0.00423 | -36.2% | -0.1529% | -1.5% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.07 | -0.38 | -0.54 |

## Trials

Trials in this window, every evaluation counted: **62,820**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
