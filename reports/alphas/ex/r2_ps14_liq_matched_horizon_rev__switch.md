# r2_ps14_liq_matched_horizon_rev__switch

Hard switch by slow tercile, to t-1: -Z_10 in the fastest third, -Z_5 in the middle, -Z_2 in the slowest.

Family PS, catalogue idea PS14; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.75** |
| Sharpe, gross, unsmoothed | 0.75 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.09 / 0.09 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.80 / 0.80 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 63% / 12% / -1% |
| rank IC (1 session ahead), mean | 0.0005 |
| IC information ratio, annualised | 0.12 |
| IC t-stat (Newey-West, 10 lags) | 0.34 |
| years with positive IC | 60% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0005 / 0.34 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.93 |
| best-net smoothing half-life (sessions) | 10 |
| Sharpe, gross, best-net half-life | 0.65 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.03 |
| Sharpe, net of 5 bps/side, best-gross half-life | -1.76 |
| Sharpe, net, traded one session later | -0.06 |
| Sharpe, net of the cost model ($100M) | -0.76 |
| annual return, net of 5 bps | 0.13% |
| daily turnover | 17.7% |
| cost-model cost a year | 5.44% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.29% / 1.32% |
| beta to the equal-weighted market | 0.07 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.91.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.75 | 0.53 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.75 | 0.53 |
| residual Sharpe after momentum and reversal | 0.09 | -0.20 |
| Sharpe, gross, returns clipped at ±30% | 0.80 | 0.58 |
| rank IC x 100 | 0.05 | 0.10 |
| IC t-stat | 0.34 | 0.58 |
| P&L t-stat, gross, unsmoothed | 1.93 | 1.50 |
| Sharpe, gross, best-net half-life | 0.65 | 0.42 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.03 | -0.01 |
| best-net half-life | 10 | 10 |
| style R² | 0.53 | 0.52 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.75 | **0.09** | -0.03 | 0.84 | 0.86 |
| unsmoothed (h0) | 0.75 | 0.09 | -0.03 | 0.84 | 0.86 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.35 | 0.37 | 0.02 | -0.12 | 0.07 | 0.25 | -0.30 | -0.54 | -0.06 | -0.31 | 0.17 | 0.28 | 0.19 | 0.20 | -0.04 | 0.53 | -0.86 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.76 | 0.75 | -5.94% | 8.20% | 65.1% |
| 2 | -0.51 | 0.73 | -1.88% | 4.32% | 34.3% |
| 5 | -0.13 | 0.71 | -0.51% | 2.99% | 23.8% |
| 10 | 0.03 | 0.65 | 0.13% | 2.23% | 17.7% |
| 20 | -0.01 | 0.43 | -0.04% | 1.66% | 13.1% |
| 40 | -0.15 | 0.16 | -0.73% | 1.25% | 9.9% |
| 60 | -0.25 | 0.02 | -1.24% | 1.08% | 8.5% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.05 | 0.09 | 0.02 | -0.08 | -0.08 | -0.05 | -0.06 | -0.07 | -0.06 | 0.05 | 0.11 | 0.01 | -0.03 | -0.12 | -0.04 | 0.02 | -0.03 | -0.06 | -0.07 | -0.10 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=10).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.33 | 2.63 | -3.02 | 2.63 | -3.02 | 2.13 | 1.12 |
| 2013 | 0.03 | 0.89 | -5.67 | 0.89 | -5.67 | -0.82 | -1.98 |
| 2014 | -0.21 | -0.89 | -4.71 | -0.89 | -4.71 | -0.84 | -1.57 |
| 2015 | -0.24 | -0.10 | -3.68 | -0.10 | -3.68 | -0.65 | -1.32 |
| 2016 | -0.23 | 0.23 | -3.64 | 0.23 | -3.64 | 1.76 | 0.94 |
| 2017 | 0.32 | 1.01 | -3.76 | 1.01 | -3.76 | 0.94 | -0.06 |
| 2018 | 0.25 | 1.84 | -2.86 | 1.84 | -2.86 | 0.05 | -0.90 |
| 2019 | -0.44 | -0.79 | -4.85 | -0.79 | -4.85 | 1.73 | 0.88 |
| 2020 | 0.62 | 1.87 | 0.81 | 1.87 | 0.81 | 1.10 | 0.80 |
| 2021 | 0.05 | 0.74 | -1.38 | 0.74 | -1.38 | 1.14 | 0.60 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.75

- Top 1% of name-days: 63% of the gross P&L (12% of the absolute contributions); top 10 names: -1%.
- Returns clipped at ±30%: gross Sharpe 0.80 (return a year 2.61% against 2.51%).
- Against the market: long side 1.29% a year (Sharpe 0.72), short side 1.23% (Sharpe 0.73; positive = its names lagged the market); long share 51%. Raw: long 9.17%, short -6.65%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 30% | 0.76% | 0.61 | 0.33 |
| mid | 42% | 1.05% | 0.75 | 0.34 |
| high | 28% | 0.71% | 0.53 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | -0.038% | -1.5% | 2285 |
| ITCI@2014-01-31 | ITCI | -0.029% | -1.1% | 1595 |
| INSM@2004-01-02 | INSM | 0.028% | 1.1% | 2054 |
| GCO@2004-01-02 | GCO | 0.026% | 1.0% | 2517 |
| HOLI@2008-08-01 | HOLI | 0.025% | 1.0% | 2390 |
| MXWL@2004-01-02 | MXWL | -0.024% | -1.0% | 901 |
| COKE@2004-01-02 | COKE | -0.022% | -0.9% | 2517 |
| CLF@2004-01-02 | CLF | -0.022% | -0.9% | 2223 |
| ACAT@2004-01-02 |  | 0.021% | 0.9% | 1241 |
| HRTX@2014-01-23 | HRTX | 0.021% | 0.9% | 1616 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00081 | 281.1% | -0.2276% | -0.9% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00095 | 193.5% | -0.1844% | -0.7% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | 0.00104 | 172.2% | 0.1786% | 0.7% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00101 | 171.6% | 0.1725% | 0.7% |  |
| 2021-01-27 | GME@2004-01-02 | GME | -0.00111 | 134.8% | -0.1503% | -0.6% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00095 | 145.0% | 0.1370% | 0.5% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | -0.00140 | 95.2% | -0.1336% | -0.5% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00040 | 295.4% | 0.1176% | 0.5% |  |
| 2013-07-15 | LEAP@2005-06-29 | LEAP | -0.00102 | 112.4% | -0.1142% | -0.5% |  |
| 2016-06-29 | TSRO@2012-06-28 | TSRO | -0.00102 | 108.0% | -0.1098% | -0.4% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.15 | 0.07 | 0.18 |

## Trials

Trials in this window, every evaluation counted: **10,390**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
