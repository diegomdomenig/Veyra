# r2_ps34_cvwap_run__zt

Main with the z transform (sized by the value of P, not its rank).

Family PS, catalogue idea PS34; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=2)** | **1.25** |
| Sharpe, gross, unsmoothed | 1.22 |
| Sharpe, gross, after momentum and reversal (h=2 / h0) | 1.05 / 0.98 |
| Sharpe, gross, returns clipped at ±30% (h=2 / h0) | 1.29 / 1.28 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 58% / 14% / -3% |
| rank IC (1 session ahead), mean | 0.0006 |
| IC information ratio, annualised | 0.21 |
| IC t-stat (Newey-West, 10 lags) | 0.56 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0006 / 0.56 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.86 |
| best-net smoothing half-life (sessions) | 10 |
| Sharpe, gross, best-net half-life | 0.96 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.02 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.56 |
| Sharpe, net, traded one session later | -0.19 |
| Sharpe, net of the cost model ($100M) | -1.28 |
| annual return, net of 5 bps | 0.05% |
| daily turnover | 16.1% |
| cost-model cost a year | 5.18% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.49% / 0.85% |
| beta to the equal-weighted market | 0.03 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.90.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.25 | 1.04 |
| best-gross half-life | 2 | 2 |
| Sharpe, gross, unsmoothed | 1.22 | 0.94 |
| residual Sharpe after momentum and reversal | 1.05 | 0.85 |
| Sharpe, gross, returns clipped at ±30% | 1.29 | 1.07 |
| rank IC x 100 | 0.06 | 0.14 |
| IC t-stat | 0.56 | 0.90 |
| P&L t-stat, gross, unsmoothed | 2.86 | 2.40 |
| Sharpe, gross, best-net half-life | 0.96 | 0.76 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.02 | 0.11 |
| best-net half-life | 10 | 10 |
| style R² | 0.48 | 0.53 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=2) | 1.25 | **1.05** | -0.02 | 0.52 | 0.61 |
| unsmoothed (h0) | 1.22 | 0.98 | -0.02 | 0.55 | 0.57 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.28 | 0.28 | 0.04 | -0.10 | 0.05 | 0.29 | -0.21 | -0.58 | -0.09 | -0.20 | 0.12 | 0.24 | 0.18 | 0.17 | -0.02 | 0.48 | -0.92 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -2.08 | 1.22 | -5.68% | 8.76% | 69.5% |
| 2 | -0.56 | 1.25 | -1.41% | 4.29% | 34.0% |
| 5 | -0.12 | 1.15 | -0.30% | 2.84% | 22.5% |
| 10 | 0.02 | 0.96 | 0.05% | 2.03% | 16.1% |
| 20 | -0.02 | 0.66 | -0.04% | 1.45% | 11.5% |
| 40 | -0.12 | 0.37 | -0.31% | 1.06% | 8.4% |
| 60 | -0.17 | 0.25 | -0.46% | 0.89% | 7.1% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.06 | 0.12 | 0.08 | -0.03 | 0.01 | 0.01 | -0.10 | 0.00 | -0.01 | 0.08 | 0.20 | 0.12 | 0.08 | 0.05 | 0.05 | -0.04 | -0.12 | -0.12 | -0.21 | -0.23 |

## By year

Sharpe gross / net at the best-gross half-life (h=2), unsmoothed (h0) and at the best-net half-life (h=10).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.21 | 1.04 | -1.99 | 1.90 | -3.73 | 1.61 | 0.13 |
| 2013 | 0.24 | 1.64 | -2.10 | 2.45 | -4.57 | 0.49 | -1.31 |
| 2014 | -0.19 | 0.93 | -1.40 | -0.30 | -4.77 | 0.43 | -0.79 |
| 2015 | 0.41 | 1.65 | -0.54 | 2.22 | -2.15 | 0.29 | -0.73 |
| 2016 | -0.32 | 0.40 | -2.06 | 0.72 | -3.55 | 0.31 | -0.98 |
| 2017 | 0.26 | 1.05 | -1.62 | 1.15 | -4.15 | 0.65 | -0.60 |
| 2018 | -0.00 | 0.26 | -2.72 | 0.87 | -4.61 | -0.22 | -1.51 |
| 2019 | -0.49 | 0.70 | -1.81 | -0.66 | -5.73 | 1.88 | 0.74 |
| 2020 | 0.62 | 2.18 | 1.33 | 2.65 | 1.15 | 1.49 | 1.01 |
| 2021 | -0.12 | 2.14 | 0.58 | 1.03 | -1.80 | 2.19 | 1.34 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=2), gross Sharpe 1.25

- Top 1% of name-days: 58% of the gross P&L (14% of the absolute contributions); top 10 names: -3%.
- Returns clipped at ±30%: gross Sharpe 1.29 (return a year 3.12% against 3.13%).
- Against the market: long side 1.91% a year (Sharpe 1.27), short side 1.22% (Sharpe 1.00; positive = its names lagged the market); long share 61%. Raw: long 9.79%, short -6.65%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 29% | 0.92% | 0.75 | 0.35 |
| mid | 42% | 1.33% | 1.14 | 0.33 |
| high | 28% | 0.88% | 0.78 | 0.32 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| AVII@2004-01-02 | SRPT | -0.050% | -1.6% | 2328 |
| CZR@2012-02-08 |  | -0.041% | -1.3% | 1823 |
| WRLD@2004-01-02 | WRLD | 0.038% | 1.2% | 2517 |
| AXSM@2015-11-19 | AXSM | -0.038% | -1.2% | 695 |
| AIMT@2015-08-06 |  | 0.037% | 1.2% | 936 |
| ONCE@2015-01-30 |  | -0.036% | -1.1% | 982 |
| PBYI@2012-10-19 | PBYI | -0.034% | -1.1% | 1951 |
| SIG@2004-11-16 | SIG | 0.032% | 1.0% | 2517 |
| PCR@2004-01-02 | TPC | 0.031% | 1.0% | 2517 |
| ALNY@2004-05-28 | ALNY | -0.030% | -1.0% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00208 | 171.6% | 0.3575% | 1.1% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | -0.00116 | 199.7% | -0.2309% | -0.7% |  |
| 2019-02-25 | ONCE@2015-01-30 | ONCE | -0.00182 | 120.1% | -0.2188% | -0.7% |  |
| 2016-12-20 | FRED@2004-01-02 | FRED | -0.00224 | 81.1% | -0.1819% | -0.6% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | -0.00187 | 95.2% | -0.1785% | -0.6% |  |
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00062 | 281.1% | -0.1732% | -0.6% |  |
| 2013-02-25 | AFFY@2006-12-15 | AFFY | -0.00198 | -85.4% | 0.1690% | 0.5% | yes |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | 0.00097 | 170.8% | 0.1650% | 0.5% |  |
| 2021-07-26 | DNJR@2018-03-20 | BTBT | 0.00148 | 109.7% | 0.1622% | 0.5% |  |
| 2019-10-10 | RARX@2016-10-26 | RARX | 0.00159 | 101.1% | 0.1611% | 0.5% |  |

### Book at the unsmoothed (h=0), gross Sharpe 1.22

- Top 1% of name-days: 64% of the gross P&L (14% of the absolute contributions); top 10 names: -1%.
- Returns clipped at ±30%: gross Sharpe 1.28 (return a year 3.32% against 3.34%).
- Against the market: long side 1.91% a year (Sharpe 1.17), short side 1.43% (Sharpe 1.06; positive = its names lagged the market); long share 57%. Raw: long 9.79%, short -6.46%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 32% | 1.06% | 0.83 | 0.35 |
| mid | 45% | 1.49% | 1.17 | 0.34 |
| high | 23% | 0.78% | 0.67 | 0.32 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| AVII@2004-01-02 | SRPT | -0.042% | -1.3% | 2327 |
| CZR@2012-02-08 |  | -0.040% | -1.2% | 1819 |
| GME@2004-01-02 | GME | -0.040% | -1.2% | 2285 |
| PCR@2004-01-02 | TPC | 0.036% | 1.1% | 2517 |
| WATT@2014-03-28 | WATT | 0.032% | 1.0% | 669 |
| LL@2007-11-09 | LL | -0.032% | -1.0% | 2075 |
| INSM@2004-01-02 | INSM | 0.032% | 0.9% | 2054 |
| ICPT@2012-10-11 | ICPT | -0.032% | -0.9% | 2013 |
| CCXI@2012-02-08 | CCXI | 0.029% | 0.9% | 482 |
| LAZ@2005-05-05 | LAZ | 0.029% | 0.9% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00151 | 281.1% | -0.4246% | -1.3% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00155 | 171.6% | 0.2653% | 0.8% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | -0.00185 | 130.4% | -0.2418% | -0.7% |  |
| 2021-01-26 | GME@2004-01-02 | GME | -0.00227 | 92.7% | -0.2102% | -0.6% |  |
| 2021-01-29 | GME@2004-01-02 | GME | -0.00288 | 67.9% | -0.1958% | -0.6% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | -0.00095 | 199.7% | -0.1895% | -0.6% |  |
| 2019-02-25 | ONCE@2015-01-30 | ONCE | -0.00147 | 120.1% | -0.1767% | -0.5% |  |
| 2015-01-20 | FXCM@2010-12-02 | FXCM | 0.00193 | -87.3% | -0.1685% | -0.5% | yes |
| 2020-04-06 | IMMU@2004-01-02 | IMMU | -0.00166 | 99.8% | -0.1659% | -0.5% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00070 | 230.9% | 0.1625% | 0.5% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.16 | 0.21 | 0.11 |

## Trials

Trials in this window, every evaluation counted: **81,048**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
