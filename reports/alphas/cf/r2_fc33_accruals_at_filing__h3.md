# r2_fc33_accruals_at_filing__h3

The main held 3 sessions from the 10-Q; other names neutral; no position on sessions with fewer than 50 live names.

Family FU-C, catalogue idea FC33; neutralisation: industry+style; window cf (2022-01-03 to 2023-12-29); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **1.41** |
| Sharpe, gross, unsmoothed | 1.21 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 1.42 / 1.18 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 1.22 / 1.52 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 50% / 17% / 13% |
| rank IC (1 session ahead), mean | 0.0062 |
| IC information ratio, annualised | 4.25 |
| IC t-stat (Newey-West, 10 lags) | 2.70 |
| years with positive IC | 100% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0146 / 2.05 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.51 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 1.41 |
| Sharpe, net of 5 bps/side, best-net half-life | 1.06 |
| Sharpe, net of 5 bps/side, best-gross half-life | 1.06 |
| Sharpe, net, traded one session later | 0.98 |
| Sharpe, net of the cost model ($100M) | 0.54 |
| annual return, net of 5 bps | 2.20% |
| daily turnover | 3.8% |
| cost-model cost a year | 1.55% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.41% / 1.51% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 25% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.94.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.41 | 1.47 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | 1.21 | 1.35 |
| residual Sharpe after momentum and reversal | 1.42 | 1.50 |
| Sharpe, gross, returns clipped at ±30% | 1.22 | 1.26 |
| rank IC x 100 | 0.62 | 0.72 |
| IC t-stat | 2.70 | 3.14 |
| P&L t-stat, gross, unsmoothed | 1.51 | 1.71 |
| Sharpe, gross, best-net half-life | 1.41 | 1.47 |
| Sharpe, net of 5 bps/side, best-net half-life | 1.06 | 1.14 |
| best-net half-life | 60 | 60 |
| style R² | 0.18 | 0.19 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 1.41 | **1.42** | 0.05 | -0.04 | 0.02 |
| unsmoothed (h0) | 1.21 | 1.18 | 0.05 | 0.05 | 0.02 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.14 | -0.05 | 0.14 | 0.08 | 0.04 | -0.14 | 0.10 | 0.08 | -0.12 | 0.04 | -0.19 | -0.22 | -0.24 | -0.20 | -0.02 | 0.18 | 1.52 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.30 | 1.21 | -0.65% | 3.21% | 25.5% |
| 2 | -0.14 | 0.84 | -0.29% | 2.00% | 15.9% |
| 5 | -0.25 | 0.58 | -0.55% | 1.69% | 13.4% |
| 10 | -0.40 | 0.43 | -0.82% | 1.54% | 12.2% |
| 20 | 0.35 | 1.01 | 0.75% | 1.20% | 9.5% |
| 40 | 0.15 | 0.40 | 0.44% | 0.49% | 3.9% |
| 60 | 1.06 | 1.41 | 2.20% | 0.48% | 3.8% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.62 | 0.17 | -0.15 | 0.00 | 0.07 | 0.52 | 0.27 | 0.31 | 0.00 | 0.10 | -0.04 | -0.01 | 0.13 | 0.31 | 0.33 | 0.27 | 0.19 | 0.46 | 0.23 | 0.29 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2022 | 0.60 | 1.84 | 1.51 | 1.33 | -0.45 | 1.84 | 1.51 |
| 2023 | 0.64 | 0.91 | 0.54 | 1.16 | -0.21 | 0.91 | 0.54 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 1.41

- Top 1% of name-days: 50% of the gross P&L (17% of the absolute contributions); top 10 names: 13%.
- Returns clipped at ±30%: gross Sharpe 1.22 (return a year 2.31% against 2.93%).
- Against the market: long side 1.41% a year (Sharpe 0.73), short side 1.51% (Sharpe 0.88; positive = its names lagged the market); long share 48%. Raw: long 2.30%, short 0.62%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -9% | -0.25% | -0.18 | 0.37 |
| mid | 74% | 2.17% | 1.54 | 0.34 |
| high | 34% | 1.00% | 1.21 | 0.29 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| RETA@2016-05-26 |  | 0.410% | 14.0% | 439 |
| SNTA@2007-02-06 | MDGL | 0.349% | 11.9% | 501 |
| CDLX@2018-02-09 | CDLX | 0.319% | 10.9% | 265 |
| PCT@2021-03-18 | PCT | -0.254% | -8.7% | 59 |
| SIGA@2004-01-02 | SIGA | -0.222% | -7.6% | 270 |
| WFRD@2021-06-02 | WFRD | -0.218% | -7.4% | 357 |
| SMCI@2007-03-29 | SMCI | 0.210% | 7.2% | 287 |
| OM@2020-09-15 | OM | -0.205% | -7.0% | 124 |
| AAOI@2013-09-26 | AAOI | -0.183% | -6.3% | 33 |
| GRPN@2011-11-04 | GRPN | 0.180% | 6.2% | 347 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2022-12-19 | SNTA@2007-02-06 | MDGL | 0.00273 | 268.1% | 0.7316% | 12.6% |  |
| 2023-03-01 | RETA@2016-05-26 | RETA | 0.00220 | 198.9% | 0.4384% | 7.5% |  |
| 2022-08-04 | CCXI@2012-02-08 | CCXI | 0.00273 | 109.2% | 0.2984% | 5.1% |  |
| 2022-12-16 | MAXR@2017-10-10 | MAXR | 0.00197 | 124.8% | 0.2463% | 4.2% |  |
| 2023-11-30 | IMGN@2004-01-02 | IMGN | -0.00268 | 82.8% | -0.2218% | -3.8% |  |
| 2023-09-26 | HSAC@2019-06-21 | IMVT | 0.00212 | 97.0% | 0.2054% | 3.5% |  |
| 2022-05-09 | RES@2004-01-02 | RES | -0.01371 | -14.0% | 0.1925% | 3.3% |  |
| 2023-01-23 | CPRX@2006-11-08 | CPRX | 0.00645 | -29.0% | -0.1874% | -3.2% |  |
| 2022-08-08 | KRTX@2019-06-28 | KRTX | 0.00253 | 71.8% | 0.1818% | 3.1% |  |
| 2022-04-26 | PTGX@2016-08-11 | PTGX | 0.00364 | -49.9% | -0.1816% | -3.1% |  |

### Book at the unsmoothed (h=0), gross Sharpe 1.21

- Top 1% of name-days: 27% of the gross P&L (14% of the absolute contributions); top 10 names: 7%.
- Returns clipped at ±30%: gross Sharpe 1.52 (return a year 2.78% against 2.62%).
- Against the market: long side 2.36% a year (Sharpe 1.09), short side 0.30% (Sharpe 0.15; positive = its names lagged the market); long share 89%. Raw: long 3.73%, short -1.11%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 14% | 0.36% | 0.22 | 0.08 |
| mid | 56% | 1.47% | 1.09 | 0.08 |
| high | 30% | 0.79% | 0.70 | 0.09 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| IMGN@2004-01-02 | IMGN | -0.708% | -27.0% | 12 |
| RETA@2016-05-26 | RETA | 0.448% | 17.1% | 21 |
| PHR@2019-07-18 | PHR | 0.383% | 14.6% | 2 |
| TRU@2015-06-25 | TRU | -0.242% | -9.2% | 23 |
| TSLA@2010-06-29 | TSLA | -0.220% | -8.4% | 15 |
| ALNY@2004-05-28 | ALNY | 0.201% | 7.7% | 24 |
| PINS@2019-04-18 | PINS | -0.179% | -6.8% | 24 |
| CDLX@2018-02-09 | CDLX | 0.171% | 6.5% | 15 |
| RBIN@2004-01-02 | DORM | 0.166% | 6.3% | 19 |
| DMYI@2021-01-04 | IONQ | 0.158% | 6.0% | 7 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2023-05-03 | IMGN@2004-01-02 | IMGN | -0.01071 | 135.8% | -1.4536% | -27.9% |  |
| 2023-03-01 | RETA@2016-05-26 | RETA | 0.00428 | 198.9% | 0.8510% | 16.3% |  |
| 2023-12-12 | PHR@2019-07-18 | PHR | 0.07279 | 6.7% | 0.4850% | 9.3% |  |
| 2022-08-03 | ALNY@2004-05-28 | ALNY | 0.00753 | 49.3% | 0.3715% | 7.1% |  |
| 2022-04-28 | SNAP@2017-03-02 | SNAP | -0.04930 | 6.3% | -0.3130% | -6.0% |  |
| 2023-12-11 | PHR@2019-07-18 | PHR | 0.06921 | 4.0% | 0.2762% | 5.3% |  |
| 2022-02-15 | AOSL@2010-04-29 | AOSL | -0.01806 | 14.0% | -0.2529% | -4.9% |  |
| 2022-02-24 | WFII@2004-01-02 | KTOS | 0.01040 | 21.7% | 0.2262% | 4.3% |  |
| 2022-02-15 | CLSK@2020-01-24 | CLSK | -0.01201 | 18.6% | -0.2232% | -4.3% |  |
| 2023-12-12 | DOCU@2018-04-27 | DOCU | 0.05205 | 4.2% | 0.2209% | 4.2% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.69 | 0.87 | 0.51 |

## Trials

Trials in this window, every evaluation counted: **6,056**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
