# r2_ps11_voltime_rev__whole

PS11 main with the boundary day taken whole.

Family PS, catalogue idea PS11; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.90** |
| Sharpe, gross, unsmoothed | 0.90 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.63 / 0.63 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.92 / 0.92 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 66% / 12% / 3% |
| rank IC (1 session ahead), mean | 0.0006 |
| IC information ratio, annualised | 0.14 |
| IC t-stat (Newey-West, 10 lags) | 0.41 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0006 / 0.41 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.27 |
| best-net smoothing half-life (sessions) | 10 |
| Sharpe, gross, best-net half-life | 0.71 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.03 |
| Sharpe, net of 5 bps/side, best-gross half-life | -1.40 |
| Sharpe, net, traded one session later | -0.11 |
| Sharpe, net of the cost model ($100M) | -0.84 |
| annual return, net of 5 bps | 0.10% |
| daily turnover | 17.8% |
| cost-model cost a year | 5.42% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.53% / 1.07% |
| beta to the equal-weighted market | 0.07 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.90.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.90 | 0.70 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.90 | 0.70 |
| residual Sharpe after momentum and reversal | 0.63 | 0.28 |
| Sharpe, gross, returns clipped at ±30% | 0.92 | 0.72 |
| rank IC x 100 | 0.06 | 0.14 |
| IC t-stat | 0.41 | 0.73 |
| P&L t-stat, gross, unsmoothed | 2.27 | 1.91 |
| Sharpe, gross, best-net half-life | 0.71 | 0.35 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.03 | 0.00 |
| best-net half-life | 10 | 20 |
| style R² | 0.57 | 0.59 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.90 | **0.63** | 0.01 | 0.85 | 0.92 |
| unsmoothed (h0) | 0.90 | 0.63 | 0.01 | 0.85 | 0.92 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.36 | 0.37 | 0.06 | -0.13 | 0.06 | 0.25 | -0.27 | -0.61 | -0.08 | -0.26 | 0.14 | 0.26 | 0.16 | 0.06 | -0.04 | 0.57 | -1.02 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.40 | 0.90 | -4.62% | 7.35% | 58.4% |
| 2 | -0.46 | 0.80 | -1.58% | 4.12% | 32.7% |
| 5 | -0.15 | 0.75 | -0.54% | 2.96% | 23.5% |
| 10 | 0.03 | 0.71 | 0.10% | 2.25% | 17.8% |
| 20 | 0.02 | 0.53 | 0.09% | 1.68% | 13.3% |
| 40 | -0.09 | 0.27 | -0.39% | 1.26% | 10.0% |
| 60 | -0.18 | 0.13 | -0.76% | 1.09% | 8.6% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.06 | 0.03 | -0.02 | -0.14 | -0.10 | -0.07 | -0.07 | -0.02 | -0.04 | 0.08 | 0.08 | 0.03 | -0.08 | -0.15 | -0.06 | -0.02 | -0.02 | -0.03 | -0.08 | -0.10 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=10).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.21 | 2.24 | -2.64 | 2.24 | -2.64 | 1.60 | 0.43 |
| 2013 | 0.25 | 2.10 | -3.61 | 2.10 | -3.61 | 0.10 | -1.31 |
| 2014 | -0.28 | -0.60 | -4.29 | -0.60 | -4.29 | -0.57 | -1.46 |
| 2015 | -0.13 | 0.85 | -2.38 | 0.85 | -2.38 | -0.53 | -1.31 |
| 2016 | -0.30 | -0.32 | -3.68 | -0.32 | -3.68 | 1.40 | 0.44 |
| 2017 | 0.35 | 0.95 | -3.22 | 0.95 | -3.22 | 1.17 | -0.04 |
| 2018 | 0.23 | 1.29 | -2.57 | 1.29 | -2.57 | 0.18 | -0.88 |
| 2019 | -0.46 | -0.28 | -3.65 | -0.28 | -3.65 | 1.92 | 0.95 |
| 2020 | 0.73 | 2.23 | 1.23 | 2.23 | 1.23 | 1.05 | 0.75 |
| 2021 | -0.01 | 0.59 | -1.30 | 0.59 | -1.30 | 1.32 | 0.70 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.90

- Top 1% of name-days: 66% of the gross P&L (12% of the absolute contributions); top 10 names: 3%.
- Returns clipped at ±30%: gross Sharpe 0.92 (return a year 2.94% against 2.98%).
- Against the market: long side 1.69% a year (Sharpe 0.94), short side 1.29% (Sharpe 0.81; positive = its names lagged the market); long share 57%. Raw: long 9.55%, short -6.57%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 19% | 0.58% | 0.46 | 0.33 |
| mid | 42% | 1.26% | 0.94 | 0.34 |
| high | 38% | 1.14% | 0.86 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | -0.052% | -1.8% | 2285 |
| CVI@2007-10-23 | CVI | -0.029% | -1.0% | 2517 |
| GCO@2004-01-02 | GCO | 0.029% | 1.0% | 2517 |
| CENX@2004-01-02 | CENX | 0.028% | 0.9% | 2078 |
| CRC@2014-12-01 | CRC | 0.027% | 0.9% | 943 |
| VRX@2004-01-02 | BHC | 0.027% | 0.9% | 2517 |
| BWS@2004-01-02 | CAL | 0.026% | 0.9% | 2517 |
| INSM@2004-01-02 | INSM | 0.026% | 0.9% | 2054 |
| ICPT@2004-01-02 | ICPT | -0.026% | -0.9% | 2013 |
| NAHC@2005-04-21 | HOLI | 0.025% | 0.9% | 2390 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-06-09 | IDIX@2004-07-22 | IDIX | -0.00078 | 229.0% | -0.1792% | -0.6% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00101 | 171.6% | 0.1731% | 0.6% |  |
| 2014-01-09 | ICPT@2004-01-02 | ICPT | -0.00055 | 281.1% | -0.1556% | -0.5% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00096 | 145.0% | 0.1388% | 0.5% |  |
| 2021-01-27 | GME@2004-01-02 | GME | -0.00098 | 134.8% | -0.1327% | -0.4% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00043 | 295.4% | 0.1258% | 0.4% |  |
| 2016-06-29 | TSRO@2012-06-28 | TSRO | -0.00111 | 108.0% | -0.1199% | -0.4% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | 0.00094 | 119.6% | 0.1124% | 0.4% |  |
| 2021-01-26 | GME@2004-01-02 | GME | -0.00119 | 92.7% | -0.1108% | -0.4% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | 0.00056 | 193.5% | 0.1082% | 0.4% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.20 | 0.08 | 0.26 |

## Trials

Trials in this window, every evaluation counted: **4,342**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
