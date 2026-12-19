# r2_fc63_asset_growth_by_funding__cfo_ms

__cfo neutralised to market + style instead of industry (funding mix differs by industry).

Family FU-C, catalogue idea FC63; neutralisation: market+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.35** |
| Sharpe, gross, unsmoothed | 0.35 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.32 / 0.32 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.48 / 0.48 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -211% / 12% / -12% |
| rank IC (1 session ahead), mean | 0.0048 |
| IC information ratio, annualised | 1.66 |
| IC t-stat (Newey-West, 10 lags) | 5.50 |
| years with positive IC | 90% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0072 / 5.90 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.12 |
| best-net smoothing half-life (sessions) | 0 |
| Sharpe, gross, best-net half-life | 0.35 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.12 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.12 |
| Sharpe, net, traded one session later | 0.03 |
| Sharpe, net of the cost model ($100M) | -0.19 |
| annual return, net of 5 bps | 0.34% |
| daily turnover | 3.3% |
| cost-model cost a year | 1.30% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.82% / 0.17% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 100% |

## Two neutralisations

Headline: **market+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: market. Correlation of their daily gross P&L: 0.87.

| metric | **market+style** (headline) | market |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.35 | 0.28 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.35 | 0.28 |
| residual Sharpe after momentum and reversal | 0.32 | 0.38 |
| Sharpe, gross, returns clipped at ±30% | 0.48 | 0.40 |
| rank IC x 100 | 0.48 | 0.55 |
| IC t-stat | 5.50 | 5.18 |
| P&L t-stat, gross, unsmoothed | 1.12 | 0.85 |
| Sharpe, gross, best-net half-life | 0.35 | 0.28 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.12 | 0.10 |
| best-net half-life | 0 | 0 |
| style R² | 0.27 | 0.45 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (market+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.35 | **0.32** | 0.04 | -0.01 | 0.01 |
| unsmoothed (h0) | 0.35 | 0.32 | 0.04 | -0.01 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.07 | -0.13 | -0.26 | 0.04 | 0.00 | -0.13 | 0.05 | 0.00 | -0.08 | 0.21 | -0.03 | -0.01 | 0.43 | 0.05 | -0.03 | 0.27 | -0.20 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.12 | 0.35 | 0.34% | 0.41% | 3.3% |
| 2 | 0.02 | 0.24 | 0.07% | 0.37% | 3.0% |
| 5 | -0.02 | 0.19 | -0.07% | 0.36% | 2.8% |
| 10 | -0.05 | 0.16 | -0.14% | 0.34% | 2.7% |
| 20 | -0.05 | 0.15 | -0.14% | 0.32% | 2.5% |
| 40 | -0.01 | 0.19 | -0.02% | 0.30% | 2.4% |
| 60 | 0.03 | 0.22 | 0.09% | 0.29% | 2.3% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.48 | 0.45 | 0.43 | 0.43 | 0.42 | 0.41 | 0.40 | 0.40 | 0.39 | 0.38 | 0.38 | 0.37 | 0.38 | 0.37 | 0.37 | 0.37 | 0.36 | 0.36 | 0.36 | 0.36 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=0).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.16 | -0.59 | -0.97 | -0.59 | -0.97 | -0.59 | -0.97 |
| 2013 | 0.37 | 0.62 | 0.30 | 0.62 | 0.30 | 0.62 | 0.30 |
| 2014 | 0.33 | -0.28 | -0.52 | -0.28 | -0.52 | -0.28 | -0.52 |
| 2015 | 0.16 | -0.06 | -0.28 | -0.06 | -0.28 | -0.06 | -0.28 |
| 2016 | 0.18 | 0.52 | 0.27 | 0.52 | 0.27 | 0.52 | 0.27 |
| 2017 | 0.85 | 0.35 | 0.05 | 0.35 | 0.05 | 0.35 | 0.05 |
| 2018 | 1.15 | 1.77 | 1.52 | 1.77 | 1.52 | 1.77 | 1.52 |
| 2019 | -0.17 | -2.67 | -2.96 | -2.67 | -2.96 | -2.67 | -2.96 |
| 2020 | 0.45 | -0.01 | -0.18 | -0.01 | -0.18 | -0.01 | -0.18 |
| 2021 | 1.36 | 2.69 | 2.50 | 2.69 | 2.50 | 2.69 | 2.50 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.35

- Top 1% of name-days: -211% of the gross P&L (12% of the absolute contributions); top 10 names: -12%.
- Returns clipped at ±30%: gross Sharpe 0.48 (return a year 1.33% against 0.99%).
- Against the market: long side 0.82% a year (Sharpe 0.37), short side 0.17% (Sharpe 0.06; positive = its names lagged the market); long share 82%. Raw: long 8.68%, short -7.69%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 86% | 0.86% | 0.65 | 0.30 |
| mid | -26% | -0.26% | -0.16 | 0.36 |
| high | 39% | 0.39% | 0.31 | 0.34 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| SEDG@2015-03-26 | SEDG | 0.078% | 7.8% | 1421 |
| ACAD@2004-05-27 | ACAD | -0.077% | -7.7% | 1287 |
| TSLA@2010-06-29 | TSLA | -0.072% | -7.3% | 2238 |
| ALGN@2004-01-02 | ALGN | 0.070% | 7.0% | 2170 |
| NFLX@2004-01-02 | NFLX | -0.069% | -6.9% | 2517 |
| SCST@2004-01-02 | SAIA | 0.068% | 6.8% | 2277 |
| HTI@2004-11-01 | HALO | -0.063% | -6.3% | 1538 |
| EXAS@2004-01-02 | EXAS | -0.060% | -6.1% | 2116 |
| ODFL@2004-01-02 | ODFL | 0.058% | 5.8% | 2517 |
| NBIX@2004-01-02 | NBIX | -0.054% | -5.5% | 1805 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00217 | 281.1% | -0.6087% | -6.1% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00192 | 295.4% | -0.5665% | -5.7% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | 0.00322 | 146.0% | 0.4702% | 4.7% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00202 | 171.6% | -0.3467% | -3.5% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | -0.00181 | 130.0% | -0.2349% | -2.4% |  |
| 2016-08-08 | MFRM@2011-11-18 | MFRM | -0.00197 | 114.4% | -0.2255% | -2.3% |  |
| 2018-10-30 | ESIO@2004-01-02 | ESIO | 0.00240 | 91.1% | 0.2190% | 2.2% |  |
| 2012-04-19 | HGSI@2004-01-02 | HGSI | -0.00219 | 97.6% | -0.2135% | -2.1% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | -0.00142 | 145.0% | -0.2060% | -2.1% |  |
| 2015-05-06 | GEVA@2011-11-04 | GEVA | -0.00181 | 112.2% | -0.2030% | -2.0% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.56 | 0.37 | 0.54 |

## Trials

Trials in this window, every evaluation counted: **89,091**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
