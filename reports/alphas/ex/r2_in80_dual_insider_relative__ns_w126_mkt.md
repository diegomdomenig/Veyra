# r2_in80_dual_insider_relative__ns_w126_mkt

IN80: one person, several companies: which one do they favour? Officers and directors (people, same reporting-owner CIK) on the roster of 2 or more universe companies at t; a(o, i) = (discretionary purchases - discretionary sales by the owner at i with K in the last W sessions) / max(STAKEV(o, i), $50,000), clipped to +-1, 0 where the owner did not trade there; rel(o, i) = a(o, i) - the mean of a(o, j) over the owner's other companies, for owners with a trade at one of them in the window, W = 126; the not-traded leg: on companies where the owner did not trade, rel = -(the mean a of their other companies); score = its sum over owners; market + style neutral.

Family IN, catalogue idea IN80; neutralisation: market+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=2)** | **0.87** |
| Sharpe, gross, unsmoothed | 0.86 |
| Sharpe, gross, after momentum and reversal (h=2 / h0) | 0.85 / 0.85 |
| Sharpe, gross, returns clipped at ±30% (h=2 / h0) | 0.95 / 0.96 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 63% / 18% / 11% |
| rank IC (1 session ahead), mean | 0.0038 |
| IC information ratio, annualised | 0.73 |
| IC t-stat (Newey-West, 10 lags) | 2.40 |
| years with positive IC | 90% |
| share of names scored exactly 0 (sparse above 50%) | 74% |
| event IC (scored names only), mean / t-stat | 0.0016 / 1.60 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.77 |
| best-net smoothing half-life (sessions) | 2 |
| Sharpe, gross, best-net half-life | 0.87 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.40 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.40 |
| Sharpe, net, traded one session later | 0.39 |
| Sharpe, net of the cost model ($100M) | 0.01 |
| annual return, net of 5 bps | 0.56% |
| daily turnover | 3.3% |
| cost-model cost a year | 0.96% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.76% / 0.47% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 100% |

## Two neutralisations

Headline: **market+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: market. Correlation of their daily gross P&L: 0.76.

| metric | **market+style** (headline) | market |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.87 | 0.79 |
| best-gross half-life | 2 | 0 |
| Sharpe, gross, unsmoothed | 0.86 | 0.79 |
| residual Sharpe after momentum and reversal | 0.85 | 0.81 |
| Sharpe, gross, returns clipped at ±30% | 0.95 | 0.87 |
| rank IC x 100 | 0.38 | 0.12 |
| IC t-stat | 2.40 | 2.50 |
| P&L t-stat, gross, unsmoothed | 2.77 | 2.55 |
| Sharpe, gross, best-net half-life | 0.87 | 0.77 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.40 | 0.43 |
| best-net half-life | 2 | 60 |
| style R² | 0.07 | 0.13 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (market+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=2) | 0.87 | **0.85** | 0.05 | -0.03 | 0.06 |
| unsmoothed (h0) | 0.86 | 0.85 | 0.05 | -0.03 | 0.06 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.05 | -0.05 | 0.03 | 0.04 | -0.03 | 0.03 | 0.16 | 0.10 | 0.14 | 0.05 | -0.16 | -0.14 | -0.13 | -0.08 | 0.09 | 0.07 | 0.44 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.34 | 0.86 | 0.48% | 0.49% | 3.9% |
| 2 | 0.40 | 0.87 | 0.56% | 0.41% | 3.3% |
| 5 | 0.40 | 0.84 | 0.56% | 0.38% | 3.0% |
| 10 | 0.39 | 0.81 | 0.55% | 0.36% | 2.8% |
| 20 | 0.38 | 0.79 | 0.54% | 0.33% | 2.6% |
| 40 | 0.39 | 0.78 | 0.56% | 0.29% | 2.3% |
| 60 | 0.38 | 0.75 | 0.54% | 0.28% | 2.2% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.38 | 0.38 | 0.42 | 0.45 | 0.43 | 0.41 | 0.40 | 0.39 | 0.40 | 0.36 | 0.31 | 0.27 | 0.30 | 0.28 | 0.36 | 0.36 | 0.36 | 0.37 | 0.31 | 0.43 |

## By year

Sharpe gross / net at the best-gross half-life (h=2), unsmoothed (h0) and at the best-net half-life (h=2).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.94 | 1.05 | 0.48 | 0.88 | 0.24 | 1.05 | 0.48 |
| 2013 | 0.14 | 0.73 | 0.06 | 0.67 | -0.07 | 0.73 | 0.06 |
| 2014 | -0.48 | 0.35 | -0.22 | 0.40 | -0.24 | 0.35 | -0.22 |
| 2015 | 0.52 | -1.10 | -1.65 | -1.09 | -1.71 | -1.10 | -1.65 |
| 2016 | 0.51 | 0.48 | -0.04 | 0.25 | -0.34 | 0.48 | -0.04 |
| 2017 | 0.06 | 1.66 | 1.19 | 1.71 | 1.17 | 1.66 | 1.19 |
| 2018 | 0.56 | 2.75 | 2.23 | 2.88 | 2.29 | 2.75 | 2.23 |
| 2019 | 0.39 | 0.04 | -0.45 | 0.23 | -0.32 | 0.04 | -0.45 |
| 2020 | 0.54 | 1.20 | 0.89 | 1.21 | 0.86 | 1.20 | 0.89 |
| 2021 | 0.64 | 1.41 | 0.92 | 1.36 | 0.83 | 1.41 | 0.92 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=2), gross Sharpe 0.87

- Top 1% of name-days: 63% of the gross P&L (18% of the absolute contributions); top 10 names: 11%.
- Returns clipped at ±30%: gross Sharpe 0.95 (return a year 1.31% against 1.23%).
- Against the market: long side 0.76% a year (Sharpe 0.69), short side 0.47% (Sharpe 0.49; positive = its names lagged the market); long share 62%. Raw: long 8.63%, short -7.40%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -1% | -0.01% | -0.02 | 0.24 |
| mid | 58% | 0.71% | 0.81 | 0.32 |
| high | 43% | 0.53% | 0.64 | 0.44 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | 0.073% | 6.0% | 2285 |
| NFLX@2004-01-02 | NFLX | 0.061% | 5.0% | 2517 |
| HTZ@2006-11-16 | HTZ | 0.042% | 3.4% | 2096 |
| LSCC@2004-01-02 | LSCC | 0.042% | 3.4% | 1933 |
| INCY@2004-01-02 | INCY | -0.041% | -3.4% | 2517 |
| QDEL@2004-01-02 | QDEL | -0.039% | -3.2% | 2517 |
| ITCI@2014-01-31 | ITCI | -0.037% | -3.1% | 1595 |
| GEVA@2011-11-04 |  | -0.037% | -3.1% | 669 |
| TRIP@2011-12-21 | TRIP | 0.036% | 3.0% | 2266 |
| PTCT@2013-06-20 | PTCT | 0.036% | 2.9% | 1826 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-03-19 | GES@2004-01-02 | GES | 0.00203 | 124.5% | 0.2527% | 2.1% |  |
| 2019-02-25 | ONCE@2015-01-30 | ONCE | -0.00206 | 120.1% | -0.2474% | -2.0% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | -0.00135 | 146.0% | -0.1972% | -1.6% |  |
| 2015-05-06 | GEVA@2011-11-04 | GEVA | -0.00176 | 112.2% | -0.1971% | -1.6% |  |
| 2016-06-29 | TSRO@2012-06-28 | TSRO | -0.00170 | 108.0% | -0.1841% | -1.5% |  |
| 2016-11-11 | PTCT@2013-06-20 | PTCT | 0.00195 | 88.3% | 0.1725% | 1.4% |  |
| 2021-01-27 | GME@2004-01-02 | GME | 0.00123 | 134.8% | 0.1652% | 1.3% |  |
| 2015-09-16 | ITCI@2014-01-31 | ITCI | -0.00175 | 86.9% | -0.1519% | -1.2% |  |
| 2021-12-27 | BBIO@2019-06-27 | BBIO | -0.00209 | -72.0% | 0.1503% | 1.2% |  |
| 2014-10-06 | SOLR@2008-07-24 | GTAT | 0.00161 | -92.8% | -0.1495% | -1.2% | yes |

### Book at the unsmoothed (h=0), gross Sharpe 0.86

- Top 1% of name-days: 73% of the gross P&L (18% of the absolute contributions); top 10 names: 6%.
- Returns clipped at ±30%: gross Sharpe 0.96 (return a year 1.31% against 1.22%).
- Against the market: long side 0.74% a year (Sharpe 0.67), short side 0.48% (Sharpe 0.50; positive = its names lagged the market); long share 61%. Raw: long 8.61%, short -7.40%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 1% | 0.02% | 0.02 | 0.24 |
| mid | 55% | 0.68% | 0.76 | 0.32 |
| high | 43% | 0.53% | 0.64 | 0.44 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | 0.079% | 6.5% | 2285 |
| NFLX@2004-01-02 | NFLX | 0.063% | 5.2% | 2517 |
| LSCC@2004-01-02 | LSCC | 0.041% | 3.4% | 1933 |
| ITCI@2014-01-31 | ITCI | -0.038% | -3.2% | 1595 |
| GEVA@2011-11-04 |  | -0.038% | -3.1% | 669 |
| HTZ@2006-11-16 | HTZ | 0.037% | 3.1% | 2096 |
| INCY@2004-01-02 | INCY | -0.037% | -3.0% | 2517 |
| QDEL@2004-01-02 | QDEL | -0.036% | -3.0% | 2517 |
| SOLR@2008-07-24 |  | -0.036% | -3.0% | 506 |
| PTCT@2013-06-20 | PTCT | 0.035% | 2.9% | 1826 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-03-19 | PVAC@2016-12-28 | PVAC | -0.00172 | 146.0% | -0.2506% | -2.1% |  |
| 2019-02-25 | ONCE@2015-01-30 | ONCE | -0.00206 | 120.1% | -0.2477% | -2.0% |  |
| 2020-03-19 | GES@2004-01-02 | GES | 0.00191 | 124.5% | 0.2372% | 1.9% |  |
| 2021-01-27 | GME@2004-01-02 | GME | 0.00146 | 134.8% | 0.1973% | 1.6% |  |
| 2015-05-06 | GEVA@2011-11-04 | GEVA | -0.00175 | 112.2% | -0.1959% | -1.6% |  |
| 2016-06-29 | TSRO@2012-06-28 | TSRO | -0.00169 | 108.0% | -0.1829% | -1.5% |  |
| 2016-11-11 | PTCT@2013-06-20 | PTCT | 0.00198 | 88.3% | 0.1751% | 1.4% |  |
| 2021-12-22 | ALLK@2018-07-19 | ALLK | 0.00189 | -89.9% | -0.1696% | -1.4% | yes |
| 2021-12-27 | BBIO@2019-06-27 | BBIO | -0.00210 | -72.0% | 0.1515% | 1.2% |  |
| 2015-09-16 | ITCI@2014-01-31 | ITCI | -0.00174 | 86.9% | -0.1513% | -1.2% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.32 | 0.38 | 0.29 |

## Trials

Trials in this window, every evaluation counted: **90,099**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
