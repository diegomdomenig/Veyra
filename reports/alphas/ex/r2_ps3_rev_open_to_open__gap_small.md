# r2_ps3_rev_open_to_open__gap_small

Minus z_on(t) where |z_on(t)| < 2, neutral elsewhere: small gaps without news (catalogue variant).

Family PS, catalogue idea PS3; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.52** |
| Sharpe, gross, unsmoothed | 0.52 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.51 / 0.51 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.60 / 0.60 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -60% / 12% / -8% |
| rank IC (1 session ahead), mean | 0.0039 |
| IC information ratio, annualised | 1.27 |
| IC t-stat (Newey-West, 10 lags) | 4.13 |
| years with positive IC | 90% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0040 / 4.14 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.68 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | -0.24 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.90 |
| Sharpe, net of 5 bps/side, best-gross half-life | -8.04 |
| Sharpe, net, traded one session later | -0.89 |
| Sharpe, net of the cost model ($100M) | -1.97 |
| annual return, net of 5 bps | -2.56% |
| daily turnover | 12.9% |
| cost-model cost a year | 4.67% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -0.51% / -0.17% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.81.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.52 | 0.19 |
| best-gross half-life | 0 | 2 |
| Sharpe, gross, unsmoothed | 0.52 | 0.15 |
| residual Sharpe after momentum and reversal | 0.51 | -0.02 |
| Sharpe, gross, returns clipped at ±30% | 0.60 | 0.24 |
| rank IC x 100 | 0.39 | 0.46 |
| IC t-stat | 4.13 | 3.09 |
| P&L t-stat, gross, unsmoothed | 1.68 | 0.56 |
| Sharpe, gross, best-net half-life | -0.24 | -0.21 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.90 | -0.68 |
| best-net half-life | 60 | 60 |
| style R² | 0.55 | 0.59 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.52 | **0.51** | -0.02 | 0.02 | 0.00 |
| unsmoothed (h0) | 0.52 | 0.51 | -0.02 | 0.02 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.08 | 0.15 | -0.13 | -0.03 | 0.04 | -0.03 | -0.67 | -0.12 | -0.35 | -0.19 | 0.31 | 0.33 | 0.25 | 0.25 | -0.28 | 0.55 | -1.10 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -8.04 | 0.52 | -16.18% | 16.98% | 134.7% |
| 2 | -4.48 | 0.21 | -9.23% | 9.41% | 74.7% |
| 5 | -2.99 | -0.05 | -6.45% | 6.10% | 48.4% |
| 10 | -2.07 | -0.13 | -4.77% | 4.23% | 33.5% |
| 20 | -1.43 | -0.19 | -3.61% | 2.89% | 22.9% |
| 40 | -1.05 | -0.23 | -2.87% | 1.99% | 15.8% |
| 60 | -0.90 | -0.24 | -2.56% | 1.63% | 12.9% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.39 | 0.07 | -0.02 | 0.08 | -0.15 | -0.09 | -0.16 | -0.07 | -0.07 | -0.01 | -0.06 | -0.08 | 0.12 | 0.07 | -0.26 | -0.09 | -0.18 | 0.05 | 0.00 | 0.13 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.11 | -0.93 | -15.52 | -0.93 | -15.52 | 0.53 | -0.63 |
| 2013 | 0.34 | 0.23 | -16.00 | 0.23 | -16.00 | -0.20 | -1.48 |
| 2014 | 0.70 | 0.40 | -12.28 | 0.40 | -12.28 | 0.10 | -0.93 |
| 2015 | 0.81 | 1.05 | -8.50 | 1.05 | -8.50 | -1.14 | -1.69 |
| 2016 | 0.64 | 1.66 | -7.23 | 1.66 | -7.23 | 1.22 | 0.41 |
| 2017 | 0.62 | 1.23 | -10.46 | 1.23 | -10.46 | -0.20 | -1.19 |
| 2018 | 0.07 | 0.12 | -11.67 | 0.12 | -11.67 | 1.85 | 0.63 |
| 2019 | 0.15 | 0.45 | -10.21 | 0.45 | -10.21 | 1.15 | 0.05 |
| 2020 | 0.64 | 0.60 | -3.87 | 0.60 | -3.87 | -1.28 | -1.63 |
| 2021 | 0.06 | 0.25 | -6.48 | 0.25 | -6.48 | -1.15 | -1.73 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.52

- Top 1% of name-days: -60% of the gross P&L (12% of the absolute contributions); top 10 names: -8%.
- Returns clipped at ±30%: gross Sharpe 0.60 (return a year 1.19% against 1.05%).
- Against the market: long side 0.33% a year (Sharpe 0.29), short side 0.72% (Sharpe 0.68; positive = its names lagged the market); long share 32%. Raw: long 8.22%, short -7.17%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 16% | 0.17% | 0.17 | 0.34 |
| mid | 46% | 0.49% | 0.45 | 0.33 |
| high | 38% | 0.40% | 0.38 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ACAD@2004-05-27 | ACAD | -0.052% | -4.9% | 2146 |
| ESPR@2013-06-26 | ESPR | -0.040% | -3.8% | 1673 |
| SSYS@2004-01-02 | SSYS | 0.034% | 3.2% | 2399 |
| WPXw@2011-12-12 |  | -0.033% | -3.2% | 1864 |
| NVAX@2004-01-02 | NVAX | 0.033% | 3.1% | 933 |
| EDIT@2016-02-03 | EDIT | -0.030% | -2.9% | 1159 |
| AG@2010-12-15 | AG | 0.029% | 2.7% | 2124 |
| DLPH@2017-12-05 |  | -0.029% | -2.7% | 449 |
| PCG@2004-01-02 | PCG | -0.028% | -2.7% | 2395 |
| BLUE@2013-06-19 | BLUE | 0.028% | 2.6% | 1775 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00116 | 193.5% | -0.2237% | -2.1% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | -0.00150 | 146.0% | -0.2184% | -2.1% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | -0.00121 | 170.8% | -0.2072% | -2.0% |  |
| 2021-06-02 | KOSS@2004-01-02 | KOSS | -0.00248 | 68.6% | -0.1704% | -1.6% |  |
| 2020-01-28 | DLPH@2017-12-05 | DLPH | -0.00280 | 59.8% | -0.1677% | -1.6% |  |
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00049 | 281.1% | -0.1365% | -1.3% |  |
| 2021-02-24 | GME@2004-01-02 | GME | -0.00131 | 103.9% | -0.1362% | -1.3% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | 0.00076 | 168.1% | 0.1281% | 1.2% |  |
| 2020-03-09 | SM@2004-01-02 | SM | -0.00200 | -61.3% | 0.1225% | 1.2% |  |
| 2021-11-29 | KRYS@2017-09-20 | KRYS | 0.00101 | 121.7% | 0.1224% | 1.2% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.23 | 0.34 | 0.55 |

## Trials

Trials in this window, every evaluation counted: **6,848**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
