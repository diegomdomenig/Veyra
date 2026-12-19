# r2_fc63_asset_growth_by_funding__cfo_g10

rc - ext over AX[4], rc = cfo_ttm - dividends - buyback (retained operating cash), ext = SD4(debt) + equity issued + option proceeds - buyback (TTM), firms with dA > 0.10 (gate plateau); state of the latest 10-Q; other names neutral; no position with fewer than 30 live names.

Family FU-C, catalogue idea FC63; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.50** |
| Sharpe, gross, unsmoothed | 0.50 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.52 / 0.52 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.64 / 0.64 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -117% / 12% / 2% |
| rank IC (1 session ahead), mean | 0.0045 |
| IC information ratio, annualised | 2.17 |
| IC t-stat (Newey-West, 10 lags) | 6.72 |
| years with positive IC | 90% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0074 / 6.73 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.47 |
| best-net smoothing half-life (sessions) | 0 |
| Sharpe, gross, best-net half-life | 0.50 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.20 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.20 |
| Sharpe, net, traded one session later | 0.05 |
| Sharpe, net of the cost model ($100M) | -0.28 |
| annual return, net of 5 bps | 0.53% |
| daily turnover | 4.1% |
| cost-model cost a year | 1.77% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.16% / 0.11% |
| beta to the equal-weighted market | -0.02 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.86.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.50 | 0.27 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.50 | 0.27 |
| residual Sharpe after momentum and reversal | 0.52 | 0.46 |
| Sharpe, gross, returns clipped at ±30% | 0.64 | 0.39 |
| rank IC x 100 | 0.45 | 0.48 |
| IC t-stat | 6.72 | 5.95 |
| P&L t-stat, gross, unsmoothed | 1.47 | 0.79 |
| Sharpe, gross, best-net half-life | 0.50 | 0.27 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.20 | 0.07 |
| best-net half-life | 0 | 0 |
| style R² | 0.21 | 0.44 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.50 | **0.52** | 0.04 | -0.05 | 0.01 |
| unsmoothed (h0) | 0.50 | 0.52 | 0.04 | -0.05 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.15 | -0.21 | -0.24 | 0.03 | 0.03 | -0.22 | 0.01 | 0.03 | -0.06 | 0.18 | -0.03 | -0.06 | 0.32 | -0.04 | -0.01 | 0.21 | 0.15 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.20 | 0.50 | 0.53% | 0.51% | 4.1% |
| 2 | 0.09 | 0.35 | 0.22% | 0.43% | 3.5% |
| 5 | 0.03 | 0.29 | 0.09% | 0.41% | 3.2% |
| 10 | -0.00 | 0.25 | -0.01% | 0.38% | 3.0% |
| 20 | -0.03 | 0.21 | -0.08% | 0.36% | 2.8% |
| 40 | -0.02 | 0.22 | -0.05% | 0.33% | 2.6% |
| 60 | 0.00 | 0.24 | 0.01% | 0.32% | 2.5% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.45 | 0.42 | 0.41 | 0.40 | 0.40 | 0.39 | 0.40 | 0.40 | 0.40 | 0.40 | 0.40 | 0.40 | 0.39 | 0.40 | 0.39 | 0.39 | 0.39 | 0.38 | 0.38 | 0.38 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=0).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.16 | 0.18 | -0.23 | 0.18 | -0.23 | 0.18 | -0.23 |
| 2013 | 0.09 | -0.01 | -0.37 | -0.01 | -0.37 | -0.01 | -0.37 |
| 2014 | 0.47 | 0.09 | -0.17 | 0.09 | -0.17 | 0.09 | -0.17 |
| 2015 | 0.56 | 1.02 | 0.71 | 1.02 | 0.71 | 1.02 | 0.71 |
| 2016 | 0.48 | 0.43 | 0.13 | 0.43 | 0.13 | 0.43 | 0.13 |
| 2017 | 0.45 | 0.31 | -0.04 | 0.31 | -0.04 | 0.31 | -0.04 |
| 2018 | 0.96 | 2.58 | 2.27 | 2.58 | 2.27 | 2.58 | 2.27 |
| 2019 | -0.14 | -2.93 | -3.25 | -2.93 | -3.25 | -2.93 | -3.25 |
| 2020 | 0.15 | -0.06 | -0.29 | -0.06 | -0.29 | -0.06 | -0.29 |
| 2021 | 1.28 | 2.63 | 2.40 | 2.63 | 2.40 | 2.63 | 2.40 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.50

- Top 1% of name-days: -117% of the gross P&L (12% of the absolute contributions); top 10 names: 2%.
- Returns clipped at ±30%: gross Sharpe 0.64 (return a year 1.58% against 1.29%).
- Against the market: long side 1.16% a year (Sharpe 0.40), short side 0.11% (Sharpe 0.03; positive = its names lagged the market); long share 91%. Raw: long 9.04%, short -7.75%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 76% | 0.98% | 0.67 | 0.29 |
| mid | -17% | -0.22% | -0.13 | 0.37 |
| high | 41% | 0.53% | 0.41 | 0.34 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ALGN@2004-01-02 | ALGN | 0.112% | 8.7% | 2107 |
| SEDG@2015-03-26 | SEDG | 0.091% | 7.0% | 1421 |
| TSLA@2010-06-29 | TSLA | -0.090% | -7.0% | 1974 |
| ACAD@2004-05-27 | ACAD | -0.088% | -6.8% | 1224 |
| ICPT@2012-10-11 | ICPT | -0.084% | -6.5% | 1158 |
| ABMD@2004-01-02 | ABMD | 0.082% | 6.4% | 2350 |
| CVNA@2017-04-28 | CVNA | -0.080% | -6.2% | 855 |
| RCAP@2013-06-05 | RCAP | 0.078% | 6.0% | 238 |
| REGI@2012-01-19 | REGI | 0.076% | 5.9% | 1026 |
| HTI@2004-11-01 | HALO | -0.074% | -5.8% | 1489 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00290 | 281.1% | -0.8155% | -6.3% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00236 | 295.4% | -0.6965% | -5.4% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | 0.00285 | 146.0% | 0.4166% | 3.2% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00211 | 171.6% | -0.3618% | -2.8% |  |
| 2020-03-19 | UCO@2004-01-02 | AROC | 0.00540 | 66.2% | 0.3573% | 2.8% |  |
| 2014-10-06 | SOLR@2008-07-24 | GTAT | -0.00346 | -92.8% | 0.3209% | 2.5% | yes |
| 2019-01-07 | LOXO@2014-08-01 | LOXO | 0.00453 | 66.3% | 0.3003% | 2.3% |  |
| 2020-03-09 | OXY@2004-01-02 | OXY | -0.00582 | -50.5% | 0.2938% | 2.3% |  |
| 2020-08-31 | AKCA@2017-07-14 | AKCA | 0.00424 | 60.6% | 0.2570% | 2.0% |  |
| 2020-09-02 | CORT@2004-04-14 | CORT | 0.00432 | 58.5% | 0.2523% | 2.0% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.54 | 0.38 | 0.49 |

## Trials

Trials in this window, every evaluation counted: **88,825**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
