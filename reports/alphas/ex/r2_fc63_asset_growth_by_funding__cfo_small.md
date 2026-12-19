# r2_fc63_asset_growth_by_funding__cfo_small

__cfo in the smaller half by market cap (previous session); state of the latest 10-Q; other names neutral; no position with fewer than 30 live names.

Family FU-C, catalogue idea FC63; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.52** |
| Sharpe, gross, unsmoothed | 0.52 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.57 / 0.57 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.64 / 0.64 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -45% / 13% / 26% |
| rank IC (1 session ahead), mean | 0.0037 |
| IC information ratio, annualised | 1.80 |
| IC t-stat (Newey-West, 10 lags) | 5.61 |
| years with positive IC | 90% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0069 / 5.14 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.59 |
| best-net smoothing half-life (sessions) | 0 |
| Sharpe, gross, best-net half-life | 0.52 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.20 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.20 |
| Sharpe, net, traded one session later | -0.04 |
| Sharpe, net of the cost model ($100M) | -0.80 |
| annual return, net of 5 bps | 0.68% |
| daily turnover | 6.4% |
| cost-model cost a year | 4.17% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.35% / 0.38% |
| beta to the equal-weighted market | -0.02 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.90.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.52 | 0.19 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.52 | 0.19 |
| residual Sharpe after momentum and reversal | 0.57 | 0.36 |
| Sharpe, gross, returns clipped at ±30% | 0.64 | 0.30 |
| rank IC x 100 | 0.37 | 0.35 |
| IC t-stat | 5.61 | 4.57 |
| P&L t-stat, gross, unsmoothed | 1.59 | 0.58 |
| Sharpe, gross, best-net half-life | 0.52 | 0.19 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.20 | -0.03 |
| best-net half-life | 0 | 0 |
| style R² | 0.24 | 0.44 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.52 | **0.57** | 0.01 | -0.06 | 0.01 |
| unsmoothed (h0) | 0.52 | 0.57 | 0.01 | -0.06 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.13 | -0.17 | -0.30 | 0.04 | 0.01 | -0.22 | -0.04 | 0.04 | -0.12 | 0.21 | 0.04 | 0.03 | 0.39 | 0.07 | -0.08 | 0.24 | 0.11 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.20 | 0.52 | 0.68% | 0.80% | 6.4% |
| 2 | 0.09 | 0.34 | 0.31% | 0.56% | 4.4% |
| 5 | 0.03 | 0.25 | 0.09% | 0.49% | 3.9% |
| 10 | -0.04 | 0.18 | -0.13% | 0.44% | 3.5% |
| 20 | -0.10 | 0.11 | -0.31% | 0.40% | 3.2% |
| 40 | -0.11 | 0.10 | -0.32% | 0.37% | 2.9% |
| 60 | -0.10 | 0.10 | -0.29% | 0.36% | 2.8% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.37 | 0.34 | 0.35 | 0.34 | 0.33 | 0.31 | 0.32 | 0.31 | 0.30 | 0.29 | 0.30 | 0.30 | 0.31 | 0.33 | 0.33 | 0.32 | 0.31 | 0.29 | 0.27 | 0.28 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=0).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.16 | -1.32 | -1.85 | -1.32 | -1.85 | -1.32 | -1.85 |
| 2013 | 0.12 | 0.85 | 0.46 | 0.85 | 0.46 | 0.85 | 0.46 |
| 2014 | 0.42 | 0.48 | 0.20 | 0.48 | 0.20 | 0.48 | 0.20 |
| 2015 | 0.39 | 1.10 | 0.78 | 1.10 | 0.78 | 1.10 | 0.78 |
| 2016 | 0.67 | 1.63 | 1.31 | 1.63 | 1.31 | 1.63 | 1.31 |
| 2017 | 0.38 | -0.27 | -0.62 | -0.27 | -0.62 | -0.27 | -0.62 |
| 2018 | 0.82 | 2.87 | 2.53 | 2.87 | 2.53 | 2.87 | 2.53 |
| 2019 | -0.33 | -2.79 | -3.13 | -2.79 | -3.13 | -2.79 | -3.13 |
| 2020 | 0.03 | -0.40 | -0.66 | -0.40 | -0.66 | -0.40 | -0.66 |
| 2021 | 1.05 | 2.49 | 2.25 | 2.49 | 2.25 | 2.49 | 2.25 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.52

- Top 1% of name-days: -45% of the gross P&L (13% of the absolute contributions); top 10 names: 26%.
- Returns clipped at ±30%: gross Sharpe 0.64 (return a year 2.03% against 1.74%).
- Against the market: long side 1.35% a year (Sharpe 0.44), short side 0.38% (Sharpe 0.10; positive = its names lagged the market); long share 78%. Raw: long 9.24%, short -7.50%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 115% | 2.01% | 0.94 | 0.57 |
| mid | 2% | 0.04% | 0.02 | 0.39 |
| high | -18% | -0.31% | -0.33 | 0.04 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| STMP@2004-01-02 | STMP | 0.151% | 8.7% | 1673 |
| REGI@2012-01-19 | REGI | 0.134% | 7.7% | 1317 |
| ICPT@2012-10-11 | ICPT | -0.124% | -7.1% | 530 |
| CORT@2004-04-14 | CORT | 0.119% | 6.9% | 1176 |
| AEGR@2010-10-22 | AEGR | -0.112% | -6.4% | 651 |
| PTC@2004-01-02 | PAR | -0.108% | -6.2% | 441 |
| BLNK@2018-02-14 | BLNK | 0.102% | 5.8% | 280 |
| ARWR@2004-09-03 | ARWR | 0.099% | 5.7% | 507 |
| SNTS@2004-04-01 |  | 0.095% | 5.5% | 352 |
| RCAP@2013-06-05 | RCAP | 0.092% | 5.3% | 237 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00355 | 281.1% | -0.9982% | -5.8% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00289 | 295.4% | -0.8542% | -4.9% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00362 | 171.6% | -0.6203% | -3.6% |  |
| 2012-01-05 | DNDN@2004-01-02 | DNDN | -0.01307 | 39.7% | -0.5192% | -3.0% |  |
| 2020-08-31 | AKCA@2017-07-14 | AKCA | 0.00764 | 60.6% | 0.4635% | 2.7% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | 0.00307 | 146.0% | 0.4489% | 2.6% |  |
| 2020-03-19 | UCO@2004-01-02 | AROC | 0.00665 | 66.2% | 0.4399% | 2.5% |  |
| 2014-10-06 | SOLR@2008-07-24 | GTAT | -0.00470 | -92.8% | 0.4364% | 2.5% | yes |
| 2020-09-02 | CORT@2004-04-14 | CORT | 0.00743 | 58.5% | 0.4342% | 2.5% |  |
| 2012-06-18 | BODY@2010-10-15 | BODY | 0.00881 | -48.6% | -0.4280% | -2.5% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.62 | 0.21 | 0.26 |

## Trials

Trials in this window, every evaluation counted: **89,021**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
