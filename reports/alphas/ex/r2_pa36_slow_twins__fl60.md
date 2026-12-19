# r2_pa36_slow_twins__fl60

PA36 with the weekly correlation floor at 0.6.

Family PX-A, catalogue idea PA36; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=5)** | **1.27** |
| Sharpe, gross, unsmoothed | 1.16 |
| Sharpe, gross, after momentum and reversal (h=5 / h0) | 1.13 / 0.89 |
| Sharpe, gross, returns clipped at ±30% (h=5 / h0) | 1.29 / 1.19 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 51% / 13% / -7% |
| rank IC (1 session ahead), mean | 0.0024 |
| IC information ratio, annualised | 0.69 |
| IC t-stat (Newey-West, 10 lags) | 1.92 |
| years with positive IC | 80% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0024 / 1.92 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.71 |
| best-net smoothing half-life (sessions) | 40 |
| Sharpe, gross, best-net half-life | 0.86 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.21 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.21 |
| Sharpe, net, traded one session later | 0.14 |
| Sharpe, net of the cost model ($100M) | -0.63 |
| annual return, net of 5 bps | 0.53% |
| daily turnover | 10.5% |
| cost-model cost a year | 3.41% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.34% / 1.78% |
| beta to the equal-weighted market | 0.02 |
| universe coverage | 27% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.81.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.27 | 1.02 |
| best-gross half-life | 5 | 5 |
| Sharpe, gross, unsmoothed | 1.16 | 0.98 |
| residual Sharpe after momentum and reversal | 1.13 | 0.83 |
| Sharpe, gross, returns clipped at ±30% | 1.29 | 1.04 |
| rank IC x 100 | 0.24 | 0.25 |
| IC t-stat | 1.92 | 1.75 |
| P&L t-stat, gross, unsmoothed | 2.71 | 2.47 |
| Sharpe, gross, best-net half-life | 0.86 | 0.83 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.21 | 0.15 |
| best-net half-life | 40 | 20 |
| style R² | 0.47 | 0.51 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=5) | 1.27 | **1.13** | -0.10 | 0.40 | 0.44 |
| unsmoothed (h0) | 1.16 | 0.89 | -0.02 | 0.48 | 0.61 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.20 | 0.28 | -0.05 | -0.06 | 0.03 | 0.16 | -0.54 | -0.26 | -0.19 | -0.27 | 0.28 | 0.32 | 0.21 | 0.21 | -0.17 | 0.47 | 0.05 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -2.38 | 1.16 | -5.48% | 7.89% | 62.6% |
| 2 | -0.79 | 1.19 | -1.85% | 4.40% | 34.9% |
| 5 | -0.21 | 1.27 | -0.50% | 3.23% | 25.7% |
| 10 | -0.05 | 1.12 | -0.13% | 2.54% | 20.2% |
| 20 | 0.17 | 1.07 | 0.40% | 1.89% | 15.0% |
| 40 | 0.21 | 0.86 | 0.53% | 1.33% | 10.5% |
| 60 | 0.14 | 0.66 | 0.36% | 1.09% | 8.6% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.24 | 0.27 | 0.21 | 0.21 | 0.12 | 0.11 | 0.10 | 0.12 | 0.05 | 0.10 | 0.06 | 0.05 | 0.08 | 0.11 | 0.02 | 0.06 | -0.08 | -0.18 | -0.14 | 0.03 |

## By year

Sharpe gross / net at the best-gross half-life (h=5), unsmoothed (h0) and at the best-net half-life (h=40).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.42 | 1.39 | -0.66 | 1.31 | -3.47 | 2.35 | 1.56 |
| 2013 | 0.62 | 1.91 | -0.36 | 2.29 | -4.08 | 0.76 | -0.10 |
| 2014 | -0.17 | 0.10 | -1.80 | -0.53 | -5.36 | -0.79 | -1.49 |
| 2015 | 0.50 | 0.86 | -0.71 | 1.54 | -2.33 | -0.11 | -0.77 |
| 2016 | -0.24 | 0.34 | -1.22 | -0.92 | -4.82 | 1.02 | 0.35 |
| 2017 | 0.28 | 2.53 | 0.18 | 1.93 | -3.70 | 1.01 | 0.14 |
| 2018 | 0.12 | 1.52 | -0.71 | 0.86 | -4.48 | 1.76 | 0.87 |
| 2019 | 0.06 | 3.03 | 0.90 | 1.20 | -4.52 | 1.45 | 0.64 |
| 2020 | 0.75 | 1.74 | 0.99 | 2.59 | 0.87 | 1.58 | 1.20 |
| 2021 | 0.10 | 0.88 | -0.52 | 1.01 | -2.37 | -0.14 | -0.76 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=5), gross Sharpe 1.27

- Top 1% of name-days: 51% of the gross P&L (13% of the absolute contributions); top 10 names: -7%.
- Returns clipped at ±30%: gross Sharpe 1.29 (return a year 3.03% against 2.98%).
- Against the market: long side 0.46% a year (Sharpe 0.16), short side 2.53% (Sharpe 1.02; positive = its names lagged the market); long share 15%. Raw: long 8.33%, short -5.35%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 24% | 0.71% | 0.72 | 0.21 |
| mid | 22% | 0.67% | 0.52 | 0.30 |
| high | 54% | 1.61% | 1.01 | 0.50 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| WLT@2004-01-02 | WLT | -0.116% | -3.9% | 634 |
| HOC@2004-01-02 | HFC | -0.083% | -2.8% | 2378 |
| PBF@2012-12-13 | PBF | 0.081% | 2.7% | 1579 |
| TRGP@2010-12-07 | TRGP | -0.078% | -2.6% | 1685 |
| SPN@2004-01-02 | SPN | 0.077% | 2.6% | 1454 |
| BTE@2006-03-27 | BTE | -0.077% | -2.6% | 366 |
| MRO@2004-01-02 | MRO | -0.075% | -2.5% | 1711 |
| AHC@2004-01-02 | HES | 0.074% | 2.5% | 1811 |
| CDE@2004-01-02 | CDE | -0.073% | -2.5% | 1949 |
| PDC@2004-01-05 | PES | 0.069% | 2.3% | 455 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-03-19 | UCO@2004-01-02 | AROC | -0.00694 | 66.2% | -0.4592% | -1.5% |  |
| 2019-01-24 | PCG@2004-01-02 | PCG | 0.00600 | 74.6% | 0.4478% | 1.5% |  |
| 2020-03-18 | UCO@2004-01-02 | AROC | -0.00734 | -44.4% | 0.3262% | 1.1% |  |
| 2017-09-20 | ALNY@2004-05-28 | ALNY | 0.00532 | 51.7% | 0.2749% | 0.9% |  |
| 2020-03-24 | AXL@2004-01-02 | AXL | -0.00573 | 46.6% | -0.2667% | -0.9% |  |
| 2015-12-17 | TK@2004-01-02 | TK | 0.00436 | -58.4% | -0.2545% | -0.9% |  |
| 2020-03-09 | CLR@2007-05-15 | CLR | 0.00458 | -52.5% | -0.2405% | -0.8% |  |
| 2020-03-09 | CVEw@2009-11-17 | CVE | 0.00454 | -52.5% | -0.2384% | -0.8% |  |
| 2020-03-09 | VET@2013-03-12 | VET | 0.00533 | -42.1% | -0.2243% | -0.8% |  |
| 2020-03-09 | PETD@2004-01-02 | PDCE | -0.00456 | -48.2% | 0.2201% | 0.7% |  |

### Book at the unsmoothed (h=0), gross Sharpe 1.16

- Top 1% of name-days: 55% of the gross P&L (11% of the absolute contributions); top 10 names: -0%.
- Returns clipped at ±30%: gross Sharpe 1.19 (return a year 2.72% against 2.66%).
- Against the market: long side 0.00% a year (Sharpe 0.00), short side 2.67% (Sharpe 0.98; positive = its names lagged the market); long share 0%. Raw: long 7.88%, short -5.22%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 20% | 0.54% | 0.55 | 0.20 |
| mid | 28% | 0.75% | 0.65 | 0.29 |
| high | 52% | 1.38% | 0.86 | 0.50 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| PDC@2004-01-05 | PES | 0.122% | 4.6% | 395 |
| WLT@2004-01-02 | WLT | -0.117% | -4.4% | 604 |
| HOC@2004-01-02 | HFC | -0.104% | -3.9% | 2328 |
| BAS@2005-12-09 | BAS | 0.084% | 3.1% | 757 |
| CDE@2004-01-02 | CDE | -0.076% | -2.8% | 1949 |
| WNR@2006-01-19 |  | 0.075% | 2.8% | 1365 |
| BZH@2004-01-02 | BZH | 0.075% | 2.8% | 1741 |
| MRO@2004-01-02 | MRO | -0.067% | -2.5% | 1691 |
| BTE@2006-03-27 | BTE | -0.067% | -2.5% | 316 |
| FANG@2012-10-12 | FANG | 0.066% | 2.5% | 1719 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-01-14 | PCG@2004-01-02 | PCG | 0.00510 | -52.4% | -0.2670% | -1.0% |  |
| 2020-03-19 | UCO@2004-01-02 | AROC | -0.00398 | 66.2% | -0.2636% | -1.0% |  |
| 2017-03-20 | ESPR@2013-06-26 | ESPR | 0.00320 | 74.1% | 0.2376% | 0.9% |  |
| 2020-03-09 | PETD@2004-01-02 | PDCE | -0.00460 | -48.2% | 0.2218% | 0.8% |  |
| 2016-02-05 | DATA@2013-05-17 | DATA | -0.00434 | -49.4% | 0.2148% | 0.8% |  |
| 2020-03-09 | WPXw@2011-12-12 | WPX | 0.00469 | -45.8% | -0.2148% | -0.8% |  |
| 2020-03-09 | HAL@2004-01-02 | HAL | 0.00545 | -37.6% | -0.2052% | -0.8% |  |
| 2020-03-09 | CVEw@2009-11-17 | CVE | 0.00387 | -52.5% | -0.2030% | -0.8% |  |
| 2019-09-16 | SEMG@2010-11-11 | SEMG | -0.00331 | 60.5% | -0.2001% | -0.8% |  |
| 2015-12-17 | TK@2004-01-02 | TK | 0.00340 | -58.4% | -0.1988% | -0.7% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.08 | 0.05 | 0.41 |

## Trials

Trials in this window, every evaluation counted: **77,450**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
