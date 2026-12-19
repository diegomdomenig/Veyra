# r2_fq86_fscore__cont_mkt

__cont neutralised to market and styles instead of industry.

Family FU-Q, catalogue idea FQ86; neutralisation: market+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.22** |
| Sharpe, gross, unsmoothed | 0.22 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.02 / 0.02 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.36 / 0.36 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -334% / 11% / 3% |
| rank IC (1 session ahead), mean | 0.0075 |
| IC information ratio, annualised | 2.02 |
| IC t-stat (Newey-West, 10 lags) | 6.46 |
| years with positive IC | 90% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0075 / 6.46 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.73 |
| best-net smoothing half-life (sessions) | 0 |
| Sharpe, gross, best-net half-life | 0.22 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.03 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.03 |
| Sharpe, net, traded one session later | -0.08 |
| Sharpe, net of the cost model ($100M) | -0.33 |
| annual return, net of 5 bps | -0.08% |
| daily turnover | 3.0% |
| cost-model cost a year | 1.14% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.47% / 0.07% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 76% |

## Two neutralisations

Headline: **market+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: market. Correlation of their daily gross P&L: 0.81.

| metric | **market+style** (headline) | market |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.22 | -0.03 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.22 | -0.03 |
| residual Sharpe after momentum and reversal | 0.02 | -0.04 |
| Sharpe, gross, returns clipped at ±30% | 0.36 | 0.09 |
| rank IC x 100 | 0.75 | 0.90 |
| IC t-stat | 6.46 | 6.05 |
| P&L t-stat, gross, unsmoothed | 0.73 | -0.11 |
| Sharpe, gross, best-net half-life | 0.22 | -0.03 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.03 | -0.22 |
| best-net half-life | 0 | 0 |
| style R² | 0.44 | 0.59 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (market+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.22 | **0.02** | 0.17 | 0.01 | 0.15 |
| unsmoothed (h0) | 0.22 | 0.02 | 0.17 | 0.01 | 0.15 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.01 | -0.11 | -0.17 | -0.01 | 0.01 | -0.04 | 0.34 | -0.04 | 0.06 | 0.23 | -0.11 | -0.09 | 0.38 | 0.00 | 0.16 | 0.44 | -0.70 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.03 | 0.22 | -0.08% | 0.38% | 3.0% |
| 2 | -0.07 | 0.16 | -0.18% | 0.34% | 2.7% |
| 5 | -0.11 | 0.12 | -0.28% | 0.32% | 2.6% |
| 10 | -0.14 | 0.09 | -0.35% | 0.31% | 2.4% |
| 20 | -0.17 | 0.05 | -0.42% | 0.29% | 2.3% |
| 40 | -0.15 | 0.07 | -0.35% | 0.28% | 2.2% |
| 60 | -0.13 | 0.08 | -0.32% | 0.27% | 2.2% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.75 | 0.73 | 0.71 | 0.69 | 0.69 | 0.68 | 0.66 | 0.66 | 0.64 | 0.62 | 0.62 | 0.62 | 0.61 | 0.61 | 0.61 | 0.60 | 0.60 | 0.59 | 0.58 | 0.59 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=0).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.72 | -0.51 | -0.93 | -0.51 | -0.93 | -0.51 | -0.93 |
| 2013 | 0.82 | 0.70 | 0.27 | 0.70 | 0.27 | 0.70 | 0.27 |
| 2014 | 0.81 | -0.17 | -0.51 | -0.17 | -0.51 | -0.17 | -0.51 |
| 2015 | 0.82 | 0.53 | 0.21 | 0.53 | 0.21 | 0.53 | 0.21 |
| 2016 | 0.25 | -0.61 | -0.90 | -0.61 | -0.90 | -0.61 | -0.90 |
| 2017 | 1.28 | 0.71 | 0.42 | 0.71 | 0.42 | 0.71 | 0.42 |
| 2018 | 1.24 | 1.36 | 1.08 | 1.36 | 1.08 | 1.36 | 1.08 |
| 2019 | -0.27 | -2.54 | -2.85 | -2.54 | -2.85 | -2.54 | -2.85 |
| 2020 | 0.12 | -0.54 | -0.70 | -0.54 | -0.70 | -0.54 | -0.70 |
| 2021 | 1.77 | 2.47 | 2.29 | 2.47 | 2.29 | 2.47 | 2.29 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.22

- Top 1% of name-days: -334% of the gross P&L (11% of the absolute contributions); top 10 names: 3%.
- Returns clipped at ±30%: gross Sharpe 0.36 (return a year 0.87% against 0.55%).
- Against the market: long side 0.47% a year (Sharpe 0.28), short side 0.07% (Sharpe 0.05; positive = its names lagged the market); long share 86%. Raw: long 8.34%, short -7.79%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 1% | 0.01% | 0.01 | 0.31 |
| mid | 57% | 0.32% | 0.28 | 0.34 |
| high | 42% | 0.23% | 0.20 | 0.35 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| AVII@2004-01-02 | SRPT | -0.068% | -12.4% | 2328 |
| NFLX@2004-01-02 | NFLX | -0.061% | -11.0% | 2517 |
| ALNY@2004-05-28 | ALNY | -0.060% | -10.9% | 2517 |
| GME@2004-01-02 | GME | 0.049% | 8.9% | 2285 |
| NBIX@2004-01-02 | NBIX | -0.047% | -8.5% | 2392 |
| ENPH@2012-03-30 | ENPH | 0.045% | 8.1% | 989 |
| FLGT@2016-09-29 | FLGT | 0.043% | 7.8% | 442 |
| CROX@2006-02-08 | CROX | 0.041% | 7.4% | 2417 |
| NVDA@2004-01-02 | NVDA | 0.039% | 7.0% | 2517 |
| SPWRA@2008-09-30 | SPWR | 0.039% | 7.0% | 2331 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-10-03 | AVII@2004-01-02 | SRPT | -0.00142 | 199.7% | -0.2846% | -5.1% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00130 | 171.6% | -0.2238% | -4.0% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00071 | 295.4% | -0.2094% | -3.8% |  |
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00073 | 281.1% | -0.2054% | -3.7% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | -0.00119 | 170.8% | -0.2025% | -3.7% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | -0.00098 | 172.2% | -0.1686% | -3.0% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00080 | 193.5% | -0.1556% | -2.8% |  |
| 2014-10-06 | SOLR@2008-07-24 | GTAT | -0.00155 | -92.8% | 0.1439% | 2.6% | yes |
| 2021-01-27 | GME@2004-01-02 | GME | 0.00106 | 134.8% | 0.1431% | 2.6% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00061 | 230.9% | -0.1414% | -2.6% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.64 | 0.83 | 0.81 |

## Trials

Trials in this window, every evaluation counted: **84,107**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
