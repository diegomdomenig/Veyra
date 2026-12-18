# r2_pa3_voltime_resid_s__dflip_rev

Control for __dflip: the opposite assignment (mirror after calm sessions, trading time after high dispersion).

Family PX-A, catalogue idea PA3; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=2)** | **1.32** |
| Sharpe, gross, unsmoothed | 1.05 |
| Sharpe, gross, after momentum and reversal (h=2 / h0) | 1.09 / 0.72 |
| Sharpe, gross, returns clipped at ±30% (h=2 / h0) | 1.37 / 1.12 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 53% / 12% / 6% |
| rank IC (1 session ahead), mean | 0.0009 |
| IC information ratio, annualised | 0.40 |
| IC t-stat (Newey-West, 10 lags) | 1.07 |
| years with positive IC | 70% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0009 / 1.07 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.48 |
| best-net smoothing half-life (sessions) | 10 |
| Sharpe, gross, best-net half-life | 1.20 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.28 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.18 |
| Sharpe, net, traded one session later | 0.23 |
| Sharpe, net of the cost model ($100M) | -0.76 |
| annual return, net of 5 bps | 0.44% |
| daily turnover | 9.6% |
| cost-model cost a year | 2.85% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.87% / 1.03% |
| beta to the equal-weighted market | 0.02 |
| universe coverage | 98% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.84.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.32 | 1.29 |
| best-gross half-life | 2 | 5 |
| Sharpe, gross, unsmoothed | 1.05 | 1.05 |
| residual Sharpe after momentum and reversal | 1.09 | 1.21 |
| Sharpe, gross, returns clipped at ±30% | 1.37 | 1.31 |
| rank IC x 100 | 0.09 | 0.14 |
| IC t-stat | 1.07 | 1.52 |
| P&L t-stat, gross, unsmoothed | 2.48 | 2.77 |
| Sharpe, gross, best-net half-life | 1.20 | 1.21 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.28 | 0.49 |
| best-net half-life | 10 | 10 |
| style R² | 0.28 | 0.20 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=2) | 1.32 | **1.09** | -0.01 | 0.23 | 0.31 |
| unsmoothed (h0) | 1.05 | 0.72 | 0.00 | 0.27 | 0.36 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.29 | 0.29 | -0.03 | -0.10 | 0.06 | 0.15 | -0.10 | -0.43 | -0.01 | -0.17 | 0.10 | 0.18 | 0.16 | 0.14 | -0.04 | 0.28 | -0.37 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.76 | 1.05 | -2.99% | 4.53% | 36.0% |
| 2 | -0.18 | 1.32 | -0.28% | 2.14% | 17.0% |
| 5 | 0.18 | 1.31 | 0.27% | 1.51% | 12.0% |
| 10 | 0.28 | 1.20 | 0.44% | 1.21% | 9.6% |
| 20 | 0.27 | 1.03 | 0.45% | 1.01% | 8.0% |
| 40 | 0.21 | 0.83 | 0.37% | 0.86% | 6.8% |
| 60 | 0.19 | 0.74 | 0.35% | 0.78% | 6.2% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.09 | 0.14 | 0.19 | 0.17 | 0.15 | 0.13 | 0.09 | 0.07 | 0.07 | 0.09 | 0.07 | 0.04 | 0.01 | -0.02 | 0.00 | -0.02 | 0.02 | -0.01 | -0.02 | -0.01 |

## By year

Sharpe gross / net at the best-gross half-life (h=2), unsmoothed (h0) and at the best-net half-life (h=10).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.28 | 2.94 | 0.53 | 2.96 | -1.60 | 2.92 | 1.55 |
| 2013 | 0.19 | 1.23 | -1.35 | 1.15 | -3.98 | 0.68 | -0.86 |
| 2014 | 0.16 | 1.30 | -0.70 | 0.86 | -2.90 | 0.20 | -0.96 |
| 2015 | -0.01 | 1.69 | -0.43 | 1.52 | -2.75 | 0.00 | -1.12 |
| 2016 | 0.20 | 1.38 | -0.50 | 1.31 | -2.38 | 1.71 | 0.57 |
| 2017 | 0.17 | 1.17 | -1.18 | 0.67 | -4.23 | 2.05 | 0.69 |
| 2018 | 0.25 | 1.58 | -0.33 | 2.25 | -1.72 | 0.62 | -0.55 |
| 2019 | -0.38 | -0.28 | -2.51 | -1.04 | -5.44 | 1.17 | -0.12 |
| 2020 | -0.02 | 1.42 | 0.71 | 1.27 | 0.02 | 1.21 | 0.76 |
| 2021 | 0.04 | 2.21 | 0.96 | 1.14 | -1.30 | 2.63 | 1.76 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=2), gross Sharpe 1.32

- Top 1% of name-days: 53% of the gross P&L (12% of the absolute contributions); top 10 names: 6%.
- Returns clipped at ±30%: gross Sharpe 1.37 (return a year 2.09% against 2.11%).
- Against the market: long side 1.05% a year (Sharpe 1.25), short side 1.06% (Sharpe 1.21; positive = its names lagged the market); long share 50%. Raw: long 8.93%, short -6.82%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 33% | 0.69% | 0.73 | 0.34 |
| mid | 37% | 0.78% | 0.99 | 0.33 |
| high | 30% | 0.63% | 0.83 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| TGI@2004-01-02 | TGI | 0.032% | 1.5% | 2514 |
| LL@2007-11-09 | LL | 0.030% | 1.4% | 2074 |
| HTI@2004-11-01 | HALO | 0.029% | 1.4% | 2517 |
| SEDG@2015-03-26 | SEDG | 0.027% | 1.3% | 1436 |
| PTCT@2013-06-20 | PTCT | 0.025% | 1.2% | 1825 |
| MTW@2004-01-02 | MTW | 0.024% | 1.2% | 2412 |
| BBBY@2004-01-02 | BBBY | -0.023% | -1.1% | 2496 |
| AXSM@2015-11-19 | AXSM | -0.023% | -1.1% | 695 |
| CSIQ@2006-11-09 | CSIQ | 0.023% | 1.1% | 2132 |
| BKD@2005-11-22 | BKD | -0.023% | -1.1% | 2074 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00083 | 281.1% | -0.2329% | -1.1% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00101 | 193.5% | -0.1963% | -0.9% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.00114 | 130.4% | 0.1488% | 0.7% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00080 | 171.6% | 0.1372% | 0.7% |  |
| 2015-05-06 | GEVA@2011-11-04 | GEVA | -0.00109 | 112.2% | -0.1220% | -0.6% |  |
| 2020-03-19 | GES@2004-01-02 | GES | 0.00095 | 124.5% | 0.1187% | 0.6% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | 0.00078 | 151.2% | 0.1179% | 0.6% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | 0.00066 | 168.1% | 0.1106% | 0.5% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | 0.00089 | 119.6% | 0.1067% | 0.5% |  |
| 2019-12-09 | ARQL@2004-01-02 | ARQL | 0.00095 | 103.9% | 0.0991% | 0.5% |  |

### Book at the unsmoothed (h=0), gross Sharpe 1.05

- Top 1% of name-days: 63% of the gross P&L (11% of the absolute contributions); top 10 names: 3%.
- Returns clipped at ±30%: gross Sharpe 1.12 (return a year 1.83% against 1.79%).
- Against the market: long side 0.93% a year (Sharpe 1.04), short side 0.86% (Sharpe 0.93; positive = its names lagged the market); long share 52%. Raw: long 8.81%, short -7.03%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 36% | 0.64% | 0.67 | 0.34 |
| mid | 36% | 0.64% | 0.80 | 0.33 |
| high | 29% | 0.51% | 0.63 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| LL@2007-11-09 | LL | 0.028% | 1.6% | 2059 |
| TGI@2004-01-02 | TGI | 0.027% | 1.5% | 2484 |
| OFG@2004-01-02 | OFG | -0.027% | -1.5% | 2486 |
| SEDG@2015-03-26 | SEDG | 0.027% | 1.5% | 1425 |
| MTW@2004-01-02 | MTW | 0.026% | 1.5% | 2402 |
| GEB@2004-01-02 | INO | -0.026% | -1.4% | 1297 |
| SMTC@2004-01-02 | SMTC | 0.025% | 1.4% | 2481 |
| AXSM@2015-11-19 | AXSM | -0.025% | -1.4% | 694 |
| PBYI@2012-10-19 | PBYI | 0.024% | 1.3% | 1946 |
| FLR@2004-01-02 | FLR | -0.024% | -1.3% | 2484 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00080 | 281.1% | -0.2254% | -1.3% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00092 | 193.5% | -0.1772% | -1.0% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | 0.00105 | 119.6% | 0.1251% | 0.7% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00072 | 171.6% | 0.1228% | 0.7% |  |
| 2020-03-19 | GES@2004-01-02 | GES | 0.00095 | 124.5% | 0.1179% | 0.7% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | 0.00077 | 151.2% | 0.1163% | 0.7% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.00088 | 130.4% | 0.1152% | 0.6% |  |
| 2019-12-09 | ARQL@2004-01-02 | ARQL | 0.00101 | 103.9% | 0.1052% | 0.6% |  |
| 2020-04-06 | IMMU@2004-01-02 | IMMU | -0.00100 | 99.8% | -0.0998% | -0.6% |  |
| 2018-02-14 | FOSL@2004-01-02 | FOSL | -0.00110 | 87.7% | -0.0961% | -0.5% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.05 | 0.00 | 0.21 |

## Trials

Trials in this window, every evaluation counted: **9,746**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
