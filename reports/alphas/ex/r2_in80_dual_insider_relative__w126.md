# r2_in80_dual_insider_relative__w126

IN80: one person, several companies: which one do they favour? Officers and directors (people, same reporting-owner CIK) on the roster of 2 or more universe companies at t; a(o, i) = (discretionary purchases - discretionary sales by the owner at i with K in the last W sessions) / max(STAKEV(o, i), $50,000), clipped to +-1, 0 where the owner did not trade there; rel(o, i) = a(o, i) - the mean of a(o, j) over the owner's other companies, for owners with a trade at one of them in the window, W = 126; score = sum of rel over owners (0 for names without one).

Family IN, catalogue idea IN80; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **-0.01** |
| Sharpe, gross, unsmoothed | -0.01 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.13 / 0.13 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.08 / 0.08 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -4216% / 14% / 578% |
| rank IC (1 session ahead), mean | 0.0007 |
| IC information ratio, annualised | 0.35 |
| IC t-stat (Newey-West, 10 lags) | 1.16 |
| years with positive IC | 70% |
| share of names scored exactly 0 (sparse above 50%) | 59% |
| event IC (scored names only), mean / t-stat | -0.0023 / -3.11 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.05 |
| best-net smoothing half-life (sessions) | 40 |
| Sharpe, gross, best-net half-life | -0.09 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.57 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.74 |
| Sharpe, net, traded one session later | -0.58 |
| Sharpe, net of the cost model ($100M) | -0.91 |
| annual return, net of 5 bps | -0.66% |
| daily turnover | 2.4% |
| cost-model cost a year | 0.69% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.33% / -0.43% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.81.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | -0.01 | 0.18 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | -0.01 | 0.18 |
| residual Sharpe after momentum and reversal | 0.13 | 0.15 |
| Sharpe, gross, returns clipped at ±30% | 0.08 | 0.21 |
| rank IC x 100 | 0.07 | -0.06 |
| IC t-stat | 1.16 | -1.07 |
| P&L t-stat, gross, unsmoothed | -0.05 | 0.57 |
| Sharpe, gross, best-net half-life | -0.09 | 0.13 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.57 | -0.20 |
| best-net half-life | 40 | 60 |
| style R² | 0.25 | 0.54 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | -0.01 | **0.13** | -0.11 | 0.01 | 0.20 |
| unsmoothed (h0) | -0.01 | 0.13 | -0.11 | 0.01 | 0.20 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.08 | 0.11 | -0.12 | -0.07 | 0.08 | 0.00 | -0.43 | 0.03 | -0.24 | -0.08 | 0.24 | 0.24 | 0.12 | 0.21 | -0.19 | 0.25 | -0.59 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.74 | -0.01 | -0.84% | 0.57% | 4.5% |
| 2 | -0.64 | -0.03 | -0.73% | 0.45% | 3.6% |
| 5 | -0.60 | -0.03 | -0.68% | 0.40% | 3.2% |
| 10 | -0.59 | -0.04 | -0.67% | 0.37% | 2.9% |
| 20 | -0.58 | -0.07 | -0.67% | 0.33% | 2.7% |
| 40 | -0.57 | -0.09 | -0.66% | 0.30% | 2.4% |
| 60 | -0.58 | -0.11 | -0.67% | 0.29% | 2.3% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.07 | 0.07 | 0.06 | 0.06 | 0.07 | 0.07 | 0.06 | 0.06 | 0.06 | 0.06 | 0.06 | 0.06 | 0.06 | 0.06 | 0.06 | 0.07 | 0.08 | 0.08 | 0.09 | 0.08 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=40).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.10 | -0.54 | -1.47 | -0.54 | -1.47 | -0.60 | -1.21 |
| 2013 | 0.29 | 0.97 | 0.01 | 0.97 | 0.01 | -0.57 | -1.13 |
| 2014 | -0.18 | -0.68 | -1.59 | -0.68 | -1.59 | -1.30 | -1.87 |
| 2015 | 0.20 | -0.64 | -1.39 | -0.64 | -1.39 | -0.83 | -1.33 |
| 2016 | -0.13 | -1.21 | -2.00 | -1.21 | -2.00 | 0.04 | -0.45 |
| 2017 | 0.09 | 0.28 | -0.56 | 0.28 | -0.56 | 0.04 | -0.52 |
| 2018 | -0.02 | 1.15 | 0.34 | 1.15 | 0.34 | 0.86 | 0.34 |
| 2019 | 0.15 | 0.75 | 0.10 | 0.75 | 0.10 | 0.64 | 0.21 |
| 2020 | 0.08 | -0.24 | -0.77 | -0.24 | -0.77 | -0.05 | -0.44 |
| 2021 | 0.12 | 0.13 | -0.50 | 0.13 | -0.50 | 0.29 | -0.13 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe -0.01

- Top 1% of name-days: -4216% of the gross P&L (14% of the absolute contributions); top 10 names: 578%.
- Returns clipped at ±30%: gross Sharpe 0.08 (return a year 0.09% against -0.02%).
- Against the market: long side 0.20% a year (Sharpe 0.24), short side -0.22% (Sharpe -0.25; positive = its names lagged the market); long share -1708%. Raw: long 8.08%, short -8.10%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 2113% | -0.35% | -0.56 | 0.25 |
| mid | -1851% | 0.31% | 0.43 | 0.32 |
| high | -161% | 0.03% | 0.03 | 0.43 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | -0.068% | 404.6% | 2285 |
| ICPT@2012-10-11 | ICPT | -0.035% | 208.8% | 2014 |
| VRTX@2004-01-02 | VRTX | 0.034% | -205.0% | 2517 |
| NFLX@2004-01-02 | NFLX | 0.034% | -202.6% | 2517 |
| FIVN@2014-04-04 | FIVN | -0.033% | 197.5% | 1300 |
| SAVE@2011-05-26 | SAVE | 0.033% | -196.8% | 2412 |
| USCR@2011-02-01 |  | 0.032% | -191.2% | 1490 |
| TTD@2016-09-21 | TTD | -0.032% | 189.8% | 1070 |
| WPXw@2011-12-12 |  | -0.031% | 187.6% | 1969 |
| STX@2004-01-02 | STX | -0.031% | 185.7% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00104 | 281.1% | -0.2913% | 174.8% |  |
| 2021-01-27 | GME@2004-01-02 | GME | -0.00186 | 134.8% | -0.2514% | 150.9% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | 0.00133 | 170.8% | 0.2266% | -135.9% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | -0.00141 | 146.0% | -0.2064% | 123.8% |  |
| 2021-02-24 | GME@2004-01-02 | GME | -0.00192 | 103.9% | -0.1997% | 119.8% |  |
| 2021-01-26 | GME@2004-01-02 | GME | -0.00187 | 92.7% | -0.1732% | 103.9% |  |
| 2019-02-25 | ONCE@2015-01-30 | ONCE | -0.00133 | 120.1% | -0.1596% | 95.7% |  |
| 2020-03-19 | GES@2004-01-02 | GES | 0.00121 | 124.5% | 0.1508% | -90.5% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00086 | 171.6% | 0.1471% | -88.2% |  |
| 2015-05-06 | GEVA@2011-11-04 | GEVA | -0.00114 | 112.2% | -0.1278% | 76.7% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.10 | 0.14 | -0.05 |

## Trials

Trials in this window, every evaluation counted: **88,524**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
