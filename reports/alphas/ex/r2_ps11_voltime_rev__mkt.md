# r2_ps11_voltime_rev__mkt

PS11 main with q over its cross-sectional median that day (market-wide volume removed).

Family PS, catalogue idea PS11; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.87** |
| Sharpe, gross, unsmoothed | 0.87 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.42 / 0.42 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.88 / 0.88 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 67% / 12% / -0% |
| rank IC (1 session ahead), mean | 0.0004 |
| IC information ratio, annualised | 0.09 |
| IC t-stat (Newey-West, 10 lags) | 0.25 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0004 / 0.25 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.16 |
| best-net smoothing half-life (sessions) | 20 |
| Sharpe, gross, best-net half-life | 0.52 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.00 |
| Sharpe, net of 5 bps/side, best-gross half-life | -1.38 |
| Sharpe, net, traded one session later | -0.10 |
| Sharpe, net of the cost model ($100M) | -0.67 |
| annual return, net of 5 bps | 0.00% |
| daily turnover | 13.8% |
| cost-model cost a year | 4.27% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.30% / 0.69% |
| beta to the equal-weighted market | 0.06 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.89.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.87 | 0.69 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.87 | 0.69 |
| residual Sharpe after momentum and reversal | 0.42 | 0.20 |
| Sharpe, gross, returns clipped at ±30% | 0.88 | 0.70 |
| rank IC x 100 | 0.04 | 0.13 |
| IC t-stat | 0.25 | 0.67 |
| P&L t-stat, gross, unsmoothed | 2.16 | 1.87 |
| Sharpe, gross, best-net half-life | 0.52 | 0.35 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.00 | -0.00 |
| best-net half-life | 20 | 20 |
| style R² | 0.60 | 0.60 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.87 | **0.42** | 0.01 | 0.87 | 0.93 |
| unsmoothed (h0) | 0.87 | 0.42 | 0.01 | 0.87 | 0.93 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.32 | 0.36 | 0.04 | -0.13 | 0.06 | 0.27 | -0.44 | -0.49 | -0.15 | -0.32 | 0.23 | 0.32 | 0.21 | 0.22 | -0.09 | 0.60 | -0.76 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.38 | 0.87 | -4.64% | 7.32% | 58.1% |
| 2 | -0.52 | 0.78 | -1.80% | 4.26% | 33.8% |
| 5 | -0.20 | 0.73 | -0.72% | 3.07% | 24.4% |
| 10 | -0.01 | 0.70 | -0.04% | 2.33% | 18.5% |
| 20 | 0.00 | 0.52 | 0.00% | 1.73% | 13.8% |
| 40 | -0.10 | 0.28 | -0.40% | 1.30% | 10.3% |
| 60 | -0.18 | 0.14 | -0.78% | 1.11% | 8.8% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.04 | 0.02 | -0.03 | -0.14 | -0.14 | -0.10 | -0.14 | -0.07 | -0.07 | 0.04 | 0.09 | 0.02 | -0.04 | -0.12 | -0.06 | -0.03 | -0.04 | -0.04 | -0.09 | -0.09 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=20).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.27 | 2.67 | -2.23 | 2.67 | -2.23 | 1.87 | 1.07 |
| 2013 | 0.28 | 2.41 | -3.32 | 2.41 | -3.32 | -0.06 | -1.03 |
| 2014 | -0.27 | -0.54 | -4.20 | -0.54 | -4.20 | -0.74 | -1.38 |
| 2015 | -0.13 | 0.69 | -2.51 | 0.69 | -2.51 | -1.02 | -1.54 |
| 2016 | -0.50 | -0.45 | -3.73 | -0.45 | -3.73 | 1.35 | 0.63 |
| 2017 | 0.23 | 0.72 | -3.42 | 0.72 | -3.42 | 0.86 | 0.02 |
| 2018 | 0.30 | 1.36 | -2.42 | 1.36 | -2.42 | -0.06 | -0.78 |
| 2019 | -0.55 | -0.47 | -3.94 | -0.47 | -3.94 | 2.05 | 1.32 |
| 2020 | 0.73 | 2.16 | 1.19 | 2.16 | 1.19 | 0.76 | 0.51 |
| 2021 | -0.01 | 0.52 | -1.32 | 0.52 | -1.32 | 0.93 | 0.45 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.87

- Top 1% of name-days: 67% of the gross P&L (12% of the absolute contributions); top 10 names: -0%.
- Returns clipped at ±30%: gross Sharpe 0.88 (return a year 2.87% against 2.93%).
- Against the market: long side 1.63% a year (Sharpe 0.89), short side 1.30% (Sharpe 0.80; positive = its names lagged the market); long share 56%. Raw: long 9.51%, short -6.59%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 20% | 0.59% | 0.47 | 0.34 |
| mid | 43% | 1.26% | 0.91 | 0.34 |
| high | 37% | 1.08% | 0.80 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | -0.041% | -1.4% | 2285 |
| VRX@2004-01-02 | BHC | 0.033% | 1.1% | 2517 |
| CVI@2007-10-23 | CVI | -0.031% | -1.0% | 2517 |
| GCO@2004-01-02 | GCO | 0.031% | 1.0% | 2517 |
| CWEI@2004-01-02 |  | -0.029% | -1.0% | 1337 |
| ICPT@2012-10-11 | ICPT | -0.028% | -0.9% | 2013 |
| SLCA@2012-02-01 | SLCA | 0.027% | 0.9% | 1740 |
| CAKE@2004-01-02 | CAKE | 0.027% | 0.9% | 2517 |
| CSTM@2013-05-23 | CSTM | 0.026% | 0.9% | 1702 |
| UNFI@2004-01-02 | UNFI | -0.026% | -0.9% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00095 | 171.6% | 0.1638% | 0.6% |  |
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00055 | 281.1% | -0.1535% | -0.5% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00086 | 145.0% | 0.1251% | 0.4% |  |
| 2021-07-26 | DNJR@2018-03-20 | BTBT | 0.00108 | 109.7% | 0.1187% | 0.4% |  |
| 2016-06-29 | TSRO@2012-06-28 | TSRO | -0.00101 | 108.0% | -0.1096% | -0.4% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | 0.00091 | 119.6% | 0.1085% | 0.4% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | 0.00053 | 193.5% | 0.1033% | 0.4% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | -0.00050 | 199.7% | -0.0994% | -0.3% |  |
| 2015-01-20 | FXCM@2010-12-02 | FXCM | 0.00108 | -87.3% | -0.0944% | -0.3% | yes |
| 2020-03-19 | GES@2004-01-02 | GES | 0.00075 | 124.5% | 0.0931% | 0.3% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.19 | 0.05 | 0.23 |

## Trials

Trials in this window, every evaluation counted: **9,466**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
