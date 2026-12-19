# r2_in80_dual_insider_relative__ns_sgn

IN80: one person, several companies: which one do they favour? Officers and directors (people, same reporting-owner CIK) on the roster of 2 or more universe companies at t; a(o, i) = (discretionary purchases - discretionary sales by the owner at i with K in the last W sessions) / max(STAKEV(o, i), $50,000), clipped to +-1, 0 where the owner did not trade there; rel(o, i) = a(o, i) - the mean of a(o, j) over the owner's other companies, for owners with a trade at one of them in the window, W = 63; the not-traded leg: on companies where the owner did not trade, rel = -(the mean a of their other companies), a = the sign of the net value where it is at least $10,000; score = its sum over owners.

Family IN, catalogue idea IN80; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=40)** | **0.36** |
| Sharpe, gross, unsmoothed | 0.32 |
| Sharpe, gross, after momentum and reversal (h=40 / h0) | 0.35 / 0.36 |
| Sharpe, gross, returns clipped at ±30% (h=40 / h0) | 0.42 / 0.34 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 20% / 18% / 5% |
| rank IC (1 session ahead), mean | -0.0011 |
| IC information ratio, annualised | -0.35 |
| IC t-stat (Newey-West, 10 lags) | -1.14 |
| years with positive IC | 40% |
| share of names scored exactly 0 (sparse above 50%) | 84% |
| event IC (scored names only), mean / t-stat | 0.0002 / 0.20 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.00 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.35 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.09 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.10 |
| Sharpe, net, traded one session later | -0.07 |
| Sharpe, net of the cost model ($100M) | -0.41 |
| annual return, net of 5 bps | -0.12% |
| daily turnover | 2.5% |
| cost-model cost a year | 0.74% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.58% / -0.13% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.95.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.36 | 0.42 |
| best-gross half-life | 40 | 60 |
| Sharpe, gross, unsmoothed | 0.32 | 0.39 |
| residual Sharpe after momentum and reversal | 0.35 | 0.43 |
| Sharpe, gross, returns clipped at ±30% | 0.42 | 0.48 |
| rank IC x 100 | -0.11 | -0.12 |
| IC t-stat | -1.14 | -1.37 |
| P&L t-stat, gross, unsmoothed | 1.00 | 1.20 |
| Sharpe, gross, best-net half-life | 0.35 | 0.42 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.09 | 0.01 |
| best-net half-life | 60 | 60 |
| style R² | 0.07 | 0.07 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=40) | 0.36 | **0.35** | 0.05 | -0.02 | 0.03 |
| unsmoothed (h0) | 0.32 | 0.36 | 0.03 | -0.03 | 0.02 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.04 | -0.03 | 0.02 | 0.06 | -0.04 | -0.01 | 0.14 | 0.08 | 0.18 | 0.01 | -0.15 | -0.14 | -0.16 | -0.09 | 0.08 | 0.07 | -0.03 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.44 | 0.32 | -0.62% | 0.83% | 6.6% |
| 2 | -0.31 | 0.30 | -0.44% | 0.63% | 5.0% |
| 5 | -0.29 | 0.28 | -0.40% | 0.54% | 4.3% |
| 10 | -0.26 | 0.27 | -0.35% | 0.48% | 3.8% |
| 20 | -0.18 | 0.31 | -0.24% | 0.41% | 3.3% |
| 40 | -0.10 | 0.36 | -0.13% | 0.35% | 2.8% |
| 60 | -0.09 | 0.35 | -0.12% | 0.32% | 2.5% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.11 | -0.13 | -0.11 | -0.09 | -0.07 | -0.08 | -0.08 | -0.08 | -0.10 | -0.13 | -0.15 | -0.13 | -0.12 | -0.14 | -0.14 | -0.12 | -0.10 | -0.12 | -0.13 | -0.11 |

## By year

Sharpe gross / net at the best-gross half-life (h=40), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.23 | 0.71 | 0.20 | 0.93 | 0.11 | 0.64 | 0.15 |
| 2013 | 0.06 | -0.67 | -1.29 | 0.35 | -0.64 | -1.01 | -1.61 |
| 2014 | -0.16 | -0.02 | -0.60 | 1.69 | 0.68 | -0.33 | -0.87 |
| 2015 | 0.30 | -1.01 | -1.50 | 0.03 | -0.82 | -0.94 | -1.42 |
| 2016 | -0.40 | -0.74 | -1.23 | -0.98 | -1.75 | -0.82 | -1.30 |
| 2017 | -0.27 | 1.75 | 1.28 | 1.57 | 0.73 | 1.83 | 1.39 |
| 2018 | -0.21 | 0.99 | 0.54 | 1.16 | 0.40 | 1.00 | 0.57 |
| 2019 | -0.43 | 0.02 | -0.43 | -2.33 | -3.18 | 0.10 | -0.33 |
| 2020 | -0.32 | 1.25 | 0.91 | 0.80 | 0.27 | 1.41 | 1.09 |
| 2021 | 0.10 | 0.38 | -0.06 | 0.18 | -0.52 | 0.27 | -0.15 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=40), gross Sharpe 0.36

- Top 1% of name-days: 20% of the gross P&L (18% of the absolute contributions); top 10 names: 5%.
- Returns clipped at ±30%: gross Sharpe 0.42 (return a year 0.53% against 0.47%).
- Against the market: long side 0.54% a year (Sharpe 0.51), short side -0.07% (Sharpe -0.08; positive = its names lagged the market); long share 115%. Raw: long 8.41%, short -7.94%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -41% | -0.20% | -0.24 | 0.25 |
| mid | 112% | 0.53% | 0.58 | 0.32 |
| high | 29% | 0.14% | 0.18 | 0.42 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| NFLX@2004-01-02 | NFLX | 0.079% | 16.7% | 2517 |
| WAL@2005-06-30 | WAL | 0.063% | 13.3% | 2517 |
| INCY@2004-01-02 | INCY | -0.063% | -13.3% | 2517 |
| BLNK@2018-02-14 | BLNK | 0.062% | 13.1% | 336 |
| ACAD@2004-05-27 | ACAD | -0.060% | -12.7% | 2245 |
| AR@2013-10-10 | AR | -0.059% | -12.6% | 1467 |
| LSCC@2004-01-02 | LSCC | 0.056% | 11.8% | 1933 |
| EDMC@2009-10-02 | EDMC | -0.054% | -11.4% | 147 |
| GEVA@2011-11-04 |  | -0.049% | -10.4% | 669 |
| IMMU@2004-01-02 |  | 0.049% | 10.3% | 926 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2015-05-06 | GEVA@2011-11-04 | GEVA | -0.00266 | 112.2% | -0.2984% | -6.3% |  |
| 2020-03-19 | GES@2004-01-02 | GES | 0.00231 | 124.5% | 0.2879% | 6.1% |  |
| 2019-02-25 | ONCE@2015-01-30 | ONCE | -0.00169 | 120.1% | -0.2033% | -4.3% |  |
| 2015-12-28 | CMRX@2013-04-11 | CMRX | 0.00238 | -81.4% | -0.1941% | -4.1% | yes |
| 2012-05-31 | END@2004-06-15 | END | 0.00275 | 70.5% | 0.1937% | 4.1% |  |
| 2016-11-11 | PTCT@2013-06-20 | PTCT | 0.00215 | 88.3% | 0.1901% | 4.0% |  |
| 2013-04-11 | ACAD@2004-05-27 | ACAD | -0.00285 | 64.4% | -0.1836% | -3.9% |  |
| 2021-08-03 | ARCT@2017-11-16 | ARCT | 0.00257 | 68.1% | 0.1748% | 3.7% |  |
| 2019-09-09 | ACAD@2004-05-27 | ACAD | 0.00272 | 63.2% | 0.1719% | 3.6% |  |
| 2014-10-06 | SOLR@2008-07-24 | GTAT | 0.00184 | -92.8% | -0.1707% | -3.6% | yes |

### Book at the unsmoothed (h=0), gross Sharpe 0.32

- Top 1% of name-days: 104% of the gross P&L (21% of the absolute contributions); top 10 names: 3%.
- Returns clipped at ±30%: gross Sharpe 0.34 (return a year 0.47% against 0.46%).
- Against the market: long side 0.39% a year (Sharpe 0.33), short side 0.07% (Sharpe 0.07; positive = its names lagged the market); long share 85%. Raw: long 8.27%, short -7.81%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -36% | -0.17% | -0.18 | 0.25 |
| mid | 156% | 0.72% | 0.75 | 0.32 |
| high | -20% | -0.09% | -0.11 | 0.43 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| BE@2018-07-25 | BE | 0.057% | 12.5% | 547 |
| LSCC@2004-01-02 | LSCC | 0.051% | 11.1% | 1933 |
| OMI@2004-01-02 | OMI | 0.050% | 11.0% | 2367 |
| AR@2013-10-10 | AR | -0.050% | -10.9% | 1467 |
| USCR@2011-02-01 |  | 0.050% | 10.9% | 1490 |
| LINTA@2006-05-10 | QRTEA | -0.049% | -10.7% | 2497 |
| STMP@2004-01-02 |  | -0.049% | -10.7% | 2475 |
| EDMC@2009-10-02 | EDMC | -0.046% | -10.0% | 147 |
| SCSS@2004-01-02 | SNBR | 0.045% | 9.9% | 2517 |
| GEVA@2011-11-04 |  | -0.045% | -9.7% | 669 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-03-19 | PVAC@2016-12-28 | PVAC | -0.00206 | 146.0% | -0.3013% | -6.6% |  |
| 2016-11-11 | PTCT@2013-06-20 | PTCT | 0.00315 | 88.3% | 0.2780% | 6.0% |  |
| 2015-05-06 | GEVA@2011-11-04 | GEVA | -0.00223 | 112.2% | -0.2501% | -5.4% |  |
| 2021-01-27 | GME@2004-01-02 | GME | 0.00178 | 134.8% | 0.2397% | 5.2% |  |
| 2021-12-22 | ALLK@2018-07-19 | ALLK | 0.00260 | -89.9% | -0.2339% | -5.1% | yes |
| 2020-07-21 | OMI@2004-01-02 | OMI | 0.00263 | 81.4% | 0.2142% | 4.7% |  |
| 2021-12-27 | BBIO@2019-06-27 | BBIO | -0.00283 | -72.0% | 0.2036% | 4.4% |  |
| 2021-02-24 | GME@2004-01-02 | GME | 0.00185 | 103.9% | 0.1925% | 4.2% |  |
| 2016-01-29 | TMSTw@2014-06-19 | TMST | 0.00240 | 75.0% | 0.1795% | 3.9% |  |
| 2015-12-28 | CMRX@2013-04-11 | CMRX | 0.00215 | -81.4% | -0.1752% | -3.8% | yes |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.17 | -0.02 | -0.22 |

## Trials

Trials in this window, every evaluation counted: **89,385**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
