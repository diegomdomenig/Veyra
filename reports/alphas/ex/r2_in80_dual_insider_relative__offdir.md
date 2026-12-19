# r2_in80_dual_insider_relative__offdir

IN80: one person, several companies: which one do they favour? Officers and directors (people, same reporting-owner CIK) on the roster of 2 or more universe companies at t; a(o, i) = (discretionary purchases - discretionary sales by the owner at i with K in the last W sessions) / max(STAKEV(o, i), $50,000), clipped to +-1, 0 where the owner did not trade there; rel(o, i) = a(o, i) - the mean of a(o, j) over the owner's other companies, for owners with a trade at one of them in the window, W = 63; only owners who are an officer at one company and an outside director at another (variant d); score = sum of rel over owners (0 for names without one).

Family IN, catalogue idea IN80; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **-0.45** |
| Sharpe, gross, unsmoothed | -0.70 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | -0.39 / -0.69 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | -0.44 / -0.63 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -61% / 21% / 0% |
| rank IC (1 session ahead), mean | 0.0013 |
| IC information ratio, annualised | 0.29 |
| IC t-stat (Newey-West, 10 lags) | 0.95 |
| years with positive IC | 60% |
| share of names scored exactly 0 (sparse above 50%) | 90% |
| event IC (scored names only), mean / t-stat | -0.0031 / -2.33 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -2.21 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | -0.45 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.84 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.84 |
| Sharpe, net, traded one session later | -0.82 |
| Sharpe, net of the cost model ($100M) | -1.14 |
| annual return, net of 5 bps | -1.22% |
| daily turnover | 2.5% |
| cost-model cost a year | 0.75% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -0.28% / -0.37% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.82.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | -0.45 | -0.12 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | -0.70 | -0.36 |
| residual Sharpe after momentum and reversal | -0.39 | -0.21 |
| Sharpe, gross, returns clipped at ±30% | -0.44 | -0.16 |
| rank IC x 100 | 0.13 | -0.16 |
| IC t-stat | 0.95 | -1.55 |
| P&L t-stat, gross, unsmoothed | -2.21 | -1.13 |
| Sharpe, gross, best-net half-life | -0.45 | -0.12 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.84 | -0.40 |
| best-net half-life | 60 | 60 |
| style R² | 0.15 | 0.46 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | -0.45 | **-0.39** | -0.11 | 0.02 | 0.13 |
| unsmoothed (h0) | -0.70 | -0.69 | -0.09 | 0.04 | 0.07 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.09 | 0.09 | -0.13 | -0.01 | 0.01 | 0.00 | -0.32 | -0.04 | -0.19 | -0.07 | 0.20 | 0.20 | 0.18 | 0.20 | -0.17 | 0.15 | -0.97 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.35 | -0.70 | -2.25% | 0.84% | 6.6% |
| 2 | -1.26 | -0.74 | -2.12% | 0.63% | 5.0% |
| 5 | -1.21 | -0.74 | -2.03% | 0.55% | 4.4% |
| 10 | -1.15 | -0.70 | -1.89% | 0.49% | 3.9% |
| 20 | -1.05 | -0.63 | -1.65% | 0.42% | 3.3% |
| 40 | -0.90 | -0.50 | -1.34% | 0.35% | 2.8% |
| 60 | -0.84 | -0.45 | -1.22% | 0.32% | 2.5% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.13 | 0.12 | 0.13 | 0.12 | 0.13 | 0.11 | 0.13 | 0.13 | 0.10 | 0.08 | 0.09 | 0.12 | 0.15 | 0.14 | 0.13 | 0.09 | 0.11 | 0.13 | 0.15 | 0.16 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.26 | 1.65 | 1.19 | 0.86 | 0.10 | 1.65 | 1.19 |
| 2013 | 0.22 | -0.05 | -0.57 | 0.63 | -0.29 | -0.05 | -0.57 |
| 2014 | -0.15 | -1.94 | -2.42 | -1.81 | -2.64 | -1.94 | -2.42 |
| 2015 | 0.29 | -1.42 | -1.83 | -1.30 | -1.98 | -1.42 | -1.83 |
| 2016 | -0.25 | 0.11 | -0.34 | -0.06 | -0.78 | 0.11 | -0.34 |
| 2017 | -0.10 | -2.02 | -2.47 | -0.94 | -1.69 | -2.02 | -2.47 |
| 2018 | -0.17 | -0.84 | -1.24 | -1.52 | -2.17 | -0.84 | -1.24 |
| 2019 | 0.48 | -0.95 | -1.31 | -1.34 | -1.98 | -0.95 | -1.31 |
| 2020 | 0.17 | -0.59 | -0.88 | -1.82 | -2.26 | -0.59 | -0.88 |
| 2021 | 0.58 | 1.36 | 0.99 | 1.00 | 0.43 | 1.36 | 0.99 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe -0.45

- Top 1% of name-days: -61% of the gross P&L (21% of the absolute contributions); top 10 names: 0%.
- Returns clipped at ±30%: gross Sharpe -0.44 (return a year -0.62% against -0.65%).
- Against the market: long side -0.28% a year (Sharpe -0.22), short side -0.37% (Sharpe -0.35; positive = its names lagged the market); long share 43%. Raw: long 7.59%, short -8.24%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 55% | -0.35% | -0.40 | 0.24 |
| mid | 23% | -0.15% | -0.14 | 0.31 |
| high | 22% | -0.14% | -0.16 | 0.44 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| MNK@2013-07-01 | MNK | -0.093% | 14.4% | 1302 |
| NFLX@2004-01-02 | NFLX | 0.089% | -13.8% | 2517 |
| TEX@2004-01-02 | TEX | 0.069% | -10.8% | 2517 |
| DXCM@2005-04-14 | DXCM | -0.067% | 10.4% | 2517 |
| GPRO@2014-06-26 | GPRO | 0.064% | -9.9% | 1244 |
| CDLX@2018-02-09 | CDLX | -0.063% | 9.8% | 588 |
| TWLO@2016-06-23 | TWLO | -0.055% | 8.5% | 1133 |
| SIG@2004-11-16 | SIG | 0.054% | -8.4% | 2517 |
| TCDA@2018-06-28 | TCDA | -0.052% | 8.0% | 463 |
| KEY@2004-01-02 | KEY | 0.052% | -8.0% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-03-19 | GES@2004-01-02 | GES | 0.00299 | 124.5% | 0.3727% | -5.8% |  |
| 2019-08-15 | PVTL@2018-04-20 | PVTL | -0.00533 | 68.7% | -0.3659% | 5.7% |  |
| 2018-09-18 | VKTX@2015-04-29 | VKTX | 0.00343 | 87.3% | 0.2997% | -4.7% |  |
| 2021-07-20 | ARDX@2014-06-19 | ARDX | -0.00387 | -73.9% | 0.2862% | -4.4% |  |
| 2021-08-03 | ARCT@2017-11-16 | ARCT | 0.00404 | 68.1% | 0.2752% | -4.3% |  |
| 2021-05-07 | CCXI@2012-02-08 | CCXI | -0.00377 | -61.9% | 0.2335% | -3.6% |  |
| 2016-01-29 | TMSTw@2014-06-19 | TMST | 0.00311 | 75.0% | 0.2330% | -3.6% |  |
| 2019-06-05 | PVTL@2018-04-20 | PVTL | -0.00554 | -41.3% | 0.2287% | -3.5% |  |
| 2019-07-31 | TWOU@2014-03-28 | TWOU | 0.00326 | -64.9% | -0.2116% | 3.3% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00115 | 171.6% | 0.1978% | -3.1% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.70

- Top 1% of name-days: -37% of the gross P&L (26% of the absolute contributions); top 10 names: 0%.
- Returns clipped at ±30%: gross Sharpe -0.63 (return a year -1.03% against -1.17%).
- Against the market: long side -0.82% a year (Sharpe -0.54), short side -0.35% (Sharpe -0.26; positive = its names lagged the market); long share 70%. Raw: long 7.05%, short -8.22%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 50% | -0.59% | -0.59 | 0.24 |
| mid | 21% | -0.25% | -0.22 | 0.31 |
| high | 28% | -0.33% | -0.29 | 0.45 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| USCR@2011-02-01 |  | 0.093% | -8.0% | 1490 |
| X@2004-01-02 | X | -0.084% | 7.2% | 2517 |
| BYD@2004-01-02 | BYD | -0.081% | 6.9% | 2517 |
| NFLX@2004-01-02 | NFLX | 0.071% | -6.1% | 2517 |
| NVTA@2015-02-12 | NVTA | -0.066% | 5.7% | 819 |
| CONN@2004-01-02 | CONN | 0.061% | -5.3% | 1970 |
| SKYW@2004-01-02 | SKYW | 0.060% | -5.1% | 2517 |
| RGS@2004-01-02 | RGS | -0.059% | 5.0% | 2390 |
| ANAC@2010-11-24 |  | 0.058% | -5.0% | 568 |
| LNKD@2011-05-19 |  | -0.056% | 4.8% | 1154 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2013-02-25 | AFFY@2006-12-15 | AFFY | -0.00338 | -85.4% | 0.2881% | -2.5% | yes |
| 2021-07-20 | ARDX@2014-06-19 | ARDX | -0.00389 | -73.9% | 0.2875% | -2.5% |  |
| 2021-08-03 | ARCT@2017-11-16 | ARCT | 0.00382 | 68.1% | 0.2601% | -2.2% |  |
| 2019-08-15 | PVTL@2018-04-20 | PVTL | -0.00367 | 68.7% | -0.2520% | 2.2% |  |
| 2016-02-08 | BCRX@2004-01-02 | BCRX | -0.00338 | -71.0% | 0.2400% | -2.1% |  |
| 2019-12-26 | SPPI@2004-01-02 | SPPI | 0.00399 | -60.0% | -0.2394% | 2.1% |  |
| 2016-04-07 | RLYP@2013-11-15 | RLYP | -0.00348 | 67.6% | -0.2355% | 2.0% |  |
| 2019-07-31 | TWOU@2014-03-28 | TWOU | 0.00358 | -64.9% | -0.2327% | 2.0% |  |
| 2021-11-05 | BLUE@2013-06-19 | BLUE | -0.00459 | -47.8% | 0.2196% | -1.9% |  |
| 2016-07-21 | RLYP@2013-11-15 | RLYP | -0.00364 | 59.0% | -0.2149% | 1.8% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.15 | 0.04 | 0.09 |

## Trials

Trials in this window, every evaluation counted: **88,881**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
