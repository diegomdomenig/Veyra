# r2_ow38_cost_basis_overhang__xpx_m8

Institutional capital-gains overhang: ACT 13F filers' (10-500 positions) average cost rebuilt from quarterly share changes (13 quarters), share-weighted RP, CGO = 1 - RP / P; __xpx, cost window 8 quarters.

Family OW, catalogue idea OW38; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=20)** | **0.88** |
| Sharpe, gross, unsmoothed | 0.76 |
| Sharpe, gross, after momentum and reversal (h=20 / h0) | 0.77 / 0.55 |
| Sharpe, gross, returns clipped at ±30% (h=20 / h0) | 0.94 / 0.81 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -55% / 16% / -2% |
| rank IC (1 session ahead), mean | 0.0031 |
| IC information ratio, annualised | 1.11 |
| IC t-stat (Newey-West, 10 lags) | 3.38 |
| years with positive IC | 80% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0031 / 3.38 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.08 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.87 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.61 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.61 |
| Sharpe, net, traded one session later | 0.63 |
| Sharpe, net of the cost model ($100M) | 0.27 |
| annual return, net of 5 bps | 1.34% |
| daily turnover | 2.6% |
| cost-model cost a year | 1.06% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.59% / 1.32% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.77.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.88 | 0.43 |
| best-gross half-life | 20 | 10 |
| Sharpe, gross, unsmoothed | 0.76 | 0.37 |
| residual Sharpe after momentum and reversal | 0.77 | 0.50 |
| Sharpe, gross, returns clipped at ±30% | 0.94 | 0.50 |
| rank IC x 100 | 0.31 | 0.45 |
| IC t-stat | 3.38 | 3.71 |
| P&L t-stat, gross, unsmoothed | 2.08 | 1.02 |
| Sharpe, gross, best-net half-life | 0.87 | 0.43 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.61 | 0.24 |
| best-net half-life | 60 | 20 |
| style R² | 0.55 | 0.67 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=20) | 0.88 | **0.77** | 0.18 | 0.02 | 0.13 |
| unsmoothed (h0) | 0.76 | 0.55 | 0.18 | 0.10 | 0.14 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.07 | -0.15 | -0.02 | 0.07 | -0.01 | -0.16 | 0.32 | -0.03 | 0.65 | 0.09 | -0.35 | -0.30 | -0.14 | -0.25 | 0.25 | 0.55 | 0.40 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.07 | 0.76 | 0.17% | 1.36% | 10.8% |
| 2 | 0.41 | 0.81 | 0.94% | 0.67% | 5.3% |
| 5 | 0.50 | 0.83 | 1.15% | 0.49% | 3.9% |
| 10 | 0.57 | 0.86 | 1.29% | 0.41% | 3.3% |
| 20 | 0.61 | 0.88 | 1.35% | 0.36% | 2.9% |
| 40 | 0.60 | 0.86 | 1.32% | 0.33% | 2.6% |
| 60 | 0.61 | 0.87 | 1.34% | 0.32% | 2.6% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.31 | 0.32 | 0.32 | 0.32 | 0.32 | 0.33 | 0.33 | 0.32 | 0.33 | 0.34 | 0.33 | 0.32 | 0.33 | 0.34 | 0.35 | 0.36 | 0.34 | 0.36 | 0.38 | 0.37 |

## By year

Sharpe gross / net at the best-gross half-life (h=20), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.07 | -0.58 | -0.92 | -1.08 | -1.98 | 0.03 | -0.28 |
| 2013 | 0.18 | 0.89 | 0.51 | 0.75 | -0.22 | 0.39 | 0.04 |
| 2014 | 0.31 | 2.68 | 2.33 | 2.19 | 1.23 | 2.37 | 2.06 |
| 2015 | 0.01 | 1.92 | 1.59 | 1.37 | 0.49 | 2.12 | 1.80 |
| 2016 | -0.10 | -0.05 | -0.27 | 0.25 | -0.33 | -0.13 | -0.34 |
| 2017 | 0.57 | 1.67 | 1.36 | 1.61 | 0.79 | 1.61 | 1.33 |
| 2018 | 0.13 | 0.06 | -0.24 | 0.19 | -0.56 | -0.23 | -0.52 |
| 2019 | 0.66 | 0.59 | 0.31 | 0.20 | -0.52 | 0.67 | 0.39 |
| 2020 | 0.85 | 1.76 | 1.50 | 2.39 | 1.80 | 1.62 | 1.37 |
| 2021 | 0.54 | 0.64 | 0.44 | -0.00 | -0.49 | 0.80 | 0.61 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=20), gross Sharpe 0.88

- Top 1% of name-days: -55% of the gross P&L (16% of the absolute contributions); top 10 names: -2%.
- Returns clipped at ±30%: gross Sharpe 0.94 (return a year 2.03% against 1.97%).
- Against the market: long side 0.59% a year (Sharpe 0.36), short side 1.37% (Sharpe 0.61; positive = its names lagged the market); long share 30%. Raw: long 8.46%, short -6.49%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 17% | 0.33% | 0.27 | 0.36 |
| mid | 58% | 1.14% | 0.93 | 0.34 |
| high | 26% | 0.50% | 0.44 | 0.30 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| MAXR@2017-10-10 | MAXR | -0.064% | -3.2% | 748 |
| ATRA@2014-10-16 | ATRA | -0.058% | -3.0% | 1562 |
| AXSM@2015-11-19 | AXSM | -0.055% | -2.8% | 695 |
| TGTX@2013-05-30 | TGTX | -0.055% | -2.8% | 1579 |
| SAGE@2014-07-18 | SAGE | 0.052% | 2.7% | 1625 |
| GME@2004-01-02 | GME | 0.051% | 2.6% | 2285 |
| AMC@2013-12-18 | AMC | 0.048% | 2.4% | 1491 |
| ICPT@2012-10-11 | ICPT | 0.047% | 2.4% | 2014 |
| CCXI@2012-02-08 | CCXI | -0.047% | -2.4% | 483 |
| CLVS@2011-11-16 | CLVS | 0.045% | 2.3% | 1913 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00201 | 199.7% | 0.4018% | 2.0% |  |
| 2014-01-09 | ICPT@2012-10-11 | ICPT | 0.00123 | 281.1% | 0.3451% | 1.8% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | -0.00214 | 145.0% | -0.3107% | -1.6% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | -0.00152 | 170.8% | -0.2590% | -1.3% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | 0.00170 | 151.2% | 0.2574% | 1.3% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00077 | 295.4% | 0.2267% | 1.2% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | 0.00153 | 146.0% | 0.2240% | 1.1% |  |
| 2013-07-15 | LEAP@2005-06-29 | LEAP | -0.00193 | 112.4% | -0.2168% | -1.1% |  |
| 2021-06-02 | KOSS@2004-01-02 | KOSS | -0.00307 | 68.6% | -0.2108% | -1.1% |  |
| 2021-10-08 | CCXI@2012-02-08 | CCXI | -0.00219 | 96.0% | -0.2098% | -1.1% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.76

- Top 1% of name-days: -73% of the gross P&L (17% of the absolute contributions); top 10 names: 2%.
- Returns clipped at ±30%: gross Sharpe 0.81 (return a year 1.82% against 1.78%).
- Against the market: long side 0.73% a year (Sharpe 0.39), short side 1.05% (Sharpe 0.44; positive = its names lagged the market); long share 41%. Raw: long 8.61%, short -6.83%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 23% | 0.41% | 0.32 | 0.36 |
| mid | 58% | 1.03% | 0.80 | 0.34 |
| high | 19% | 0.34% | 0.28 | 0.30 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ICPT@2012-10-11 | ICPT | 0.074% | 4.1% | 2011 |
| SAGE@2014-07-18 | SAGE | 0.065% | 3.6% | 1622 |
| MAXR@2017-10-10 | MAXR | -0.058% | -3.3% | 748 |
| OVAS@2013-04-30 | OVAS | 0.057% | 3.2% | 463 |
| AXSM@2015-11-19 | AXSM | -0.055% | -3.1% | 695 |
| AMC@2013-12-18 | AMC | 0.052% | 2.9% | 1491 |
| CCXI@2012-02-08 | CCXI | -0.049% | -2.8% | 481 |
| CWEI@2004-01-02 |  | 0.043% | 2.4% | 1337 |
| TUSK@2016-10-14 | TUSK | -0.042% | -2.4% | 294 |
| AGIO@2013-07-24 | AGIO | -0.042% | -2.4% | 1868 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00185 | 199.7% | 0.3700% | 2.1% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00113 | 295.4% | 0.3341% | 1.9% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | -0.00208 | 145.0% | -0.3010% | -1.7% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | 0.00201 | 146.0% | 0.2936% | 1.7% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | 0.00187 | 151.2% | 0.2834% | 1.6% |  |
| 2014-01-09 | ICPT@2012-10-11 | ICPT | 0.00099 | 281.1% | 0.2792% | 1.6% |  |
| 2021-06-02 | KOSS@2004-01-02 | KOSS | -0.00323 | 68.6% | -0.2217% | -1.2% |  |
| 2013-07-15 | LEAP@2005-06-29 | LEAP | -0.00193 | 112.4% | -0.2168% | -1.2% |  |
| 2021-10-08 | CCXI@2012-02-08 | CCXI | -0.00217 | 96.0% | -0.2078% | -1.2% |  |
| 2015-05-06 | GEVA@2011-11-04 | GEVA | 0.00178 | 112.2% | 0.2001% | 1.1% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.28 | 0.27 | 0.41 |

## Trials

Trials in this window, every evaluation counted: **35,352**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
