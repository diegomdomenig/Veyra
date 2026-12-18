# r2_fc6_sue_streak__frac12_xsue

__frac12 minus its cross-sectional fit on the rank of the latest EPS SUE (held 60): the track record beyond the surprise just reported.

Family FU-C, catalogue idea FC6; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.69** |
| Sharpe, gross, unsmoothed | 0.60 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.63 / 0.49 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.80 / 0.72 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -41% / 12% / -2% |
| rank IC (1 session ahead), mean | 0.0044 |
| IC information ratio, annualised | 1.92 |
| IC t-stat (Newey-West, 10 lags) | 5.55 |
| years with positive IC | 100% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0044 / 5.55 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.85 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.69 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.29 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.29 |
| Sharpe, net, traded one session later | 0.31 |
| Sharpe, net of the cost model ($100M) | -0.03 |
| annual return, net of 5 bps | 0.36% |
| daily turnover | 2.1% |
| cost-model cost a year | 0.66% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.78% / 0.09% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 72% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.75.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.69 | 0.46 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | 0.60 | 0.26 |
| residual Sharpe after momentum and reversal | 0.63 | 0.54 |
| Sharpe, gross, returns clipped at ±30% | 0.80 | 0.59 |
| rank IC x 100 | 0.44 | 0.59 |
| IC t-stat | 5.55 | 5.79 |
| P&L t-stat, gross, unsmoothed | 1.85 | 0.82 |
| Sharpe, gross, best-net half-life | 0.69 | 0.46 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.29 | 0.18 |
| best-net half-life | 60 | 60 |
| style R² | 0.17 | 0.53 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.69 | **0.63** | 0.03 | 0.01 | 0.01 |
| unsmoothed (h0) | 0.60 | 0.49 | 0.03 | 0.03 | 0.02 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.04 | 0.01 | -0.06 | 0.08 | -0.03 | 0.01 | 0.10 | -0.05 | 0.30 | -0.01 | -0.08 | -0.14 | 0.16 | -0.10 | 0.06 | 0.17 | -0.03 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.29 | 0.60 | -0.36% | 0.88% | 7.0% |
| 2 | -0.12 | 0.47 | -0.16% | 0.51% | 4.1% |
| 5 | 0.05 | 0.54 | 0.06% | 0.38% | 3.0% |
| 10 | 0.22 | 0.65 | 0.28% | 0.29% | 2.3% |
| 20 | 0.24 | 0.66 | 0.31% | 0.27% | 2.2% |
| 40 | 0.26 | 0.67 | 0.33% | 0.26% | 2.1% |
| 60 | 0.29 | 0.69 | 0.36% | 0.26% | 2.1% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.44 | 0.45 | 0.45 | 0.42 | 0.42 | 0.41 | 0.43 | 0.41 | 0.41 | 0.40 | 0.40 | 0.42 | 0.41 | 0.42 | 0.42 | 0.40 | 0.41 | 0.39 | 0.37 | 0.37 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.55 | -0.09 | -0.49 | 0.52 | -0.41 | -0.09 | -0.49 |
| 2013 | 0.36 | 0.95 | 0.40 | -0.15 | -1.37 | 0.95 | 0.40 |
| 2014 | 0.07 | -0.14 | -0.56 | -1.02 | -2.06 | -0.14 | -0.56 |
| 2015 | 0.51 | 2.05 | 1.55 | 1.68 | 0.59 | 2.05 | 1.55 |
| 2016 | 0.09 | -0.06 | -0.52 | 0.32 | -0.65 | -0.06 | -0.52 |
| 2017 | 0.73 | 1.81 | 1.37 | 1.07 | -0.01 | 1.81 | 1.37 |
| 2018 | 0.54 | 1.42 | 1.04 | 1.35 | 0.45 | 1.42 | 1.04 |
| 2019 | 0.67 | 0.95 | 0.56 | 1.11 | 0.23 | 0.95 | 0.56 |
| 2020 | 0.07 | -0.19 | -0.57 | -0.16 | -0.85 | -0.19 | -0.57 |
| 2021 | 0.78 | 1.01 | 0.69 | 1.33 | 0.65 | 1.01 | 0.69 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.69

- Top 1% of name-days: -41% of the gross P&L (12% of the absolute contributions); top 10 names: -2%.
- Returns clipped at ±30%: gross Sharpe 0.80 (return a year 0.98% against 0.87%).
- Against the market: long side 0.78% a year (Sharpe 0.79), short side 0.09% (Sharpe 0.10; positive = its names lagged the market); long share 90%. Raw: long 8.65%, short -7.78%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 42% | 0.36% | 0.49 | 0.30 |
| mid | 49% | 0.43% | 0.53 | 0.32 |
| high | 9% | 0.08% | 0.10 | 0.39 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| BAC@2004-01-02 | BAC | -0.066% | -7.5% | 2517 |
| NVAX@2004-01-02 | NVAX | 0.063% | 7.3% | 973 |
| GME@2004-01-02 | GME | -0.059% | -6.7% | 2214 |
| NFLX@2004-01-02 | NFLX | 0.045% | 5.2% | 2512 |
| CRM@2004-06-23 | CRM | -0.039% | -4.5% | 2517 |
| IMMU@2004-01-02 |  | -0.037% | -4.3% | 926 |
| TMO@2004-01-02 | TMO | 0.037% | 4.2% | 2517 |
| GMCR@2004-01-02 |  | 0.037% | 4.2% | 920 |
| EXAS@2004-01-02 | EXAS | -0.035% | -4.1% | 2127 |
| MTD@2004-01-02 | MTD | 0.035% | 4.1% | 2373 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-05-07 | VRTX@2004-01-02 | VRTX | -0.00381 | 55.4% | -0.2110% | -2.4% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00097 | 171.6% | -0.1666% | -1.9% |  |
| 2019-10-10 | RARX@2016-10-26 | RARX | 0.00138 | 101.1% | 0.1399% | 1.6% |  |
| 2021-01-27 | GME@2004-01-02 | GME | -0.00102 | 134.8% | -0.1372% | -1.6% |  |
| 2014-03-21 | ECYT@2011-02-04 | ECYT | 0.00144 | 92.4% | 0.1330% | 1.5% |  |
| 2020-03-19 | GES@2004-01-02 | GES | -0.00102 | 124.5% | -0.1273% | -1.5% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00086 | 145.0% | 0.1240% | 1.4% |  |
| 2013-09-25 | MAKO@2008-02-14 | MAKO | 0.00151 | 82.2% | 0.1238% | 1.4% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | -0.00072 | 170.8% | -0.1236% | -1.4% |  |
| 2021-11-29 | KRYS@2017-09-20 | KRYS | -0.00099 | 121.7% | -0.1207% | -1.4% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.60

- Top 1% of name-days: -33% of the gross P&L (12% of the absolute contributions); top 10 names: -25%.
- Returns clipped at ±30%: gross Sharpe 0.72 (return a year 0.89% against 0.77%).
- Against the market: long side 0.76% a year (Sharpe 0.73), short side -0.00% (Sharpe -0.00; positive = its names lagged the market); long share 100%. Raw: long 8.63%, short -7.87%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 46% | 0.35% | 0.48 | 0.29 |
| mid | 39% | 0.30% | 0.38 | 0.32 |
| high | 16% | 0.12% | 0.15 | 0.39 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | -0.074% | -9.6% | 1858 |
| BAC@2004-01-02 | BAC | -0.068% | -8.9% | 2378 |
| NVAX@2004-01-02 | NVAX | 0.066% | 8.6% | 882 |
| W@2014-10-02 | W | -0.042% | -5.5% | 1182 |
| MU@2004-01-02 | MU | -0.041% | -5.3% | 2201 |
| NFLX@2004-01-02 | NFLX | 0.040% | 5.2% | 2364 |
| FSLR@2006-11-17 | FSLR | -0.039% | -5.1% | 2263 |
| CROX@2006-02-08 | CROX | 0.038% | 5.0% | 1915 |
| CREE@2004-01-02 | WOLF | -0.035% | -4.6% | 2088 |
| CRM@2004-06-23 | CRM | -0.035% | -4.5% | 2363 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-05-07 | VRTX@2004-01-02 | VRTX | -0.00386 | 55.4% | -0.2138% | -2.8% |  |
| 2021-01-27 | GME@2004-01-02 | GME | -0.00140 | 134.8% | -0.1888% | -2.5% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | 0.00120 | 130.0% | 0.1564% | 2.0% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00089 | 171.6% | -0.1530% | -2.0% |  |
| 2019-02-25 | ONCE@2015-01-30 | ONCE | -0.00126 | 120.1% | -0.1513% | -2.0% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00102 | 145.0% | 0.1476% | 1.9% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | -0.00113 | 130.4% | -0.1472% | -1.9% |  |
| 2019-10-10 | RARX@2016-10-26 | RARX | 0.00139 | 101.1% | 0.1410% | 1.8% |  |
| 2021-02-24 | GME@2004-01-02 | GME | -0.00127 | 103.9% | -0.1316% | -1.7% |  |
| 2015-01-20 | FXCM@2010-12-02 | FXCM | -0.00141 | -87.3% | 0.1234% | 1.6% | yes |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.50 | 0.56 | 0.30 |

## Trials

Trials in this window, every evaluation counted: **30,844**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
