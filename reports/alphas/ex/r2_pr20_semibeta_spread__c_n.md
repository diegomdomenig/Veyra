# r2_pr20_semibeta_spread__c_n

βN ⟂ β alone on centred returns (252 sessions).

Family PX-R, catalogue idea PR20; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.28** |
| Sharpe, gross, unsmoothed | 0.28 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | -0.21 / -0.21 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.27 / 0.27 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 84% / 13% / 16% |
| rank IC (1 session ahead), mean | -0.0012 |
| IC information ratio, annualised | -0.28 |
| IC t-stat (Newey-West, 10 lags) | -0.88 |
| years with positive IC | 30% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | -0.0012 / -0.88 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.77 |
| best-net smoothing half-life (sessions) | 2 |
| Sharpe, gross, best-net half-life | 0.24 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.02 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.09 |
| Sharpe, net, traded one session later | -0.06 |
| Sharpe, net of the cost model ($100M) | -0.29 |
| annual return, net of 5 bps | -0.05% |
| daily turnover | 4.4% |
| cost-model cost a year | 1.41% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.38% / 0.40% |
| beta to the equal-weighted market | 0.04 |
| universe coverage | 99% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.87.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.28 | 0.21 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.28 | 0.21 |
| residual Sharpe after momentum and reversal | -0.21 | -0.12 |
| Sharpe, gross, returns clipped at ±30% | 0.27 | 0.14 |
| rank IC x 100 | -0.12 | -0.51 |
| IC t-stat | -0.88 | -2.75 |
| P&L t-stat, gross, unsmoothed | 0.77 | 0.58 |
| Sharpe, gross, best-net half-life | 0.24 | 0.17 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.02 | 0.01 |
| best-net half-life | 2 | 2 |
| style R² | 0.62 | 0.80 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.28 | **-0.21** | 0.13 | 0.45 | 0.28 |
| unsmoothed (h0) | 0.28 | -0.21 | 0.13 | 0.45 | 0.28 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.23 | 0.25 | 0.45 | -0.05 | -0.02 | 0.48 | 0.19 | -0.45 | 0.36 | -0.30 | -0.23 | -0.12 | -0.23 | -0.17 | 0.37 | 0.62 | -0.88 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.09 | 0.28 | -0.29% | 0.99% | 7.8% |
| 2 | -0.02 | 0.24 | -0.05% | 0.56% | 4.4% |
| 5 | -0.02 | 0.22 | -0.05% | 0.44% | 3.5% |
| 10 | -0.04 | 0.19 | -0.12% | 0.38% | 3.1% |
| 20 | -0.06 | 0.17 | -0.16% | 0.35% | 2.8% |
| 40 | -0.08 | 0.16 | -0.19% | 0.34% | 2.7% |
| 60 | -0.10 | 0.14 | -0.24% | 0.33% | 2.6% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.12 | -0.13 | -0.14 | -0.15 | -0.16 | -0.17 | -0.18 | -0.20 | -0.19 | -0.19 | -0.19 | -0.20 | -0.21 | -0.21 | -0.22 | -0.23 | -0.24 | -0.26 | -0.25 | -0.25 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=2).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.44 | -0.16 | -0.82 | -0.16 | -0.82 | -0.26 | -0.69 |
| 2013 | -0.16 | 1.52 | 0.50 | 1.52 | 0.50 | 1.51 | 0.86 |
| 2014 | -0.35 | 0.11 | -0.53 | 0.11 | -0.53 | 0.12 | -0.30 |
| 2015 | -0.56 | -0.78 | -1.27 | -0.78 | -1.27 | -0.91 | -1.24 |
| 2016 | -0.47 | -1.22 | -1.57 | -1.22 | -1.57 | -1.20 | -1.44 |
| 2017 | 0.36 | 0.83 | 0.16 | 0.83 | 0.16 | 1.03 | 0.59 |
| 2018 | -0.47 | -0.71 | -1.37 | -0.71 | -1.37 | -0.85 | -1.29 |
| 2019 | 0.35 | 1.04 | 0.46 | 1.04 | 0.46 | 1.24 | 0.85 |
| 2020 | 0.90 | 1.81 | 1.64 | 1.81 | 1.64 | 1.74 | 1.61 |
| 2021 | -0.39 | -0.43 | -0.72 | -0.43 | -0.72 | -0.44 | -0.63 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.28

- Top 1% of name-days: 84% of the gross P&L (13% of the absolute contributions); top 10 names: 16%.
- Returns clipped at ±30%: gross Sharpe 0.27 (return a year 0.87% against 0.94%).
- Against the market: long side 0.46% a year (Sharpe 0.25), short side 0.51% (Sharpe 0.29; positive = its names lagged the market); long share 48%. Raw: long 8.30%, short -7.36%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -57% | -0.54% | -0.39 | 0.36 |
| mid | 70% | 0.67% | 0.50 | 0.33 |
| high | 87% | 0.82% | 0.60 | 0.31 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| TSLA@2010-06-29 | TSLA | 0.064% | 6.8% | 2517 |
| GME@2004-01-02 | GME | -0.063% | -6.6% | 2285 |
| ITCI@2014-01-31 | ITCI | 0.041% | 4.4% | 1595 |
| MED@2004-01-02 | MED | -0.040% | -4.3% | 2517 |
| AMD@2004-01-02 | AMD | 0.038% | 4.1% | 1532 |
| GIII@2004-01-02 | GIII | 0.037% | 3.9% | 2517 |
| SIG@2004-11-16 | SIG | 0.036% | 3.9% | 2517 |
| SHOP@2015-05-21 | SHOP | 0.034% | 3.6% | 1311 |
| CPE@2004-01-02 | CPE | 0.034% | 3.6% | 1426 |
| RCII@2004-01-02 | RCII | -0.033% | -3.5% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-01-27 | GME@2004-01-02 | GME | -0.00173 | 134.8% | -0.2335% | -2.5% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00074 | 295.4% | 0.2173% | 2.3% |  |
| 2020-09-14 | IMMU@2004-01-02 | IMMU | -0.00165 | 98.0% | -0.1612% | -1.7% |  |
| 2021-01-26 | GME@2004-01-02 | GME | -0.00170 | 92.7% | -0.1575% | -1.7% |  |
| 2021-06-02 | KOSS@2004-01-02 | KOSS | -0.00209 | 68.6% | -0.1437% | -1.5% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00080 | 171.6% | 0.1381% | 1.5% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | 0.00076 | 170.8% | 0.1300% | 1.4% |  |
| 2019-02-25 | ONCE@2015-01-30 | ONCE | -0.00101 | 120.1% | -0.1214% | -1.3% |  |
| 2014-09-15 | AVN@2004-01-02 | AVNR | 0.00131 | 85.3% | 0.1115% | 1.2% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00046 | 230.9% | 0.1070% | 1.1% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.53 | -0.04 | 0.14 |

## Trials

Trials in this window, every evaluation counted: **5,826**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
