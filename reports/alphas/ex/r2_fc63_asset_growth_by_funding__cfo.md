# r2_fc63_asset_growth_by_funding__cfo

rc - ext over AX[4], rc = cfo_ttm - dividends - buyback (retained operating cash, in place of net income); growers only (SD4(AX) / AX[4] > 0.05); state of the latest 10-Q; other names neutral; no position with fewer than 30 live names.

Family FU-C, catalogue idea FC63; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.50** |
| Sharpe, gross, unsmoothed | 0.50 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.53 / 0.53 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.63 / 0.63 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -122% / 12% / 11% |
| rank IC (1 session ahead), mean | 0.0049 |
| IC information ratio, annualised | 2.24 |
| IC t-stat (Newey-West, 10 lags) | 6.88 |
| years with positive IC | 90% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0067 / 6.62 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.48 |
| best-net smoothing half-life (sessions) | 0 |
| Sharpe, gross, best-net half-life | 0.50 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.18 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.18 |
| Sharpe, net, traded one session later | 0.02 |
| Sharpe, net of the cost model ($100M) | -0.27 |
| annual return, net of 5 bps | 0.39% |
| daily turnover | 3.8% |
| cost-model cost a year | 1.46% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.05% / 0.06% |
| beta to the equal-weighted market | -0.02 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.84.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.50 | 0.27 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.50 | 0.27 |
| residual Sharpe after momentum and reversal | 0.53 | 0.48 |
| Sharpe, gross, returns clipped at ±30% | 0.63 | 0.37 |
| rank IC x 100 | 0.49 | 0.51 |
| IC t-stat | 6.88 | 5.65 |
| P&L t-stat, gross, unsmoothed | 1.48 | 0.77 |
| Sharpe, gross, best-net half-life | 0.50 | 0.27 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.18 | 0.05 |
| best-net half-life | 0 | 0 |
| style R² | 0.27 | 0.52 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.50 | **0.53** | 0.04 | -0.05 | 0.01 |
| unsmoothed (h0) | 0.50 | 0.53 | 0.04 | -0.05 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.15 | -0.22 | -0.29 | 0.04 | 0.03 | -0.25 | 0.02 | 0.04 | -0.08 | 0.21 | -0.02 | -0.06 | 0.37 | -0.03 | -0.04 | 0.27 | 0.09 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.18 | 0.50 | 0.39% | 0.47% | 3.8% |
| 2 | 0.05 | 0.34 | 0.11% | 0.40% | 3.2% |
| 5 | -0.02 | 0.26 | -0.05% | 0.38% | 3.0% |
| 10 | -0.07 | 0.20 | -0.16% | 0.35% | 2.8% |
| 20 | -0.10 | 0.16 | -0.22% | 0.33% | 2.6% |
| 40 | -0.08 | 0.18 | -0.18% | 0.30% | 2.4% |
| 60 | -0.04 | 0.21 | -0.09% | 0.29% | 2.3% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.49 | 0.45 | 0.44 | 0.43 | 0.43 | 0.42 | 0.41 | 0.42 | 0.42 | 0.41 | 0.41 | 0.40 | 0.40 | 0.40 | 0.39 | 0.39 | 0.39 | 0.38 | 0.38 | 0.37 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=0).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.21 | -0.49 | -0.96 | -0.49 | -0.96 | -0.49 | -0.96 |
| 2013 | 0.17 | 0.15 | -0.28 | 0.15 | -0.28 | 0.15 | -0.28 |
| 2014 | 0.40 | 0.33 | 0.01 | 0.33 | 0.01 | 0.33 | 0.01 |
| 2015 | 0.58 | 1.09 | 0.74 | 1.09 | 0.74 | 1.09 | 0.74 |
| 2016 | 0.50 | 0.93 | 0.58 | 0.93 | 0.58 | 0.93 | 0.58 |
| 2017 | 0.60 | -0.06 | -0.47 | -0.06 | -0.47 | -0.06 | -0.47 |
| 2018 | 0.98 | 2.19 | 1.85 | 2.19 | 1.85 | 2.19 | 1.85 |
| 2019 | -0.17 | -3.03 | -3.41 | -3.03 | -3.41 | -3.03 | -3.41 |
| 2020 | 0.28 | -0.11 | -0.36 | -0.11 | -0.36 | -0.11 | -0.36 |
| 2021 | 1.35 | 2.67 | 2.43 | 2.67 | 2.43 | 2.67 | 2.43 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.50

- Top 1% of name-days: -122% of the gross P&L (12% of the absolute contributions); top 10 names: 11%.
- Returns clipped at ±30%: gross Sharpe 0.63 (return a year 1.35% against 1.11%).
- Against the market: long side 1.05% a year (Sharpe 0.48), short side 0.06% (Sharpe 0.02; positive = its names lagged the market); long share 95%. Raw: long 8.92%, short -7.80%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 99% | 1.10% | 0.91 | 0.30 |
| mid | -14% | -0.15% | -0.11 | 0.36 |
| high | 15% | 0.16% | 0.15 | 0.35 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ALGN@2004-01-02 | ALGN | 0.083% | 7.5% | 2170 |
| TSLA@2010-06-29 | TSLA | -0.074% | -6.7% | 2238 |
| SEDG@2015-03-26 | SEDG | 0.066% | 5.9% | 1421 |
| ACAD@2004-05-27 | ACAD | -0.065% | -5.8% | 1287 |
| STMP@2004-01-02 |  | 0.062% | 5.6% | 2171 |
| CVNA@2017-04-28 | CVNA | -0.061% | -5.4% | 855 |
| EXAS@2004-01-02 | EXAS | -0.061% | -5.4% | 2116 |
| ABMD@2004-01-02 | ABMD | 0.059% | 5.3% | 2410 |
| CRVL@2004-01-02 | CRVL | 0.057% | 5.1% | 1671 |
| REGI@2012-01-19 | REGI | 0.054% | 4.9% | 1318 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00198 | 281.1% | -0.5564% | -5.0% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00164 | 295.4% | -0.4849% | -4.4% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | 0.00207 | 146.0% | 0.3025% | 2.7% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00158 | 171.6% | -0.2712% | -2.4% |  |
| 2020-03-19 | UCO@2004-01-02 | AROC | 0.00394 | 66.2% | 0.2607% | 2.3% |  |
| 2019-01-07 | LOXO@2014-08-01 | LOXO | 0.00316 | 66.3% | 0.2095% | 1.9% |  |
| 2014-10-06 | SOLR@2008-07-24 | GTAT | -0.00225 | -92.8% | 0.2089% | 1.9% | yes |
| 2020-03-09 | OXY@2004-01-02 | OXY | -0.00406 | -50.5% | 0.2050% | 1.8% |  |
| 2012-04-19 | HGSI@2004-01-02 | HGSI | -0.00207 | 97.6% | -0.2020% | -1.8% |  |
| 2018-10-30 | ESIO@2004-01-02 | ESIO | 0.00216 | 91.1% | 0.1966% | 1.8% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.64 | 0.39 | 0.50 |

## Trials

Trials in this window, every evaluation counted: **88,426**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
