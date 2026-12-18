# r2_pm42_signed_volume_co__raw_dv

Main with the plain monthly sign and dollar volume (the two better tweaks).

Family PM, catalogue idea PM42; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.44** |
| Sharpe, gross, unsmoothed | 0.36 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.26 / 0.06 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.40 / 0.33 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -25% / 14% / 28% |
| rank IC (1 session ahead), mean | 0.0062 |
| IC information ratio, annualised | 1.27 |
| IC t-stat (Newey-West, 10 lags) | 4.04 |
| years with positive IC | 90% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0062 / 4.04 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.16 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.44 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.29 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.29 |
| Sharpe, net, traded one session later | 0.29 |
| Sharpe, net of the cost model ($100M) | 0.12 |
| annual return, net of 5 bps | 1.19% |
| daily turnover | 3.0% |
| cost-model cost a year | 1.06% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.17% / 0.67% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.91.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.44 | 0.34 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | 0.36 | 0.27 |
| residual Sharpe after momentum and reversal | 0.26 | 0.82 |
| Sharpe, gross, returns clipped at ±30% | 0.40 | 0.34 |
| rank IC x 100 | 0.62 | 0.83 |
| IC t-stat | 4.04 | 4.17 |
| P&L t-stat, gross, unsmoothed | 1.16 | 0.86 |
| Sharpe, gross, best-net half-life | 0.44 | 0.34 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.29 | 0.22 |
| best-net half-life | 60 | 60 |
| style R² | 0.90 | 0.88 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.44 | **0.26** | 0.88 | 0.00 | 0.93 |
| unsmoothed (h0) | 0.36 | 0.06 | 0.69 | -0.01 | 0.88 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.03 | -0.13 | 0.19 | 0.00 | -0.04 | 0.02 | 0.92 | -0.02 | 0.39 | 0.16 | -0.35 | -0.37 | -0.29 | -0.30 | 0.28 | 0.90 | 0.06 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.88 | 0.36 | -6.27% | 7.23% | 57.4% |
| 2 | -0.35 | 0.37 | -1.36% | 2.53% | 20.1% |
| 5 | -0.01 | 0.38 | -0.02% | 1.31% | 10.4% |
| 10 | 0.14 | 0.39 | 0.55% | 0.80% | 6.3% |
| 20 | 0.21 | 0.40 | 0.85% | 0.53% | 4.2% |
| 40 | 0.25 | 0.41 | 1.05% | 0.41% | 3.2% |
| 60 | 0.29 | 0.44 | 1.19% | 0.37% | 3.0% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.62 | 0.58 | 0.62 | 0.61 | 0.57 | 0.58 | 0.60 | 0.54 | 0.58 | 0.59 | 0.56 | 0.60 | 0.62 | 0.63 | 0.58 | 0.60 | 0.60 | 0.59 | 0.61 | 0.63 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.27 | 0.34 | 0.15 | -0.11 | -3.23 | 0.34 | 0.15 |
| 2013 | 0.53 | 0.45 | 0.22 | 0.36 | -2.87 | 0.45 | 0.22 |
| 2014 | 0.46 | -0.18 | -0.42 | 0.26 | -3.18 | -0.18 | -0.42 |
| 2015 | 1.36 | 1.28 | 1.15 | 1.08 | -0.86 | 1.28 | 1.15 |
| 2016 | -0.06 | -1.18 | -1.34 | -0.77 | -3.45 | -1.18 | -1.34 |
| 2017 | 0.79 | 1.28 | 1.11 | 0.94 | -1.54 | 1.28 | 1.11 |
| 2018 | 0.82 | 0.57 | 0.40 | 0.89 | -1.53 | 0.57 | 0.40 |
| 2019 | 0.36 | -0.16 | -0.30 | -0.21 | -2.42 | -0.16 | -0.30 |
| 2020 | 0.70 | 0.52 | 0.41 | 0.09 | -1.30 | 0.52 | 0.41 |
| 2021 | 0.99 | 1.24 | 1.10 | 1.14 | -1.05 | 1.24 | 1.10 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.44

- Top 1% of name-days: -25% of the gross P&L (14% of the absolute contributions); top 10 names: 28%.
- Returns clipped at ±30%: gross Sharpe 0.40 (return a year 1.63% against 1.81%).
- Against the market: long side 1.17% a year (Sharpe 0.46), short side 0.67% (Sharpe 0.36; positive = its names lagged the market); long share 63%. Raw: long 9.02%, short -7.20%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 4% | 0.08% | 0.06 | 0.33 |
| mid | 61% | 1.10% | 0.61 | 0.35 |
| high | 35% | 0.64% | 0.34 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| AVII@2004-01-02 | SRPT | 0.076% | 4.2% | 2328 |
| AXSM@2015-11-19 | AXSM | 0.065% | 3.6% | 695 |
| NVAX@2004-01-02 | NVAX | 0.055% | 3.1% | 985 |
| INHX@2004-06-04 |  | 0.053% | 2.9% | 40 |
| GME@2004-01-02 | GME | 0.050% | 2.7% | 2285 |
| PCYC@2004-01-02 |  | 0.047% | 2.6% | 857 |
| AEGR@2010-10-22 | AEGR | 0.042% | 2.3% | 817 |
| GPAC@2015-10-29 | PRPL | 0.040% | 2.2% | 442 |
| TNDM@2013-11-14 | TNDM | 0.039% | 2.1% | 903 |
| SHOP@2015-05-21 | SHOP | 0.039% | 2.1% | 1407 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00294 | 199.7% | 0.5864% | 3.2% |  |
| 2012-01-09 | INHX@2004-06-04 | INHX | 0.00358 | 140.1% | 0.5011% | 2.8% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00137 | 145.0% | 0.1986% | 1.1% |  |
| 2019-12-09 | ARQL@2004-01-02 | ARQL | 0.00186 | 103.9% | 0.1929% | 1.1% |  |
| 2013-01-31 | CLN@2004-01-02 | CLSN | 0.00225 | -81.2% | -0.1828% | -1.0% | yes |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00078 | 230.9% | -0.1808% | -1.0% |  |
| 2019-12-16 | AXSM@2015-11-19 | AXSM | 0.00251 | 70.5% | 0.1770% | 1.0% |  |
| 2019-06-05 | IFRX@2017-11-08 | IFRX | 0.00182 | -91.8% | -0.1672% | -0.9% | yes |
| 2019-08-05 | ALLK@2018-07-19 | ALLK | 0.00147 | 110.5% | 0.1627% | 0.9% |  |
| 2021-09-22 | MRIN@2013-03-22 | MRIN | 0.00261 | 61.9% | 0.1615% | 0.9% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.36

- Top 1% of name-days: -57% of the gross P&L (13% of the absolute contributions); top 10 names: 25%.
- Returns clipped at ±30%: gross Sharpe 0.33 (return a year 1.10% against 1.21%).
- Against the market: long side 0.87% a year (Sharpe 0.44), short side 0.37% (Sharpe 0.24; positive = its names lagged the market); long share 70%. Raw: long 8.72%, short -7.51%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -9% | -0.11% | -0.10 | 0.33 |
| mid | 72% | 0.88% | 0.61 | 0.34 |
| high | 37% | 0.45% | 0.30 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | 0.062% | 5.1% | 2285 |
| AVII@2004-01-02 | SRPT | 0.044% | 3.6% | 2328 |
| PCYC@2004-01-02 |  | 0.035% | 2.9% | 857 |
| AXSM@2015-11-19 | AXSM | 0.035% | 2.9% | 695 |
| AEGR@2010-10-22 | AEGR | 0.035% | 2.9% | 817 |
| INHX@2004-06-04 |  | 0.033% | 2.8% | 40 |
| SPWRA@2008-09-30 | SPWR | 0.031% | 2.6% | 2331 |
| MBI@2004-01-02 | MBI | -0.031% | -2.6% | 2517 |
| ACAD@2004-05-27 | ACAD | 0.031% | 2.6% | 2245 |
| TNDM@2013-11-14 | TNDM | 0.030% | 2.5% | 903 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00194 | 199.7% | 0.3869% | 3.2% |  |
| 2012-01-09 | INHX@2004-06-04 | INHX | 0.00230 | 140.1% | 0.3228% | 2.7% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00082 | 295.4% | -0.2426% | -2.0% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | 0.00201 | 95.2% | 0.1918% | 1.6% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | -0.00144 | 130.0% | -0.1873% | -1.5% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00072 | 230.9% | -0.1669% | -1.4% |  |
| 2013-01-31 | CLN@2004-01-02 | CLSN | 0.00187 | -81.2% | -0.1515% | -1.3% | yes |
| 2017-04-10 | STRP@2013-08-01 | STRP | -0.00094 | 151.2% | -0.1427% | -1.2% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00093 | 145.0% | 0.1349% | 1.1% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00077 | 171.6% | -0.1318% | -1.1% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.43 | 0.75 | 0.72 |

## Trials

Trials in this window, every evaluation counted: **37,396**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
