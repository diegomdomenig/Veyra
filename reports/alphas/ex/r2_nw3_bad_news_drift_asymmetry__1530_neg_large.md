# r2_nw3_bad_news_drift_asymmetry__1530_neg_large

[1530] __1530_neg in the large half (market-cap rank <= 1,000).

Family NW, catalogue idea NW3; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.55** |
| Sharpe, gross, unsmoothed | 0.55 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.71 / 0.71 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.59 / 0.59 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -159% / 33% / 6% |
| rank IC (1 session ahead), mean | 0.0034 |
| IC information ratio, annualised | 0.52 |
| IC t-stat (Newey-West, 10 lags) | 1.65 |
| years with positive IC | 80% |
| share of names scored exactly 0 (sparse above 50%) | 98% |
| event IC (scored names only), mean / t-stat | 0.0052 / 1.49 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.63 |
| best-net smoothing half-life (sessions) | 40 |
| Sharpe, gross, best-net half-life | 0.23 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.20 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.81 |
| Sharpe, net, traded one session later | -0.25 |
| Sharpe, net of the cost model ($100M) | -0.43 |
| annual return, net of 5 bps | -0.33% |
| daily turnover | 3.6% |
| cost-model cost a year | 0.83% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.03% / 0.31% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 86% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.24.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.55 | 0.48 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.55 | 0.48 |
| residual Sharpe after momentum and reversal | 0.71 | 0.62 |
| Sharpe, gross, returns clipped at ±30% | 0.59 | 0.46 |
| rank IC x 100 | 0.34 | -0.28 |
| IC t-stat | 1.65 | -1.92 |
| P&L t-stat, gross, unsmoothed | 1.63 | 1.48 |
| Sharpe, gross, best-net half-life | 0.23 | 0.09 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.20 | -0.14 |
| best-net half-life | 40 | 40 |
| style R² | 0.27 | 0.74 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.55 | **0.71** | 0.04 | -0.13 | 0.05 |
| unsmoothed (h0) | 0.55 | 0.71 | 0.04 | -0.13 | 0.05 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.05 | -0.09 | 0.01 | 0.21 | -0.23 | -0.06 | 0.40 | 0.05 | 0.20 | 0.11 | -0.22 | -0.21 | -0.13 | -0.14 | 0.16 | 0.27 | -0.25 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.81 | 0.55 | -1.77% | 2.75% | 21.8% |
| 2 | -0.47 | 0.49 | -0.97% | 1.72% | 13.7% |
| 5 | -0.38 | 0.42 | -0.71% | 1.25% | 9.9% |
| 10 | -0.26 | 0.38 | -0.45% | 0.88% | 6.9% |
| 20 | -0.31 | 0.22 | -0.51% | 0.62% | 4.9% |
| 40 | -0.20 | 0.23 | -0.33% | 0.45% | 3.6% |
| 60 | -0.23 | 0.17 | -0.37% | 0.40% | 3.2% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.34 | 0.33 | 0.28 | 0.23 | 0.23 | 0.26 | 0.29 | 0.34 | 0.41 | 0.47 | 0.49 | 0.56 | 0.43 | 0.48 | 0.52 | 0.49 | 0.53 | 0.58 | 0.51 | 0.52 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=40).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.39 | 0.41 | -1.27 | 0.41 | -1.27 | 0.09 | -0.45 |
| 2013 | -0.17 | 1.13 | -0.69 | 1.13 | -0.69 | -3.12 | -3.80 |
| 2014 | 0.86 | 0.00 | -1.60 | 0.00 | -1.60 | 0.60 | -0.06 |
| 2015 | 0.68 | 2.07 | 0.75 | 2.07 | 0.75 | 2.40 | 1.90 |
| 2016 | -0.95 | -1.24 | -2.72 | -1.24 | -2.72 | -0.81 | -1.30 |
| 2017 | 0.87 | 1.94 | -0.00 | 1.94 | -0.00 | 2.19 | 1.66 |
| 2018 | 0.53 | 1.04 | -0.47 | 1.04 | -0.47 | 0.04 | -0.48 |
| 2019 | 0.53 | -1.30 | -3.16 | -1.30 | -3.16 | 0.33 | -0.10 |
| 2020 | 0.37 | 0.71 | 0.11 | 0.71 | 0.11 | 0.79 | 0.53 |
| 2021 | 0.37 | 0.65 | -0.46 | 0.65 | -0.46 | -0.69 | -1.00 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.55

- Top 1% of name-days: -159% of the gross P&L (33% of the absolute contributions); top 10 names: 6%.
- Returns clipped at ±30%: gross Sharpe 0.59 (return a year 1.23% against 1.20%).
- Against the market: long side -0.48% a year (Sharpe -0.31), short side 1.67% (Sharpe 0.66; positive = its names lagged the market); long share -40%. Raw: long 5.88%, short -4.68%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -40% | -0.48% | -0.53 | 0.12 |
| mid | 55% | 0.66% | 0.55 | 0.20 |
| high | 85% | 1.01% | 0.52 | 0.54 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| MRNA@2018-12-07 | MRNA | -0.194% | -16.2% | 375 |
| VRX@2004-01-02 | BHC | 0.143% | 11.9% | 2164 |
| TSLA@2010-06-29 | TSLA | -0.107% | -8.9% | 2164 |
| NVAX@2004-01-02 | NVAX | -0.097% | -8.1% | 829 |
| AMZN@2004-01-02 | AMZN | -0.090% | -7.5% | 2164 |
| AMC@2013-12-18 | AMC | 0.089% | 7.4% | 1283 |
| AER@2006-11-21 | AER | 0.089% | 7.4% | 2164 |
| RIMM@2004-01-02 | BB | 0.084% | 7.0% | 2056 |
| GME@2004-01-02 | GME | 0.081% | 6.7% | 2061 |
| FCX@2004-01-02 | FCX | 0.079% | 6.6% | 2144 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-01-24 | PCG@2004-01-02 | PCG | -0.01063 | 74.6% | -0.7930% | -6.6% |  |
| 2012-12-05 | MMR@2004-01-02 | MMR | -0.00817 | 87.0% | -0.7107% | -5.9% |  |
| 2020-11-04 | BIIB@2004-01-02 | BIIB | -0.01249 | 44.0% | -0.5493% | -4.6% |  |
| 2016-01-04 | FCAU@2014-10-13 | FCAU | -0.01536 | -35.7% | 0.5480% | 4.6% |  |
| 2021-01-29 | GME@2004-01-02 | GME | -0.00761 | 67.9% | -0.5162% | -4.3% |  |
| 2013-10-18 | ARIA@2004-01-02 | ARIA | -0.01255 | -40.7% | 0.5104% | 4.3% |  |
| 2016-10-06 | ALNY@2004-05-28 | ALNY | -0.01021 | -48.5% | 0.4952% | 4.1% |  |
| 2019-01-14 | PCG@2004-01-02 | PCG | -0.00933 | -52.4% | 0.4883% | 4.1% |  |
| 2017-09-20 | ALNY@2004-05-28 | ALNY | -0.00881 | 51.7% | -0.4554% | -3.8% |  |
| 2021-02-02 | GME@2004-01-02 | GME | -0.00749 | -60.0% | 0.4494% | 3.7% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.06 | 0.01 | 0.24 |

## Trials

Trials in this window, every evaluation counted: **35,030**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
