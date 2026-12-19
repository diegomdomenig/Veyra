# r2_in80_dual_insider_relative__ctrl_nsany

IN80: one person, several companies: which one do they favour? Officers and directors (people, same reporting-owner CIK) on the roster of 2 or more universe companies at t; a(o, i) = (discretionary purchases - discretionary sales by the owner at i with K in the last W sessions) / max(STAKEV(o, i), $50,000), clipped to +-1, 0 where the owner did not trade there; rel(o, i) = a(o, i) - the mean of a(o, j) over the owner's other companies, for owners with a trade at one of them in the window, W = 63; control: +1 per owner on every company where an active owner did not trade, whatever they did elsewhere.

Family IN, catalogue idea IN80; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.42** |
| Sharpe, gross, unsmoothed | 0.42 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.44 / 0.44 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.44 / 0.44 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 359% / 14% / 64% |
| rank IC (1 session ahead), mean | -0.0040 |
| IC information ratio, annualised | -1.16 |
| IC t-stat (Newey-West, 10 lags) | -3.79 |
| years with positive IC | 10% |
| share of names scored exactly 0 (sparse above 50%) | 83% |
| event IC (scored names only), mean / t-stat | -0.0031 / -1.61 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.35 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.25 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.24 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.40 |
| Sharpe, net, traded one session later | -0.27 |
| Sharpe, net of the cost model ($100M) | -0.59 |
| annual return, net of 5 bps | -0.27% |
| daily turnover | 2.4% |
| cost-model cost a year | 0.68% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.38% / -0.10% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.68.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.42 | 0.21 |
| best-gross half-life | 0 | 60 |
| Sharpe, gross, unsmoothed | 0.42 | 0.18 |
| residual Sharpe after momentum and reversal | 0.44 | 0.32 |
| Sharpe, gross, returns clipped at ±30% | 0.44 | 0.22 |
| rank IC x 100 | -0.40 | -0.11 |
| IC t-stat | -3.79 | -1.35 |
| P&L t-stat, gross, unsmoothed | 1.35 | 0.59 |
| Sharpe, gross, best-net half-life | 0.25 | 0.21 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.24 | -0.15 |
| best-net half-life | 60 | 60 |
| style R² | 0.15 | 0.52 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.42 | **0.44** | -0.04 | 0.02 | 0.03 |
| unsmoothed (h0) | 0.42 | 0.44 | -0.04 | 0.02 | 0.03 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.07 | 0.03 | -0.17 | -0.03 | 0.00 | 0.09 | -0.22 | 0.07 | -0.23 | -0.02 | 0.14 | 0.16 | 0.14 | 0.23 | -0.13 | 0.15 | -0.36 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.40 | 0.42 | -0.43% | 0.63% | 5.0% |
| 2 | -0.29 | 0.40 | -0.31% | 0.49% | 3.9% |
| 5 | -0.29 | 0.35 | -0.31% | 0.44% | 3.5% |
| 10 | -0.29 | 0.30 | -0.32% | 0.40% | 3.2% |
| 20 | -0.29 | 0.27 | -0.32% | 0.36% | 2.9% |
| 40 | -0.26 | 0.26 | -0.28% | 0.32% | 2.5% |
| 60 | -0.24 | 0.25 | -0.27% | 0.30% | 2.4% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.40 | -0.40 | -0.42 | -0.41 | -0.42 | -0.42 | -0.42 | -0.44 | -0.42 | -0.44 | -0.42 | -0.41 | -0.44 | -0.44 | -0.44 | -0.44 | -0.43 | -0.44 | -0.46 | -0.47 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.47 | 0.95 | -0.06 | 0.95 | -0.06 | 0.02 | -0.60 |
| 2013 | -0.34 | 1.69 | 0.63 | 1.69 | 0.63 | 1.76 | 1.12 |
| 2014 | -0.42 | 1.80 | 0.79 | 1.80 | 0.79 | -0.04 | -0.62 |
| 2015 | -0.56 | 0.70 | -0.17 | 0.70 | -0.17 | -0.42 | -1.02 |
| 2016 | 0.18 | -0.69 | -1.53 | -0.69 | -1.53 | 1.23 | 0.68 |
| 2017 | -0.70 | 0.21 | -0.70 | 0.21 | -0.70 | 1.09 | 0.49 |
| 2018 | -0.26 | 1.37 | 0.50 | 1.37 | 0.50 | 0.11 | -0.45 |
| 2019 | -0.55 | -1.31 | -2.12 | -1.31 | -2.12 | -1.02 | -1.45 |
| 2020 | -0.44 | 0.34 | -0.23 | 0.34 | -0.23 | 0.10 | -0.29 |
| 2021 | -0.43 | 0.07 | -0.69 | 0.07 | -0.69 | 0.44 | 0.04 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.42

- Top 1% of name-days: 359% of the gross P&L (14% of the absolute contributions); top 10 names: 64%.
- Returns clipped at ±30%: gross Sharpe 0.44 (return a year 0.46% against 0.45%).
- Against the market: long side 0.43% a year (Sharpe 0.41), short side -0.01% (Sharpe -0.01; positive = its names lagged the market); long share 101%. Raw: long 8.31%, short -7.87%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -48% | -0.22% | -0.32 | 0.25 |
| mid | 88% | 0.39% | 0.51 | 0.32 |
| high | 61% | 0.27% | 0.40 | 0.43 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | 0.085% | 19.1% | 2285 |
| ACAD@2004-05-27 | ACAD | 0.059% | 13.3% | 2245 |
| SGEN@2004-01-02 | SGEN | 0.042% | 9.5% | 2517 |
| TROX@2012-06-18 | TROX | -0.040% | -8.9% | 1658 |
| STMP@2004-01-02 |  | 0.039% | 8.7% | 2475 |
| MU@2004-01-02 | MU | -0.035% | -7.8% | 2517 |
| INCY@2004-01-02 | INCY | 0.034% | 7.7% | 2517 |
| SCSS@2004-01-02 | SNBR | 0.034% | 7.7% | 2517 |
| PLT@2004-01-02 | POLY | 0.034% | 7.7% | 2517 |
| BLNK@2018-02-14 | BLNK | 0.034% | 7.6% | 336 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-03-19 | PVAC@2016-12-28 | PVAC | 0.00161 | 146.0% | 0.2356% | 5.3% |  |
| 2016-11-11 | PTCT@2013-06-20 | PTCT | 0.00234 | 88.3% | 0.2065% | 4.6% |  |
| 2021-01-27 | GME@2004-01-02 | GME | 0.00148 | 134.8% | 0.2002% | 4.5% |  |
| 2015-05-06 | GEVA@2011-11-04 | GEVA | 0.00175 | 112.2% | 0.1957% | 4.4% |  |
| 2021-12-22 | ALLK@2018-07-19 | ALLK | 0.00175 | -89.9% | -0.1571% | -3.5% | yes |
| 2016-01-29 | TMSTw@2014-06-19 | TMST | 0.00201 | 75.0% | 0.1506% | 3.4% |  |
| 2021-12-27 | BBIO@2019-06-27 | BBIO | 0.00205 | -72.0% | -0.1472% | -3.3% |  |
| 2021-01-26 | GME@2004-01-02 | GME | 0.00150 | 92.7% | 0.1389% | 3.1% |  |
| 2021-02-24 | GME@2004-01-02 | GME | 0.00129 | 103.9% | 0.1340% | 3.0% |  |
| 2013-02-25 | AFFY@2006-12-15 | AFFY | 0.00146 | -85.4% | -0.1249% | -2.8% | yes |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.38 | -0.35 | -0.30 |

## Trials

Trials in this window, every evaluation counted: **89,245**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
