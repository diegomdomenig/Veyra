# r2_ps11_voltime_rev__inv

Inverse clock: walk back on 1/q (q in [1/3, 3]): heavy days pass quickly, quiet days slowly (PA3: heavy-volume moves should count less).

Family PS, catalogue idea PS11; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.83** |
| Sharpe, gross, unsmoothed | 0.83 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.29 / 0.29 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.87 / 0.87 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 60% / 12% / -5% |
| rank IC (1 session ahead), mean | 0.0011 |
| IC information ratio, annualised | 0.27 |
| IC t-stat (Newey-West, 10 lags) | 0.76 |
| years with positive IC | 60% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0011 / 0.76 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.02 |
| best-net smoothing half-life (sessions) | 10 |
| Sharpe, gross, best-net half-life | 0.68 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.05 |
| Sharpe, net of 5 bps/side, best-gross half-life | -1.23 |
| Sharpe, net, traded one session later | -0.04 |
| Sharpe, net of the cost model ($100M) | -0.75 |
| annual return, net of 5 bps | 0.20% |
| daily turnover | 16.4% |
| cost-model cost a year | 5.03% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.30% / 1.20% |
| beta to the equal-weighted market | 0.07 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.91.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.83 | 0.66 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.83 | 0.66 |
| residual Sharpe after momentum and reversal | 0.29 | 0.08 |
| Sharpe, gross, returns clipped at ±30% | 0.87 | 0.70 |
| rank IC x 100 | 0.11 | 0.23 |
| IC t-stat | 0.76 | 1.18 |
| P&L t-stat, gross, unsmoothed | 2.02 | 1.74 |
| Sharpe, gross, best-net half-life | 0.68 | 0.35 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.05 | 0.02 |
| best-net half-life | 10 | 20 |
| style R² | 0.55 | 0.57 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.83 | **0.29** | -0.01 | 0.89 | 0.93 |
| unsmoothed (h0) | 0.83 | 0.29 | -0.01 | 0.89 | 0.93 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.37 | 0.37 | -0.00 | -0.10 | 0.06 | 0.24 | -0.30 | -0.55 | -0.06 | -0.32 | 0.17 | 0.28 | 0.20 | 0.21 | -0.05 | 0.55 | -0.89 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.23 | 0.83 | -4.25% | 6.87% | 54.5% |
| 2 | -0.43 | 0.75 | -1.51% | 3.90% | 30.9% |
| 5 | -0.11 | 0.73 | -0.40% | 2.77% | 22.0% |
| 10 | 0.05 | 0.68 | 0.20% | 2.07% | 16.4% |
| 20 | 0.02 | 0.47 | 0.09% | 1.53% | 12.1% |
| 40 | -0.12 | 0.20 | -0.52% | 1.15% | 9.1% |
| 60 | -0.22 | 0.05 | -0.99% | 0.99% | 7.9% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.11 | 0.09 | 0.02 | -0.10 | -0.07 | -0.01 | -0.03 | 0.01 | -0.03 | 0.07 | 0.09 | 0.06 | 0.02 | -0.03 | -0.00 | -0.02 | -0.06 | -0.04 | -0.07 | -0.07 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=10).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.51 | 3.25 | -1.40 | 3.25 | -1.40 | 2.12 | 1.11 |
| 2013 | 0.24 | 1.72 | -3.64 | 1.72 | -3.64 | -0.19 | -1.41 |
| 2014 | -0.04 | -0.45 | -3.66 | -0.45 | -3.66 | -0.63 | -1.40 |
| 2015 | -0.07 | 0.39 | -2.56 | 0.39 | -2.56 | -0.95 | -1.65 |
| 2016 | -0.48 | -0.65 | -3.79 | -0.65 | -3.79 | 1.23 | 0.38 |
| 2017 | 0.42 | 1.18 | -2.59 | 1.18 | -2.59 | 0.91 | -0.07 |
| 2018 | 0.22 | 1.42 | -2.18 | 1.42 | -2.18 | 0.18 | -0.77 |
| 2019 | -0.44 | -0.57 | -3.74 | -0.57 | -3.74 | 1.94 | 1.05 |
| 2020 | 0.70 | 2.04 | 1.15 | 2.04 | 1.15 | 1.22 | 0.91 |
| 2021 | 0.08 | 0.54 | -1.14 | 0.54 | -1.14 | 1.08 | 0.54 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.83

- Top 1% of name-days: 60% of the gross P&L (12% of the absolute contributions); top 10 names: -5%.
- Returns clipped at ±30%: gross Sharpe 0.87 (return a year 2.92% against 2.87%).
- Against the market: long side 1.51% a year (Sharpe 0.83), short side 1.36% (Sharpe 0.78; positive = its names lagged the market); long share 53%. Raw: long 9.39%, short -6.52%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 23% | 0.65% | 0.53 | 0.33 |
| mid | 41% | 1.18% | 0.85 | 0.34 |
| high | 36% | 1.04% | 0.70 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | -0.041% | -1.4% | 2285 |
| ICPT@2012-10-11 | ICPT | -0.036% | -1.2% | 2013 |
| ITCI@2014-01-31 | ITCI | -0.035% | -1.2% | 1595 |
| GCO@2004-01-02 | GCO | 0.031% | 1.1% | 2517 |
| OSTK@2004-01-02 | OSTK | -0.030% | -1.1% | 2180 |
| MXWL@2004-01-02 | MXWL | -0.029% | -1.0% | 901 |
| IPOA@2017-09-29 | SPCE | -0.025% | -0.9% | 545 |
| CWEI@2004-01-02 |  | -0.025% | -0.9% | 1337 |
| SPPI@2004-01-02 | SPPI | 0.025% | 0.9% | 1592 |
| WATT@2014-03-28 | WATT | 0.025% | 0.9% | 669 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00081 | 281.1% | -0.2279% | -0.8% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | 0.00115 | 172.2% | 0.1988% | 0.7% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00098 | 193.5% | -0.1899% | -0.7% |  |
| 2021-01-27 | GME@2004-01-02 | GME | -0.00106 | 134.8% | -0.1429% | -0.5% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | -0.00136 | 95.2% | -0.1294% | -0.5% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00075 | 171.6% | 0.1292% | 0.5% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00086 | 145.0% | 0.1254% | 0.4% |  |
| 2012-01-09 | INHX@2004-06-04 | INHX | 0.00088 | 140.1% | 0.1238% | 0.4% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | 0.00069 | 170.8% | 0.1180% | 0.4% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | 0.00097 | 119.6% | 0.1159% | 0.4% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.08 | 0.07 | 0.32 |

## Trials

Trials in this window, every evaluation counted: **8,794**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
