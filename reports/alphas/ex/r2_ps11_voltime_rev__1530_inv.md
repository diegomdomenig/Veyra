# r2_ps11_voltime_rev__1530_inv

__1530 on the inverse clock 1/q.

Family PS, catalogue idea PS11; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.87** |
| Sharpe, gross, unsmoothed | 0.87 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.43 / 0.43 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.93 / 0.93 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 30% / 12% / -4% |
| rank IC (1 session ahead), mean | 0.0043 |
| IC information ratio, annualised | 0.98 |
| IC t-stat (Newey-West, 10 lags) | 2.62 |
| years with positive IC | 90% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0043 / 2.62 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.30 |
| best-net smoothing half-life (sessions) | 10 |
| Sharpe, gross, best-net half-life | 0.75 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.13 |
| Sharpe, net of 5 bps/side, best-gross half-life | -1.15 |
| Sharpe, net, traded one session later | -0.01 |
| Sharpe, net of the cost model ($100M) | -0.66 |
| annual return, net of 5 bps | 0.50% |
| daily turnover | 17.3% |
| cost-model cost a year | 5.25% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.58% / 1.35% |
| beta to the equal-weighted market | 0.08 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.91.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.87 | 0.60 |
| best-gross half-life | 0 | 2 |
| Sharpe, gross, unsmoothed | 0.87 | 0.58 |
| residual Sharpe after momentum and reversal | 0.43 | 0.01 |
| Sharpe, gross, returns clipped at ±30% | 0.93 | 0.65 |
| rank IC x 100 | 0.43 | 0.52 |
| IC t-stat | 2.62 | 2.64 |
| P&L t-stat, gross, unsmoothed | 2.30 | 1.69 |
| Sharpe, gross, best-net half-life | 0.75 | 0.38 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.13 | 0.05 |
| best-net half-life | 10 | 20 |
| style R² | 0.62 | 0.60 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.87 | **0.43** | 0.00 | 0.87 | 0.75 |
| unsmoothed (h0) | 0.87 | 0.43 | 0.00 | 0.87 | 0.75 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.39 | 0.39 | 0.03 | -0.10 | 0.05 | 0.21 | -0.27 | -0.65 | -0.04 | -0.29 | 0.13 | 0.26 | 0.17 | 0.07 | -0.04 | 0.62 | -0.96 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.15 | 0.87 | -4.34% | 7.37% | 58.5% |
| 2 | -0.31 | 0.84 | -1.19% | 4.18% | 33.2% |
| 5 | -0.02 | 0.81 | -0.06% | 2.94% | 23.3% |
| 10 | 0.13 | 0.75 | 0.50% | 2.18% | 17.3% |
| 20 | 0.09 | 0.54 | 0.35% | 1.60% | 12.7% |
| 40 | -0.07 | 0.25 | -0.32% | 1.20% | 9.5% |
| 60 | -0.17 | 0.10 | -0.80% | 1.03% | 8.2% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.43 | 0.09 | 0.07 | -0.00 | -0.10 | -0.07 | -0.05 | -0.03 | -0.04 | -0.01 | 0.06 | 0.09 | 0.05 | 0.02 | -0.04 | -0.01 | -0.02 | -0.07 | -0.08 | -0.11 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=10).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.45 | 2.65 | -2.16 | 2.65 | -2.16 | 2.35 | 1.30 |
| 2013 | 0.38 | 1.24 | -4.09 | 1.24 | -4.09 | 0.06 | -1.20 |
| 2014 | 0.36 | -0.14 | -3.24 | -0.14 | -3.24 | -0.75 | -1.52 |
| 2015 | 0.52 | 0.93 | -2.11 | 0.93 | -2.11 | -0.73 | -1.45 |
| 2016 | 0.26 | 0.69 | -2.21 | 0.69 | -2.21 | 1.25 | 0.39 |
| 2017 | 0.72 | 1.26 | -2.77 | 1.26 | -2.77 | 1.08 | 0.05 |
| 2018 | 0.48 | 1.96 | -1.79 | 1.96 | -1.79 | 0.46 | -0.53 |
| 2019 | -0.08 | -0.72 | -3.97 | -0.72 | -3.97 | 1.63 | 0.68 |
| 2020 | 1.10 | 1.87 | 0.99 | 1.87 | 0.99 | 1.46 | 1.17 |
| 2021 | 0.14 | 0.32 | -1.32 | 0.32 | -1.32 | 0.88 | 0.36 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.87

- Top 1% of name-days: 30% of the gross P&L (12% of the absolute contributions); top 10 names: -4%.
- Returns clipped at ±30%: gross Sharpe 0.93 (return a year 3.38% against 3.28%).
- Against the market: long side 1.50% a year (Sharpe 0.76), short side 1.78% (Sharpe 0.95; positive = its names lagged the market); long share 46%. Raw: long 9.36%, short -6.08%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 55% | 1.81% | 1.35 | 0.33 |
| mid | 28% | 0.93% | 0.62 | 0.34 |
| high | 16% | 0.54% | 0.35 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | -0.042% | -1.3% | 2285 |
| GCO@2004-01-02 | GCO | 0.037% | 1.1% | 2517 |
| ICPT@2004-01-02 | ICPT | -0.035% | -1.1% | 2013 |
| GLNG@2004-01-02 | GLNG | 0.034% | 1.0% | 2517 |
| IPOA@2017-09-29 | SPCE | -0.033% | -1.0% | 545 |
| ITCI@2014-01-31 | ITCI | -0.032% | -1.0% | 1595 |
| OSTK@2004-01-02 | OSTK | -0.030% | -0.9% | 2180 |
| CWEI@2004-01-02 |  | -0.029% | -0.9% | 1336 |
| GDP@2004-01-02 | GDP | -0.028% | -0.9% | 755 |
| KOP@2006-02-01 | KOP | 0.028% | 0.8% | 2496 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00091 | 295.4% | 0.2703% | 0.8% |  |
| 2014-01-09 | ICPT@2004-01-02 | ICPT | -0.00088 | 281.1% | -0.2468% | -0.8% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00097 | 193.5% | -0.1870% | -0.6% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00078 | 230.9% | -0.1809% | -0.6% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | -0.00189 | 95.2% | -0.1798% | -0.5% |  |
| 2021-01-27 | GME@2004-01-02 | GME | -0.00121 | 134.8% | -0.1635% | -0.5% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00097 | 145.0% | 0.1412% | 0.4% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | 0.00109 | 119.6% | 0.1298% | 0.4% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | 0.00074 | 170.8% | 0.1269% | 0.4% |  |
| 2014-06-09 | IDIX@2004-07-22 | IDIX | -0.00053 | 229.0% | -0.1209% | -0.4% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.58 | 0.25 | 0.41 |

## Trials

Trials in this window, every evaluation counted: **4,300**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
