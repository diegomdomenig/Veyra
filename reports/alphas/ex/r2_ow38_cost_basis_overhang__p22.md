# r2_ow38_cost_basis_overhang__p22

Institutional capital-gains overhang: ACT 13F filers' (10-500 positions) average cost rebuilt from quarterly share changes (13 quarters), share-weighted RP, CGO = 1 - RP / P; CGO against the close of t-22 (without the last month).

Family OW, catalogue idea OW38; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **1.03** |
| Sharpe, gross, unsmoothed | 0.63 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 1.00 / 0.49 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 1.10 / 0.72 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -47% / 15% / 4% |
| rank IC (1 session ahead), mean | 0.0054 |
| IC information ratio, annualised | 1.58 |
| IC t-stat (Newey-West, 10 lags) | 4.75 |
| years with positive IC | 90% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0054 / 4.75 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.84 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 1.03 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.80 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.80 |
| Sharpe, net, traded one session later | 0.80 |
| Sharpe, net of the cost model ($100M) | 0.53 |
| annual return, net of 5 bps | 1.95% |
| daily turnover | 2.5% |
| cost-model cost a year | 0.99% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.03% / 1.48% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.72.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.03 | 0.52 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | 0.63 | 0.23 |
| residual Sharpe after momentum and reversal | 1.00 | 0.66 |
| Sharpe, gross, returns clipped at ±30% | 1.10 | 0.63 |
| rank IC x 100 | 0.54 | 0.81 |
| IC t-stat | 4.75 | 5.08 |
| P&L t-stat, gross, unsmoothed | 1.84 | 0.65 |
| Sharpe, gross, best-net half-life | 1.03 | 0.52 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.80 | 0.38 |
| best-net half-life | 60 | 60 |
| style R² | 0.66 | 0.84 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 1.03 | **1.00** | 0.25 | -0.02 | 0.21 |
| unsmoothed (h0) | 0.63 | 0.49 | 0.26 | 0.02 | 0.21 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.06 | -0.16 | -0.09 | 0.10 | 0.00 | -0.25 | 0.42 | 0.01 | 0.66 | 0.17 | -0.37 | -0.33 | -0.12 | -0.24 | 0.24 | 0.66 | 0.74 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.07 | 0.63 | 0.17% | 1.21% | 9.6% |
| 2 | 0.35 | 0.68 | 0.88% | 0.61% | 4.9% |
| 5 | 0.46 | 0.74 | 1.18% | 0.47% | 3.7% |
| 10 | 0.57 | 0.82 | 1.45% | 0.40% | 3.2% |
| 20 | 0.68 | 0.92 | 1.70% | 0.35% | 2.8% |
| 40 | 0.76 | 0.99 | 1.88% | 0.32% | 2.6% |
| 60 | 0.80 | 1.03 | 1.95% | 0.31% | 2.5% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.54 | 0.53 | 0.55 | 0.56 | 0.56 | 0.58 | 0.58 | 0.58 | 0.59 | 0.59 | 0.60 | 0.60 | 0.60 | 0.61 | 0.62 | 0.63 | 0.62 | 0.61 | 0.63 | 0.64 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.04 | 0.36 | 0.02 | -0.76 | -1.75 | 0.36 | 0.02 |
| 2013 | 0.49 | 0.36 | 0.03 | 0.94 | 0.16 | 0.36 | 0.03 |
| 2014 | 0.19 | 1.28 | 1.01 | 1.02 | 0.33 | 1.28 | 1.01 |
| 2015 | 0.37 | 2.66 | 2.37 | 1.66 | 0.92 | 2.66 | 2.37 |
| 2016 | 0.03 | -0.38 | -0.61 | -0.14 | -0.67 | -0.38 | -0.61 |
| 2017 | 0.65 | 1.98 | 1.75 | 1.33 | 0.68 | 1.98 | 1.75 |
| 2018 | 0.66 | 1.10 | 0.85 | 0.66 | 0.05 | 1.10 | 0.85 |
| 2019 | 0.78 | 0.76 | 0.47 | 0.37 | -0.37 | 0.76 | 0.47 |
| 2020 | 1.09 | 1.59 | 1.38 | 1.50 | 1.03 | 1.59 | 1.38 |
| 2021 | 1.14 | 0.91 | 0.76 | 0.07 | -0.25 | 0.91 | 0.76 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 1.03

- Top 1% of name-days: -47% of the gross P&L (15% of the absolute contributions); top 10 names: 4%.
- Returns clipped at ±30%: gross Sharpe 1.10 (return a year 2.62% against 2.52%).
- Against the market: long side 1.03% a year (Sharpe 0.77), short side 1.48% (Sharpe 0.75; positive = its names lagged the market); long share 41%. Raw: long 8.90%, short -6.38%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 31% | 0.78% | 0.69 | 0.36 |
| mid | 57% | 1.43% | 1.21 | 0.34 |
| high | 12% | 0.30% | 0.24 | 0.30 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| CWEI@2004-01-02 |  | 0.050% | 2.0% | 1340 |
| ITMN@2004-01-02 |  | -0.050% | -2.0% | 691 |
| TGTX@2013-05-30 | TGTX | -0.049% | -1.9% | 1579 |
| AXSM@2015-11-19 | AXSM | -0.049% | -1.9% | 695 |
| SM@2004-01-02 | SM | 0.048% | 1.9% | 2307 |
| CPE@2004-01-02 | CPE | 0.048% | 1.9% | 1426 |
| ICPT@2012-10-11 | ICPT | 0.047% | 1.8% | 2014 |
| STMP@2004-01-02 |  | 0.044% | 1.8% | 2475 |
| STRP@2013-08-01 |  | 0.044% | 1.8% | 565 |
| RCPT@2013-05-09 |  | -0.044% | -1.7% | 330 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00215 | 199.7% | 0.4292% | 1.7% |  |
| 2014-01-09 | ICPT@2012-10-11 | ICPT | 0.00137 | 281.1% | 0.3854% | 1.5% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | -0.00194 | 145.0% | -0.2813% | -1.1% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | -0.00164 | 170.8% | -0.2799% | -1.1% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00139 | 193.5% | -0.2689% | -1.1% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | 0.00153 | 151.2% | 0.2309% | 0.9% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00094 | 230.9% | -0.2164% | -0.9% |  |
| 2012-01-09 | INHX@2004-06-04 | INHX | -0.00152 | 140.1% | -0.2136% | -0.8% |  |
| 2015-05-06 | GEVA@2011-11-04 | GEVA | 0.00189 | 112.2% | 0.2120% | 0.8% |  |
| 2016-06-29 | TSRO@2012-06-28 | TSRO | 0.00180 | 108.0% | 0.1945% | 0.8% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.63

- Top 1% of name-days: -127% of the gross P&L (16% of the absolute contributions); top 10 names: 2%.
- Returns clipped at ±30%: gross Sharpe 0.72 (return a year 1.81% against 1.63%).
- Against the market: long side 0.65% a year (Sharpe 0.45), short side 0.95% (Sharpe 0.43; positive = its names lagged the market); long share 41%. Raw: long 8.53%, short -6.90%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 40% | 0.66% | 0.54 | 0.37 |
| mid | 65% | 1.06% | 0.82 | 0.34 |
| high | -5% | -0.08% | -0.06 | 0.30 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ICPT@2012-10-11 | ICPT | 0.079% | 4.9% | 2012 |
| SAGE@2014-07-18 | SAGE | 0.067% | 4.1% | 1623 |
| AXSM@2015-11-19 | AXSM | -0.053% | -3.3% | 695 |
| TGTX@2013-05-30 | TGTX | -0.051% | -3.2% | 1579 |
| STRP@2013-08-01 |  | 0.049% | 3.0% | 565 |
| AMHC@2004-01-02 | TVTY | -0.045% | -2.8% | 2517 |
| ITCI@2014-01-31 | ITCI | -0.043% | -2.7% | 1595 |
| ATRA@2014-10-16 | ATRA | -0.043% | -2.6% | 1562 |
| FOSL@2004-01-02 | FOSL | 0.039% | 2.4% | 2053 |
| SM@2004-01-02 | SM | 0.039% | 2.4% | 2307 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00175 | 199.7% | 0.3486% | 2.1% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | 0.00214 | 151.2% | 0.3239% | 2.0% |  |
| 2014-01-09 | ICPT@2012-10-11 | ICPT | 0.00111 | 281.1% | 0.3116% | 1.9% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | -0.00168 | 145.0% | -0.2432% | -1.5% |  |
| 2021-07-26 | DNJR@2018-03-20 | BTBT | -0.00211 | 109.7% | -0.2316% | -1.4% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00099 | 230.9% | -0.2289% | -1.4% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00107 | 193.5% | -0.2077% | -1.3% |  |
| 2015-05-06 | GEVA@2011-11-04 | GEVA | 0.00182 | 112.2% | 0.2043% | 1.3% |  |
| 2012-01-09 | INHX@2004-06-04 | INHX | -0.00137 | 140.1% | -0.1922% | -1.2% |  |
| 2013-07-15 | LEAP@2005-06-29 | LEAP | -0.00170 | 112.4% | -0.1908% | -1.2% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.64 | 0.54 | 0.59 |

## Trials

Trials in this window, every evaluation counted: **35,156**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
