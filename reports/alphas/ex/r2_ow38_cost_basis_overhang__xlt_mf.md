# r2_ow38_cost_basis_overhang__xlt_mf

Institutional capital-gains overhang: ACT 13F filers' (10-500 positions) average cost rebuilt from quarterly share changes (13 quarters), share-weighted RP, CGO = 1 - RP / P; __xlt, mutual-fund advisers only.

Family OW, catalogue idea OW38; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.79** |
| Sharpe, gross, unsmoothed | 0.79 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.65 / 0.65 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.76 / 0.76 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 24% / 16% / 9% |
| rank IC (1 session ahead), mean | 0.0013 |
| IC information ratio, annualised | 0.68 |
| IC t-stat (Newey-West, 10 lags) | 2.10 |
| years with positive IC | 60% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0013 / 2.10 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.33 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.70 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.32 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.01 |
| Sharpe, net, traded one session later | 0.34 |
| Sharpe, net of the cost model ($100M) | -0.12 |
| annual return, net of 5 bps | 0.45% |
| daily turnover | 2.3% |
| cost-model cost a year | 0.92% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.66% / 0.34% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 91% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.72.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.79 | 0.67 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.79 | 0.67 |
| residual Sharpe after momentum and reversal | 0.65 | 0.72 |
| Sharpe, gross, returns clipped at ±30% | 0.76 | 0.67 |
| rank IC x 100 | 0.13 | 0.30 |
| IC t-stat | 2.10 | 3.60 |
| P&L t-stat, gross, unsmoothed | 2.33 | 1.94 |
| Sharpe, gross, best-net half-life | 0.70 | 0.51 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.32 | 0.26 |
| best-net half-life | 60 | 60 |
| style R² | 0.10 | 0.51 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.79 | **0.65** | 0.00 | 0.08 | 0.03 |
| unsmoothed (h0) | 0.79 | 0.65 | 0.00 | 0.08 | 0.03 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.02 | -0.02 | -0.12 | 0.06 | -0.05 | -0.15 | -0.01 | 0.02 | -0.06 | 0.10 | -0.19 | -0.04 | 0.01 | 0.02 | -0.04 | 0.10 | 0.33 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.01 | 0.79 | 0.02% | 0.97% | 7.7% |
| 2 | 0.23 | 0.74 | 0.35% | 0.53% | 4.2% |
| 5 | 0.26 | 0.70 | 0.39% | 0.41% | 3.3% |
| 10 | 0.28 | 0.70 | 0.42% | 0.36% | 2.9% |
| 20 | 0.29 | 0.69 | 0.43% | 0.33% | 2.6% |
| 40 | 0.31 | 0.70 | 0.45% | 0.30% | 2.4% |
| 60 | 0.32 | 0.70 | 0.45% | 0.29% | 2.3% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.13 | 0.13 | 0.13 | 0.12 | 0.14 | 0.14 | 0.14 | 0.14 | 0.14 | 0.14 | 0.14 | 0.13 | 0.14 | 0.15 | 0.15 | 0.15 | 0.15 | 0.15 | 0.15 | 0.16 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.23 | 1.27 | 0.40 | 1.27 | 0.40 | 1.47 | 1.05 |
| 2013 | -0.15 | -1.54 | -2.50 | -1.54 | -2.50 | -1.22 | -1.69 |
| 2014 | 0.12 | 1.17 | 0.18 | 1.17 | 0.18 | 0.12 | -0.29 |
| 2015 | -0.03 | -0.56 | -1.44 | -0.56 | -1.44 | -0.19 | -0.61 |
| 2016 | -0.16 | 1.48 | 0.66 | 1.48 | 0.66 | 0.71 | 0.33 |
| 2017 | -0.05 | 0.12 | -0.69 | 0.12 | -0.69 | 1.54 | 1.16 |
| 2018 | 0.24 | 0.32 | -0.48 | 0.32 | -0.48 | -0.03 | -0.40 |
| 2019 | 0.48 | 2.00 | 1.20 | 2.00 | 1.20 | 1.27 | 0.90 |
| 2020 | 0.21 | 2.08 | 1.46 | 2.08 | 1.46 | 0.03 | -0.35 |
| 2021 | 0.39 | 0.51 | -0.12 | 0.51 | -0.12 | 2.58 | 2.26 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.79

- Top 1% of name-days: 24% of the gross P&L (16% of the absolute contributions); top 10 names: 9%.
- Returns clipped at ±30%: gross Sharpe 0.76 (return a year 1.12% against 1.24%).
- Against the market: long side 1.07% a year (Sharpe 0.67), short side 0.18% (Sharpe 0.11; positive = its names lagged the market); long share 86%. Raw: long 8.96%, short -7.71%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 43% | 0.53% | 0.49 | 0.35 |
| mid | 35% | 0.44% | 0.46 | 0.34 |
| high | 22% | 0.27% | 0.29 | 0.31 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | 0.074% | 5.9% | 2227 |
| DERM@2014-10-03 |  | 0.065% | 5.2% | 598 |
| WLT@2004-01-02 | WLT | -0.063% | -5.1% | 670 |
| RH@2012-11-02 | RH | 0.057% | 4.6% | 1550 |
| NVAX@2004-01-02 | NVAX | -0.055% | -4.4% | 985 |
| AVII@2004-01-02 | SRPT | -0.054% | -4.4% | 2324 |
| ENPH@2012-03-30 | ENPH | -0.054% | -4.3% | 862 |
| UNFI@2004-01-02 | UNFI | 0.051% | 4.1% | 2498 |
| AA@2016-11-01 | AA | 0.050% | 4.0% | 544 |
| AMC@2013-12-18 | AMC | 0.046% | 3.7% | 897 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-03-19 | PVAC@2016-12-28 | PVAC | 0.00218 | 146.0% | 0.3187% | 2.6% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | 0.00227 | 130.0% | 0.2951% | 2.4% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | -0.00172 | 145.0% | -0.2494% | -2.0% |  |
| 2021-10-08 | CCXI@2012-02-08 | CCXI | -0.00245 | 96.0% | -0.2349% | -1.9% |  |
| 2016-11-11 | PTCT@2013-06-20 | PTCT | 0.00246 | 88.3% | 0.2171% | 1.7% |  |
| 2020-07-21 | OMI@2004-01-02 | OMI | 0.00242 | 81.4% | 0.1969% | 1.6% |  |
| 2018-02-14 | FOSL@2004-01-02 | FOSL | 0.00206 | 87.7% | 0.1804% | 1.5% |  |
| 2021-01-27 | GME@2004-01-02 | GME | 0.00133 | 134.8% | 0.1791% | 1.4% |  |
| 2017-03-20 | ESPR@2013-06-26 | ESPR | -0.00241 | 74.1% | -0.1790% | -1.4% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00089 | 193.5% | -0.1730% | -1.4% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.05 | 0.04 | 0.31 |

## Trials

Trials in this window, every evaluation counted: **36,864**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
