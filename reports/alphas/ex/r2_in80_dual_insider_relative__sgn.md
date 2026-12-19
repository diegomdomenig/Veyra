# r2_in80_dual_insider_relative__sgn

IN80: one person, several companies: which one do they favour? Officers and directors (people, same reporting-owner CIK) on the roster of 2 or more universe companies at t; a(o, i) = (discretionary purchases - discretionary sales by the owner at i with K in the last W sessions) / max(STAKEV(o, i), $50,000), clipped to +-1, 0 where the owner did not trade there; rel(o, i) = a(o, i) - the mean of a(o, j) over the owner's other companies, for owners with a trade at one of them in the window, W = 63; a = sign of the net value where it is at least $10,000 (variant b); score = sum of rel over owners (0 for names without one).

Family IN, catalogue idea IN80; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **-0.26** |
| Sharpe, gross, unsmoothed | -0.26 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | -0.16 / -0.16 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | -0.11 / -0.11 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -245% / 18% / 30% |
| rank IC (1 session ahead), mean | 0.0023 |
| IC information ratio, annualised | 0.73 |
| IC t-stat (Newey-West, 10 lags) | 2.33 |
| years with positive IC | 80% |
| share of names scored exactly 0 (sparse above 50%) | 75% |
| event IC (scored names only), mean / t-stat | -0.0024 / -2.47 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.75 |
| best-net smoothing half-life (sessions) | 40 |
| Sharpe, gross, best-net half-life | -0.41 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.88 |
| Sharpe, net of 5 bps/side, best-gross half-life | -1.07 |
| Sharpe, net, traded one session later | -0.86 |
| Sharpe, net of the cost model ($100M) | -1.21 |
| annual return, net of 5 bps | -1.14% |
| daily turnover | 2.8% |
| cost-model cost a year | 0.79% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.11% / -0.65% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.81.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | -0.26 | 0.01 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | -0.26 | 0.01 |
| residual Sharpe after momentum and reversal | -0.16 | -0.10 |
| Sharpe, gross, returns clipped at ±30% | -0.11 | 0.08 |
| rank IC x 100 | 0.23 | 0.04 |
| IC t-stat | 2.33 | 0.44 |
| P&L t-stat, gross, unsmoothed | -0.75 | 0.02 |
| Sharpe, gross, best-net half-life | -0.41 | -0.09 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.88 | -0.39 |
| best-net half-life | 40 | 60 |
| style R² | 0.27 | 0.58 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | -0.26 | **-0.16** | -0.11 | 0.02 | 0.16 |
| unsmoothed (h0) | -0.26 | -0.16 | -0.11 | 0.02 | 0.16 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.13 | 0.15 | -0.14 | -0.04 | 0.05 | -0.01 | -0.45 | -0.03 | -0.23 | -0.11 | 0.24 | 0.25 | 0.16 | 0.24 | -0.21 | 0.27 | -1.01 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.07 | -0.26 | -1.41% | 0.83% | 6.6% |
| 2 | -1.02 | -0.36 | -1.35% | 0.63% | 5.0% |
| 5 | -1.01 | -0.41 | -1.33% | 0.55% | 4.3% |
| 10 | -0.98 | -0.42 | -1.28% | 0.48% | 3.8% |
| 20 | -0.93 | -0.42 | -1.21% | 0.42% | 3.3% |
| 40 | -0.88 | -0.41 | -1.14% | 0.35% | 2.8% |
| 60 | -0.88 | -0.44 | -1.15% | 0.32% | 2.6% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.23 | 0.21 | 0.20 | 0.20 | 0.22 | 0.21 | 0.21 | 0.21 | 0.21 | 0.20 | 0.21 | 0.23 | 0.24 | 0.23 | 0.20 | 0.20 | 0.20 | 0.21 | 0.23 | 0.22 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=40).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.32 | 0.41 | -0.56 | 0.41 | -0.56 | 0.10 | -0.51 |
| 2013 | 0.33 | 0.84 | -0.23 | 0.84 | -0.23 | -0.06 | -0.63 |
| 2014 | 0.05 | -0.33 | -1.31 | -0.33 | -1.31 | -1.27 | -1.78 |
| 2015 | 0.44 | -0.85 | -1.74 | -0.85 | -1.74 | -1.30 | -1.79 |
| 2016 | -0.16 | -0.37 | -1.23 | -0.37 | -1.23 | -0.14 | -0.66 |
| 2017 | 0.34 | 1.26 | 0.32 | 1.26 | 0.32 | 0.41 | -0.13 |
| 2018 | -0.02 | -0.70 | -1.53 | -0.70 | -1.53 | -0.45 | -0.97 |
| 2019 | 0.50 | -0.74 | -1.52 | -0.74 | -1.52 | 0.36 | -0.05 |
| 2020 | 0.15 | -0.88 | -1.46 | -0.88 | -1.46 | -1.02 | -1.37 |
| 2021 | 0.34 | -0.34 | -1.05 | -0.34 | -1.05 | -0.42 | -0.82 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe -0.26

- Top 1% of name-days: -245% of the gross P&L (18% of the absolute contributions); top 10 names: 30%.
- Returns clipped at ±30%: gross Sharpe -0.11 (return a year -0.14% against -0.34%).
- Against the market: long side 0.09% a year (Sharpe 0.09), short side -0.43% (Sharpe -0.42; positive = its names lagged the market); long share -27%. Raw: long 7.97%, short -8.30%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 135% | -0.46% | -0.58 | 0.25 |
| mid | -117% | 0.40% | 0.44 | 0.32 |
| high | 82% | -0.28% | -0.31 | 0.43 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | -0.108% | 31.8% | 2285 |
| NVDA@2004-01-02 | NVDA | -0.063% | 18.7% | 2517 |
| ICPT@2012-10-11 | ICPT | -0.059% | 17.5% | 2014 |
| LSCC@2004-01-02 | LSCC | 0.044% | -13.0% | 1933 |
| AXK@2004-01-02 | AXDX | 0.043% | -12.7% | 1302 |
| OMI@2004-01-02 | OMI | 0.043% | -12.6% | 2367 |
| STMP@2004-01-02 |  | -0.042% | 12.5% | 2475 |
| OIS@2004-01-02 | OIS | 0.042% | -12.3% | 2075 |
| BZH@2004-01-02 | BZH | 0.036% | -10.6% | 2307 |
| BYD@2004-01-02 | BYD | -0.035% | 10.5% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00173 | 281.1% | -0.4858% | 14.4% |  |
| 2021-01-27 | GME@2004-01-02 | GME | -0.00244 | 134.8% | -0.3287% | 9.7% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | -0.00201 | 146.0% | -0.2936% | 8.7% |  |
| 2021-01-26 | GME@2004-01-02 | GME | -0.00243 | 92.7% | -0.2257% | 6.7% |  |
| 2021-02-24 | GME@2004-01-02 | GME | -0.00185 | 103.9% | -0.1919% | 5.7% |  |
| 2015-05-06 | GEVA@2011-11-04 | GEVA | -0.00168 | 112.2% | -0.1882% | 5.6% |  |
| 2016-11-11 | PTCT@2013-06-20 | PTCT | 0.00195 | 88.3% | 0.1722% | -5.1% |  |
| 2021-12-22 | ALLK@2018-07-19 | ALLK | 0.00179 | -89.9% | -0.1608% | 4.8% | yes |
| 2021-01-29 | GME@2004-01-02 | GME | -0.00234 | 67.9% | -0.1588% | 4.7% |  |
| 2020-07-21 | OMI@2004-01-02 | OMI | 0.00183 | 81.4% | 0.1487% | -4.4% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.24 | 0.29 | 0.09 |

## Trials

Trials in this window, every evaluation counted: **88,587**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
