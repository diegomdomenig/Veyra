# r2_pa27_pci_pairs__ctrl_eg_dw5_1530

Control: the Engle-Granger pairs' spread change from the close of t-5 to 15:30 of t (5 pairs), like-for-like with __dw5_1530.

Family PX-A, catalogue idea PA27; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=5)** | **1.45** |
| Sharpe, gross, unsmoothed | 1.44 |
| Sharpe, gross, after momentum and reversal (h=5 / h0) | 1.34 / 1.23 |
| Sharpe, gross, returns clipped at ±30% (h=5 / h0) | 1.51 / 1.52 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 56% / 13% / 2% |
| rank IC (1 session ahead), mean | 0.0032 |
| IC information ratio, annualised | 1.12 |
| IC t-stat (Newey-West, 10 lags) | 3.12 |
| years with positive IC | 80% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0032 / 3.12 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 4.11 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.75 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.13 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.33 |
| Sharpe, net, traded one session later | -0.05 |
| Sharpe, net of the cost model ($100M) | -0.76 |
| annual return, net of 5 bps | 0.28% |
| daily turnover | 8.7% |
| cost-model cost a year | 3.02% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.59% / 0.01% |
| beta to the equal-weighted market | 0.02 |
| universe coverage | 39% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.94.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.45 | 1.35 |
| best-gross half-life | 5 | 0 |
| Sharpe, gross, unsmoothed | 1.44 | 1.35 |
| residual Sharpe after momentum and reversal | 1.34 | 1.23 |
| Sharpe, gross, returns clipped at ±30% | 1.51 | 1.42 |
| rank IC x 100 | 0.32 | 0.33 |
| IC t-stat | 3.12 | 3.00 |
| P&L t-stat, gross, unsmoothed | 4.11 | 4.02 |
| Sharpe, gross, best-net half-life | 0.75 | 0.85 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.13 | 0.33 |
| best-net half-life | 60 | 60 |
| style R² | 0.45 | 0.54 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=5) | 1.45 | **1.34** | -0.08 | 0.30 | 0.36 |
| unsmoothed (h0) | 1.44 | 1.23 | 0.00 | 0.40 | 0.44 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.16 | 0.19 | -0.06 | -0.08 | 0.07 | 0.08 | -0.58 | -0.15 | -0.21 | -0.25 | 0.26 | 0.30 | 0.23 | 0.23 | -0.18 | 0.45 | 0.10 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -2.05 | 1.44 | -4.67% | 7.71% | 61.2% |
| 2 | -0.86 | 1.38 | -1.79% | 4.41% | 35.0% |
| 5 | -0.33 | 1.45 | -0.65% | 3.25% | 25.8% |
| 10 | -0.14 | 1.27 | -0.29% | 2.54% | 20.2% |
| 20 | 0.05 | 1.09 | 0.11% | 1.85% | 14.7% |
| 40 | -0.01 | 0.73 | -0.03% | 1.32% | 10.5% |
| 60 | 0.13 | 0.75 | 0.28% | 1.09% | 8.7% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.32 | 0.08 | 0.09 | 0.03 | -0.03 | -0.10 | -0.12 | -0.08 | -0.08 | -0.06 | -0.03 | -0.04 | 0.01 | 0.03 | 0.10 | 0.17 | 0.15 | 0.04 | -0.08 | -0.13 |

## By year

Sharpe gross / net at the best-gross half-life (h=5), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.61 | 2.65 | 0.42 | 3.38 | -2.72 | 2.36 | 1.73 |
| 2013 | 0.27 | 1.33 | -1.55 | 2.16 | -4.98 | 0.96 | -0.06 |
| 2014 | 0.37 | -1.03 | -3.42 | 0.63 | -4.21 | -0.14 | -0.82 |
| 2015 | 0.65 | 1.16 | -1.15 | 2.71 | -2.94 | -1.35 | -2.09 |
| 2016 | -0.18 | 0.20 | -1.94 | -0.61 | -5.75 | 1.00 | 0.24 |
| 2017 | 0.61 | 1.09 | -1.31 | 1.74 | -3.60 | 0.22 | -0.55 |
| 2018 | -0.07 | 0.64 | -1.50 | 1.47 | -3.75 | 0.83 | -0.03 |
| 2019 | 0.01 | 1.09 | -1.15 | 0.49 | -4.86 | 0.91 | 0.23 |
| 2020 | 0.97 | 3.60 | 2.66 | 2.72 | 1.21 | 1.52 | 1.14 |
| 2021 | 0.01 | 1.79 | 0.33 | 0.81 | -2.40 | 0.74 | 0.16 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=5), gross Sharpe 1.45

- Top 1% of name-days: 56% of the gross P&L (13% of the absolute contributions); top 10 names: 2%.
- Returns clipped at ±30%: gross Sharpe 1.51 (return a year 2.87% against 2.85%).
- Against the market: long side 2.39% a year (Sharpe 1.30), short side 0.45% (Sharpe 0.27; positive = its names lagged the market); long share 84%. Raw: long 10.27%, short -7.42%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 27% | 0.77% | 0.75 | 0.28 |
| mid | 18% | 0.53% | 0.47 | 0.33 |
| high | 54% | 1.55% | 1.36 | 0.39 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| PBYI@2012-10-19 | PBYI | -0.086% | -3.0% | 742 |
| CXO@2007-08-03 |  | 0.066% | 2.3% | 2072 |
| MTDR@2012-02-02 | MTDR | -0.060% | -2.1% | 1702 |
| PETD@2004-01-02 | PDCE | -0.054% | -1.9% | 2080 |
| APA@2004-01-02 | APA | 0.053% | 1.9% | 2254 |
| CRC@2014-12-01 | CRC | 0.051% | 1.8% | 923 |
| SN@2011-12-14 | SN | -0.047% | -1.6% | 673 |
| GIII@2004-01-02 | GIII | 0.046% | 1.6% | 1073 |
| TEX@2004-01-02 | TEX | 0.046% | 1.6% | 2273 |
| FLEX@2004-01-02 | FLEX | 0.045% | 1.6% | 2000 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00180 | 295.4% | -0.5317% | -1.9% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | 0.00334 | 119.6% | 0.3998% | 1.4% |  |
| 2019-12-03 | BOLD@2016-07-20 | BOLD | 0.00362 | 106.0% | 0.3838% | 1.3% |  |
| 2017-03-20 | ESPR@2013-06-26 | ESPR | -0.00396 | 74.1% | -0.2933% | -1.0% |  |
| 2012-12-05 | MMR@2004-01-02 | MMR | 0.00321 | 87.0% | 0.2797% | 1.0% |  |
| 2020-03-19 | DSW@2005-06-29 | DBI | 0.00326 | 85.2% | 0.2778% | 1.0% |  |
| 2020-03-09 | MTDR@2012-02-02 | MTDR | 0.00426 | -64.1% | -0.2733% | -1.0% |  |
| 2019-09-09 | ACAD@2004-05-27 | ACAD | 0.00418 | 63.2% | 0.2640% | 0.9% |  |
| 2018-01-17 | JUNO@2014-12-19 | JUNO | 0.00435 | 51.9% | 0.2257% | 0.8% |  |
| 2019-11-08 | ANAB@2017-01-26 | ANAB | 0.00310 | -71.8% | -0.2230% | -0.8% |  |

### Book at the unsmoothed (h=0), gross Sharpe 1.44

- Top 1% of name-days: 42% of the gross P&L (12% of the absolute contributions); top 10 names: 9%.
- Returns clipped at ±30%: gross Sharpe 1.52 (return a year 3.13% against 3.29%).
- Against the market: long side 2.45% a year (Sharpe 1.23), short side 0.84% (Sharpe 0.44; positive = its names lagged the market); long share 74%. Raw: long 10.34%, short -7.05%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 37% | 1.21% | 1.06 | 0.28 |
| mid | 24% | 0.80% | 0.66 | 0.33 |
| high | 39% | 1.28% | 1.14 | 0.40 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| MTDR@2012-02-02 | MTDR | -0.079% | -2.4% | 1652 |
| NBR@2004-01-02 | NBR | 0.068% | 2.1% | 1928 |
| GCO@2004-01-02 | GCO | 0.064% | 1.9% | 1215 |
| KOS@2011-05-11 | KOS | -0.061% | -1.8% | 871 |
| INSM@2004-01-02 | INSM | 0.056% | 1.7% | 819 |
| AMG@2004-01-02 | AMG | 0.054% | 1.6% | 1911 |
| PVAC@2016-12-28 | PVAC | 0.053% | 1.6% | 164 |
| FOE@2004-01-02 | FOE | 0.053% | 1.6% | 1087 |
| GES@2004-01-02 | GES | 0.051% | 1.6% | 672 |
| PBYI@2012-10-19 | PBYI | 0.050% | 1.5% | 672 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00314 | 295.4% | 0.9284% | 2.8% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | 0.00356 | 119.6% | 0.4253% | 1.3% |  |
| 2020-03-19 | DSW@2005-06-29 | DBI | 0.00444 | 85.2% | 0.3778% | 1.1% |  |
| 2020-03-19 | GES@2004-01-02 | GES | 0.00303 | 124.5% | 0.3769% | 1.1% |  |
| 2020-03-09 | MTDR@2012-02-02 | MTDR | 0.00425 | -64.1% | -0.2728% | -0.8% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | 0.00174 | 146.0% | 0.2536% | 0.8% |  |
| 2019-12-03 | BOLD@2016-07-20 | BOLD | 0.00232 | 106.0% | 0.2455% | 0.7% |  |
| 2020-03-09 | FANG@2012-10-12 | FANG | 0.00498 | -44.6% | -0.2221% | -0.7% |  |
| 2016-06-14 | DPII@2004-01-02 | INFI | 0.00305 | -69.2% | -0.2109% | -0.6% |  |
| 2020-03-09 | SM@2004-01-02 | SM | 0.00339 | -61.3% | -0.2077% | -0.6% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.40 | 0.02 | 0.52 |

## Trials

Trials in this window, every evaluation counted: **69,414**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
