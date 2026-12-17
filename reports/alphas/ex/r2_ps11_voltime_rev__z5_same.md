# r2_ps11_voltime_rev__z5_same

-Z_5 to t-1 only where the clocks agree (|av_5| <= 0.5) (control).

Family PS, catalogue idea PS11; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.83** |
| Sharpe, gross, unsmoothed | 0.83 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.41 / 0.41 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.85 / 0.85 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 65% / 12% / 1% |
| rank IC (1 session ahead), mean | 0.0004 |
| IC information ratio, annualised | 0.11 |
| IC t-stat (Newey-West, 10 lags) | 0.31 |
| years with positive IC | 60% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0005 / 0.34 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.01 |
| best-net smoothing half-life (sessions) | 20 |
| Sharpe, gross, best-net half-life | 0.51 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.01 |
| Sharpe, net of 5 bps/side, best-gross half-life | -1.66 |
| Sharpe, net, traded one session later | -0.12 |
| Sharpe, net of the cost model ($100M) | -0.64 |
| annual return, net of 5 bps | -0.05% |
| daily turnover | 13.4% |
| cost-model cost a year | 4.01% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.30% / 0.60% |
| beta to the equal-weighted market | 0.06 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.89.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.83 | 0.69 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.83 | 0.69 |
| residual Sharpe after momentum and reversal | 0.41 | 0.27 |
| Sharpe, gross, returns clipped at ±30% | 0.85 | 0.70 |
| rank IC x 100 | 0.04 | 0.15 |
| IC t-stat | 0.31 | 0.79 |
| P&L t-stat, gross, unsmoothed | 2.01 | 1.75 |
| Sharpe, gross, best-net half-life | 0.51 | 0.35 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.01 | -0.01 |
| best-net half-life | 20 | 20 |
| style R² | 0.56 | 0.58 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.83 | **0.41** | 0.01 | 0.89 | 0.95 |
| unsmoothed (h0) | 0.83 | 0.41 | 0.01 | 0.89 | 0.95 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.31 | 0.35 | 0.02 | -0.12 | 0.05 | 0.23 | -0.45 | -0.48 | -0.17 | -0.26 | 0.20 | 0.31 | 0.22 | 0.09 | -0.11 | 0.56 | -0.77 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.66 | 0.83 | -5.68% | 8.26% | 65.6% |
| 2 | -0.62 | 0.74 | -2.13% | 4.43% | 35.1% |
| 5 | -0.26 | 0.71 | -0.90% | 3.09% | 24.5% |
| 10 | -0.05 | 0.67 | -0.16% | 2.29% | 18.2% |
| 20 | -0.01 | 0.51 | -0.05% | 1.69% | 13.4% |
| 40 | -0.10 | 0.28 | -0.39% | 1.26% | 10.0% |
| 60 | -0.17 | 0.15 | -0.72% | 1.08% | 8.6% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.04 | 0.06 | 0.01 | -0.07 | -0.13 | -0.12 | -0.11 | -0.04 | 0.03 | 0.08 | 0.07 | 0.03 | -0.02 | -0.09 | -0.06 | -0.03 | -0.11 | -0.11 | -0.10 | -0.04 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=20).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.27 | 2.12 | -3.23 | 2.12 | -3.23 | 1.85 | 1.05 |
| 2013 | 0.45 | 3.03 | -2.95 | 3.03 | -2.95 | 0.17 | -0.81 |
| 2014 | -0.19 | -0.81 | -4.63 | -0.81 | -4.63 | -0.94 | -1.55 |
| 2015 | -0.18 | 0.55 | -2.94 | 0.55 | -2.94 | -1.04 | -1.57 |
| 2016 | -0.39 | -0.52 | -4.04 | -0.52 | -4.04 | 1.71 | 0.97 |
| 2017 | 0.28 | 1.11 | -3.40 | 1.11 | -3.40 | 0.74 | -0.09 |
| 2018 | 0.11 | 0.93 | -3.06 | 0.93 | -3.06 | -0.15 | -0.86 |
| 2019 | -0.53 | -0.64 | -4.39 | -0.64 | -4.39 | 1.90 | 1.19 |
| 2020 | 0.51 | 2.04 | 0.98 | 2.04 | 0.98 | 0.63 | 0.38 |
| 2021 | 0.12 | 0.78 | -1.39 | 0.78 | -1.39 | 1.18 | 0.67 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.83

- Top 1% of name-days: 65% of the gross P&L (12% of the absolute contributions); top 10 names: 1%.
- Returns clipped at ±30%: gross Sharpe 0.85 (return a year 2.82% against 2.83%).
- Against the market: long side 1.66% a year (Sharpe 0.86), short side 1.17% (Sharpe 0.71; positive = its names lagged the market); long share 59%. Raw: long 9.52%, short -6.69%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 19% | 0.53% | 0.41 | 0.33 |
| mid | 41% | 1.17% | 0.83 | 0.33 |
| high | 40% | 1.13% | 0.81 | 0.34 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| UNFI@2004-01-02 | UNFI | -0.040% | -1.4% | 2037 |
| CWEI@2004-01-02 | CWEI | -0.032% | -1.1% | 956 |
| ICPT@2004-01-02 | ICPT | -0.030% | -1.1% | 1581 |
| CENX@2004-01-02 | CENX | 0.030% | 1.1% | 1787 |
| MGNX@2013-10-10 | MGNX | 0.029% | 1.0% | 1412 |
| VRX@2004-01-02 | BHC | 0.028% | 1.0% | 1938 |
| NAHC@2005-04-21 | HOLI | 0.027% | 0.9% | 1836 |
| GCO@2004-01-02 | GCO | 0.027% | 0.9% | 2158 |
| KOS@2011-05-11 | KOS | -0.026% | -0.9% | 1601 |
| BWS@2004-01-02 | CAL | 0.026% | 0.9% | 2118 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2004-01-02 | ICPT | -0.00089 | 281.1% | -0.2490% | -0.9% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00107 | 171.6% | 0.1831% | 0.6% |  |
| 2014-06-09 | IDIX@2004-07-22 | IDIX | -0.00064 | 229.0% | -0.1458% | -0.5% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | -0.00069 | 199.7% | -0.1377% | -0.5% |  |
| 2016-11-11 | PTCT@2013-06-20 | PTCT | 0.00152 | 88.3% | 0.1341% | 0.5% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00091 | 145.0% | 0.1319% | 0.5% |  |
| 2021-08-23 | TRIL@2014-12-19 | TRIL | -0.00068 | 188.8% | -0.1286% | -0.5% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | 0.00105 | 119.6% | 0.1255% | 0.4% |  |
| 2021-07-26 | DNJR@2018-03-20 | BTBT | 0.00112 | 109.7% | 0.1231% | 0.4% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00049 | 230.9% | 0.1137% | 0.4% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.15 | 0.01 | 0.26 |

## Trials

Trials in this window, every evaluation counted: **4,188**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
