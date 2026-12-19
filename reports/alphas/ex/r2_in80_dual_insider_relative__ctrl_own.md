# r2_in80_dual_insider_relative__ctrl_own

IN80: one person, several companies: which one do they favour? Officers and directors (people, same reporting-owner CIK) on the roster of 2 or more universe companies at t; a(o, i) = (discretionary purchases - discretionary sales by the owner at i with K in the last W sessions) / max(STAKEV(o, i), $50,000), clipped to +-1, 0 where the owner did not trade there; rel(o, i) = a(o, i) - the mean of a(o, j) over the owner's other companies, for owners with a trade at one of them in the window, W = 63; control: the owner's own a on the companies they traded, no comparison; score = its sum over owners.

Family IN, catalogue idea IN80; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **-0.37** |
| Sharpe, gross, unsmoothed | -0.37 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | -0.30 / -0.30 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | -0.27 / -0.27 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -206% / 21% / 50% |
| rank IC (1 session ahead), mean | 0.0047 |
| IC information ratio, annualised | 1.05 |
| IC t-stat (Newey-West, 10 lags) | 3.51 |
| years with positive IC | 90% |
| share of names scored exactly 0 (sparse above 50%) | 87% |
| event IC (scored names only), mean / t-stat | -0.0053 / -3.06 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -1.11 |
| best-net smoothing half-life (sessions) | 40 |
| Sharpe, gross, best-net half-life | -0.54 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.85 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.91 |
| Sharpe, net, traded one session later | -0.86 |
| Sharpe, net of the cost model ($100M) | -1.09 |
| annual return, net of 5 bps | -1.57% |
| daily turnover | 2.7% |
| cost-model cost a year | 0.76% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -0.00% / -0.99% |
| beta to the equal-weighted market | 0.02 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.86.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | -0.37 | -0.08 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | -0.37 | -0.08 |
| residual Sharpe after momentum and reversal | -0.30 | -0.23 |
| Sharpe, gross, returns clipped at ±30% | -0.27 | -0.04 |
| rank IC x 100 | 0.47 | 0.19 |
| IC t-stat | 3.51 | 1.87 |
| P&L t-stat, gross, unsmoothed | -1.11 | -0.25 |
| Sharpe, gross, best-net half-life | -0.54 | -0.17 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.85 | -0.38 |
| best-net half-life | 40 | 40 |
| style R² | 0.49 | 0.69 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | -0.37 | **-0.30** | -0.23 | 0.06 | 0.33 |
| unsmoothed (h0) | -0.37 | -0.30 | -0.23 | 0.06 | 0.33 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.16 | 0.17 | -0.16 | -0.10 | 0.10 | -0.01 | -0.58 | -0.08 | -0.37 | -0.12 | 0.37 | 0.36 | 0.29 | 0.32 | -0.27 | 0.49 | -1.23 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.91 | -0.37 | -1.69% | 0.75% | 5.9% |
| 2 | -0.90 | -0.47 | -1.70% | 0.57% | 4.5% |
| 5 | -0.91 | -0.51 | -1.72% | 0.50% | 4.0% |
| 10 | -0.90 | -0.52 | -1.68% | 0.45% | 3.6% |
| 20 | -0.88 | -0.53 | -1.63% | 0.39% | 3.1% |
| 40 | -0.85 | -0.54 | -1.57% | 0.33% | 2.7% |
| 60 | -0.87 | -0.56 | -1.59% | 0.31% | 2.4% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.47 | 0.45 | 0.45 | 0.44 | 0.44 | 0.41 | 0.42 | 0.43 | 0.43 | 0.43 | 0.46 | 0.47 | 0.47 | 0.45 | 0.46 | 0.44 | 0.44 | 0.46 | 0.47 | 0.46 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=40).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.31 | -0.50 | -1.21 | -0.50 | -1.21 | -0.54 | -0.99 |
| 2013 | 0.50 | 0.81 | 0.01 | 0.81 | 0.01 | 0.19 | -0.28 |
| 2014 | 0.47 | -1.58 | -2.26 | -1.58 | -2.26 | -1.25 | -1.64 |
| 2015 | 0.44 | -1.13 | -1.71 | -1.13 | -1.71 | -0.87 | -1.22 |
| 2016 | -0.14 | 1.19 | 0.52 | 1.19 | 0.52 | 0.92 | 0.54 |
| 2017 | 0.65 | 0.06 | -0.65 | 0.06 | -0.65 | -0.65 | -1.11 |
| 2018 | 0.46 | -1.18 | -1.76 | -1.18 | -1.76 | -1.07 | -1.41 |
| 2019 | 0.99 | 0.88 | 0.37 | 0.88 | 0.37 | 0.59 | 0.30 |
| 2020 | 0.57 | -1.05 | -1.37 | -1.05 | -1.37 | -1.39 | -1.59 |
| 2021 | 0.40 | -0.46 | -1.00 | -0.46 | -1.00 | -0.75 | -1.07 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe -0.37

- Top 1% of name-days: -206% of the gross P&L (21% of the absolute contributions); top 10 names: 50%.
- Returns clipped at ±30%: gross Sharpe -0.27 (return a year -0.49% against -0.69%).
- Against the market: long side 0.01% a year (Sharpe 0.01), short side -0.69% (Sharpe -0.50; positive = its names lagged the market); long share -1%. Raw: long 7.88%, short -8.57%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 43% | -0.30% | -0.37 | 0.24 |
| mid | 22% | -0.15% | -0.14 | 0.32 |
| high | 35% | -0.24% | -0.21 | 0.44 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | -0.117% | 17.0% | 2285 |
| NVDA@2004-01-02 | NVDA | -0.098% | 14.1% | 2517 |
| ICPT@2012-10-11 | ICPT | -0.074% | 10.7% | 2014 |
| RNG@2013-09-27 | RNG | -0.058% | 8.4% | 1616 |
| AXK@2004-01-02 | AXDX | 0.056% | -8.1% | 1302 |
| CD@2004-01-02 | CAR | -0.054% | 7.8% | 2517 |
| NVTA@2015-02-12 | NVTA | -0.052% | 7.6% | 819 |
| BYD@2004-01-02 | BYD | -0.052% | 7.6% | 2517 |
| OIS@2004-01-02 | OIS | 0.052% | -7.5% | 2075 |
| MDCO@2004-01-02 |  | 0.051% | -7.4% | 2034 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00270 | 281.1% | -0.7587% | 11.0% |  |
| 2021-01-27 | GME@2004-01-02 | GME | -0.00313 | 134.8% | -0.4217% | 6.1% |  |
| 2021-01-26 | GME@2004-01-02 | GME | -0.00314 | 92.7% | -0.2914% | 4.2% |  |
| 2021-02-24 | GME@2004-01-02 | GME | -0.00256 | 103.9% | -0.2664% | 3.9% |  |
| 2015-12-02 | ZFGN@2014-06-19 | ZFGN | -0.00333 | -60.6% | 0.2018% | -2.9% |  |
| 2021-01-29 | GME@2004-01-02 | GME | -0.00286 | 67.9% | -0.1940% | 2.8% |  |
| 2020-07-21 | OMI@2004-01-02 | OMI | 0.00235 | 81.4% | 0.1909% | -2.8% |  |
| 2016-07-21 | RLYP@2013-11-15 | RLYP | -0.00310 | 59.0% | -0.1826% | 2.6% |  |
| 2019-08-15 | PVTL@2018-04-20 | PVTL | -0.00266 | 68.7% | -0.1825% | 2.6% |  |
| 2021-07-20 | ARDX@2014-06-19 | ARDX | -0.00245 | -73.9% | 0.1809% | -2.6% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.51 | 0.36 | 0.45 |

## Trials

Trials in this window, every evaluation counted: **89,007**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
