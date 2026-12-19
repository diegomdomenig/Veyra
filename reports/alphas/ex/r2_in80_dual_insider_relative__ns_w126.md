# r2_in80_dual_insider_relative__ns_w126

IN80: one person, several companies: which one do they favour? Officers and directors (people, same reporting-owner CIK) on the roster of 2 or more universe companies at t; a(o, i) = (discretionary purchases - discretionary sales by the owner at i with K in the last W sessions) / max(STAKEV(o, i), $50,000), clipped to +-1, 0 where the owner did not trade there; rel(o, i) = a(o, i) - the mean of a(o, j) over the owner's other companies, for owners with a trade at one of them in the window, W = 126; the not-traded leg: on companies where the owner did not trade, rel = -(the mean a of their other companies); score = its sum over owners.

Family IN, catalogue idea IN80; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.72** |
| Sharpe, gross, unsmoothed | 0.72 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.78 / 0.78 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.82 / 0.82 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 101% / 17% / 14% |
| rank IC (1 session ahead), mean | -0.0001 |
| IC information ratio, annualised | -0.03 |
| IC t-stat (Newey-West, 10 lags) | -0.10 |
| years with positive IC | 30% |
| share of names scored exactly 0 (sparse above 50%) | 74% |
| event IC (scored names only), mean / t-stat | 0.0009 / 1.00 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.27 |
| best-net smoothing half-life (sessions) | 5 |
| Sharpe, gross, best-net half-life | 0.68 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.14 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.04 |
| Sharpe, net, traded one session later | 0.14 |
| Sharpe, net of the cost model ($100M) | -0.27 |
| annual return, net of 5 bps | 0.17% |
| daily turnover | 3.2% |
| cost-model cost a year | 0.89% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.62% / 0.20% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.78.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.72 | 0.70 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.72 | 0.70 |
| residual Sharpe after momentum and reversal | 0.78 | 0.74 |
| Sharpe, gross, returns clipped at ±30% | 0.82 | 0.77 |
| rank IC x 100 | -0.01 | -0.08 |
| IC t-stat | -0.10 | -1.12 |
| P&L t-stat, gross, unsmoothed | 2.27 | 2.21 |
| Sharpe, gross, best-net half-life | 0.68 | 0.63 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.14 | 0.21 |
| best-net half-life | 5 | 60 |
| style R² | 0.05 | 0.07 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.72 | **0.78** | 0.03 | -0.03 | 0.02 |
| unsmoothed (h0) | 0.72 | 0.78 | 0.03 | -0.03 | 0.02 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.05 | -0.03 | 0.02 | 0.04 | -0.03 | -0.00 | 0.08 | 0.09 | 0.11 | 0.01 | -0.10 | -0.12 | -0.15 | -0.09 | 0.06 | 0.05 | 0.27 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.04 | 0.72 | 0.05% | 0.57% | 4.5% |
| 2 | 0.14 | 0.72 | 0.16% | 0.45% | 3.6% |
| 5 | 0.14 | 0.68 | 0.17% | 0.40% | 3.2% |
| 10 | 0.13 | 0.64 | 0.15% | 0.37% | 2.9% |
| 20 | 0.12 | 0.60 | 0.14% | 0.33% | 2.6% |
| 40 | 0.12 | 0.58 | 0.14% | 0.30% | 2.4% |
| 60 | 0.11 | 0.56 | 0.13% | 0.28% | 2.3% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.01 | -0.01 | -0.02 | -0.01 | -0.01 | -0.01 | -0.03 | -0.03 | -0.04 | -0.05 | -0.09 | -0.08 | -0.07 | -0.07 | -0.07 | -0.06 | -0.05 | -0.05 | -0.05 | -0.02 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=5).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.37 | 0.87 | 0.06 | 0.87 | 0.06 | 1.00 | 0.37 |
| 2013 | -0.08 | 0.14 | -0.76 | 0.14 | -0.76 | -0.06 | -0.78 |
| 2014 | -0.01 | 1.35 | 0.51 | 1.35 | 0.51 | 1.04 | 0.38 |
| 2015 | 0.25 | -0.85 | -1.60 | -0.85 | -1.60 | -1.01 | -1.61 |
| 2016 | -0.09 | -0.55 | -1.28 | -0.55 | -1.28 | -0.32 | -0.88 |
| 2017 | -0.16 | 1.98 | 1.24 | 1.98 | 1.24 | 2.00 | 1.44 |
| 2018 | -0.00 | 2.82 | 2.12 | 2.82 | 2.12 | 2.49 | 1.95 |
| 2019 | -0.21 | -0.41 | -1.11 | -0.41 | -1.11 | -0.59 | -1.13 |
| 2020 | -0.17 | 0.81 | 0.32 | 0.81 | 0.32 | 0.76 | 0.35 |
| 2021 | 0.04 | 1.27 | 0.63 | 1.27 | 0.63 | 1.44 | 0.92 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.72

- Top 1% of name-days: 101% of the gross P&L (17% of the absolute contributions); top 10 names: 14%.
- Returns clipped at ±30%: gross Sharpe 0.82 (return a year 0.95% against 0.87%).
- Against the market: long side 0.61% a year (Sharpe 0.62), short side 0.27% (Sharpe 0.29; positive = its names lagged the market); long share 70%. Raw: long 8.48%, short -7.61%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -16% | -0.14% | -0.18 | 0.25 |
| mid | 69% | 0.60% | 0.73 | 0.32 |
| high | 47% | 0.41% | 0.57 | 0.43 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | 0.070% | 8.0% | 2285 |
| NFLX@2004-01-02 | NFLX | 0.054% | 6.2% | 2517 |
| INCY@2004-01-02 | INCY | -0.040% | -4.6% | 2517 |
| LSCC@2004-01-02 | LSCC | 0.038% | 4.3% | 1933 |
| ITCI@2014-01-31 | ITCI | -0.038% | -4.3% | 1595 |
| HTZ@2006-11-16 | HTZ | 0.036% | 4.2% | 2096 |
| PTCT@2013-06-20 | PTCT | 0.036% | 4.2% | 1826 |
| GEVA@2011-11-04 |  | -0.035% | -4.1% | 669 |
| TDCw@2007-09-12 | TDC | 0.034% | 3.9% | 2517 |
| SOLR@2008-07-24 |  | -0.032% | -3.7% | 506 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-03-19 | PVAC@2016-12-28 | PVAC | -0.00146 | 146.0% | -0.2133% | -2.4% |  |
| 2019-02-25 | ONCE@2015-01-30 | ONCE | -0.00177 | 120.1% | -0.2129% | -2.4% |  |
| 2020-03-19 | GES@2004-01-02 | GES | 0.00161 | 124.5% | 0.1998% | 2.3% |  |
| 2016-11-11 | PTCT@2013-06-20 | PTCT | 0.00212 | 88.3% | 0.1874% | 2.2% |  |
| 2015-05-06 | GEVA@2011-11-04 | GEVA | -0.00161 | 112.2% | -0.1807% | -2.1% |  |
| 2021-01-27 | GME@2004-01-02 | GME | 0.00126 | 134.8% | 0.1698% | 1.9% |  |
| 2021-12-22 | ALLK@2018-07-19 | ALLK | 0.00189 | -89.9% | -0.1695% | -1.9% | yes |
| 2016-06-29 | TSRO@2012-06-28 | TSRO | -0.00153 | 108.0% | -0.1652% | -1.9% |  |
| 2021-12-27 | BBIO@2019-06-27 | BBIO | -0.00202 | -72.0% | 0.1455% | 1.7% |  |
| 2015-09-16 | ITCI@2014-01-31 | ITCI | -0.00158 | 86.9% | -0.1368% | -1.6% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.15 | 0.07 | -0.03 |

## Trials

Trials in this window, every evaluation counted: **89,371**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
