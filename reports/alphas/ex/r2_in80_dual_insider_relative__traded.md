# r2_in80_dual_insider_relative__traded

IN80: one person, several companies: which one do they favour? Officers and directors (people, same reporting-owner CIK) on the roster of 2 or more universe companies at t; a(o, i) = (discretionary purchases - discretionary sales by the owner at i with K in the last W sessions) / max(STAKEV(o, i), $50,000), clipped to +-1, 0 where the owner did not trade there; rel(o, i) = a(o, i) - the mean of a(o, j) over the owner's other companies, for owners with a trade at one of them in the window, W = 63; the traded leg only: rel on the companies where the owner traded; score = its sum over owners (doubt test).

Family IN, catalogue idea IN80; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **-0.51** |
| Sharpe, gross, unsmoothed | -0.51 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | -0.50 / -0.50 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | -0.41 / -0.41 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -121% / 22% / 26% |
| rank IC (1 session ahead), mean | 0.0042 |
| IC information ratio, annualised | 0.93 |
| IC t-stat (Newey-West, 10 lags) | 3.04 |
| years with positive IC | 90% |
| share of names scored exactly 0 (sparse above 50%) | 87% |
| event IC (scored names only), mean / t-stat | -0.0051 / -3.14 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -1.54 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | -0.64 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.95 |
| Sharpe, net of 5 bps/side, best-gross half-life | -1.08 |
| Sharpe, net, traded one session later | -0.94 |
| Sharpe, net of the cost model ($100M) | -1.18 |
| annual return, net of 5 bps | -1.74% |
| daily turnover | 2.5% |
| cost-model cost a year | 0.74% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -0.12% / -1.06% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.86.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | -0.51 | -0.18 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | -0.51 | -0.18 |
| residual Sharpe after momentum and reversal | -0.50 | -0.39 |
| Sharpe, gross, returns clipped at ±30% | -0.41 | -0.14 |
| rank IC x 100 | 0.42 | 0.15 |
| IC t-stat | 3.04 | 1.48 |
| P&L t-stat, gross, unsmoothed | -1.54 | -0.58 |
| Sharpe, gross, best-net half-life | -0.64 | -0.24 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.95 | -0.46 |
| best-net half-life | 60 | 40 |
| style R² | 0.50 | 0.69 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | -0.51 | **-0.50** | -0.22 | 0.07 | 0.32 |
| unsmoothed (h0) | -0.51 | -0.50 | -0.22 | 0.07 | 0.32 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.15 | 0.16 | -0.16 | -0.10 | 0.10 | -0.00 | -0.58 | -0.07 | -0.39 | -0.12 | 0.38 | 0.37 | 0.29 | 0.34 | -0.27 | 0.50 | -1.35 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.08 | -0.51 | -2.00% | 0.81% | 6.4% |
| 2 | -1.05 | -0.59 | -1.97% | 0.61% | 4.8% |
| 5 | -1.05 | -0.63 | -1.97% | 0.53% | 4.2% |
| 10 | -1.03 | -0.64 | -1.93% | 0.47% | 3.7% |
| 20 | -1.00 | -0.64 | -1.86% | 0.41% | 3.2% |
| 40 | -0.95 | -0.63 | -1.75% | 0.34% | 2.7% |
| 60 | -0.95 | -0.64 | -1.74% | 0.31% | 2.5% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.42 | 0.40 | 0.41 | 0.39 | 0.38 | 0.36 | 0.36 | 0.37 | 0.38 | 0.36 | 0.40 | 0.43 | 0.41 | 0.40 | 0.40 | 0.39 | 0.39 | 0.41 | 0.43 | 0.41 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.25 | -0.46 | -1.20 | -0.46 | -1.20 | -0.61 | -1.04 |
| 2013 | 0.20 | 0.34 | -0.51 | 0.34 | -0.51 | -0.42 | -0.87 |
| 2014 | 0.28 | -1.60 | -2.31 | -1.60 | -2.31 | -1.52 | -1.87 |
| 2015 | 0.47 | -0.97 | -1.61 | -0.97 | -1.61 | -0.47 | -0.82 |
| 2016 | -0.07 | 0.36 | -0.35 | 0.36 | -0.35 | 0.38 | 0.04 |
| 2017 | 0.74 | -0.21 | -0.97 | -0.21 | -0.97 | -1.21 | -1.63 |
| 2018 | 0.52 | -1.02 | -1.65 | -1.02 | -1.65 | -0.79 | -1.14 |
| 2019 | 0.91 | 0.23 | -0.31 | 0.23 | -0.31 | 0.30 | 0.01 |
| 2020 | 0.45 | -1.08 | -1.42 | -1.08 | -1.42 | -1.36 | -1.57 |
| 2021 | 0.44 | -0.31 | -0.90 | -0.31 | -0.90 | -0.64 | -0.94 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe -0.51

- Top 1% of name-days: -121% of the gross P&L (22% of the absolute contributions); top 10 names: 26%.
- Returns clipped at ±30%: gross Sharpe -0.41 (return a year -0.74% against -0.94%).
- Against the market: long side -0.14% a year (Sharpe -0.09), short side -0.80% (Sharpe -0.58; positive = its names lagged the market); long share 15%. Raw: long 7.73%, short -8.67%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 55% | -0.52% | -0.62 | 0.24 |
| mid | 19% | -0.18% | -0.16 | 0.32 |
| high | 26% | -0.24% | -0.21 | 0.44 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | -0.123% | 13.1% | 2285 |
| NVDA@2004-01-02 | NVDA | -0.093% | 9.9% | 2517 |
| ICPT@2012-10-11 | ICPT | -0.075% | 8.0% | 2014 |
| BYD@2004-01-02 | BYD | -0.067% | 7.2% | 2517 |
| AXK@2004-01-02 | AXDX | 0.064% | -6.8% | 1302 |
| RNG@2013-09-27 | RNG | -0.060% | 6.3% | 1616 |
| OIS@2004-01-02 | OIS | 0.054% | -5.7% | 2075 |
| NVTA@2015-02-12 | NVTA | -0.054% | 5.7% | 819 |
| RCII@2004-01-02 | RCII | 0.053% | -5.7% | 2517 |
| ACAD@2004-05-27 | ACAD | 0.052% | -5.5% | 2245 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00276 | 281.1% | -0.7759% | 8.3% |  |
| 2021-01-27 | GME@2004-01-02 | GME | -0.00315 | 134.8% | -0.4245% | 4.5% |  |
| 2021-01-26 | GME@2004-01-02 | GME | -0.00317 | 92.7% | -0.2942% | 3.1% |  |
| 2021-02-24 | GME@2004-01-02 | GME | -0.00262 | 103.9% | -0.2728% | 2.9% |  |
| 2015-12-02 | ZFGN@2014-06-19 | ZFGN | -0.00335 | -60.6% | 0.2032% | -2.2% |  |
| 2021-01-29 | GME@2004-01-02 | GME | -0.00294 | 67.9% | -0.1997% | 2.1% |  |
| 2020-07-21 | OMI@2004-01-02 | OMI | 0.00239 | 81.4% | 0.1946% | -2.1% |  |
| 2019-08-15 | PVTL@2018-04-20 | PVTL | -0.00270 | 68.7% | -0.1853% | 2.0% |  |
| 2021-07-20 | ARDX@2014-06-19 | ARDX | -0.00248 | -73.9% | 0.1836% | -2.0% |  |
| 2016-07-21 | RLYP@2013-11-15 | RLYP | -0.00310 | 59.0% | -0.1830% | 1.9% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.46 | 0.34 | 0.41 |

## Trials

Trials in this window, every evaluation counted: **88,965**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
