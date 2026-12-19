# r2_fc63_asset_growth_by_funding__xda_z

__xda (the main residualised on dA over growers) with a winsorised z-score.

Family FU-C, catalogue idea FC63; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.16** |
| Sharpe, gross, unsmoothed | 0.16 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.16 / 0.16 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.39 / 0.39 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -543% / 19% / -73% |
| rank IC (1 session ahead), mean | 0.0025 |
| IC information ratio, annualised | 1.29 |
| IC t-stat (Newey-West, 10 lags) | 4.22 |
| years with positive IC | 80% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0047 / 5.57 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.50 |
| best-net smoothing half-life (sessions) | 0 |
| Sharpe, gross, best-net half-life | 0.16 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.09 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.09 |
| Sharpe, net, traded one session later | -0.16 |
| Sharpe, net of the cost model ($100M) | -0.59 |
| annual return, net of 5 bps | -0.30% |
| daily turnover | 4.6% |
| cost-model cost a year | 2.18% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.17% / 0.33% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.88.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.16 | 0.08 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.16 | 0.08 |
| residual Sharpe after momentum and reversal | 0.16 | 0.24 |
| Sharpe, gross, returns clipped at ±30% | 0.39 | 0.27 |
| rank IC x 100 | 0.25 | 0.35 |
| IC t-stat | 4.22 | 4.46 |
| P&L t-stat, gross, unsmoothed | 0.50 | 0.24 |
| Sharpe, gross, best-net half-life | 0.16 | 0.08 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.09 | -0.11 |
| best-net half-life | 0 | 0 |
| style R² | 0.23 | 0.44 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.16 | **0.16** | 0.04 | -0.02 | 0.00 |
| unsmoothed (h0) | 0.16 | 0.16 | 0.04 | -0.02 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.08 | -0.14 | -0.24 | 0.05 | 0.03 | -0.17 | 0.04 | 0.01 | -0.02 | 0.13 | 0.01 | 0.03 | 0.40 | 0.05 | 0.00 | 0.23 | -0.33 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.09 | 0.16 | -0.30% | 0.57% | 4.6% |
| 2 | -0.12 | 0.11 | -0.38% | 0.47% | 3.8% |
| 5 | -0.13 | 0.09 | -0.42% | 0.44% | 3.5% |
| 10 | -0.14 | 0.07 | -0.43% | 0.41% | 3.3% |
| 20 | -0.14 | 0.06 | -0.43% | 0.38% | 3.0% |
| 40 | -0.13 | 0.08 | -0.38% | 0.35% | 2.8% |
| 60 | -0.11 | 0.09 | -0.33% | 0.34% | 2.7% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.25 | 0.23 | 0.22 | 0.24 | 0.24 | 0.24 | 0.23 | 0.24 | 0.24 | 0.23 | 0.24 | 0.23 | 0.22 | 0.22 | 0.21 | 0.20 | 0.21 | 0.21 | 0.21 | 0.23 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=0).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.11 | -0.77 | -1.19 | -0.77 | -1.19 | -0.77 | -1.19 |
| 2013 | -0.31 | -0.19 | -0.50 | -0.19 | -0.50 | -0.19 | -0.50 |
| 2014 | 0.26 | -0.61 | -0.82 | -0.61 | -0.82 | -0.61 | -0.82 |
| 2015 | 0.20 | 0.72 | 0.46 | 0.72 | 0.46 | 0.72 | 0.46 |
| 2016 | 0.34 | 0.72 | 0.46 | 0.72 | 0.46 | 0.72 | 0.46 |
| 2017 | 0.35 | -0.23 | -0.51 | -0.23 | -0.51 | -0.23 | -0.51 |
| 2018 | 0.49 | 0.94 | 0.68 | 0.94 | 0.68 | 0.94 | 0.68 |
| 2019 | -0.09 | -1.77 | -2.05 | -1.77 | -2.05 | -1.77 | -2.05 |
| 2020 | 0.52 | 0.07 | -0.14 | 0.07 | -0.14 | 0.07 | -0.14 |
| 2021 | 0.63 | 2.08 | 1.85 | 2.08 | 1.85 | 2.08 | 1.85 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.16

- Top 1% of name-days: -543% of the gross P&L (19% of the absolute contributions); top 10 names: -73%.
- Returns clipped at ±30%: gross Sharpe 0.39 (return a year 1.16% against 0.52%).
- Against the market: long side 0.17% a year (Sharpe 0.05), short side 0.33% (Sharpe 0.07; positive = its names lagged the market); long share 33%. Raw: long 8.04%, short -7.52%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 171% | 0.90% | 0.51 | 0.30 |
| mid | -59% | -0.31% | -0.14 | 0.38 |
| high | -12% | -0.06% | -0.04 | 0.32 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ACAD@2004-05-27 | ACAD | -0.175% | -33.5% | 1287 |
| ADPT@2014-06-25 | ADPT | -0.144% | -27.6% | 420 |
| ICPT@2012-10-11 | ICPT | -0.131% | -25.0% | 1269 |
| HTI@2004-11-01 | HALO | -0.126% | -24.0% | 1538 |
| TSLA@2010-06-29 | TSLA | -0.117% | -22.3% | 2238 |
| REGI@2012-01-19 | REGI | 0.107% | 20.5% | 1318 |
| SOLR@2008-07-24 |  | 0.103% | 19.6% | 164 |
| RCAP@2013-06-05 | RCAP | 0.099% | 19.0% | 238 |
| KERX@2004-01-02 | KERX | 0.099% | 18.9% | 752 |
| ESPR@2013-06-26 | ESPR | -0.097% | -18.5% | 897 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00498 | 295.4% | -1.4707% | -28.2% |  |
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00500 | 281.1% | -1.4058% | -26.9% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00414 | 171.6% | -0.7109% | -13.6% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00442 | 145.0% | 0.6409% | 12.3% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | -0.00391 | 130.0% | -0.5079% | -9.7% |  |
| 2014-10-06 | SOLR@2008-07-24 | GTAT | -0.00530 | -92.8% | 0.4912% | 9.4% | yes |
| 2015-09-16 | ITCI@2014-01-31 | ITCI | -0.00545 | 86.9% | -0.4731% | -9.1% |  |
| 2016-11-02 | ADPT@2014-06-25 | ADPT | 0.00692 | -68.0% | -0.4707% | -9.0% |  |
| 2015-05-06 | GEVA@2011-11-04 | GEVA | -0.00411 | 112.2% | -0.4605% | -8.8% |  |
| 2012-04-19 | HGSI@2004-01-02 | HGSI | -0.00457 | 97.6% | -0.4466% | -8.6% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.27 | 0.39 | 0.15 |

## Trials

Trials in this window, every evaluation counted: **88,510**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
