# r2_ps11_voltime_rev__same

PS11 main only where the clocks agree (|av_5| <= 0.5), neutral elsewhere.

Family PS, catalogue idea PS11; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.94** |
| Sharpe, gross, unsmoothed | 0.94 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.70 / 0.70 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.95 / 0.95 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 62% / 12% / 2% |
| rank IC (1 session ahead), mean | 0.0010 |
| IC information ratio, annualised | 0.25 |
| IC t-stat (Newey-West, 10 lags) | 0.72 |
| years with positive IC | 60% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0010 / 0.70 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.38 |
| best-net smoothing half-life (sessions) | 20 |
| Sharpe, gross, best-net half-life | 0.55 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.01 |
| Sharpe, net of 5 bps/side, best-gross half-life | -1.52 |
| Sharpe, net, traded one session later | -0.11 |
| Sharpe, net of the cost model ($100M) | -0.63 |
| annual return, net of 5 bps | 0.05% |
| daily turnover | 13.4% |
| cost-model cost a year | 4.01% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.34% / 0.66% |
| beta to the equal-weighted market | 0.06 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.89.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.94 | 0.75 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.94 | 0.75 |
| residual Sharpe after momentum and reversal | 0.70 | 0.44 |
| Sharpe, gross, returns clipped at ±30% | 0.95 | 0.76 |
| rank IC x 100 | 0.10 | 0.20 |
| IC t-stat | 0.72 | 1.10 |
| P&L t-stat, gross, unsmoothed | 2.38 | 2.07 |
| Sharpe, gross, best-net half-life | 0.55 | 0.38 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.01 | 0.02 |
| best-net half-life | 20 | 20 |
| style R² | 0.59 | 0.59 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.94 | **0.70** | 0.00 | 0.83 | 0.90 |
| unsmoothed (h0) | 0.94 | 0.70 | 0.00 | 0.83 | 0.90 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.32 | 0.36 | 0.03 | -0.13 | 0.06 | 0.22 | -0.46 | -0.49 | -0.18 | -0.27 | 0.20 | 0.31 | 0.22 | 0.09 | -0.11 | 0.59 | -0.75 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.52 | 0.94 | -4.97% | 7.81% | 62.0% |
| 2 | -0.55 | 0.83 | -1.85% | 4.38% | 34.8% |
| 5 | -0.22 | 0.75 | -0.75% | 3.09% | 24.5% |
| 10 | -0.02 | 0.71 | -0.06% | 2.30% | 18.2% |
| 20 | 0.01 | 0.55 | 0.05% | 1.69% | 13.4% |
| 40 | -0.07 | 0.32 | -0.28% | 1.26% | 10.0% |
| 60 | -0.15 | 0.18 | -0.59% | 1.07% | 8.5% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.10 | 0.05 | -0.00 | -0.13 | -0.10 | -0.07 | -0.13 | -0.06 | -0.01 | 0.11 | 0.13 | 0.03 | -0.06 | -0.15 | -0.09 | -0.06 | -0.08 | -0.07 | -0.12 | -0.10 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=20).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.27 | 2.38 | -2.76 | 2.38 | -2.76 | 1.61 | 0.78 |
| 2013 | 0.42 | 2.95 | -3.00 | 2.95 | -3.00 | 0.40 | -0.64 |
| 2014 | -0.18 | -0.39 | -4.37 | -0.39 | -4.37 | -0.79 | -1.45 |
| 2015 | -0.02 | 0.95 | -2.48 | 0.95 | -2.48 | -0.94 | -1.48 |
| 2016 | -0.21 | -0.19 | -3.68 | -0.19 | -3.68 | 1.71 | 0.94 |
| 2017 | 0.29 | 1.09 | -3.29 | 1.09 | -3.29 | 0.74 | -0.12 |
| 2018 | 0.15 | 0.79 | -3.13 | 0.79 | -3.13 | -0.22 | -0.94 |
| 2019 | -0.46 | -0.58 | -4.19 | -0.58 | -4.19 | 2.08 | 1.36 |
| 2020 | 0.68 | 2.23 | 1.17 | 2.23 | 1.17 | 0.68 | 0.43 |
| 2021 | 0.03 | 0.60 | -1.45 | 0.60 | -1.45 | 1.23 | 0.70 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.94

- Top 1% of name-days: 62% of the gross P&L (12% of the absolute contributions); top 10 names: 2%.
- Returns clipped at ±30%: gross Sharpe 0.95 (return a year 3.02% against 3.08%).
- Against the market: long side 1.79% a year (Sharpe 0.95), short side 1.29% (Sharpe 0.82; positive = its names lagged the market); long share 58%. Raw: long 9.65%, short -6.57%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 26% | 0.80% | 0.63 | 0.33 |
| mid | 38% | 1.17% | 0.86 | 0.33 |
| high | 36% | 1.11% | 0.83 | 0.34 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| VRX@2004-01-02 | BHC | 0.035% | 1.1% | 1938 |
| CENX@2004-01-02 | CENX | 0.033% | 1.1% | 1787 |
| GCO@2004-01-02 | GCO | 0.033% | 1.1% | 2158 |
| CVI@2007-10-23 | CVI | -0.033% | -1.1% | 2237 |
| CWEI@2004-01-02 | CWEI | -0.030% | -1.0% | 956 |
| UNFI@2004-01-02 | UNFI | -0.029% | -0.9% | 2037 |
| SIGY@2004-01-02 | SIG | 0.029% | 0.9% | 2031 |
| LCI@2004-01-02 | LCI | 0.029% | 0.9% | 1321 |
| BLUE@2013-06-19 | BLUE | -0.028% | -0.9% | 1474 |
| CSTM@2013-05-23 | CSTM | 0.028% | 0.9% | 1347 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00119 | 171.6% | 0.2037% | 0.7% |  |
| 2014-01-09 | ICPT@2004-01-02 | ICPT | -0.00061 | 281.1% | -0.1718% | -0.6% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00106 | 145.0% | 0.1536% | 0.5% |  |
| 2016-06-29 | TSRO@2012-06-28 | TSRO | -0.00127 | 108.0% | -0.1369% | -0.4% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | 0.00112 | 119.6% | 0.1335% | 0.4% |  |
| 2021-07-26 | DNJR@2018-03-20 | BTBT | 0.00114 | 109.7% | 0.1255% | 0.4% |  |
| 2014-10-13 | SOLR@2008-07-24 | GTAT | -0.00214 | -51.9% | 0.1108% | 0.4% |  |
| 2014-06-09 | IDIX@2004-07-22 | IDIX | -0.00048 | 229.0% | -0.1101% | -0.4% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | -0.00054 | 199.7% | -0.1083% | -0.4% |  |
| 2020-12-14 | ARVN@2018-09-27 | ARVN | -0.00106 | 95.1% | -0.1012% | -0.3% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.05 | 0.06 | 0.27 |

## Trials

Trials in this window, every evaluation counted: **4,174**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
