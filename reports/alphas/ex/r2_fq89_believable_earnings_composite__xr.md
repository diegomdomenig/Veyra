# r2_fq89_believable_earnings_composite__xr

The composite with each component ranked across the ex-financial universe (xrank) instead of within industry (variant d).

Family FU-Q, catalogue idea FQ89; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.37** |
| Sharpe, gross, unsmoothed | 0.37 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.49 / 0.49 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.47 / 0.47 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -48% / 12% / 26% |
| rank IC (1 session ahead), mean | 0.0043 |
| IC information ratio, annualised | 1.49 |
| IC t-stat (Newey-West, 10 lags) | 4.23 |
| years with positive IC | 90% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0043 / 4.23 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.04 |
| best-net smoothing half-life (sessions) | 0 |
| Sharpe, gross, best-net half-life | 0.37 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.04 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.04 |
| Sharpe, net, traded one session later | -0.01 |
| Sharpe, net of the cost model ($100M) | -0.30 |
| annual return, net of 5 bps | 0.09% |
| daily turnover | 3.0% |
| cost-model cost a year | 1.06% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.55% / 0.14% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 77% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.66.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.37 | 0.04 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.37 | 0.04 |
| residual Sharpe after momentum and reversal | 0.49 | 0.25 |
| Sharpe, gross, returns clipped at ±30% | 0.47 | 0.16 |
| rank IC x 100 | 0.43 | 0.78 |
| IC t-stat | 4.23 | 4.19 |
| P&L t-stat, gross, unsmoothed | 1.04 | 0.11 |
| Sharpe, gross, best-net half-life | 0.37 | 0.04 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.04 | -0.11 |
| best-net half-life | 0 | 0 |
| style R² | 0.48 | 0.81 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.37 | **0.49** | -0.09 | -0.02 | 0.04 |
| unsmoothed (h0) | 0.37 | 0.49 | -0.09 | -0.02 | 0.04 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.01 | -0.06 | -0.48 | 0.01 | 0.07 | -0.31 | -0.21 | 0.05 | -0.22 | 0.18 | 0.28 | 0.16 | 0.55 | 0.23 | -0.26 | 0.48 | -0.18 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.04 | 0.37 | 0.09% | 0.38% | 3.0% |
| 2 | 0.02 | 0.31 | 0.03% | 0.31% | 2.5% |
| 5 | -0.01 | 0.27 | -0.01% | 0.29% | 2.3% |
| 10 | -0.03 | 0.24 | -0.06% | 0.28% | 2.2% |
| 20 | -0.05 | 0.22 | -0.10% | 0.27% | 2.1% |
| 40 | -0.02 | 0.26 | -0.04% | 0.26% | 2.1% |
| 60 | -0.00 | 0.29 | -0.00% | 0.26% | 2.1% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.43 | 0.42 | 0.41 | 0.41 | 0.40 | 0.40 | 0.40 | 0.40 | 0.39 | 0.38 | 0.38 | 0.37 | 0.37 | 0.37 | 0.37 | 0.37 | 0.37 | 0.37 | 0.36 | 0.35 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=0).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.47 | -0.18 | -0.66 | -0.18 | -0.66 | -0.18 | -0.66 |
| 2013 | 0.33 | -0.56 | -1.06 | -0.56 | -1.06 | -0.56 | -1.06 |
| 2014 | 0.55 | -0.28 | -0.71 | -0.28 | -0.71 | -0.28 | -0.71 |
| 2015 | 0.54 | 1.03 | 0.67 | 1.03 | 0.67 | 1.03 | 0.67 |
| 2016 | 0.56 | 1.84 | 1.48 | 1.84 | 1.48 | 1.84 | 1.48 |
| 2017 | 0.34 | -0.46 | -0.83 | -0.46 | -0.83 | -0.46 | -0.83 |
| 2018 | 0.60 | 1.28 | 0.91 | 1.28 | 0.91 | 1.28 | 0.91 |
| 2019 | 0.18 | 0.02 | -0.39 | 0.02 | -0.39 | 0.02 | -0.39 |
| 2020 | -0.49 | -1.54 | -1.78 | -1.54 | -1.78 | -1.54 | -1.78 |
| 2021 | 1.27 | 2.46 | 2.23 | 2.46 | 2.23 | 2.46 | 2.23 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.37

- Top 1% of name-days: -48% of the gross P&L (12% of the absolute contributions); top 10 names: 26%.
- Returns clipped at ±30%: gross Sharpe 0.47 (return a year 0.89% against 0.72%).
- Against the market: long side 0.55% a year (Sharpe 0.49), short side 0.14% (Sharpe 0.09; positive = its names lagged the market); long share 79%. Raw: long 8.42%, short -7.70%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 132% | 0.95% | 0.98 | 0.33 |
| mid | 6% | 0.05% | 0.05 | 0.33 |
| high | -38% | -0.28% | -0.33 | 0.34 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| TSLA@2010-06-29 | TSLA | -0.061% | -8.5% | 2478 |
| STRP@2013-08-01 |  | 0.054% | 7.6% | 565 |
| CD@2004-01-02 | CAR | 0.054% | 7.5% | 2517 |
| UBNT@2011-10-14 | UI | 0.053% | 7.4% | 2307 |
| CVNA@2017-04-28 | CVNA | -0.051% | -7.1% | 903 |
| AXSM@2015-11-19 | AXSM | 0.049% | 6.9% | 695 |
| MED@2004-01-02 | MED | 0.046% | 6.4% | 2465 |
| USNA@2004-01-02 | USNA | 0.046% | 6.4% | 2466 |
| ALNY@2004-05-28 | ALNY | -0.044% | -6.1% | 2517 |
| MANH@2004-01-02 | MANH | 0.043% | 6.0% | 2480 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2017-04-10 | STRP@2013-08-01 | STRP | 0.00139 | 151.2% | 0.2102% | 2.9% |  |
| 2019-12-16 | AXSM@2015-11-19 | AXSM | 0.00252 | 70.5% | 0.1777% | 2.5% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | 0.00121 | 146.0% | 0.1771% | 2.5% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00102 | 171.6% | -0.1754% | -2.4% |  |
| 2016-06-14 | DPII@2004-01-02 | INFI | 0.00236 | -69.2% | -0.1635% | -2.3% |  |
| 2021-11-02 | CD@2004-01-02 | CAR | 0.00130 | 108.3% | 0.1411% | 2.0% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00072 | 193.5% | -0.1386% | -1.9% |  |
| 2016-11-30 | CRC@2014-12-01 | CRC | 0.00296 | 44.4% | 0.1313% | 1.8% |  |
| 2021-12-22 | ALLK@2018-07-19 | ALLK | -0.00132 | -89.9% | 0.1186% | 1.7% | yes |
| 2015-01-12 | TKMR@2010-11-15 | TKMR | 0.00207 | 57.2% | 0.1183% | 1.6% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.64 | 0.40 | 0.26 |

## Trials

Trials in this window, every evaluation counted: **89,147**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
