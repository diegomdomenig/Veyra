# r2_ps3_rev_open_to_open__gap_small

Minus z_on(t) where |z_on(t)| < 2, neutral elsewhere: small gaps without news (catalogue variant).

Family PS, catalogue idea PS3; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.52** |
| Sharpe, gross, unsmoothed | 0.52 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.50 / 0.50 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.59 / 0.59 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -59% / 12% / -9% |
| rank IC (1 session ahead), mean | 0.0039 |
| IC information ratio, annualised | 1.25 |
| IC t-stat (Newey-West, 10 lags) | 4.08 |
| years with positive IC | 90% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0040 / 4.08 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.68 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | -0.21 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.86 |
| Sharpe, net of 5 bps/side, best-gross half-life | -7.99 |
| Sharpe, net, traded one session later | -0.87 |
| Sharpe, net of the cost model ($100M) | -1.91 |
| annual return, net of 5 bps | -2.45% |
| daily turnover | 12.8% |
| cost-model cost a year | 4.58% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -0.57% / 0.00% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.82.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.52 | 0.19 |
| best-gross half-life | 0 | 2 |
| Sharpe, gross, unsmoothed | 0.52 | 0.14 |
| residual Sharpe after momentum and reversal | 0.50 | -0.00 |
| Sharpe, gross, returns clipped at ±30% | 0.59 | 0.24 |
| rank IC x 100 | 0.39 | 0.45 |
| IC t-stat | 4.08 | 3.00 |
| P&L t-stat, gross, unsmoothed | 1.68 | 0.52 |
| Sharpe, gross, best-net half-life | -0.21 | -0.20 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.86 | -0.68 |
| best-net half-life | 60 | 60 |
| style R² | 0.56 | 0.59 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.52 | **0.50** | -0.02 | 0.02 | 0.00 |
| unsmoothed (h0) | 0.52 | 0.50 | -0.02 | 0.02 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.07 | 0.15 | -0.14 | -0.02 | 0.05 | -0.05 | -0.69 | -0.12 | -0.38 | -0.18 | 0.25 | 0.31 | 0.26 | 0.16 | -0.31 | 0.56 | -1.00 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -7.99 | 0.52 | -16.17% | 16.97% | 134.7% |
| 2 | -4.42 | 0.25 | -9.12% | 9.40% | 74.6% |
| 5 | -2.93 | 0.01 | -6.31% | 6.08% | 48.3% |
| 10 | -2.01 | -0.07 | -4.63% | 4.21% | 33.4% |
| 20 | -1.38 | -0.14 | -3.47% | 2.87% | 22.8% |
| 40 | -1.00 | -0.19 | -2.73% | 1.97% | 15.7% |
| 60 | -0.86 | -0.21 | -2.45% | 1.62% | 12.8% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.39 | 0.07 | -0.02 | 0.05 | -0.16 | -0.08 | -0.16 | -0.05 | -0.07 | -0.02 | -0.08 | -0.09 | 0.13 | 0.06 | -0.27 | -0.09 | -0.20 | 0.04 | -0.00 | 0.13 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.07 | -0.72 | -15.27 | -0.72 | -15.27 | 0.48 | -0.64 |
| 2013 | 0.32 | 0.19 | -16.03 | 0.19 | -16.03 | -0.11 | -1.32 |
| 2014 | 0.74 | 0.49 | -11.90 | 0.49 | -11.90 | 0.30 | -0.68 |
| 2015 | 0.73 | 0.91 | -8.56 | 0.91 | -8.56 | -1.04 | -1.58 |
| 2016 | 0.66 | 1.69 | -7.12 | 1.69 | -7.12 | 1.17 | 0.35 |
| 2017 | 0.56 | 1.01 | -10.54 | 1.01 | -10.54 | 0.07 | -0.93 |
| 2018 | 0.12 | 0.28 | -11.44 | 0.28 | -11.44 | 1.89 | 0.70 |
| 2019 | 0.13 | 0.21 | -10.53 | 0.21 | -10.53 | 0.90 | -0.17 |
| 2020 | 0.67 | 0.62 | -3.84 | 0.62 | -3.84 | -1.28 | -1.62 |
| 2021 | 0.06 | 0.32 | -6.33 | 0.32 | -6.33 | -1.10 | -1.68 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.52

- Top 1% of name-days: -59% of the gross P&L (12% of the absolute contributions); top 10 names: -9%.
- Returns clipped at ±30%: gross Sharpe 0.59 (return a year 1.18% against 1.05%).
- Against the market: long side 0.34% a year (Sharpe 0.31), short side 0.71% (Sharpe 0.67; positive = its names lagged the market); long share 33%. Raw: long 8.20%, short -7.15%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 18% | 0.19% | 0.19 | 0.34 |
| mid | 40% | 0.42% | 0.40 | 0.33 |
| high | 42% | 0.44% | 0.42 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ACAD@2004-05-27 | ACAD | -0.052% | -4.9% | 2145 |
| ESPR@2004-01-02 | ESPR | -0.040% | -3.8% | 1673 |
| WPXw@2011-12-12 |  | -0.036% | -3.4% | 1865 |
| DLPH@2011-11-17 |  | -0.035% | -3.3% | 1866 |
| NVAX@2004-01-02 | NVAX | 0.034% | 3.2% | 933 |
| SSYS@2004-01-02 | SSYS | 0.033% | 3.2% | 2400 |
| EDIT@2016-02-03 | EDIT | -0.030% | -2.9% | 1159 |
| PCG@2004-01-02 | PCG | -0.030% | -2.8% | 2395 |
| AG@2010-12-15 | AG | 0.029% | 2.8% | 2124 |
| INSP@2004-01-02 | BCOR | 0.028% | 2.6% | 2422 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00115 | 193.5% | -0.2234% | -2.1% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | -0.00151 | 146.0% | -0.2211% | -2.1% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | -0.00116 | 170.8% | -0.1978% | -1.9% |  |
| 2021-06-02 | KOSS@2004-01-02 | KOSS | -0.00249 | 68.6% | -0.1708% | -1.6% |  |
| 2020-01-28 | DLPH@2011-11-17 | DLPH | -0.00281 | 59.8% | -0.1680% | -1.6% |  |
| 2021-02-24 | GME@2004-01-02 | GME | -0.00130 | 103.9% | -0.1356% | -1.3% |  |
| 2014-01-09 | ICPT@2004-01-02 | ICPT | -0.00047 | 281.1% | -0.1309% | -1.2% |  |
| 2014-10-06 | SOLR@2008-07-24 | GTAT | 0.00137 | -92.8% | -0.1272% | -1.2% | yes |
| 2020-03-09 | SM@2004-01-02 | SM | -0.00207 | -61.3% | 0.1266% | 1.2% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | 0.00075 | 168.1% | 0.1261% | 1.2% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.24 | 0.32 | 0.56 |

## Trials

Trials in this window, every evaluation counted: **912**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
