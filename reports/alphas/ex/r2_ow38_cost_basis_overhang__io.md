# r2_ow38_cost_basis_overhang__io

Institutional capital-gains overhang: ACT 13F filers' (10-500 positions) average cost rebuilt from quarterly share changes (13 quarters), share-weighted RP, CGO = 1 - RP / P; z(IO x CGO): overhang weighted by the ACT share of the company.

Family OW, catalogue idea OW38; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.75** |
| Sharpe, gross, unsmoothed | 0.12 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.71 / 0.34 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.84 / 0.17 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -99% / 17% / -0% |
| rank IC (1 session ahead), mean | 0.0035 |
| IC information ratio, annualised | 1.19 |
| IC t-stat (Newey-West, 10 lags) | 3.44 |
| years with positive IC | 70% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0035 / 3.44 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.33 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.75 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.53 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.53 |
| Sharpe, net, traded one session later | 0.53 |
| Sharpe, net of the cost model ($100M) | 0.26 |
| annual return, net of 5 bps | 1.40% |
| daily turnover | 2.5% |
| cost-model cost a year | 1.04% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.37% / 0.61% |
| beta to the equal-weighted market | -0.02 |
| universe coverage | 94% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.81.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.75 | 0.42 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | 0.12 | -0.01 |
| residual Sharpe after momentum and reversal | 0.71 | 0.57 |
| Sharpe, gross, returns clipped at ±30% | 0.84 | 0.55 |
| rank IC x 100 | 0.35 | 0.55 |
| IC t-stat | 3.44 | 3.89 |
| P&L t-stat, gross, unsmoothed | 0.33 | -0.04 |
| Sharpe, gross, best-net half-life | 0.75 | 0.42 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.53 | 0.28 |
| best-net half-life | 60 | 60 |
| style R² | 0.65 | 0.79 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.75 | **0.71** | 0.33 | -0.04 | 0.33 |
| unsmoothed (h0) | 0.12 | 0.34 | 0.28 | -0.33 | 0.34 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.13 | -0.20 | -0.00 | 0.14 | -0.06 | -0.21 | 0.52 | 0.02 | 0.60 | 0.21 | -0.38 | -0.36 | -0.19 | -0.30 | 0.29 | 0.65 | 0.50 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.43 | 0.12 | -1.31% | 1.42% | 11.3% |
| 2 | -0.06 | 0.27 | -0.17% | 0.70% | 5.6% |
| 5 | 0.09 | 0.36 | 0.26% | 0.52% | 4.1% |
| 10 | 0.23 | 0.47 | 0.63% | 0.43% | 3.4% |
| 20 | 0.37 | 0.59 | 1.02% | 0.37% | 2.9% |
| 40 | 0.49 | 0.71 | 1.31% | 0.33% | 2.6% |
| 60 | 0.53 | 0.75 | 1.40% | 0.32% | 2.5% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.35 | 0.38 | 0.39 | 0.41 | 0.43 | 0.43 | 0.45 | 0.45 | 0.45 | 0.46 | 0.45 | 0.47 | 0.49 | 0.52 | 0.51 | 0.52 | 0.51 | 0.51 | 0.53 | 0.54 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.12 | -0.54 | -0.87 | -2.09 | -3.18 | -0.54 | -0.87 |
| 2013 | 0.18 | 1.24 | 0.91 | 0.93 | 0.00 | 1.24 | 0.91 |
| 2014 | -0.01 | 1.49 | 1.21 | 1.05 | 0.36 | 1.49 | 1.21 |
| 2015 | 0.15 | 2.36 | 2.08 | 1.25 | 0.43 | 2.36 | 2.08 |
| 2016 | -0.13 | -0.57 | -0.80 | -0.37 | -1.01 | -0.57 | -0.80 |
| 2017 | 0.40 | 1.74 | 1.52 | 1.09 | 0.39 | 1.74 | 1.52 |
| 2018 | 0.54 | 1.50 | 1.24 | 0.58 | -0.19 | 1.50 | 1.24 |
| 2019 | 0.70 | -0.01 | -0.28 | 0.01 | -0.75 | -0.01 | -0.28 |
| 2020 | 0.85 | 1.15 | 0.97 | 0.08 | -0.26 | 1.15 | 0.97 |
| 2021 | 0.90 | 0.14 | 0.01 | -0.63 | -0.96 | 0.14 | 0.01 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.75

- Top 1% of name-days: -99% of the gross P&L (17% of the absolute contributions); top 10 names: -0%.
- Returns clipped at ±30%: gross Sharpe 0.84 (return a year 2.17% against 1.97%).
- Against the market: long side 1.37% a year (Sharpe 0.70), short side 0.61% (Sharpe 0.28; positive = its names lagged the market); long share 69%. Raw: long 9.23%, short -7.26%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 11% | 0.21% | 0.18 | 0.33 |
| mid | 69% | 1.36% | 0.86 | 0.36 |
| high | 20% | 0.40% | 0.33 | 0.31 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| AXSM@2015-11-19 | AXSM | -0.069% | -3.5% | 695 |
| IMMU@2004-01-02 |  | 0.066% | 3.4% | 926 |
| MGNX@2013-10-10 | MGNX | -0.066% | -3.4% | 1742 |
| ATRA@2014-10-16 | ATRA | -0.065% | -3.3% | 1562 |
| MKTX@2004-11-05 | MKTX | 0.061% | 3.1% | 2517 |
| GEVA@2011-11-04 |  | 0.060% | 3.0% | 664 |
| SGEN@2004-01-02 | SGEN | 0.059% | 3.0% | 2517 |
| MELI@2007-08-10 | MELI | 0.058% | 2.9% | 2517 |
| ARWR@2004-09-03 | ARWR | -0.056% | -2.8% | 1429 |
| MARA@2014-07-28 | MARA | -0.055% | -2.8% | 251 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00205 | 230.9% | -0.4745% | -2.4% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00146 | 295.4% | -0.4306% | -2.2% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | -0.00243 | 145.0% | -0.3520% | -1.8% |  |
| 2015-05-06 | GEVA@2011-11-04 | GEVA | 0.00279 | 112.2% | 0.3126% | 1.6% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | -0.00196 | 130.0% | -0.2545% | -1.3% |  |
| 2016-06-29 | TSRO@2012-06-28 | TSRO | 0.00233 | 108.0% | 0.2519% | 1.3% |  |
| 2014-01-09 | ICPT@2012-10-11 | ICPT | 0.00085 | 281.1% | 0.2391% | 1.2% |  |
| 2013-07-15 | LEAP@2005-06-29 | LEAP | -0.00206 | 112.4% | -0.2314% | -1.2% |  |
| 2017-09-26 | AXON@2015-06-11 | AXON | 0.00281 | -73.9% | -0.2074% | -1.1% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | -0.00120 | 170.8% | -0.2058% | -1.0% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.12

- Top 1% of name-days: -887% of the gross P&L (17% of the absolute contributions); top 10 names: -9%.
- Returns clipped at ±30%: gross Sharpe 0.17 (return a year 0.49% against 0.36%).
- Against the market: long side 0.39% a year (Sharpe 0.21), short side -0.03% (Sharpe -0.01; positive = its names lagged the market); long share 109%. Raw: long 8.26%, short -7.91%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 72% | 0.25% | 0.20 | 0.34 |
| mid | 128% | 0.46% | 0.28 | 0.36 |
| high | -100% | -0.36% | -0.25 | 0.30 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| MGNX@2013-10-10 | MGNX | -0.086% | -24.3% | 1742 |
| CWEI@2004-01-02 |  | 0.063% | 17.6% | 1340 |
| ICPT@2012-10-11 | ICPT | 0.061% | 17.1% | 2012 |
| AXSM@2015-11-19 | AXSM | -0.060% | -17.0% | 695 |
| ATRA@2014-10-16 | ATRA | -0.060% | -16.8% | 1562 |
| MAXR@2017-10-10 | MAXR | -0.054% | -15.1% | 651 |
| FOSL@2004-01-02 | FOSL | 0.053% | 14.8% | 2053 |
| GEVA@2011-11-04 |  | 0.052% | 14.7% | 664 |
| STRP@2013-08-01 |  | 0.052% | 14.5% | 565 |
| NVAX@2004-01-02 | NVAX | -0.051% | -14.4% | 985 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00150 | 230.9% | -0.3465% | -9.7% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00187 | 171.6% | -0.3209% | -9.0% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | -0.00211 | 145.0% | -0.3055% | -8.6% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | -0.00231 | 130.4% | -0.3010% | -8.5% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | -0.00170 | 170.8% | -0.2905% | -8.2% |  |
| 2015-05-06 | GEVA@2011-11-04 | GEVA | 0.00242 | 112.2% | 0.2719% | 7.6% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | 0.00156 | 151.2% | 0.2353% | 6.6% |  |
| 2016-06-29 | TSRO@2012-06-28 | TSRO | 0.00211 | 108.0% | 0.2283% | 6.4% |  |
| 2016-01-20 | ZFGN@2014-06-19 | ZFGN | 0.00278 | 78.6% | 0.2189% | 6.2% |  |
| 2020-12-09 | ITEK@2015-02-18 | RCKT | 0.00262 | 83.4% | 0.2183% | 6.1% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.34 | 0.39 | 0.41 |

## Trials

Trials in this window, every evaluation counted: **34,232**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
