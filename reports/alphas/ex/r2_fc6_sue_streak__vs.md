# r2_fc6_sue_streak__vs

The main score sized by inverse volatility.

Family FU-C, catalogue idea FC6; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.58** |
| Sharpe, gross, unsmoothed | 0.58 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.43 / 0.43 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.60 / 0.60 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -135% / 10% / 7% |
| rank IC (1 session ahead), mean | 0.0067 |
| IC information ratio, annualised | 2.35 |
| IC t-stat (Newey-West, 10 lags) | 7.22 |
| years with positive IC | 90% |
| share of names scored exactly 0 (sparse above 50%) | 2% |
| event IC (scored names only), mean / t-stat | 0.0067 / 7.15 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.95 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.24 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.15 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.19 |
| Sharpe, net, traded one session later | -0.16 |
| Sharpe, net of the cost model ($100M) | -0.40 |
| annual return, net of 5 bps | -0.23% |
| daily turnover | 2.8% |
| cost-model cost a year | 0.75% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.64% / -0.28% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 80% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.79.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.58 | 0.40 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.58 | 0.40 |
| residual Sharpe after momentum and reversal | 0.43 | 0.56 |
| Sharpe, gross, returns clipped at ±30% | 0.60 | 0.43 |
| rank IC x 100 | 0.67 | 0.81 |
| IC t-stat | 7.22 | 6.92 |
| P&L t-stat, gross, unsmoothed | 1.95 | 1.27 |
| Sharpe, gross, best-net half-life | 0.24 | 0.40 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.15 | -0.19 |
| best-net half-life | 60 | 0 |
| style R² | 0.50 | 0.65 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.58 | **0.43** | 0.25 | 0.00 | 0.51 |
| unsmoothed (h0) | 0.58 | 0.43 | 0.25 | 0.00 | 0.51 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.06 | -0.19 | -0.02 | 0.05 | -0.03 | -0.05 | 0.59 | -0.01 | 0.27 | 0.19 | -0.23 | -0.27 | 0.02 | -0.15 | 0.33 | 0.50 | -0.75 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.19 | 0.58 | -0.30% | 0.95% | 7.6% |
| 2 | -0.27 | 0.30 | -0.42% | 0.63% | 5.0% |
| 5 | -0.32 | 0.17 | -0.50% | 0.51% | 4.1% |
| 10 | -0.24 | 0.19 | -0.38% | 0.43% | 3.4% |
| 20 | -0.22 | 0.19 | -0.35% | 0.39% | 3.1% |
| 40 | -0.20 | 0.19 | -0.31% | 0.36% | 2.9% |
| 60 | -0.15 | 0.24 | -0.23% | 0.35% | 2.8% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.67 | 0.59 | 0.55 | 0.54 | 0.51 | 0.52 | 0.51 | 0.50 | 0.49 | 0.47 | 0.48 | 0.47 | 0.47 | 0.45 | 0.45 | 0.43 | 0.43 | 0.42 | 0.42 | 0.41 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.99 | 1.50 | 0.42 | 1.50 | 0.42 | 0.57 | 0.07 |
| 2013 | 0.58 | 0.63 | -0.70 | 0.63 | -0.70 | -0.27 | -0.88 |
| 2014 | 0.65 | 1.14 | -0.43 | 1.14 | -0.43 | 1.45 | 0.77 |
| 2015 | 1.40 | 2.25 | 1.39 | 2.25 | 1.39 | 1.52 | 1.11 |
| 2016 | 0.57 | 0.08 | -0.80 | 0.08 | -0.80 | -1.12 | -1.48 |
| 2017 | 1.37 | 2.85 | 1.74 | 2.85 | 1.74 | 0.90 | 0.41 |
| 2018 | 0.28 | 0.35 | -0.85 | 0.35 | -0.85 | 0.24 | -0.24 |
| 2019 | -0.23 | -1.46 | -2.44 | -1.46 | -2.44 | -1.66 | -2.14 |
| 2020 | 0.05 | -0.87 | -1.25 | -0.87 | -1.25 | -0.58 | -0.83 |
| 2021 | 1.02 | 2.35 | 1.65 | 2.35 | 1.65 | 2.21 | 1.89 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.58

- Top 1% of name-days: -135% of the gross P&L (10% of the absolute contributions); top 10 names: 7%.
- Returns clipped at ±30%: gross Sharpe 0.60 (return a year 0.92% against 0.90%).
- Against the market: long side 1.00% a year (Sharpe 0.61), short side -0.12% (Sharpe -0.09; positive = its names lagged the market); long share 113%. Raw: long 8.88%, short -7.98%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 35% | 0.32% | 0.47 | 0.29 |
| mid | 36% | 0.32% | 0.45 | 0.33 |
| high | 29% | 0.26% | 0.31 | 0.38 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| IDXX@2004-01-02 | IDXX | 0.036% | 4.0% | 2384 |
| NVAX@2004-01-02 | NVAX | -0.030% | -3.3% | 882 |
| MKTX@2004-11-05 | MKTX | 0.030% | 3.3% | 2256 |
| MTD@2004-01-02 | MTD | 0.028% | 3.1% | 2371 |
| AA@2016-11-01 | AA | 0.028% | 3.1% | 890 |
| W@2014-10-02 | W | -0.026% | -2.9% | 1413 |
| PANW@2012-07-20 | PANW | -0.026% | -2.8% | 1921 |
| LLY@2004-01-02 | LLY | -0.025% | -2.8% | 2297 |
| WST@2004-01-02 | WST | 0.025% | 2.7% | 2289 |
| DPZ@2004-07-13 | DPZ | 0.024% | 2.7% | 2153 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-05-05 | PTLA@2013-05-22 | PTLA | 0.00078 | 130.0% | 0.1015% | 1.1% |  |
| 2013-10-21 | XTXI@2004-01-13 | XTXI | -0.00138 | 71.5% | -0.0985% | -1.1% |  |
| 2019-08-01 | TCB@2004-01-02 | TCF | 0.00100 | 92.6% | 0.0930% | 1.0% |  |
| 2014-01-09 | ICPT@2012-10-11 | ICPT | 0.00030 | 281.1% | 0.0849% | 0.9% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00048 | 171.6% | -0.0825% | -0.9% |  |
| 2020-09-14 | IMMU@2004-01-02 | IMMU | 0.00081 | 98.0% | 0.0790% | 0.9% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00034 | 230.9% | 0.0780% | 0.9% |  |
| 2012-01-26 | JCP@2004-01-02 | JCP | -0.00412 | 18.8% | -0.0774% | -0.9% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | 0.00038 | 193.5% | 0.0735% | 0.8% |  |
| 2013-12-30 | PZZA@2004-01-02 | PZZA | 0.00150 | -48.9% | -0.0734% | -0.8% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.61 | 0.55 | 0.85 |

## Trials

Trials in this window, every evaluation counted: **48,218**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
