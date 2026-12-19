# r2_in80_dual_insider_relative__sellside

IN80: one person, several companies: which one do they favour? Officers and directors (people, same reporting-owner CIK) on the roster of 2 or more universe companies at t; a(o, i) = (discretionary purchases - discretionary sales by the owner at i with K in the last W sessions) / max(STAKEV(o, i), $50,000), clipped to +-1, 0 where the owner did not trade there; rel(o, i) = a(o, i) - the mean of a(o, j) over the owner's other companies, for owners with a trade at one of them in the window, W = 63; a from sales only: a = clip(-dsV / max(STAKEV, $50,000)), 0 without one; score = sum of rel over owners (0 for names without one).

Family IN, catalogue idea IN80; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.01** |
| Sharpe, gross, unsmoothed | 0.01 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.15 / 0.15 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.10 / 0.10 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 15452% / 21% / -3054% |
| rank IC (1 session ahead), mean | 0.0013 |
| IC information ratio, annualised | 0.38 |
| IC t-stat (Newey-West, 10 lags) | 1.21 |
| years with positive IC | 80% |
| share of names scored exactly 0 (sparse above 50%) | 82% |
| event IC (scored names only), mean / t-stat | -0.0032 / -2.93 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.02 |
| best-net smoothing half-life (sessions) | 40 |
| Sharpe, gross, best-net half-life | -0.12 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.57 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.76 |
| Sharpe, net, traded one session later | -0.57 |
| Sharpe, net of the cost model ($100M) | -0.88 |
| annual return, net of 5 bps | -0.76% |
| daily turnover | 2.8% |
| cost-model cost a year | 0.77% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.41% / -0.56% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.94.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.01 | 0.05 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.01 | 0.05 |
| residual Sharpe after momentum and reversal | 0.15 | 0.09 |
| Sharpe, gross, returns clipped at ±30% | 0.10 | 0.13 |
| rank IC x 100 | 0.13 | 0.00 |
| IC t-stat | 1.21 | 0.03 |
| P&L t-stat, gross, unsmoothed | 0.02 | 0.16 |
| Sharpe, gross, best-net half-life | -0.12 | -0.02 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.57 | -0.39 |
| best-net half-life | 40 | 60 |
| style R² | 0.19 | 0.30 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.01 | **0.15** | -0.11 | -0.00 | 0.12 |
| unsmoothed (h0) | 0.01 | 0.15 | -0.11 | -0.00 | 0.12 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.06 | 0.06 | -0.14 | -0.05 | 0.05 | 0.04 | -0.37 | 0.00 | -0.25 | -0.08 | 0.20 | 0.19 | 0.14 | 0.19 | -0.16 | 0.19 | -0.60 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.76 | 0.01 | -1.06% | 0.82% | 6.5% |
| 2 | -0.67 | -0.05 | -0.95% | 0.62% | 5.0% |
| 5 | -0.65 | -0.08 | -0.91% | 0.54% | 4.3% |
| 10 | -0.65 | -0.12 | -0.90% | 0.48% | 3.8% |
| 20 | -0.62 | -0.13 | -0.85% | 0.42% | 3.3% |
| 40 | -0.57 | -0.12 | -0.76% | 0.35% | 2.8% |
| 60 | -0.57 | -0.14 | -0.76% | 0.32% | 2.6% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.13 | 0.11 | 0.11 | 0.09 | 0.10 | 0.10 | 0.11 | 0.09 | 0.08 | 0.07 | 0.11 | 0.15 | 0.16 | 0.16 | 0.13 | 0.14 | 0.14 | 0.13 | 0.16 | 0.13 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=40).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.35 | 0.99 | 0.13 | 0.99 | 0.13 | 0.49 | -0.04 |
| 2013 | -0.01 | 1.25 | 0.22 | 1.25 | 0.22 | 0.16 | -0.39 |
| 2014 | -0.05 | 0.10 | -0.79 | 0.10 | -0.79 | -1.65 | -2.12 |
| 2015 | 0.32 | 0.09 | -0.80 | 0.09 | -0.80 | -0.88 | -1.39 |
| 2016 | 0.06 | -1.13 | -1.96 | -1.13 | -1.96 | 0.22 | -0.31 |
| 2017 | 0.13 | 1.61 | 0.73 | 1.61 | 0.73 | 1.41 | 0.87 |
| 2018 | 0.06 | 1.43 | 0.64 | 1.43 | 0.64 | 0.75 | 0.26 |
| 2019 | 0.29 | -2.07 | -2.81 | -2.07 | -2.81 | -0.83 | -1.23 |
| 2020 | 0.02 | -0.76 | -1.31 | -0.76 | -1.31 | -0.62 | -0.97 |
| 2021 | 0.11 | -0.23 | -0.91 | -0.23 | -0.91 | 0.36 | -0.03 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.01

- Top 1% of name-days: 15452% of the gross P&L (21% of the absolute contributions); top 10 names: -3054%.
- Returns clipped at ±30%: gross Sharpe 0.10 (return a year 0.14% against 0.01%).
- Against the market: long side 0.40% a year (Sharpe 0.32), short side -0.40% (Sharpe -0.31; positive = its names lagged the market); long share 8829%. Raw: long 8.29%, short -8.28%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -3602% | -0.34% | -0.38 | 0.25 |
| mid | 6432% | 0.60% | 0.62 | 0.32 |
| high | -2729% | -0.25% | -0.25 | 0.43 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ICPT@2012-10-11 | ICPT | -0.096% | -1030.2% | 2014 |
| GME@2004-01-02 | GME | -0.077% | -831.6% | 2285 |
| NVDA@2004-01-02 | NVDA | -0.064% | -683.3% | 2517 |
| BE@2018-07-25 | BE | 0.058% | 624.0% | 547 |
| NVTA@2015-02-12 | NVTA | -0.055% | -594.5% | 819 |
| RNG@2013-09-27 | RNG | -0.055% | -591.2% | 1616 |
| MTH@2004-01-02 | MTH | 0.051% | 546.8% | 2517 |
| OIS@2004-01-02 | OIS | 0.050% | 534.9% | 2075 |
| FIVN@2014-04-04 | FIVN | -0.049% | -527.8% | 1300 |
| DATA@2013-05-17 |  | -0.047% | -501.5% | 1344 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00190 | 281.1% | -0.5345% | -575.0% |  |
| 2021-01-27 | GME@2004-01-02 | GME | -0.00230 | 134.8% | -0.3097% | -333.2% |  |
| 2016-11-11 | PTCT@2013-06-20 | PTCT | 0.00278 | 88.3% | 0.2452% | 263.7% |  |
| 2021-12-22 | ALLK@2018-07-19 | ALLK | 0.00273 | -89.9% | -0.2450% | -263.6% | yes |
| 2021-02-24 | GME@2004-01-02 | GME | -0.00233 | 103.9% | -0.2427% | -261.0% |  |
| 2021-01-26 | GME@2004-01-02 | GME | -0.00230 | 92.7% | -0.2130% | -229.1% |  |
| 2015-12-28 | CMRX@2013-04-11 | CMRX | 0.00238 | -81.4% | -0.1940% | -208.7% | yes |
| 2018-12-03 | TSRO@2012-06-28 | TSRO | 0.00306 | 58.5% | 0.1787% | 192.2% |  |
| 2021-12-27 | BBIO@2019-06-27 | BBIO | 0.00247 | -72.0% | -0.1777% | -191.2% |  |
| 2020-07-21 | OMI@2004-01-02 | OMI | 0.00216 | 81.4% | 0.1759% | 189.2% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.24 | 0.10 | -0.01 |

## Trials

Trials in this window, every evaluation counted: **89,539**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
