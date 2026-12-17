# r2_ps11_voltime_rev__mean

PS11 main with ADV = 63-session mean dollar volume (a normal week then sums to about 5; the median makes it about 6).

Family PS, catalogue idea PS11; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.92** |
| Sharpe, gross, unsmoothed | 0.92 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.71 / 0.71 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.93 / 0.93 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 70% / 12% / 2% |
| rank IC (1 session ahead), mean | 0.0004 |
| IC information ratio, annualised | 0.10 |
| IC t-stat (Newey-West, 10 lags) | 0.28 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0004 / 0.28 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.32 |
| best-net smoothing half-life (sessions) | 10 |
| Sharpe, gross, best-net half-life | 0.72 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.06 |
| Sharpe, net of 5 bps/side, best-gross half-life | -1.16 |
| Sharpe, net, traded one session later | -0.08 |
| Sharpe, net of the cost model ($100M) | -0.77 |
| annual return, net of 5 bps | 0.22% |
| daily turnover | 17.1% |
| cost-model cost a year | 5.22% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.55% / 1.09% |
| beta to the equal-weighted market | 0.07 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.89.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.92 | 0.72 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.92 | 0.72 |
| residual Sharpe after momentum and reversal | 0.71 | 0.35 |
| Sharpe, gross, returns clipped at ±30% | 0.93 | 0.73 |
| rank IC x 100 | 0.04 | 0.12 |
| IC t-stat | 0.28 | 0.60 |
| P&L t-stat, gross, unsmoothed | 2.32 | 1.95 |
| Sharpe, gross, best-net half-life | 0.72 | 0.45 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.06 | 0.01 |
| best-net half-life | 10 | 10 |
| style R² | 0.57 | 0.56 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.92 | **0.71** | 0.00 | 0.86 | 0.92 |
| unsmoothed (h0) | 0.92 | 0.71 | 0.00 | 0.86 | 0.92 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.36 | 0.37 | 0.07 | -0.14 | 0.06 | 0.26 | -0.28 | -0.61 | -0.08 | -0.27 | 0.14 | 0.26 | 0.16 | 0.06 | -0.04 | 0.57 | -0.95 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.16 | 0.92 | -3.92% | 6.78% | 53.8% |
| 2 | -0.39 | 0.81 | -1.34% | 3.93% | 31.2% |
| 5 | -0.10 | 0.76 | -0.38% | 2.84% | 22.6% |
| 10 | 0.06 | 0.72 | 0.22% | 2.16% | 17.1% |
| 20 | 0.04 | 0.52 | 0.14% | 1.61% | 12.8% |
| 40 | -0.09 | 0.26 | -0.38% | 1.21% | 9.6% |
| 60 | -0.18 | 0.12 | -0.79% | 1.04% | 8.3% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.04 | 0.02 | -0.04 | -0.15 | -0.11 | -0.06 | -0.09 | -0.05 | -0.04 | 0.06 | 0.08 | 0.01 | -0.08 | -0.15 | -0.07 | -0.03 | -0.03 | -0.04 | -0.09 | -0.12 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=10).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.16 | 2.32 | -2.16 | 2.32 | -2.16 | 1.57 | 0.46 |
| 2013 | 0.26 | 2.42 | -2.79 | 2.42 | -2.79 | 0.28 | -1.08 |
| 2014 | -0.31 | -0.50 | -3.83 | -0.50 | -3.83 | -0.60 | -1.46 |
| 2015 | -0.18 | 0.64 | -2.28 | 0.64 | -2.28 | -0.56 | -1.31 |
| 2016 | -0.31 | -0.23 | -3.35 | -0.23 | -3.35 | 1.41 | 0.49 |
| 2017 | 0.35 | 1.00 | -2.80 | 1.00 | -2.80 | 1.28 | 0.12 |
| 2018 | 0.28 | 1.42 | -2.07 | 1.42 | -2.07 | 0.18 | -0.83 |
| 2019 | -0.50 | -0.24 | -3.35 | -0.24 | -3.35 | 2.01 | 1.08 |
| 2020 | 0.68 | 2.19 | 1.28 | 2.19 | 1.28 | 1.02 | 0.72 |
| 2021 | -0.04 | 0.63 | -1.07 | 0.63 | -1.07 | 1.30 | 0.72 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.92

- Top 1% of name-days: 70% of the gross P&L (12% of the absolute contributions); top 10 names: 2%.
- Returns clipped at ±30%: gross Sharpe 0.93 (return a year 3.04% against 3.12%).
- Against the market: long side 1.70% a year (Sharpe 0.92), short side 1.42% (Sharpe 0.87; positive = its names lagged the market); long share 55%. Raw: long 9.56%, short -6.44%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 23% | 0.71% | 0.55 | 0.34 |
| mid | 42% | 1.30% | 0.95 | 0.34 |
| high | 36% | 1.11% | 0.83 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | -0.034% | -1.1% | 2285 |
| CVI@2007-10-23 | CVI | -0.030% | -1.0% | 2517 |
| CENX@2004-01-02 | CENX | 0.029% | 0.9% | 2078 |
| VRX@2004-01-02 | BHC | 0.029% | 0.9% | 2517 |
| BWS@2004-01-02 | CAL | 0.029% | 0.9% | 2517 |
| GCO@2004-01-02 | GCO | 0.027% | 0.9% | 2517 |
| MXWL@2004-01-02 | MXWL | -0.027% | -0.9% | 901 |
| NAHC@2005-04-21 | HOLI | 0.026% | 0.8% | 2390 |
| CWEI@2004-01-02 |  | -0.025% | -0.8% | 1337 |
| MGNX@2013-10-10 | MGNX | 0.025% | 0.8% | 1742 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00102 | 171.6% | 0.1749% | 0.6% |  |
| 2014-06-09 | IDIX@2004-07-22 | IDIX | -0.00075 | 229.0% | -0.1708% | -0.5% |  |
| 2014-01-09 | ICPT@2004-01-02 | ICPT | -0.00057 | 281.1% | -0.1614% | -0.5% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00096 | 145.0% | 0.1393% | 0.4% |  |
| 2016-06-29 | TSRO@2012-06-28 | TSRO | -0.00110 | 108.0% | -0.1191% | -0.4% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | 0.00096 | 119.6% | 0.1149% | 0.4% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | -0.00056 | 199.7% | -0.1123% | -0.4% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00038 | 295.4% | 0.1117% | 0.4% |  |
| 2016-11-11 | PTCT@2013-06-20 | PTCT | 0.00120 | 88.3% | 0.1060% | 0.3% |  |
| 2012-01-09 | INHX@2004-06-04 | INHX | 0.00075 | 140.1% | 0.1057% | 0.3% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.19 | 0.04 | 0.23 |

## Trials

Trials in this window, every evaluation counted: **4,272**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
