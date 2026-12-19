# r2_in80_dual_insider_relative__ctrl_nsany_w126

IN80: one person, several companies: which one do they favour? Officers and directors (people, same reporting-owner CIK) on the roster of 2 or more universe companies at t; a(o, i) = (discretionary purchases - discretionary sales by the owner at i with K in the last W sessions) / max(STAKEV(o, i), $50,000), clipped to +-1, 0 where the owner did not trade there; rel(o, i) = a(o, i) - the mean of a(o, j) over the owner's other companies, for owners with a trade at one of them in the window, W = 126; control: +1 per owner on every company where an active owner did not trade, whatever they did elsewhere.

Family IN, catalogue idea IN80; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.20** |
| Sharpe, gross, unsmoothed | 0.15 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.37 / 0.21 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.09 / 0.18 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 549% / 12% / 209% |
| rank IC (1 session ahead), mean | -0.0035 |
| IC information ratio, annualised | -1.34 |
| IC t-stat (Newey-West, 10 lags) | -4.22 |
| years with positive IC | 10% |
| share of names scored exactly 0 (sparse above 50%) | 74% |
| event IC (scored names only), mean / t-stat | -0.0052 / -2.80 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.46 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.20 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.30 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.30 |
| Sharpe, net, traded one session later | -0.32 |
| Sharpe, net of the cost model ($100M) | -0.65 |
| annual return, net of 5 bps | -0.31% |
| daily turnover | 2.1% |
| cost-model cost a year | 0.63% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.37% / -0.16% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.65.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.20 | 0.20 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | 0.15 | 0.02 |
| residual Sharpe after momentum and reversal | 0.37 | 0.32 |
| Sharpe, gross, returns clipped at ±30% | 0.09 | 0.21 |
| rank IC x 100 | -0.35 | -0.01 |
| IC t-stat | -4.22 | -0.09 |
| P&L t-stat, gross, unsmoothed | 0.46 | 0.07 |
| Sharpe, gross, best-net half-life | 0.20 | 0.20 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.30 | -0.15 |
| best-net half-life | 60 | 60 |
| style R² | 0.19 | 0.60 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.20 | **0.37** | -0.06 | -0.02 | 0.08 |
| unsmoothed (h0) | 0.15 | 0.21 | -0.06 | 0.02 | 0.07 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.07 | 0.03 | -0.20 | -0.01 | -0.00 | 0.07 | -0.26 | 0.07 | -0.28 | -0.02 | 0.15 | 0.18 | 0.16 | 0.24 | -0.17 | 0.19 | -0.41 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.54 | 0.15 | -0.54% | 0.44% | 3.5% |
| 2 | -0.48 | 0.13 | -0.48% | 0.36% | 2.9% |
| 5 | -0.44 | 0.14 | -0.44% | 0.34% | 2.7% |
| 10 | -0.40 | 0.17 | -0.40% | 0.32% | 2.5% |
| 20 | -0.36 | 0.18 | -0.37% | 0.30% | 2.4% |
| 40 | -0.32 | 0.20 | -0.32% | 0.28% | 2.2% |
| 60 | -0.30 | 0.20 | -0.31% | 0.27% | 2.1% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.35 | -0.35 | -0.35 | -0.36 | -0.36 | -0.36 | -0.37 | -0.37 | -0.35 | -0.37 | -0.36 | -0.36 | -0.37 | -0.37 | -0.37 | -0.36 | -0.36 | -0.36 | -0.37 | -0.37 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.33 | 0.02 | -0.56 | 0.32 | -0.49 | 0.02 | -0.56 |
| 2013 | -0.28 | 1.84 | 1.22 | 0.95 | 0.06 | 1.84 | 1.22 |
| 2014 | -0.45 | 0.23 | -0.34 | 0.58 | -0.29 | 0.23 | -0.34 |
| 2015 | -0.66 | -0.63 | -1.26 | -1.32 | -2.13 | -0.63 | -1.26 |
| 2016 | 0.13 | 1.31 | 0.77 | 0.83 | 0.11 | 1.31 | 0.77 |
| 2017 | -0.72 | 0.41 | -0.18 | 1.10 | 0.25 | 0.41 | -0.18 |
| 2018 | -0.25 | 0.14 | -0.41 | 0.65 | -0.11 | 0.14 | -0.41 |
| 2019 | -0.51 | -1.39 | -1.81 | -1.36 | -2.00 | -1.39 | -1.81 |
| 2020 | -0.25 | 0.15 | -0.27 | 0.29 | -0.19 | 0.15 | -0.27 |
| 2021 | -0.17 | 0.55 | 0.13 | -0.10 | -0.69 | 0.55 | 0.13 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.20

- Top 1% of name-days: 549% of the gross P&L (12% of the absolute contributions); top 10 names: 209%.
- Returns clipped at ±30%: gross Sharpe 0.09 (return a year 0.09% against 0.21%).
- Against the market: long side 0.37% a year (Sharpe 0.46), short side -0.16% (Sharpe -0.30; positive = its names lagged the market); long share 175%. Raw: long 8.24%, short -8.03%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -135% | -0.28% | -0.42 | 0.28 |
| mid | 94% | 0.20% | 0.24 | 0.33 |
| high | 140% | 0.29% | 0.45 | 0.39 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ACAD@2004-05-27 | ACAD | 0.063% | 30.0% | 2245 |
| GME@2004-01-02 | GME | 0.055% | 26.4% | 2285 |
| NFLX@2004-01-02 | NFLX | 0.049% | 23.2% | 2517 |
| INCY@2004-01-02 | INCY | 0.043% | 20.7% | 2517 |
| STMP@2004-01-02 |  | 0.043% | 20.4% | 2475 |
| WAL@2005-06-30 | WAL | 0.042% | 19.9% | 2517 |
| GEVA@2011-11-04 |  | 0.040% | 19.3% | 669 |
| LTD@2004-01-02 |  | 0.035% | 16.7% | 2433 |
| LSCC@2004-01-02 | LSCC | 0.035% | 16.5% | 1933 |
| SGEN@2004-01-02 | SGEN | 0.034% | 16.3% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2015-05-06 | GEVA@2011-11-04 | GEVA | 0.00173 | 112.2% | 0.1942% | 9.3% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00119 | 145.0% | 0.1723% | 8.2% |  |
| 2014-10-06 | SOLR@2008-07-24 | GTAT | 0.00168 | -92.8% | -0.1555% | -7.4% | yes |
| 2021-01-27 | GME@2004-01-02 | GME | 0.00113 | 134.8% | 0.1520% | 7.3% |  |
| 2019-02-25 | ONCE@2015-01-30 | ONCE | 0.00109 | 120.1% | 0.1315% | 6.3% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00044 | 295.4% | -0.1305% | -6.2% |  |
| 2019-03-18 | DERM@2014-10-03 | DERM | 0.00155 | 84.4% | 0.1304% | 6.2% |  |
| 2013-04-11 | ACAD@2004-05-27 | ACAD | 0.00200 | 64.4% | 0.1290% | 6.2% |  |
| 2015-09-16 | ITCI@2014-01-31 | ITCI | 0.00143 | 86.9% | 0.1242% | 5.9% |  |
| 2019-07-12 | TOWR@2010-10-15 | TOWR | 0.00165 | 69.6% | 0.1147% | 5.5% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.15

- Top 1% of name-days: 954% of the gross P&L (12% of the absolute contributions); top 10 names: 144%.
- Returns clipped at ±30%: gross Sharpe 0.18 (return a year 0.18% against 0.15%).
- Against the market: long side 0.25% a year (Sharpe 0.29), short side -0.12% (Sharpe -0.21; positive = its names lagged the market); long share 193%. Raw: long 8.13%, short -7.98%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -86% | -0.13% | -0.21 | 0.26 |
| mid | 39% | 0.06% | 0.08 | 0.33 |
| high | 147% | 0.22% | 0.36 | 0.41 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ACAD@2004-05-27 | ACAD | 0.051% | 34.1% | 2245 |
| IHP@2004-01-02 | DIN | 0.040% | 26.8% | 2517 |
| TROX@2012-06-18 | TROX | -0.039% | -26.0% | 1658 |
| GME@2004-01-02 | GME | 0.035% | 23.5% | 2285 |
| NFLX@2004-01-02 | NFLX | 0.034% | 23.0% | 2517 |
| TMSTw@2014-06-19 | TMST | 0.033% | 22.1% | 1174 |
| WAL@2005-06-30 | WAL | 0.030% | 20.2% | 2517 |
| MBI@2004-01-02 | MBI | 0.030% | 20.0% | 2517 |
| BE@2018-07-25 | BE | 0.029% | 19.8% | 547 |
| SOLR@2008-07-24 |  | -0.029% | -19.6% | 506 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-03-19 | PVAC@2016-12-28 | PVAC | 0.00116 | 146.0% | 0.1698% | 11.4% |  |
| 2015-05-06 | GEVA@2011-11-04 | GEVA | 0.00133 | 112.2% | 0.1491% | 10.1% |  |
| 2014-10-06 | SOLR@2008-07-24 | GTAT | 0.00147 | -92.8% | -0.1364% | -9.2% | yes |
| 2019-02-25 | ONCE@2015-01-30 | ONCE | 0.00108 | 120.1% | 0.1294% | 8.7% |  |
| 2016-11-11 | PTCT@2013-06-20 | PTCT | 0.00133 | 88.3% | 0.1171% | 7.9% |  |
| 2021-12-27 | BBIO@2019-06-27 | BBIO | 0.00144 | -72.0% | -0.1033% | -7.0% |  |
| 2019-03-18 | DERM@2014-10-03 | DERM | 0.00122 | 84.4% | 0.1033% | 7.0% |  |
| 2020-03-19 | GES@2004-01-02 | GES | 0.00078 | 124.5% | 0.0974% | 6.6% |  |
| 2021-12-22 | ALLK@2018-07-19 | ALLK | 0.00108 | -89.9% | -0.0968% | -6.5% | yes |
| 2016-06-29 | TSRO@2012-06-28 | TSRO | 0.00089 | 108.0% | 0.0965% | 6.5% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.41 | -0.40 | -0.19 |

## Trials

Trials in this window, every evaluation counted: **90,071**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
