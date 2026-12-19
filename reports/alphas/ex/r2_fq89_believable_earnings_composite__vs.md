# r2_fq89_believable_earnings_composite__vs

The composite sized by inverse volatility.

Family FU-Q, catalogue idea FQ89; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.30** |
| Sharpe, gross, unsmoothed | 0.30 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.44 / 0.44 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.39 / 0.39 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -63% / 11% / 14% |
| rank IC (1 session ahead), mean | 0.0039 |
| IC information ratio, annualised | 1.41 |
| IC t-stat (Newey-West, 10 lags) | 3.97 |
| years with positive IC | 90% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0039 / 3.97 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.87 |
| best-net smoothing half-life (sessions) | 0 |
| Sharpe, gross, best-net half-life | 0.30 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.11 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.11 |
| Sharpe, net, traded one session later | -0.15 |
| Sharpe, net of the cost model ($100M) | -0.43 |
| annual return, net of 5 bps | -0.19% |
| daily turnover | 3.4% |
| cost-model cost a year | 0.95% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.44% / 0.03% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 77% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.62.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.30 | 0.02 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.30 | 0.02 |
| residual Sharpe after momentum and reversal | 0.44 | 0.24 |
| Sharpe, gross, returns clipped at ±30% | 0.39 | 0.11 |
| rank IC x 100 | 0.39 | 0.73 |
| IC t-stat | 3.97 | 4.06 |
| P&L t-stat, gross, unsmoothed | 0.87 | 0.06 |
| Sharpe, gross, best-net half-life | 0.30 | 0.02 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.11 | -0.18 |
| best-net half-life | 0 | 0 |
| style R² | 0.47 | 0.81 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.30 | **0.44** | -0.07 | -0.03 | 0.04 |
| unsmoothed (h0) | 0.30 | 0.44 | -0.07 | -0.03 | 0.04 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.02 | -0.06 | -0.48 | -0.00 | 0.07 | -0.34 | -0.20 | 0.09 | -0.20 | 0.15 | 0.28 | 0.12 | 0.49 | 0.20 | -0.28 | 0.47 | -0.33 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.11 | 0.30 | -0.19% | 0.43% | 3.4% |
| 2 | -0.13 | 0.25 | -0.21% | 0.36% | 2.9% |
| 5 | -0.14 | 0.22 | -0.23% | 0.34% | 2.7% |
| 10 | -0.17 | 0.19 | -0.27% | 0.33% | 2.6% |
| 20 | -0.18 | 0.18 | -0.29% | 0.32% | 2.5% |
| 40 | -0.16 | 0.20 | -0.24% | 0.31% | 2.5% |
| 60 | -0.14 | 0.23 | -0.21% | 0.31% | 2.4% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.39 | 0.38 | 0.37 | 0.36 | 0.36 | 0.36 | 0.36 | 0.36 | 0.35 | 0.34 | 0.34 | 0.34 | 0.33 | 0.33 | 0.33 | 0.34 | 0.34 | 0.33 | 0.33 | 0.32 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=0).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.38 | -0.27 | -0.92 | -0.27 | -0.92 | -0.27 | -0.92 |
| 2013 | 0.32 | -0.41 | -1.08 | -0.41 | -1.08 | -0.41 | -1.08 |
| 2014 | 0.59 | 0.19 | -0.45 | 0.19 | -0.45 | 0.19 | -0.45 |
| 2015 | 0.51 | 0.72 | 0.19 | 0.72 | 0.19 | 0.72 | 0.19 |
| 2016 | 0.46 | 1.61 | 1.14 | 1.61 | 1.14 | 1.61 | 1.14 |
| 2017 | 0.37 | -0.26 | -0.76 | -0.26 | -0.76 | -0.26 | -0.76 |
| 2018 | 0.60 | 1.53 | 1.06 | 1.53 | 1.06 | 1.53 | 1.06 |
| 2019 | 0.04 | -0.44 | -0.98 | -0.44 | -0.98 | -0.44 | -0.98 |
| 2020 | -0.57 | -1.65 | -1.93 | -1.65 | -1.93 | -1.65 | -1.93 |
| 2021 | 1.25 | 2.43 | 2.14 | 2.43 | 2.14 | 2.43 | 2.14 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.30

- Top 1% of name-days: -63% of the gross P&L (11% of the absolute contributions); top 10 names: 14%.
- Returns clipped at ±30%: gross Sharpe 0.39 (return a year 0.63% against 0.50%).
- Against the market: long side 0.44% a year (Sharpe 0.28), short side 0.03% (Sharpe 0.02; positive = its names lagged the market); long share 94%. Raw: long 8.31%, short -7.81%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 155% | 0.77% | 0.98 | 0.30 |
| mid | 12% | 0.06% | 0.08 | 0.33 |
| high | -68% | -0.34% | -0.46 | 0.38 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| CDN@2004-01-02 | CDNS | -0.044% | -8.9% | 2517 |
| HEI@2004-01-02 | HEI | 0.041% | 8.2% | 2517 |
| MANH@2004-01-02 | MANH | 0.039% | 7.8% | 2480 |
| TSLA@2010-06-29 | TSLA | -0.039% | -7.8% | 2478 |
| RRR@2004-01-02 | CHE | 0.038% | 7.7% | 2517 |
| COST@2004-01-02 | COST | -0.038% | -7.6% | 2517 |
| AMZN@2004-01-02 | AMZN | -0.037% | -7.5% | 2517 |
| CD@2004-01-02 | CAR | 0.037% | 7.5% | 2517 |
| RSG@2004-01-02 | RSG | 0.037% | 7.5% | 2517 |
| MED@2004-01-02 | MED | 0.037% | 7.4% | 2465 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00115 | 171.6% | -0.1979% | -4.0% |  |
| 2021-12-22 | ALLK@2018-07-19 | ALLK | -0.00115 | -89.9% | 0.1038% | 2.1% | yes |
| 2013-10-21 | XTXI@2004-01-13 | XTXI | -0.00136 | 71.5% | -0.0969% | -2.0% |  |
| 2019-08-05 | ALLK@2018-07-19 | ALLK | -0.00084 | 110.5% | -0.0926% | -1.9% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00047 | 193.5% | -0.0919% | -1.9% |  |
| 2019-10-10 | RARX@2016-10-26 | RARX | -0.00089 | 101.1% | -0.0898% | -1.8% |  |
| 2015-10-26 | PNY@2004-01-02 | PNY | -0.00242 | 36.9% | -0.0895% | -1.8% |  |
| 2015-11-20 | MENT@2004-01-02 | MENT | -0.00238 | -35.7% | 0.0850% | 1.7% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | 0.00058 | 146.0% | 0.0842% | 1.7% |  |
| 2021-11-02 | CD@2004-01-02 | CAR | 0.00077 | 108.3% | 0.0832% | 1.7% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.63 | 0.39 | 0.16 |

## Trials

Trials in this window, every evaluation counted: **88,643**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
