# r2_fc63_asset_growth_by_funding__xda

The main residualised each session (OLS) on dA (clipped [-1, 3]) over growers: the funding mix at equal growth; state of the latest 10-Q; other names neutral; no position with fewer than 30 live names.

Family FU-C, catalogue idea FC63; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.16** |
| Sharpe, gross, unsmoothed | 0.16 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.12 / 0.12 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.35 / 0.35 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -539% / 12% / 28% |
| rank IC (1 session ahead), mean | 0.0035 |
| IC information ratio, annualised | 1.84 |
| IC t-stat (Newey-West, 10 lags) | 5.61 |
| years with positive IC | 80% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0053 / 5.84 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.46 |
| best-net smoothing half-life (sessions) | 0 |
| Sharpe, gross, best-net half-life | 0.16 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.21 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.21 |
| Sharpe, net, traded one session later | -0.30 |
| Sharpe, net of the cost model ($100M) | -0.73 |
| annual return, net of 5 bps | -0.42% |
| daily turnover | 3.9% |
| cost-model cost a year | 1.55% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.63% / -0.33% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.86.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.16 | -0.02 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.16 | -0.02 |
| residual Sharpe after momentum and reversal | 0.12 | 0.13 |
| Sharpe, gross, returns clipped at ±30% | 0.35 | 0.13 |
| rank IC x 100 | 0.35 | 0.37 |
| IC t-stat | 5.61 | 4.96 |
| P&L t-stat, gross, unsmoothed | 0.46 | -0.06 |
| Sharpe, gross, best-net half-life | 0.16 | -0.02 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.21 | -0.30 |
| best-net half-life | 0 | 0 |
| style R² | 0.24 | 0.43 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.16 | **0.12** | 0.10 | -0.03 | 0.05 |
| unsmoothed (h0) | 0.16 | 0.12 | 0.10 | -0.03 | 0.05 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.12 | -0.20 | -0.18 | 0.04 | 0.03 | -0.15 | 0.18 | 0.04 | 0.09 | 0.13 | -0.07 | -0.09 | 0.30 | -0.10 | 0.05 | 0.24 | -0.47 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.21 | 0.16 | -0.42% | 0.49% | 3.9% |
| 2 | -0.24 | 0.09 | -0.48% | 0.41% | 3.3% |
| 5 | -0.26 | 0.05 | -0.52% | 0.38% | 3.0% |
| 10 | -0.27 | 0.03 | -0.55% | 0.36% | 2.9% |
| 20 | -0.28 | 0.02 | -0.55% | 0.33% | 2.7% |
| 40 | -0.25 | 0.03 | -0.50% | 0.31% | 2.5% |
| 60 | -0.23 | 0.05 | -0.44% | 0.30% | 2.4% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.35 | 0.32 | 0.32 | 0.32 | 0.30 | 0.30 | 0.30 | 0.30 | 0.30 | 0.29 | 0.29 | 0.29 | 0.27 | 0.28 | 0.27 | 0.26 | 0.26 | 0.24 | 0.25 | 0.24 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=0).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.15 | -1.07 | -1.59 | -1.07 | -1.59 | -1.07 | -1.59 |
| 2013 | -0.12 | -0.91 | -1.37 | -0.91 | -1.37 | -0.91 | -1.37 |
| 2014 | 0.25 | -0.30 | -0.65 | -0.30 | -0.65 | -0.30 | -0.65 |
| 2015 | 0.55 | 1.17 | 0.78 | 1.17 | 0.78 | 1.17 | 0.78 |
| 2016 | 0.32 | 0.30 | -0.04 | 0.30 | -0.04 | 0.30 | -0.04 |
| 2017 | 0.55 | -0.53 | -0.94 | -0.53 | -0.94 | -0.53 | -0.94 |
| 2018 | 0.45 | 0.58 | 0.20 | 0.58 | 0.20 | 0.58 | 0.20 |
| 2019 | -0.06 | -2.51 | -2.91 | -2.51 | -2.91 | -2.51 | -2.91 |
| 2020 | 0.47 | 0.78 | 0.49 | 0.78 | 0.49 | 0.78 | 0.49 |
| 2021 | 0.98 | 2.51 | 2.19 | 2.51 | 2.19 | 2.51 | 2.19 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.16

- Top 1% of name-days: -539% of the gross P&L (12% of the absolute contributions); top 10 names: 28%.
- Returns clipped at ±30%: gross Sharpe 0.35 (return a year 0.67% against 0.32%).
- Against the market: long side 0.63% a year (Sharpe 0.25), short side -0.33% (Sharpe -0.13; positive = its names lagged the market); long share 209%. Raw: long 8.51%, short -8.19%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 138% | 0.44% | 0.38 | 0.30 |
| mid | -6% | -0.02% | -0.02 | 0.36 |
| high | -32% | -0.10% | -0.10 | 0.34 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| TSLA@2010-06-29 | TSLA | -0.095% | -29.9% | 2238 |
| ADPT@2014-06-25 | ADPT | -0.084% | -26.6% | 420 |
| TTD@2016-09-21 | TTD | 0.079% | 24.9% | 1039 |
| ACAD@2004-05-27 | ACAD | -0.072% | -22.7% | 1287 |
| ALGN@2004-01-02 | ALGN | 0.069% | 21.8% | 2373 |
| SEDG@2015-03-26 | SEDG | 0.066% | 20.8% | 1421 |
| AMD@2004-01-02 | AMD | 0.063% | 19.8% | 1199 |
| REGI@2012-01-19 | REGI | 0.063% | 19.8% | 1318 |
| ICPT@2012-10-11 | ICPT | -0.061% | -19.3% | 1269 |
| EPAM@2012-02-08 | EPAM | 0.061% | 19.3% | 2098 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00209 | 295.4% | -0.6181% | -19.6% |  |
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00214 | 281.1% | -0.6003% | -19.0% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00254 | 145.0% | 0.3687% | 11.7% |  |
| 2020-03-19 | UCO@2004-01-02 | AROC | 0.00398 | 66.2% | 0.2631% | 8.3% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00147 | 171.6% | -0.2517% | -8.0% |  |
| 2016-11-02 | ADPT@2014-06-25 | ADPT | 0.00327 | -68.0% | -0.2226% | -7.0% |  |
| 2012-04-19 | HGSI@2004-01-02 | HGSI | -0.00224 | 97.6% | -0.2186% | -6.9% |  |
| 2014-10-06 | SOLR@2008-07-24 | GTAT | -0.00231 | -92.8% | 0.2145% | 6.8% | yes |
| 2017-03-02 | ADPT@2014-06-25 | ADPT | 0.00372 | -57.4% | -0.2135% | -6.8% |  |
| 2018-10-30 | ESIO@2004-01-02 | ESIO | 0.00218 | 91.1% | 0.1988% | 6.3% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.39 | 0.42 | 0.29 |

## Trials

Trials in this window, every evaluation counted: **87,635**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
