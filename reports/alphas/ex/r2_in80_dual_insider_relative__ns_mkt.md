# r2_in80_dual_insider_relative__ns_mkt

IN80: one person, several companies: which one do they favour? Officers and directors (people, same reporting-owner CIK) on the roster of 2 or more universe companies at t; a(o, i) = (discretionary purchases - discretionary sales by the owner at i with K in the last W sessions) / max(STAKEV(o, i), $50,000), clipped to +-1, 0 where the owner did not trade there; rel(o, i) = a(o, i) - the mean of a(o, j) over the owner's other companies, for owners with a trade at one of them in the window, W = 63; the not-traded leg: on companies where the owner did not trade, rel = -(the mean a of their other companies); score = its sum over owners; market + style neutral.

Family IN, catalogue idea IN80; neutralisation: market+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.65** |
| Sharpe, gross, unsmoothed | 0.65 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.64 / 0.64 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.66 / 0.66 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 68% / 22% / 4% |
| rank IC (1 session ahead), mean | 0.0057 |
| IC information ratio, annualised | 0.83 |
| IC t-stat (Newey-West, 10 lags) | 2.72 |
| years with positive IC | 80% |
| share of names scored exactly 0 (sparse above 50%) | 83% |
| event IC (scored names only), mean / t-stat | 0.0010 / 0.79 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.05 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.55 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.19 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.08 |
| Sharpe, net, traded one session later | 0.19 |
| Sharpe, net of the cost model ($100M) | -0.08 |
| annual return, net of 5 bps | 0.29% |
| daily turnover | 2.5% |
| cost-model cost a year | 0.72% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.75% / 0.09% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 100% |

## Two neutralisations

Headline: **market+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: market. Correlation of their daily gross P&L: 0.94.

| metric | **market+style** (headline) | market |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.65 | 0.62 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.65 | 0.62 |
| residual Sharpe after momentum and reversal | 0.64 | 0.62 |
| Sharpe, gross, returns clipped at ±30% | 0.66 | 0.60 |
| rank IC x 100 | 0.57 | 0.07 |
| IC t-stat | 2.72 | 1.48 |
| P&L t-stat, gross, unsmoothed | 2.05 | 1.94 |
| Sharpe, gross, best-net half-life | 0.55 | 0.53 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.19 | 0.19 |
| best-net half-life | 60 | 60 |
| style R² | 0.12 | 0.12 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (market+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.65 | **0.64** | 0.06 | -0.03 | 0.04 |
| unsmoothed (h0) | 0.65 | 0.64 | 0.06 | -0.03 | 0.04 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.05 | -0.06 | 0.03 | 0.06 | -0.05 | 0.04 | 0.23 | 0.08 | 0.23 | 0.07 | -0.23 | -0.18 | -0.13 | -0.10 | 0.12 | 0.12 | 0.11 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.08 | 0.65 | 0.13% | 0.72% | 5.7% |
| 2 | 0.12 | 0.61 | 0.20% | 0.58% | 4.6% |
| 5 | 0.10 | 0.56 | 0.16% | 0.52% | 4.1% |
| 10 | 0.09 | 0.53 | 0.15% | 0.47% | 3.7% |
| 20 | 0.12 | 0.54 | 0.20% | 0.41% | 3.2% |
| 40 | 0.18 | 0.56 | 0.28% | 0.34% | 2.7% |
| 60 | 0.19 | 0.55 | 0.29% | 0.31% | 2.5% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.57 | 0.48 | 0.43 | 0.48 | 0.52 | 0.54 | 0.59 | 0.60 | 0.65 | 0.49 | 0.41 | 0.44 | 0.50 | 0.48 | 0.47 | 0.50 | 0.58 | 0.57 | 0.55 | 0.53 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 1.16 | 1.09 | 0.46 | 1.09 | 0.46 | 1.10 | 0.65 |
| 2013 | 0.14 | 0.96 | 0.17 | 0.96 | 0.17 | -0.07 | -0.63 |
| 2014 | -1.02 | 1.20 | 0.46 | 1.20 | 0.46 | -1.10 | -1.55 |
| 2015 | 0.46 | 0.26 | -0.40 | 0.26 | -0.40 | -1.02 | -1.46 |
| 2016 | 0.69 | -0.10 | -0.70 | -0.10 | -0.70 | -0.22 | -0.64 |
| 2017 | -0.01 | 1.55 | 0.93 | 1.55 | 0.93 | 1.88 | 1.52 |
| 2018 | 0.54 | 2.14 | 1.55 | 2.14 | 1.55 | 1.19 | 0.81 |
| 2019 | 0.70 | -1.88 | -2.50 | -1.88 | -2.50 | 0.23 | -0.16 |
| 2020 | 1.10 | 0.90 | 0.51 | 0.90 | 0.51 | 1.59 | 1.35 |
| 2021 | 1.96 | 0.64 | 0.09 | 0.64 | 0.09 | 0.47 | 0.08 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.65

- Top 1% of name-days: 68% of the gross P&L (22% of the absolute contributions); top 10 names: 4%.
- Returns clipped at ±30%: gross Sharpe 0.66 (return a year 1.07% against 1.11%).
- Against the market: long side 0.76% a year (Sharpe 0.57), short side 0.34% (Sharpe 0.31; positive = its names lagged the market); long share 69%. Raw: long 8.64%, short -7.53%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -1% | -0.01% | -0.01 | 0.24 |
| mid | 82% | 0.90% | 0.85 | 0.32 |
| high | 19% | 0.21% | 0.22 | 0.44 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | 0.092% | 8.3% | 2285 |
| BE@2018-07-25 | BE | 0.061% | 5.5% | 547 |
| LINTA@2006-05-10 | QRTEA | -0.056% | -5.1% | 2497 |
| STMP@2004-01-02 |  | -0.054% | -4.9% | 2475 |
| SGEN@2004-01-02 | SGEN | -0.053% | -4.8% | 2517 |
| USCR@2011-02-01 |  | 0.053% | 4.8% | 1490 |
| INCY@2004-01-02 | INCY | -0.052% | -4.7% | 2517 |
| OMI@2004-01-02 | OMI | 0.051% | 4.6% | 2367 |
| AR@2013-10-10 | AR | -0.050% | -4.6% | 1467 |
| LSCC@2004-01-02 | LSCC | 0.050% | 4.6% | 1933 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-01-27 | GME@2004-01-02 | GME | 0.00234 | 134.8% | 0.3156% | 2.9% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | -0.00209 | 146.0% | -0.3055% | -2.8% |  |
| 2016-11-11 | PTCT@2013-06-20 | PTCT | 0.00332 | 88.3% | 0.2932% | 2.7% |  |
| 2021-12-22 | ALLK@2018-07-19 | ALLK | 0.00303 | -89.9% | -0.2725% | -2.5% | yes |
| 2015-05-06 | GEVA@2011-11-04 | GEVA | -0.00230 | 112.2% | -0.2574% | -2.3% |  |
| 2021-02-24 | GME@2004-01-02 | GME | 0.00238 | 103.9% | 0.2474% | 2.2% |  |
| 2021-12-27 | BBIO@2019-06-27 | BBIO | -0.00312 | -72.0% | 0.2246% | 2.0% |  |
| 2020-07-21 | OMI@2004-01-02 | OMI | 0.00269 | 81.4% | 0.2189% | 2.0% |  |
| 2021-01-26 | GME@2004-01-02 | GME | 0.00235 | 92.7% | 0.2178% | 2.0% |  |
| 2015-12-28 | CMRX@2013-04-11 | CMRX | 0.00259 | -81.4% | -0.2111% | -1.9% | yes |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.53 | 0.53 | 0.54 |

## Trials

Trials in this window, every evaluation counted: **89,413**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
