# r2_ow38_cost_basis_overhang__xpx_fifo

Institutional capital-gains overhang: ACT 13F filers' (10-500 positions) average cost rebuilt from quarterly share changes (13 quarters), share-weighted RP, CGO = 1 - RP / P; __xpx with FIFO cost.

Family OW, catalogue idea OW38; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **1.05** |
| Sharpe, gross, unsmoothed | 0.91 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 1.00 / 0.71 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 1.12 / 0.94 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -43% / 16% / 1% |
| rank IC (1 session ahead), mean | 0.0039 |
| IC information ratio, annualised | 1.43 |
| IC t-stat (Newey-West, 10 lags) | 4.22 |
| years with positive IC | 90% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0039 / 4.22 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.46 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 1.05 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.79 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.79 |
| Sharpe, net, traded one session later | 0.80 |
| Sharpe, net of the cost model ($100M) | 0.47 |
| annual return, net of 5 bps | 1.69% |
| daily turnover | 2.4% |
| cost-model cost a year | 1.00% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.72% / 1.51% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.78.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.05 | 0.55 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | 0.91 | 0.46 |
| residual Sharpe after momentum and reversal | 1.00 | 0.68 |
| Sharpe, gross, returns clipped at ±30% | 1.12 | 0.64 |
| rank IC x 100 | 0.39 | 0.58 |
| IC t-stat | 4.22 | 4.64 |
| P&L t-stat, gross, unsmoothed | 2.46 | 1.25 |
| Sharpe, gross, best-net half-life | 1.05 | 0.55 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.79 | 0.38 |
| best-net half-life | 60 | 60 |
| style R² | 0.57 | 0.75 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 1.05 | **1.00** | 0.16 | -0.01 | 0.11 |
| unsmoothed (h0) | 0.91 | 0.71 | 0.17 | 0.10 | 0.13 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.07 | -0.13 | -0.03 | 0.10 | -0.03 | -0.18 | 0.32 | 0.01 | 0.66 | 0.09 | -0.34 | -0.32 | -0.12 | -0.26 | 0.22 | 0.57 | 0.76 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.24 | 0.91 | 0.56% | 1.29% | 10.2% |
| 2 | 0.55 | 0.94 | 1.24% | 0.63% | 5.0% |
| 5 | 0.63 | 0.95 | 1.41% | 0.47% | 3.7% |
| 10 | 0.70 | 0.99 | 1.57% | 0.39% | 3.1% |
| 20 | 0.76 | 1.03 | 1.67% | 0.34% | 2.7% |
| 40 | 0.78 | 1.04 | 1.68% | 0.32% | 2.5% |
| 60 | 0.79 | 1.05 | 1.69% | 0.31% | 2.4% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.39 | 0.41 | 0.41 | 0.41 | 0.41 | 0.41 | 0.41 | 0.41 | 0.41 | 0.42 | 0.42 | 0.40 | 0.41 | 0.42 | 0.42 | 0.43 | 0.43 | 0.44 | 0.47 | 0.46 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.13 | 0.44 | 0.12 | -0.29 | -1.19 | 0.44 | 0.12 |
| 2013 | 0.17 | 0.24 | -0.11 | 0.50 | -0.40 | 0.24 | -0.11 |
| 2014 | 0.44 | 2.31 | 2.00 | 2.42 | 1.47 | 2.31 | 2.00 |
| 2015 | 0.05 | 2.29 | 1.96 | 1.48 | 0.59 | 2.29 | 1.96 |
| 2016 | -0.07 | 0.07 | -0.16 | 0.19 | -0.39 | 0.07 | -0.16 |
| 2017 | 0.54 | 1.65 | 1.38 | 1.79 | 1.02 | 1.65 | 1.38 |
| 2018 | 0.29 | -0.05 | -0.32 | 0.16 | -0.54 | -0.05 | -0.32 |
| 2019 | 0.73 | 0.88 | 0.58 | 0.42 | -0.33 | 0.88 | 0.58 |
| 2020 | 1.05 | 2.20 | 1.95 | 2.71 | 2.16 | 2.20 | 1.95 |
| 2021 | 0.61 | 0.84 | 0.66 | -0.03 | -0.49 | 0.84 | 0.66 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 1.05

- Top 1% of name-days: -43% of the gross P&L (16% of the absolute contributions); top 10 names: 1%.
- Returns clipped at ±30%: gross Sharpe 1.12 (return a year 2.32% against 2.25%).
- Against the market: long side 0.72% a year (Sharpe 0.52), short side 1.51% (Sharpe 0.76; positive = its names lagged the market); long share 32%. Raw: long 8.60%, short -6.35%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 19% | 0.43% | 0.38 | 0.36 |
| mid | 53% | 1.19% | 1.02 | 0.34 |
| high | 28% | 0.62% | 0.53 | 0.31 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | 0.059% | 2.6% | 2285 |
| CWEI@2004-01-02 |  | 0.058% | 2.6% | 1340 |
| MAXR@2017-10-10 | MAXR | -0.054% | -2.4% | 748 |
| SM@2004-01-02 | SM | 0.051% | 2.3% | 2307 |
| CPE@2004-01-02 | CPE | 0.050% | 2.2% | 1426 |
| AXSM@2015-11-19 | AXSM | -0.050% | -2.2% | 695 |
| TGTX@2013-05-30 | TGTX | -0.049% | -2.2% | 1579 |
| SDRL@2010-04-15 | SDRL | -0.048% | -2.2% | 1151 |
| ITMN@2004-01-02 |  | -0.046% | -2.0% | 691 |
| NFLX@2004-01-02 | NFLX | 0.045% | 2.0% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00262 | 199.7% | 0.5242% | 2.3% |  |
| 2014-01-09 | ICPT@2012-10-11 | ICPT | 0.00138 | 281.1% | 0.3885% | 1.7% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | -0.00210 | 145.0% | -0.3037% | -1.4% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | -0.00172 | 170.8% | -0.2932% | -1.3% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00144 | 193.5% | -0.2784% | -1.2% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | 0.00147 | 151.2% | 0.2220% | 1.0% |  |
| 2013-07-15 | LEAP@2005-06-29 | LEAP | -0.00192 | 112.4% | -0.2159% | -1.0% |  |
| 2016-06-29 | TSRO@2012-06-28 | TSRO | 0.00193 | 108.0% | 0.2088% | 0.9% |  |
| 2015-05-06 | GEVA@2011-11-04 | GEVA | 0.00184 | 112.2% | 0.2069% | 0.9% |  |
| 2021-06-02 | KOSS@2004-01-02 | KOSS | -0.00292 | 68.6% | -0.2004% | -0.9% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.91

- Top 1% of name-days: -62% of the gross P&L (17% of the absolute contributions); top 10 names: 10%.
- Returns clipped at ±30%: gross Sharpe 0.94 (return a year 2.08% against 2.10%).
- Against the market: long side 0.94% a year (Sharpe 0.53), short side 1.16% (Sharpe 0.51; positive = its names lagged the market); long share 45%. Raw: long 8.82%, short -6.73%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 25% | 0.53% | 0.43 | 0.36 |
| mid | 58% | 1.21% | 0.95 | 0.34 |
| high | 17% | 0.35% | 0.28 | 0.31 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ICPT@2012-10-11 | ICPT | 0.074% | 3.5% | 2011 |
| MAXR@2017-10-10 | MAXR | -0.063% | -3.0% | 748 |
| SAGE@2014-07-18 | SAGE | 0.058% | 2.8% | 1622 |
| OVAS@2013-04-30 | OVAS | 0.057% | 2.7% | 463 |
| AXSM@2015-11-19 | AXSM | -0.056% | -2.7% | 695 |
| CCXI@2012-02-08 | CCXI | -0.051% | -2.4% | 481 |
| CWEI@2004-01-02 |  | 0.050% | 2.4% | 1337 |
| ENDP@2004-01-02 | ENDP | 0.046% | 2.2% | 1948 |
| AMC@2013-12-18 | AMC | 0.045% | 2.1% | 1491 |
| PBYI@2012-10-19 | PBYI | 0.045% | 2.1% | 1951 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00211 | 199.7% | 0.4205% | 2.0% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | 0.00230 | 146.0% | 0.3365% | 1.6% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00108 | 295.4% | 0.3203% | 1.5% |  |
| 2014-01-09 | ICPT@2012-10-11 | ICPT | 0.00108 | 281.1% | 0.3037% | 1.5% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | 0.00197 | 151.2% | 0.2975% | 1.4% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | -0.00203 | 145.0% | -0.2940% | -1.4% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | -0.00137 | 170.8% | -0.2340% | -1.1% |  |
| 2021-10-08 | CCXI@2012-02-08 | CCXI | -0.00232 | 96.0% | -0.2231% | -1.1% |  |
| 2021-11-29 | KRYS@2017-09-20 | KRYS | 0.00168 | 121.7% | 0.2046% | 1.0% |  |
| 2015-05-06 | GEVA@2011-11-04 | GEVA | 0.00179 | 112.2% | 0.2003% | 1.0% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.33 | 0.39 | 0.54 |

## Trials

Trials in this window, every evaluation counted: **35,282**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
