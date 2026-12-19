# r2_in80_dual_insider_relative__live

IN80: one person, several companies: which one do they favour? Officers and directors (people, same reporting-owner CIK) on the roster of 2 or more universe companies at t; a(o, i) = (discretionary purchases - discretionary sales by the owner at i with K in the last W sessions) / max(STAKEV(o, i), $50,000), clipped to +-1, 0 where the owner did not trade there; rel(o, i) = a(o, i) - the mean of a(o, j) over the owner's other companies, for owners with a trade at one of them in the window, W = 63; score = sum of rel over owners (no position for names without one).

Family IN, catalogue idea IN80; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **-0.28** |
| Sharpe, gross, unsmoothed | -0.28 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | -0.22 / -0.22 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | -0.20 / -0.20 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 9% / 11% / 62% |
| rank IC (1 session ahead), mean | -0.0019 |
| IC information ratio, annualised | -0.69 |
| IC t-stat (Newey-West, 10 lags) | -2.10 |
| years with positive IC | 20% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | -0.0019 / -2.10 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.87 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | -0.41 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.85 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.97 |
| Sharpe, net, traded one session later | -0.87 |
| Sharpe, net of the cost model ($100M) | -1.24 |
| annual return, net of 5 bps | -1.24% |
| daily turnover | 3.0% |
| cost-model cost a year | 0.97% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.30% / -0.91% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 27% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.84.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | -0.28 | -0.01 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | -0.28 | -0.01 |
| residual Sharpe after momentum and reversal | -0.22 | -0.11 |
| Sharpe, gross, returns clipped at ±30% | -0.20 | 0.05 |
| rank IC x 100 | -0.19 | -0.25 |
| IC t-stat | -2.10 | -2.34 |
| P&L t-stat, gross, unsmoothed | -0.87 | -0.02 |
| Sharpe, gross, best-net half-life | -0.41 | -0.11 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.85 | -0.44 |
| best-net half-life | 60 | 60 |
| style R² | 0.26 | 0.52 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | -0.28 | **-0.22** | -0.14 | 0.04 | 0.13 |
| unsmoothed (h0) | -0.28 | -0.22 | -0.14 | 0.04 | 0.13 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.07 | 0.12 | -0.10 | -0.07 | 0.06 | -0.01 | -0.46 | -0.00 | -0.24 | -0.11 | 0.26 | 0.22 | 0.12 | 0.18 | -0.19 | 0.26 | -0.85 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.97 | -0.28 | -1.75% | 1.00% | 8.0% |
| 2 | -0.94 | -0.36 | -1.68% | 0.79% | 6.3% |
| 5 | -0.92 | -0.37 | -1.59% | 0.70% | 5.6% |
| 10 | -0.98 | -0.44 | -1.62% | 0.64% | 5.1% |
| 20 | -0.92 | -0.39 | -1.42% | 0.56% | 4.5% |
| 40 | -0.94 | -0.48 | -1.40% | 0.43% | 3.4% |
| 60 | -0.85 | -0.41 | -1.24% | 0.38% | 3.0% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.19 | -0.23 | -0.25 | -0.23 | -0.23 | -0.22 | -0.24 | -0.24 | -0.25 | -0.23 | -0.22 | -0.21 | -0.19 | -0.18 | -0.18 | -0.16 | -0.18 | -0.18 | -0.18 | -0.19 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.33 | 0.21 | -0.63 | 0.21 | -0.63 | -0.67 | -1.22 |
| 2013 | 0.40 | 1.26 | 0.29 | 1.26 | 0.29 | 0.02 | -0.50 |
| 2014 | -0.40 | -0.87 | -1.75 | -0.87 | -1.75 | -1.45 | -1.99 |
| 2015 | -0.34 | 0.05 | -0.70 | 0.05 | -0.70 | -0.05 | -0.53 |
| 2016 | 0.08 | -0.51 | -1.33 | -0.51 | -1.33 | -0.17 | -0.61 |
| 2017 | -0.04 | 0.98 | 0.17 | 0.98 | 0.17 | -0.90 | -1.42 |
| 2018 | -0.35 | 0.28 | -0.46 | 0.28 | -0.46 | 0.18 | -0.29 |
| 2019 | -0.30 | -0.63 | -1.34 | -0.63 | -1.34 | -0.04 | -0.48 |
| 2020 | -0.43 | -1.05 | -1.50 | -1.05 | -1.50 | -0.66 | -0.96 |
| 2021 | -0.17 | -1.24 | -1.83 | -1.24 | -1.83 | -0.56 | -0.97 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe -0.28

- Top 1% of name-days: 9% of the gross P&L (11% of the absolute contributions); top 10 names: 62%.
- Returns clipped at ±30%: gross Sharpe -0.20 (return a year -0.34% against -0.50%).
- Against the market: long side 0.24% a year (Sharpe 0.17), short side -0.74% (Sharpe -0.49; positive = its names lagged the market); long share -47%. Raw: long 8.12%, short -8.62%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 94% | -0.47% | -0.46 | 0.21 |
| mid | -84% | 0.42% | 0.36 | 0.31 |
| high | 90% | -0.45% | -0.36 | 0.47 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | -0.227% | 45.4% | 822 |
| ICPT@2012-10-11 | ICPT | -0.085% | 16.9% | 490 |
| RNG@2013-09-27 | RNG | -0.068% | 13.6% | 946 |
| OIS@2004-01-02 | OIS | 0.066% | -13.2% | 479 |
| USCR@2011-02-01 | USCR | 0.063% | -12.6% | 703 |
| ROKU@2017-09-28 | ROKU | -0.061% | 12.1% | 378 |
| BAS@2005-12-09 | BAS | 0.060% | -12.1% | 913 |
| ROG@2004-01-02 | ROG | -0.060% | 12.0% | 1033 |
| MED@2004-01-02 | MED | -0.059% | 11.8% | 798 |
| AM@2014-11-05 | AM | 0.058% | -11.6% | 505 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-01-27 | GME@2004-01-02 | GME | -0.00531 | 134.8% | -0.7159% | 14.3% |  |
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00193 | 281.1% | -0.5425% | 10.9% |  |
| 2021-01-26 | GME@2004-01-02 | GME | -0.00527 | 92.7% | -0.4890% | 9.8% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | -0.00311 | 146.0% | -0.4546% | 9.1% |  |
| 2021-02-24 | GME@2004-01-02 | GME | -0.00406 | 103.9% | -0.4217% | 8.4% |  |
| 2015-12-02 | ZFGN@2014-06-19 | ZFGN | -0.00504 | -60.6% | 0.3053% | -6.1% |  |
| 2021-01-22 | GME@2004-01-02 | GME | -0.00572 | 51.1% | -0.2924% | 5.9% |  |
| 2021-12-27 | BBIO@2019-06-27 | BBIO | -0.00404 | -72.0% | 0.2907% | -5.8% |  |
| 2016-11-11 | PTCT@2013-06-20 | PTCT | 0.00320 | 88.3% | 0.2830% | -5.7% |  |
| 2019-01-24 | PCG@2004-01-02 | PCG | -0.00357 | 74.6% | -0.2665% | 5.3% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.48 | 0.11 | -0.30 |

## Trials

Trials in this window, every evaluation counted: **88,657**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
