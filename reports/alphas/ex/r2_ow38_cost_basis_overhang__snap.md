# r2_ow38_cost_basis_overhang__snap

Institutional capital-gains overhang: ACT 13F filers' (10-500 positions) average cost rebuilt from quarterly share changes (13 quarters), share-weighted RP, CGO = 1 - RP / P; SNAP clock: S(q) to S(q+1).

Family OW, catalogue idea OW38; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.81** |
| Sharpe, gross, unsmoothed | -0.12 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.85 / 0.12 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.85 / -0.11 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -72% / 16% / 10% |
| rank IC (1 session ahead), mean | 0.0040 |
| IC information ratio, annualised | 1.07 |
| IC t-stat (Newey-West, 10 lags) | 3.09 |
| years with positive IC | 80% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0040 / 3.09 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.32 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.81 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.61 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.61 |
| Sharpe, net, traded one session later | 0.62 |
| Sharpe, net of the cost model ($100M) | 0.36 |
| annual return, net of 5 bps | 1.80% |
| daily turnover | 2.6% |
| cost-model cost a year | 1.06% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.01% / 1.37% |
| beta to the equal-weighted market | -0.02 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.77.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.81 | 0.39 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | -0.12 | -0.14 |
| residual Sharpe after momentum and reversal | 0.85 | 0.59 |
| Sharpe, gross, returns clipped at ±30% | 0.85 | 0.48 |
| rank IC x 100 | 0.40 | 0.68 |
| IC t-stat | 3.09 | 3.78 |
| P&L t-stat, gross, unsmoothed | -0.32 | -0.41 |
| Sharpe, gross, best-net half-life | 0.81 | 0.39 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.61 | 0.27 |
| best-net half-life | 60 | 60 |
| style R² | 0.75 | 0.87 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.81 | **0.85** | 0.43 | -0.08 | 0.45 |
| unsmoothed (h0) | -0.12 | 0.12 | 0.32 | -0.44 | 0.42 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.13 | -0.24 | -0.04 | 0.10 | -0.01 | -0.24 | 0.60 | 0.07 | 0.61 | 0.25 | -0.40 | -0.39 | -0.19 | -0.29 | 0.25 | 0.75 | 0.67 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.69 | -0.12 | -2.34% | 1.68% | 13.4% |
| 2 | -0.29 | 0.03 | -0.95% | 0.81% | 6.4% |
| 5 | -0.08 | 0.19 | -0.24% | 0.59% | 4.6% |
| 10 | 0.13 | 0.36 | 0.40% | 0.47% | 3.7% |
| 20 | 0.35 | 0.56 | 1.07% | 0.39% | 3.1% |
| 40 | 0.52 | 0.72 | 1.57% | 0.35% | 2.8% |
| 60 | 0.61 | 0.81 | 1.80% | 0.33% | 2.6% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.40 | 0.44 | 0.44 | 0.47 | 0.49 | 0.50 | 0.53 | 0.53 | 0.54 | 0.55 | 0.54 | 0.57 | 0.60 | 0.63 | 0.63 | 0.65 | 0.65 | 0.66 | 0.69 | 0.70 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.27 | -0.11 | -0.40 | -2.19 | -3.33 | -0.11 | -0.40 |
| 2013 | 0.38 | 0.75 | 0.46 | 0.83 | -0.07 | 0.75 | 0.46 |
| 2014 | 0.08 | 1.48 | 1.25 | 0.96 | 0.29 | 1.48 | 1.25 |
| 2015 | 0.39 | 2.23 | 2.00 | 0.85 | 0.09 | 2.23 | 2.00 |
| 2016 | -0.14 | -0.87 | -1.09 | -0.71 | -1.37 | -0.87 | -1.09 |
| 2017 | 0.44 | 1.62 | 1.41 | 0.62 | -0.12 | 1.62 | 1.41 |
| 2018 | 0.68 | 1.09 | 0.87 | 0.05 | -0.71 | 1.09 | 0.87 |
| 2019 | 0.64 | 0.38 | 0.14 | -0.11 | -0.91 | 0.38 | 0.14 |
| 2020 | 0.84 | 0.94 | 0.79 | -0.60 | -0.93 | 0.94 | 0.79 |
| 2021 | 0.93 | 0.74 | 0.60 | -0.45 | -0.86 | 0.74 | 0.60 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.81

- Top 1% of name-days: -72% of the gross P&L (16% of the absolute contributions); top 10 names: 10%.
- Returns clipped at ±30%: gross Sharpe 0.85 (return a year 2.46% against 2.38%).
- Against the market: long side 1.01% a year (Sharpe 0.69), short side 1.37% (Sharpe 0.60; positive = its names lagged the market); long share 42%. Raw: long 8.87%, short -6.49%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 25% | 0.60% | 0.48 | 0.36 |
| mid | 60% | 1.44% | 1.07 | 0.34 |
| high | 14% | 0.34% | 0.24 | 0.30 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ICPT@2012-10-11 | ICPT | 0.072% | 3.0% | 2014 |
| STMP@2004-01-02 |  | 0.052% | 2.2% | 2475 |
| STRP@2013-08-01 |  | 0.050% | 2.1% | 565 |
| SM@2004-01-02 | SM | 0.048% | 2.0% | 2307 |
| AXSM@2015-11-19 | AXSM | -0.048% | -2.0% | 695 |
| CLVS@2011-11-16 | CLVS | 0.048% | 2.0% | 1913 |
| CPE@2004-01-02 | CPE | 0.048% | 2.0% | 1426 |
| GME@2004-01-02 | GME | 0.047% | 2.0% | 2285 |
| ITMN@2004-01-02 |  | -0.046% | -1.9% | 691 |
| TGTX@2013-05-30 | TGTX | -0.043% | -1.8% | 1579 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2012-10-11 | ICPT | 0.00205 | 281.1% | 0.5771% | 2.4% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00242 | 199.7% | 0.4827% | 2.0% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | -0.00204 | 145.0% | -0.2954% | -1.2% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | -0.00159 | 170.8% | -0.2718% | -1.1% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | 0.00160 | 151.2% | 0.2413% | 1.0% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00104 | 230.9% | -0.2412% | -1.0% |  |
| 2012-01-09 | INHX@2004-06-04 | INHX | -0.00160 | 140.1% | -0.2246% | -0.9% |  |
| 2016-06-29 | TSRO@2012-06-28 | TSRO | 0.00196 | 108.0% | 0.2115% | 0.9% |  |
| 2015-05-06 | GEVA@2011-11-04 | GEVA | 0.00186 | 112.2% | 0.2083% | 0.9% |  |
| 2016-06-14 | DPII@2004-01-02 | INFI | -0.00262 | -69.2% | 0.1813% | 0.8% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.12

- Top 1% of name-days: 839% of the gross P&L (16% of the absolute contributions); top 10 names: -12%.
- Returns clipped at ±30%: gross Sharpe -0.11 (return a year -0.35% against -0.41%).
- Against the market: long side -0.41% a year (Sharpe -0.27), short side -0.01% (Sharpe -0.00; positive = its names lagged the market); long share 97%. Raw: long 7.47%, short -7.88%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 9% | -0.04% | -0.03 | 0.37 |
| mid | -45% | 0.19% | 0.13 | 0.34 |
| high | 136% | -0.56% | -0.35 | 0.30 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ICPT@2012-10-11 | ICPT | 0.089% | -21.8% | 2012 |
| SAGE@2014-07-18 | SAGE | 0.055% | -13.4% | 1623 |
| LL@2007-11-09 | LL | -0.054% | 13.2% | 2075 |
| STRP@2013-08-01 |  | 0.054% | -13.1% | 565 |
| MGNX@2013-10-10 | MGNX | -0.053% | 13.0% | 1742 |
| CWEI@2004-01-02 |  | 0.053% | -12.9% | 1340 |
| ITMN@2004-01-02 |  | -0.049% | 11.9% | 691 |
| AXSM@2015-11-19 | AXSM | -0.047% | 11.4% | 695 |
| SOLR@2008-07-24 |  | 0.047% | -11.4% | 500 |
| ATRA@2014-10-16 | ATRA | -0.046% | 11.3% | 1562 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2012-10-11 | ICPT | 0.00157 | 281.1% | 0.4409% | -10.8% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | -0.00200 | 170.8% | -0.3422% | 8.4% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00171 | 199.7% | 0.3414% | -8.4% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | 0.00221 | 151.2% | 0.3336% | -8.2% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | 0.00226 | 146.0% | 0.3307% | -8.1% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00151 | 171.6% | -0.2589% | 6.3% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | -0.00197 | 130.4% | -0.2575% | 6.3% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | -0.00176 | 145.0% | -0.2549% | 6.2% |  |
| 2015-05-06 | GEVA@2011-11-04 | GEVA | 0.00182 | 112.2% | 0.2037% | -5.0% |  |
| 2016-06-29 | TSRO@2012-06-28 | TSRO | 0.00178 | 108.0% | 0.1922% | -4.7% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.47 | 0.41 | 0.52 |

## Trials

Trials in this window, every evaluation counted: **34,204**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
