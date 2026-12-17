# r2_ps11_voltime_rev__inv

Inverse clock: walk back on 1/q (q in [1/3, 3]): heavy days pass quickly, quiet days slowly (PA3: heavy-volume moves should count less).

Family PS, catalogue idea PS11; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.80** |
| Sharpe, gross, unsmoothed | 0.80 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.32 / 0.32 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.85 / 0.85 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 61% / 12% / -5% |
| rank IC (1 session ahead), mean | 0.0012 |
| IC information ratio, annualised | 0.28 |
| IC t-stat (Newey-West, 10 lags) | 0.79 |
| years with positive IC | 70% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0012 / 0.79 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.99 |
| best-net smoothing half-life (sessions) | 10 |
| Sharpe, gross, best-net half-life | 0.67 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.04 |
| Sharpe, net of 5 bps/side, best-gross half-life | -1.24 |
| Sharpe, net, traded one session later | -0.06 |
| Sharpe, net of the cost model ($100M) | -0.74 |
| annual return, net of 5 bps | 0.16% |
| daily turnover | 16.4% |
| cost-model cost a year | 4.96% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.29% / 1.18% |
| beta to the equal-weighted market | 0.07 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.91.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.80 | 0.65 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.80 | 0.65 |
| residual Sharpe after momentum and reversal | 0.32 | 0.09 |
| Sharpe, gross, returns clipped at ±30% | 0.85 | 0.69 |
| rank IC x 100 | 0.12 | 0.24 |
| IC t-stat | 0.79 | 1.24 |
| P&L t-stat, gross, unsmoothed | 1.99 | 1.73 |
| Sharpe, gross, best-net half-life | 0.67 | 0.34 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.04 | 0.02 |
| best-net half-life | 10 | 20 |
| style R² | 0.54 | 0.57 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.80 | **0.32** | -0.01 | 0.89 | 0.93 |
| unsmoothed (h0) | 0.80 | 0.32 | -0.01 | 0.89 | 0.93 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.37 | 0.38 | 0.01 | -0.10 | 0.05 | 0.21 | -0.31 | -0.55 | -0.07 | -0.29 | 0.15 | 0.28 | 0.19 | 0.08 | -0.07 | 0.54 | -0.89 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.24 | 0.80 | -4.32% | 6.87% | 54.5% |
| 2 | -0.46 | 0.72 | -1.60% | 3.90% | 31.0% |
| 5 | -0.13 | 0.72 | -0.45% | 2.77% | 22.0% |
| 10 | 0.04 | 0.67 | 0.16% | 2.07% | 16.4% |
| 20 | 0.02 | 0.46 | 0.06% | 1.53% | 12.1% |
| 40 | -0.12 | 0.19 | -0.55% | 1.15% | 9.1% |
| 60 | -0.21 | 0.06 | -0.98% | 0.99% | 7.9% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.12 | 0.09 | 0.02 | -0.10 | -0.08 | -0.02 | -0.03 | 0.01 | -0.02 | 0.08 | 0.10 | 0.07 | 0.03 | -0.03 | -0.00 | -0.02 | -0.07 | -0.05 | -0.08 | -0.07 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=10).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.49 | 3.23 | -1.36 | 3.23 | -1.36 | 2.14 | 1.13 |
| 2013 | 0.25 | 1.65 | -3.73 | 1.65 | -3.73 | -0.21 | -1.41 |
| 2014 | 0.00 | -0.43 | -3.66 | -0.43 | -3.66 | -0.68 | -1.45 |
| 2015 | -0.06 | 0.38 | -2.58 | 0.38 | -2.58 | -0.91 | -1.62 |
| 2016 | -0.42 | -0.59 | -3.74 | -0.59 | -3.74 | 1.23 | 0.38 |
| 2017 | 0.44 | 1.03 | -2.80 | 1.03 | -2.80 | 1.01 | 0.02 |
| 2018 | 0.21 | 1.42 | -2.17 | 1.42 | -2.17 | 0.15 | -0.79 |
| 2019 | -0.43 | -0.62 | -3.78 | -0.62 | -3.78 | 1.80 | 0.91 |
| 2020 | 0.66 | 1.97 | 1.09 | 1.97 | 1.09 | 1.20 | 0.90 |
| 2021 | 0.06 | 0.55 | -1.12 | 0.55 | -1.12 | 1.06 | 0.52 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.80

- Top 1% of name-days: 61% of the gross P&L (12% of the absolute contributions); top 10 names: -5%.
- Returns clipped at ±30%: gross Sharpe 0.85 (return a year 2.88% against 2.80%).
- Against the market: long side 1.48% a year (Sharpe 0.81), short side 1.33% (Sharpe 0.76; positive = its names lagged the market); long share 53%. Raw: long 9.33%, short -6.53%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 22% | 0.62% | 0.50 | 0.33 |
| mid | 41% | 1.16% | 0.84 | 0.34 |
| high | 37% | 1.03% | 0.70 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | -0.040% | -1.4% | 2285 |
| ICPT@2004-01-02 | ICPT | -0.036% | -1.3% | 2013 |
| ITCI@2014-01-31 | ITCI | -0.035% | -1.3% | 1595 |
| GCO@2004-01-02 | GCO | 0.031% | 1.1% | 2517 |
| OSTK@2004-01-02 | OSTK | -0.031% | -1.1% | 2180 |
| MXWL@2004-01-02 | MXWL | -0.029% | -1.1% | 901 |
| IPOA@2017-09-29 | SPCE | -0.025% | -0.9% | 545 |
| CWEI@2004-01-02 |  | -0.025% | -0.9% | 1337 |
| SPPI@2004-01-02 | SPPI | 0.025% | 0.9% | 1592 |
| ACAT@2004-01-02 |  | 0.024% | 0.9% | 1240 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2004-01-02 | ICPT | -0.00083 | 281.1% | -0.2332% | -0.8% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00098 | 193.5% | -0.1901% | -0.7% |  |
| 2021-01-27 | GME@2004-01-02 | GME | -0.00107 | 134.8% | -0.1442% | -0.5% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | -0.00140 | 95.2% | -0.1334% | -0.5% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00076 | 171.6% | 0.1299% | 0.5% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00087 | 145.0% | 0.1256% | 0.4% |  |
| 2014-06-09 | IDIX@2004-07-22 | IDIX | -0.00051 | 229.0% | -0.1175% | -0.4% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | 0.00069 | 170.8% | 0.1170% | 0.4% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | 0.00097 | 119.6% | 0.1164% | 0.4% |  |
| 2012-01-09 | INHX@2004-06-04 | INHX | 0.00082 | 140.1% | 0.1145% | 0.4% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.06 | 0.07 | 0.31 |

## Trials

Trials in this window, every evaluation counted: **4,286**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
