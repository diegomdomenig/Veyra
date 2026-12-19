# r2_pa37_small_vs_large_twin__r2hi

PA37 on the half of the tier-S stocks with the highest in-window R^2 against their large-cap replica.

Family PX-A, catalogue idea PA37; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.84** |
| Sharpe, gross, unsmoothed | 0.84 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.36 / 0.36 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.90 / 0.90 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 85% / 12% / 3% |
| rank IC (1 session ahead), mean | -0.0005 |
| IC information ratio, annualised | -0.12 |
| IC t-stat (Newey-West, 10 lags) | -0.34 |
| years with positive IC | 40% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | -0.0005 / -0.34 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.84 |
| best-net smoothing half-life (sessions) | 40 |
| Sharpe, gross, best-net half-life | 0.45 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.13 |
| Sharpe, net of 5 bps/side, best-gross half-life | -1.78 |
| Sharpe, net, traded one session later | -0.27 |
| Sharpe, net of the cost model ($100M) | -1.81 |
| annual return, net of 5 bps | -0.37% |
| daily turnover | 11.0% |
| cost-model cost a year | 6.11% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.42% / -0.17% |
| beta to the equal-weighted market | 0.03 |
| universe coverage | 25% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.83.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.84 | 0.87 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.84 | 0.87 |
| residual Sharpe after momentum and reversal | 0.36 | 0.59 |
| Sharpe, gross, returns clipped at ±30% | 0.90 | 0.93 |
| rank IC x 100 | -0.05 | -0.02 |
| IC t-stat | -0.34 | -0.10 |
| P&L t-stat, gross, unsmoothed | 1.84 | 1.93 |
| Sharpe, gross, best-net half-life | 0.45 | 0.52 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.13 | -0.07 |
| best-net half-life | 40 | 20 |
| style R² | 0.41 | 0.52 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.84 | **0.36** | -0.01 | 0.66 | 0.63 |
| unsmoothed (h0) | 0.84 | 0.36 | -0.01 | 0.66 | 0.63 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.25 | 0.27 | -0.05 | -0.06 | 0.04 | 0.17 | -0.47 | -0.31 | -0.13 | -0.25 | 0.19 | 0.27 | 0.17 | 0.21 | -0.11 | 0.41 | -0.60 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.78 | 0.84 | -5.56% | 7.92% | 62.9% |
| 2 | -0.88 | 0.70 | -2.58% | 4.37% | 34.7% |
| 5 | -0.52 | 0.71 | -1.46% | 3.20% | 25.4% |
| 10 | -0.34 | 0.66 | -0.93% | 2.51% | 19.9% |
| 20 | -0.16 | 0.61 | -0.44% | 1.88% | 14.9% |
| 40 | -0.13 | 0.45 | -0.37% | 1.38% | 11.0% |
| 60 | -0.14 | 0.35 | -0.41% | 1.15% | 9.2% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.05 | -0.11 | -0.13 | -0.32 | -0.26 | -0.23 | -0.11 | -0.01 | 0.09 | 0.22 | 0.18 | 0.13 | 0.13 | 0.03 | 0.04 | 0.10 | 0.01 | -0.02 | 0.02 | -0.08 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=40).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.58 | 2.40 | -1.84 | 2.40 | -1.84 | 0.88 | 0.16 |
| 2013 | -0.39 | 0.52 | -4.31 | 0.52 | -4.31 | -0.80 | -1.57 |
| 2014 | -0.31 | -0.83 | -4.61 | -0.83 | -4.61 | -0.71 | -1.41 |
| 2015 | -0.33 | -0.47 | -3.65 | -0.47 | -3.65 | -1.43 | -2.02 |
| 2016 | -0.59 | -0.73 | -4.40 | -0.73 | -4.40 | 1.35 | 0.69 |
| 2017 | 0.19 | 0.02 | -3.95 | 0.02 | -3.95 | 1.34 | 0.49 |
| 2018 | 0.10 | 1.64 | -1.92 | 1.64 | -1.92 | -0.18 | -0.86 |
| 2019 | -0.51 | -1.38 | -5.34 | -1.38 | -5.34 | 1.94 | 1.31 |
| 2020 | 0.86 | 2.93 | 1.74 | 2.93 | 1.74 | 1.09 | 0.76 |
| 2021 | -0.10 | 1.10 | -1.82 | 1.10 | -1.82 | 0.58 | -0.02 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.84

- Top 1% of name-days: 85% of the gross P&L (12% of the absolute contributions); top 10 names: 3%.
- Returns clipped at ±30%: gross Sharpe 0.90 (return a year 2.70% against 2.61%).
- Against the market: long side 2.04% a year (Sharpe 0.65), short side 0.58% (Sharpe 0.18; positive = its names lagged the market); long share 78%. Raw: long 9.92%, short -7.31%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 37% | 0.98% | 0.46 | 0.62 |
| mid | 63% | 1.63% | 0.90 | 0.38 |
| high | 0% | 0.00% | 0.00 | 0.00 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| CWEI@2004-01-02 | CWEI | -0.184% | -7.0% | 915 |
| BZH@2004-01-02 | BZH | 0.105% | 4.0% | 2119 |
| CENX@2004-01-02 | CENX | 0.099% | 3.8% | 1338 |
| SSRI@2004-01-02 | SSRM | -0.094% | -3.6% | 2047 |
| BPFH@2004-01-02 |  | 0.076% | 2.9% | 2373 |
| MTW@2004-01-02 | MTW | 0.072% | 2.7% | 1070 |
| HTI@2004-11-01 | HALO | -0.071% | -2.7% | 1298 |
| MBUU@2014-01-31 | MBUU | 0.070% | 2.7% | 711 |
| MGNX@2013-10-10 | MGNX | 0.069% | 2.7% | 651 |
| TK@2004-01-02 | TK | -0.063% | -2.4% | 1020 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-03-19 | NUS@2004-01-02 | NUS | 0.01369 | 57.4% | 0.7862% | 3.0% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00265 | 230.9% | 0.6119% | 2.3% |  |
| 2017-09-26 | AXON@2015-06-11 | AXON | -0.00531 | -73.9% | 0.3922% | 1.5% |  |
| 2014-09-15 | AVN@2004-01-02 | AVNR | -0.00458 | 85.3% | -0.3907% | -1.5% |  |
| 2014-01-07 | NBIX@2004-01-02 | NBIX | -0.00357 | 89.7% | -0.3203% | -1.2% |  |
| 2020-03-19 | ESGR@2004-01-02 | ESGR | 0.00964 | 31.7% | 0.3060% | 1.2% |  |
| 2015-08-18 | OMER@2009-10-08 | OMER | 0.00423 | 72.0% | 0.3048% | 1.2% |  |
| 2014-12-09 | BLUE@2013-06-19 | BLUE | -0.00414 | 72.4% | -0.2994% | -1.1% |  |
| 2020-04-06 | MXL@2010-03-24 | MXL | -0.00947 | 31.5% | -0.2986% | -1.1% |  |
| 2020-03-18 | ESGR@2004-01-02 | ESGR | 0.00900 | -31.6% | -0.2846% | -1.1% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.10 | -0.00 | nan |

## Trials

Trials in this window, every evaluation counted: **82,126**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
