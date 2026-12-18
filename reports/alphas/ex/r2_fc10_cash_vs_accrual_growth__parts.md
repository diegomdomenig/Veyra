# r2_fc10_cash_vs_accrual_growth__parts

Mean of the centred ranks of the cash part SUR(cfo / A1) and minus the accrual part SUR((ni - cfo) / A1), each held 60 sessions (the two parts as equals).

Family FU-C, catalogue idea FC10; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.78** |
| Sharpe, gross, unsmoothed | 0.78 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.71 / 0.71 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.93 / 0.93 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -48% / 12% / 5% |
| rank IC (1 session ahead), mean | 0.0040 |
| IC information ratio, annualised | 2.14 |
| IC t-stat (Newey-West, 10 lags) | 6.46 |
| years with positive IC | 80% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0040 / 6.46 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.44 |
| best-net smoothing half-life (sessions) | 40 |
| Sharpe, gross, best-net half-life | 0.67 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.14 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.32 |
| Sharpe, net, traded one session later | 0.11 |
| Sharpe, net of the cost model ($100M) | -0.28 |
| annual return, net of 5 bps | 0.17% |
| daily turnover | 3.1% |
| cost-model cost a year | 0.91% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.62% / 0.19% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 74% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.95.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.78 | 0.66 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.78 | 0.66 |
| residual Sharpe after momentum and reversal | 0.71 | 0.64 |
| Sharpe, gross, returns clipped at ±30% | 0.93 | 0.80 |
| rank IC x 100 | 0.40 | 0.40 |
| IC t-stat | 6.46 | 6.16 |
| P&L t-stat, gross, unsmoothed | 2.44 | 2.09 |
| Sharpe, gross, best-net half-life | 0.67 | 0.40 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.14 | -0.08 |
| best-net half-life | 40 | 40 |
| style R² | 0.12 | 0.12 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.78 | **0.71** | 0.07 | -0.00 | 0.07 |
| unsmoothed (h0) | 0.78 | 0.71 | 0.07 | -0.00 | 0.07 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.04 | -0.07 | -0.00 | -0.01 | -0.01 | -0.13 | 0.29 | 0.02 | 0.04 | 0.06 | -0.05 | -0.08 | -0.02 | -0.07 | 0.14 | 0.12 | 0.19 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.32 | 0.78 | -0.37% | 1.02% | 8.1% |
| 2 | -0.36 | 0.52 | -0.41% | 0.76% | 6.0% |
| 5 | -0.26 | 0.52 | -0.29% | 0.64% | 5.0% |
| 10 | -0.15 | 0.48 | -0.17% | 0.48% | 3.8% |
| 20 | 0.03 | 0.61 | 0.03% | 0.43% | 3.4% |
| 40 | 0.14 | 0.67 | 0.17% | 0.39% | 3.1% |
| 60 | 0.13 | 0.62 | 0.17% | 0.37% | 2.9% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.40 | 0.29 | 0.25 | 0.24 | 0.24 | 0.23 | 0.23 | 0.24 | 0.25 | 0.26 | 0.25 | 0.23 | 0.25 | 0.25 | 0.25 | 0.26 | 0.26 | 0.24 | 0.24 | 0.24 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=40).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.58 | 1.21 | 0.23 | 1.21 | 0.23 | 2.36 | 1.82 |
| 2013 | 0.22 | 0.25 | -1.24 | 0.25 | -1.24 | 0.95 | 0.26 |
| 2014 | 0.42 | 1.60 | 0.32 | 1.60 | 0.32 | 0.20 | -0.46 |
| 2015 | 0.56 | 2.03 | 0.70 | 2.03 | 0.70 | 1.19 | 0.56 |
| 2016 | 0.61 | 1.76 | 0.55 | 1.76 | 0.55 | 1.01 | 0.38 |
| 2017 | 0.53 | 1.03 | -0.30 | 1.03 | -0.30 | 1.45 | 0.94 |
| 2018 | 0.64 | 2.53 | 1.28 | 2.53 | 1.28 | 2.11 | 1.53 |
| 2019 | -0.02 | -0.83 | -2.21 | -0.83 | -2.21 | -0.62 | -1.19 |
| 2020 | -0.18 | -2.15 | -2.88 | -2.15 | -2.88 | -2.55 | -2.93 |
| 2021 | 0.68 | 2.39 | 1.39 | 2.39 | 1.39 | 2.60 | 2.14 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.78

- Top 1% of name-days: -48% of the gross P&L (12% of the absolute contributions); top 10 names: 5%.
- Returns clipped at ±30%: gross Sharpe 0.93 (return a year 1.03% against 0.90%).
- Against the market: long side 0.58% a year (Sharpe 0.56), short side 0.31% (Sharpe 0.30; positive = its names lagged the market); long share 65%. Raw: long 8.45%, short -7.55%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 40% | 0.36% | 0.56 | 0.30 |
| mid | 25% | 0.23% | 0.33 | 0.31 |
| high | 34% | 0.31% | 0.42 | 0.39 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | -0.067% | -7.4% | 2087 |
| NVAX@2004-01-02 | NVAX | 0.058% | 6.5% | 878 |
| CONN@2004-01-02 | CONN | 0.033% | 3.6% | 1466 |
| CD@2004-01-02 | CAR | -0.032% | -3.6% | 2172 |
| ITCI@2014-01-31 | ITCI | -0.029% | -3.2% | 1441 |
| MGNX@2013-10-10 | MGNX | -0.029% | -3.2% | 1397 |
| SCHL@2004-01-02 | SCHL | 0.029% | 3.2% | 2216 |
| AAOI@2013-09-26 | AAOI | 0.028% | 3.1% | 1376 |
| ANR@2005-02-15 | ANR | 0.028% | 3.1% | 503 |
| GMCR@2004-01-02 |  | 0.027% | 3.1% | 778 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-02-24 | GME@2004-01-02 | GME | -0.00280 | 103.9% | -0.2908% | -3.2% |  |
| 2012-07-12 | SVU@2004-01-02 | SVU | 0.00394 | -49.1% | -0.1939% | -2.2% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00100 | 193.5% | -0.1930% | -2.2% |  |
| 2021-01-27 | GME@2004-01-02 | GME | -0.00126 | 134.8% | -0.1692% | -1.9% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00069 | 230.9% | -0.1602% | -1.8% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00084 | 171.6% | -0.1447% | -1.6% |  |
| 2012-02-14 | BKS@2004-01-02 | BKS | 0.01490 | 9.3% | 0.1382% | 1.5% |  |
| 2013-02-14 | STZ@2004-01-02 | STZ | -0.00361 | 37.2% | -0.1343% | -1.5% |  |
| 2014-02-20 | CONN@2004-01-02 | CONN | -0.00293 | -42.8% | 0.1257% | 1.4% |  |
| 2012-07-26 | WDC@2004-01-02 | WDC | 0.00543 | 20.9% | 0.1137% | 1.3% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.55 | 0.40 | 0.37 |

## Trials

Trials in this window, every evaluation counted: **48,806**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
