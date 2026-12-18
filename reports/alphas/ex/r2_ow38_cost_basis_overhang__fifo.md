# r2_ow38_cost_basis_overhang__fifo

Institutional capital-gains overhang: ACT 13F filers' (10-500 positions) average cost rebuilt from quarterly share changes (13 quarters), share-weighted RP, CGO = 1 - RP / P; first-in-first-out cost (variant c, Frazzini).

Family OW, catalogue idea OW38; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.82** |
| Sharpe, gross, unsmoothed | -0.13 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.88 / 0.13 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.86 / -0.12 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -64% / 16% / 13% |
| rank IC (1 session ahead), mean | 0.0040 |
| IC information ratio, annualised | 1.07 |
| IC t-stat (Newey-West, 10 lags) | 3.10 |
| years with positive IC | 80% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0040 / 3.10 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.35 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.82 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.62 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.62 |
| Sharpe, net, traded one session later | 0.63 |
| Sharpe, net of the cost model ($100M) | 0.37 |
| annual return, net of 5 bps | 1.83% |
| daily turnover | 2.7% |
| cost-model cost a year | 1.07% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.05% / 1.36% |
| beta to the equal-weighted market | -0.02 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.77.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.82 | 0.39 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | -0.13 | -0.14 |
| residual Sharpe after momentum and reversal | 0.88 | 0.60 |
| Sharpe, gross, returns clipped at ±30% | 0.86 | 0.49 |
| rank IC x 100 | 0.40 | 0.68 |
| IC t-stat | 3.10 | 3.79 |
| P&L t-stat, gross, unsmoothed | -0.35 | -0.42 |
| Sharpe, gross, best-net half-life | 0.82 | 0.39 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.62 | 0.28 |
| best-net half-life | 60 | 60 |
| style R² | 0.74 | 0.87 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.82 | **0.88** | 0.44 | -0.08 | 0.46 |
| unsmoothed (h0) | -0.13 | 0.13 | 0.32 | -0.45 | 0.43 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.13 | -0.25 | -0.05 | 0.10 | -0.01 | -0.26 | 0.61 | 0.07 | 0.59 | 0.26 | -0.40 | -0.38 | -0.19 | -0.28 | 0.25 | 0.74 | 0.70 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.71 | -0.13 | -2.43% | 1.72% | 13.7% |
| 2 | -0.31 | 0.02 | -1.02% | 0.82% | 6.5% |
| 5 | -0.09 | 0.17 | -0.30% | 0.60% | 4.7% |
| 10 | 0.12 | 0.36 | 0.39% | 0.47% | 3.8% |
| 20 | 0.35 | 0.56 | 1.07% | 0.40% | 3.1% |
| 40 | 0.53 | 0.73 | 1.60% | 0.35% | 2.8% |
| 60 | 0.62 | 0.82 | 1.83% | 0.34% | 2.7% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.40 | 0.43 | 0.45 | 0.47 | 0.49 | 0.50 | 0.53 | 0.53 | 0.54 | 0.56 | 0.55 | 0.58 | 0.60 | 0.64 | 0.63 | 0.66 | 0.66 | 0.67 | 0.69 | 0.70 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.26 | -0.16 | -0.45 | -2.20 | -3.34 | -0.16 | -0.45 |
| 2013 | 0.41 | 0.98 | 0.69 | 1.04 | 0.12 | 0.98 | 0.69 |
| 2014 | 0.08 | 1.57 | 1.34 | 1.01 | 0.33 | 1.57 | 1.34 |
| 2015 | 0.39 | 2.20 | 1.97 | 0.79 | 0.02 | 2.20 | 1.97 |
| 2016 | -0.15 | -0.84 | -1.07 | -0.71 | -1.39 | -0.84 | -1.07 |
| 2017 | 0.40 | 1.62 | 1.41 | 0.52 | -0.26 | 1.62 | 1.41 |
| 2018 | 0.70 | 1.07 | 0.85 | 0.17 | -0.62 | 1.07 | 0.85 |
| 2019 | 0.63 | 0.25 | 0.01 | -0.17 | -0.98 | 0.25 | 0.01 |
| 2020 | 0.84 | 0.86 | 0.72 | -0.65 | -0.97 | 0.86 | 0.72 |
| 2021 | 0.95 | 0.85 | 0.71 | -0.50 | -0.91 | 0.85 | 0.71 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.82

- Top 1% of name-days: -64% of the gross P&L (16% of the absolute contributions); top 10 names: 13%.
- Returns clipped at ±30%: gross Sharpe 0.86 (return a year 2.49% against 2.42%).
- Against the market: long side 1.05% a year (Sharpe 0.71), short side 1.36% (Sharpe 0.60; positive = its names lagged the market); long share 44%. Raw: long 8.92%, short -6.50%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 25% | 0.60% | 0.47 | 0.36 |
| mid | 62% | 1.49% | 1.10 | 0.34 |
| high | 14% | 0.33% | 0.23 | 0.30 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ICPT@2012-10-11 | ICPT | 0.074% | 3.1% | 2014 |
| GME@2004-01-02 | GME | 0.055% | 2.3% | 2285 |
| STMP@2004-01-02 |  | 0.054% | 2.2% | 2475 |
| STRP@2013-08-01 |  | 0.048% | 2.0% | 565 |
| AXSM@2015-11-19 | AXSM | -0.048% | -2.0% | 695 |
| CLVS@2011-11-16 | CLVS | 0.047% | 1.9% | 1913 |
| CPE@2004-01-02 | CPE | 0.045% | 1.9% | 1426 |
| SOLR@2008-07-24 |  | 0.044% | 1.8% | 506 |
| SM@2004-01-02 | SM | 0.044% | 1.8% | 2307 |
| TGTX@2013-05-30 | TGTX | -0.043% | -1.8% | 1579 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2012-10-11 | ICPT | 0.00212 | 281.1% | 0.5967% | 2.5% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00252 | 199.7% | 0.5025% | 2.1% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | -0.00203 | 145.0% | -0.2947% | -1.2% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | -0.00144 | 170.8% | -0.2451% | -1.0% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00102 | 230.9% | -0.2347% | -1.0% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | 0.00153 | 151.2% | 0.2317% | 1.0% |  |
| 2012-01-09 | INHX@2004-06-04 | INHX | -0.00156 | 140.1% | -0.2182% | -0.9% |  |
| 2016-06-29 | TSRO@2012-06-28 | TSRO | 0.00202 | 108.0% | 0.2176% | 0.9% |  |
| 2015-05-06 | GEVA@2011-11-04 | GEVA | 0.00193 | 112.2% | 0.2161% | 0.9% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00102 | 193.5% | -0.1970% | -0.8% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.13

- Top 1% of name-days: 757% of the gross P&L (16% of the absolute contributions); top 10 names: -13%.
- Returns clipped at ±30%: gross Sharpe -0.12 (return a year -0.38% against -0.45%).
- Against the market: long side -0.37% a year (Sharpe -0.24), short side -0.09% (Sharpe -0.03; positive = its names lagged the market); long share 80%. Raw: long 7.51%, short -7.96%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 15% | -0.07% | -0.05 | 0.37 |
| mid | -40% | 0.18% | 0.12 | 0.34 |
| high | 125% | -0.56% | -0.35 | 0.30 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ICPT@2012-10-11 | ICPT | 0.094% | -20.8% | 2012 |
| SAGE@2014-07-18 | SAGE | 0.056% | -12.4% | 1623 |
| MGNX@2013-10-10 | MGNX | -0.053% | 11.8% | 1742 |
| SOLR@2008-07-24 |  | 0.052% | -11.6% | 500 |
| LL@2007-11-09 | LL | -0.051% | 11.4% | 2075 |
| STRP@2013-08-01 |  | 0.051% | -11.3% | 565 |
| FOSL@2004-01-02 | FOSL | 0.049% | -10.8% | 2053 |
| ATRA@2014-10-16 | ATRA | -0.046% | 10.3% | 1562 |
| AXSM@2015-11-19 | AXSM | -0.046% | 10.2% | 695 |
| NVAX@2004-01-02 | NVAX | -0.045% | 10.1% | 985 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2012-10-11 | ICPT | 0.00161 | 281.1% | 0.4539% | -10.1% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00175 | 199.7% | 0.3496% | -7.8% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | 0.00228 | 146.0% | 0.3326% | -7.4% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | 0.00220 | 151.2% | 0.3320% | -7.4% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | -0.00179 | 170.8% | -0.3058% | 6.8% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00165 | 171.6% | -0.2839% | 6.3% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | -0.00197 | 130.4% | -0.2576% | 5.7% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | -0.00175 | 145.0% | -0.2544% | 5.6% |  |
| 2021-07-26 | DNJR@2018-03-20 | BTBT | -0.00205 | 109.7% | -0.2250% | 5.0% |  |
| 2015-05-06 | GEVA@2011-11-04 | GEVA | 0.00183 | 112.2% | 0.2054% | -4.6% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.46 | 0.41 | 0.53 |

## Trials

Trials in this window, every evaluation counted: **33,714**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
