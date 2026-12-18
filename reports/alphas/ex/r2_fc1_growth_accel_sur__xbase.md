# r2_fc1_growth_accel_sur__xbase

The main score minus its cross-sectional fit on last quarter's growth G4(rev)[1] (acceleration is partly the base effect: high growth a quarter ago predicts deceleration).

Family FU-C, catalogue idea FC1; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.65** |
| Sharpe, gross, unsmoothed | 0.65 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.57 / 0.57 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.66 / 0.66 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -47% / 11% / -0% |
| rank IC (1 session ahead), mean | 0.0044 |
| IC information ratio, annualised | 1.81 |
| IC t-stat (Newey-West, 10 lags) | 5.32 |
| years with positive IC | 100% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0044 / 5.32 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.91 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.50 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.22 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.13 |
| Sharpe, net, traded one session later | 0.23 |
| Sharpe, net of the cost model ($100M) | -0.05 |
| annual return, net of 5 bps | 0.49% |
| daily turnover | 3.0% |
| cost-model cost a year | 0.98% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.09% / 0.01% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 73% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.95.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.65 | 0.40 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.65 | 0.40 |
| residual Sharpe after momentum and reversal | 0.57 | 0.42 |
| Sharpe, gross, returns clipped at ±30% | 0.66 | 0.41 |
| rank IC x 100 | 0.44 | 0.44 |
| IC t-stat | 5.32 | 4.78 |
| P&L t-stat, gross, unsmoothed | 1.91 | 1.17 |
| Sharpe, gross, best-net half-life | 0.50 | 0.25 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.22 | 0.02 |
| best-net half-life | 60 | 60 |
| style R² | 0.60 | 0.58 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.65 | **0.57** | 0.21 | -0.02 | 0.39 |
| unsmoothed (h0) | 0.65 | 0.57 | 0.21 | -0.02 | 0.39 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.02 | -0.14 | 0.14 | -0.00 | -0.01 | 0.02 | 0.67 | -0.05 | 0.26 | 0.14 | -0.29 | -0.29 | -0.23 | -0.17 | 0.48 | 0.60 | -0.08 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.13 | 0.65 | -0.20% | 0.97% | 7.7% |
| 2 | -0.15 | 0.41 | -0.25% | 0.68% | 5.4% |
| 5 | -0.14 | 0.32 | -0.25% | 0.57% | 4.5% |
| 10 | -0.02 | 0.38 | -0.03% | 0.48% | 3.8% |
| 20 | 0.11 | 0.46 | 0.21% | 0.43% | 3.5% |
| 40 | 0.22 | 0.53 | 0.47% | 0.40% | 3.1% |
| 60 | 0.22 | 0.50 | 0.49% | 0.38% | 3.0% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.44 | 0.42 | 0.42 | 0.41 | 0.39 | 0.42 | 0.40 | 0.40 | 0.39 | 0.39 | 0.40 | 0.39 | 0.40 | 0.38 | 0.39 | 0.39 | 0.38 | 0.40 | 0.41 | 0.39 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.03 | 0.40 | -0.55 | 0.40 | -0.55 | 1.80 | 1.39 |
| 2013 | 0.56 | 1.05 | -0.16 | 1.05 | -0.16 | 1.18 | 0.70 |
| 2014 | 0.32 | 1.09 | -0.08 | 1.09 | -0.08 | 1.67 | 1.21 |
| 2015 | 0.62 | 1.38 | 0.63 | 1.38 | 0.63 | 0.91 | 0.64 |
| 2016 | 0.35 | -0.60 | -1.60 | -0.60 | -1.60 | -1.39 | -1.69 |
| 2017 | 0.56 | 1.72 | 0.64 | 1.72 | 0.64 | 1.46 | 1.10 |
| 2018 | 0.71 | 1.67 | 0.68 | 1.67 | 0.68 | -0.25 | -0.65 |
| 2019 | 0.25 | 0.52 | -0.31 | 0.52 | -0.31 | -0.43 | -0.73 |
| 2020 | 0.24 | -0.29 | -0.73 | -0.29 | -0.73 | 0.02 | -0.15 |
| 2021 | 0.78 | 1.34 | 0.61 | 1.34 | 0.61 | 1.73 | 1.47 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.65

- Top 1% of name-days: -47% of the gross P&L (11% of the absolute contributions); top 10 names: -0%.
- Returns clipped at ±30%: gross Sharpe 0.66 (return a year 1.01% against 1.02%).
- Against the market: long side 1.04% a year (Sharpe 0.93), short side -0.03% (Sharpe -0.03; positive = its names lagged the market); long share 102%. Raw: long 8.91%, short -7.89%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 34% | 0.34% | 0.48 | 0.30 |
| mid | 56% | 0.56% | 0.74 | 0.33 |
| high | 11% | 0.11% | 0.13 | 0.36 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| AIR@2004-01-02 | AIR | -0.035% | -3.5% | 2280 |
| TSLA@2010-06-29 | TSLA | 0.034% | 3.3% | 2233 |
| BBBY@2004-01-02 | BBBY | -0.033% | -3.2% | 2327 |
| RUBI@2014-04-02 | MGNI | 0.031% | 3.1% | 842 |
| SIG@2004-11-16 | SIG | 0.031% | 3.1% | 2267 |
| ERI@2014-09-22 | CZR | 0.031% | 3.0% | 1077 |
| GME@2004-01-02 | GME | -0.030% | -3.0% | 2017 |
| UNFI@2004-01-02 | UNFI | -0.030% | -3.0% | 2299 |
| BE@2018-07-25 | BE | -0.030% | -2.9% | 486 |
| FLGT@2016-09-29 | FLGT | 0.030% | 2.9% | 402 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.00206 | 130.4% | 0.2682% | 2.6% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | 0.00110 | 170.8% | 0.1872% | 1.8% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | 0.00117 | 151.2% | 0.1774% | 1.8% |  |
| 2019-02-25 | ONCE@2015-01-30 | ONCE | 0.00146 | 120.1% | 0.1748% | 1.7% |  |
| 2020-09-14 | IMMU@2004-01-02 | IMMU | 0.00178 | 98.0% | 0.1741% | 1.7% |  |
| 2021-01-27 | GME@2004-01-02 | GME | -0.00127 | 134.8% | -0.1712% | -1.7% |  |
| 2016-08-08 | MFRM@2011-11-18 | MFRM | 0.00131 | 114.4% | 0.1501% | 1.5% |  |
| 2016-01-29 | GGC@2004-01-02 | AXLL | -0.00177 | 83.0% | -0.1468% | -1.4% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | -0.00087 | 168.1% | -0.1455% | -1.4% |  |
| 2021-02-24 | GME@2004-01-02 | GME | -0.00121 | 103.9% | -0.1257% | -1.2% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.36 | 0.48 | 0.50 |

## Trials

Trials in this window, every evaluation counted: **11,412**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
