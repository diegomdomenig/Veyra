# r2_ps11_voltime_rev__mean

PS11 main with ADV = 63-session mean dollar volume (a normal week then sums to about 5; the median makes it about 6).

Family PS, catalogue idea PS11; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.94** |
| Sharpe, gross, unsmoothed | 0.94 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.66 / 0.66 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.94 / 0.94 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 70% / 12% / 1% |
| rank IC (1 session ahead), mean | 0.0003 |
| IC information ratio, annualised | 0.08 |
| IC t-stat (Newey-West, 10 lags) | 0.22 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0003 / 0.22 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.34 |
| best-net smoothing half-life (sessions) | 10 |
| Sharpe, gross, best-net half-life | 0.72 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.06 |
| Sharpe, net of 5 bps/side, best-gross half-life | -1.16 |
| Sharpe, net, traded one session later | -0.08 |
| Sharpe, net of the cost model ($100M) | -0.81 |
| annual return, net of 5 bps | 0.21% |
| daily turnover | 17.1% |
| cost-model cost a year | 5.30% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.54% / 1.07% |
| beta to the equal-weighted market | 0.07 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.89.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.94 | 0.73 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.94 | 0.73 |
| residual Sharpe after momentum and reversal | 0.66 | 0.32 |
| Sharpe, gross, returns clipped at ±30% | 0.94 | 0.73 |
| rank IC x 100 | 0.03 | 0.10 |
| IC t-stat | 0.22 | 0.53 |
| P&L t-stat, gross, unsmoothed | 2.34 | 1.96 |
| Sharpe, gross, best-net half-life | 0.72 | 0.46 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.06 | 0.01 |
| best-net half-life | 10 | 10 |
| style R² | 0.57 | 0.56 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.94 | **0.66** | 0.00 | 0.86 | 0.92 |
| unsmoothed (h0) | 0.94 | 0.66 | 0.00 | 0.86 | 0.92 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.36 | 0.37 | 0.06 | -0.13 | 0.07 | 0.28 | -0.27 | -0.60 | -0.07 | -0.29 | 0.16 | 0.26 | 0.16 | 0.18 | -0.03 | 0.57 | -0.96 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.16 | 0.94 | -3.89% | 6.78% | 53.8% |
| 2 | -0.37 | 0.83 | -1.30% | 3.92% | 31.1% |
| 5 | -0.10 | 0.76 | -0.37% | 2.84% | 22.6% |
| 10 | 0.06 | 0.72 | 0.21% | 2.16% | 17.1% |
| 20 | 0.04 | 0.53 | 0.13% | 1.61% | 12.8% |
| 40 | -0.09 | 0.27 | -0.35% | 1.21% | 9.6% |
| 60 | -0.18 | 0.12 | -0.76% | 1.04% | 8.3% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.03 | 0.02 | -0.04 | -0.15 | -0.12 | -0.07 | -0.09 | -0.04 | -0.04 | 0.05 | 0.08 | 0.01 | -0.08 | -0.15 | -0.07 | -0.04 | -0.02 | -0.03 | -0.08 | -0.11 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=10).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.20 | 2.40 | -2.16 | 2.40 | -2.16 | 1.71 | 0.59 |
| 2013 | 0.22 | 2.38 | -2.83 | 2.38 | -2.83 | 0.15 | -1.21 |
| 2014 | -0.33 | -0.48 | -3.82 | -0.48 | -3.82 | -0.53 | -1.39 |
| 2015 | -0.21 | 0.62 | -2.30 | 0.62 | -2.30 | -0.64 | -1.38 |
| 2016 | -0.38 | -0.33 | -3.45 | -0.33 | -3.45 | 1.38 | 0.46 |
| 2017 | 0.33 | 1.08 | -2.71 | 1.08 | -2.71 | 1.28 | 0.12 |
| 2018 | 0.31 | 1.47 | -2.04 | 1.47 | -2.04 | 0.22 | -0.79 |
| 2019 | -0.50 | -0.22 | -3.32 | -0.22 | -3.32 | 2.12 | 1.18 |
| 2020 | 0.71 | 2.25 | 1.33 | 2.25 | 1.33 | 1.03 | 0.73 |
| 2021 | -0.03 | 0.61 | -1.11 | 0.61 | -1.11 | 1.24 | 0.64 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.94

- Top 1% of name-days: 70% of the gross P&L (12% of the absolute contributions); top 10 names: 1%.
- Returns clipped at ±30%: gross Sharpe 0.94 (return a year 3.05% against 3.14%).
- Against the market: long side 1.72% a year (Sharpe 0.94), short side 1.43% (Sharpe 0.89; positive = its names lagged the market); long share 55%. Raw: long 9.60%, short -6.46%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 23% | 0.71% | 0.56 | 0.34 |
| mid | 42% | 1.32% | 0.95 | 0.34 |
| high | 35% | 1.11% | 0.83 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | -0.035% | -1.1% | 2285 |
| CVI@2007-10-23 | CVI | -0.029% | -0.9% | 2517 |
| VRX@2004-01-02 | BHC | 0.029% | 0.9% | 2517 |
| BWS@2004-01-02 | CAL | 0.029% | 0.9% | 2517 |
| GCO@2004-01-02 | GCO | 0.028% | 0.9% | 2517 |
| MXWL@2004-01-02 | MXWL | -0.027% | -0.9% | 901 |
| CENX@2004-01-02 | CENX | 0.027% | 0.8% | 1972 |
| CWEI@2004-01-02 |  | -0.026% | -0.8% | 1337 |
| HOLI@2008-08-01 | HOLI | 0.025% | 0.8% | 2390 |
| MGNX@2013-10-10 | MGNX | 0.025% | 0.8% | 1742 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00100 | 171.6% | 0.1712% | 0.5% |  |
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00055 | 281.1% | -0.1546% | -0.5% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00096 | 145.0% | 0.1396% | 0.4% |  |
| 2016-06-29 | TSRO@2012-06-28 | TSRO | -0.00110 | 108.0% | -0.1186% | -0.4% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | 0.00069 | 172.2% | 0.1184% | 0.4% |  |
| 2012-01-09 | INHX@2004-06-04 | INHX | 0.00082 | 140.1% | 0.1149% | 0.4% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | 0.00096 | 119.6% | 0.1147% | 0.4% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00039 | 295.4% | 0.1142% | 0.4% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | -0.00055 | 199.7% | -0.1098% | -0.3% |  |
| 2016-11-11 | PTCT@2013-06-20 | PTCT | 0.00120 | 88.3% | 0.1060% | 0.3% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.22 | 0.05 | 0.24 |

## Trials

Trials in this window, every evaluation counted: **9,228**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
