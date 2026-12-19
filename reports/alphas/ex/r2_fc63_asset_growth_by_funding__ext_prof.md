# r2_fc63_asset_growth_by_funding__ext_prof

-ext among profitable growers (net_income_ttm > 0); state of the latest 10-Q; other names neutral; no position with fewer than 30 live names.

Family FU-C, catalogue idea FC63; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.21** |
| Sharpe, gross, unsmoothed | 0.21 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.21 / 0.21 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.24 / 0.24 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -71% / 12% / 42% |
| rank IC (1 session ahead), mean | 0.0011 |
| IC information ratio, annualised | 0.69 |
| IC t-stat (Newey-West, 10 lags) | 2.25 |
| years with positive IC | 70% |
| share of names scored exactly 0 (sparse above 50%) | 5% |
| event IC (scored names only), mean / t-stat | 0.0027 / 3.24 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.66 |
| best-net smoothing half-life (sessions) | 0 |
| Sharpe, gross, best-net half-life | 0.21 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.28 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.28 |
| Sharpe, net, traded one session later | -0.48 |
| Sharpe, net of the cost model ($100M) | -0.83 |
| annual return, net of 5 bps | -0.41% |
| daily turnover | 3.7% |
| cost-model cost a year | 1.30% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.56% / -0.24% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.89.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.21 | 0.17 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.21 | 0.17 |
| residual Sharpe after momentum and reversal | 0.21 | 0.32 |
| Sharpe, gross, returns clipped at ±30% | 0.24 | 0.20 |
| rank IC x 100 | 0.11 | 0.10 |
| IC t-stat | 2.25 | 1.82 |
| P&L t-stat, gross, unsmoothed | 0.66 | 0.53 |
| Sharpe, gross, best-net half-life | 0.21 | 0.17 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.28 | -0.21 |
| best-net half-life | 0 | 0 |
| style R² | 0.09 | 0.32 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.21 | **0.21** | 0.04 | -0.02 | 0.02 |
| unsmoothed (h0) | 0.21 | 0.21 | 0.04 | -0.02 | 0.02 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.17 | -0.17 | -0.07 | 0.06 | -0.01 | -0.08 | 0.06 | 0.04 | -0.04 | 0.11 | -0.06 | -0.10 | 0.09 | -0.16 | -0.06 | 0.09 | -0.19 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.28 | 0.21 | -0.41% | 0.47% | 3.7% |
| 2 | -0.42 | 0.01 | -0.63% | 0.40% | 3.1% |
| 5 | -0.51 | -0.09 | -0.75% | 0.37% | 2.9% |
| 10 | -0.54 | -0.14 | -0.80% | 0.34% | 2.7% |
| 20 | -0.56 | -0.18 | -0.82% | 0.31% | 2.5% |
| 40 | -0.52 | -0.15 | -0.75% | 0.28% | 2.3% |
| 60 | -0.46 | -0.09 | -0.65% | 0.27% | 2.1% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.11 | 0.08 | 0.07 | 0.07 | 0.08 | 0.06 | 0.06 | 0.05 | 0.04 | 0.03 | 0.03 | 0.04 | 0.05 | 0.06 | 0.05 | 0.06 | 0.05 | 0.05 | 0.04 | 0.05 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=0).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.42 | 0.04 | -0.53 | 0.04 | -0.53 | 0.04 | -0.53 |
| 2013 | 0.11 | -0.67 | -1.23 | -0.67 | -1.23 | -0.67 | -1.23 |
| 2014 | 0.21 | 1.73 | 1.18 | 1.73 | 1.18 | 1.73 | 1.18 |
| 2015 | 0.13 | -0.23 | -0.72 | -0.23 | -0.72 | -0.23 | -0.72 |
| 2016 | -0.08 | -0.59 | -1.08 | -0.59 | -1.08 | -0.59 | -1.08 |
| 2017 | 0.06 | -0.83 | -1.45 | -0.83 | -1.45 | -0.83 | -1.45 |
| 2018 | 0.25 | 1.41 | 0.91 | 1.41 | 0.91 | 1.41 | 0.91 |
| 2019 | -0.24 | -0.96 | -1.45 | -0.96 | -1.45 | -0.96 | -1.45 |
| 2020 | -0.02 | 0.99 | 0.61 | 0.99 | 0.61 | 0.99 | 0.61 |
| 2021 | 0.25 | 0.69 | 0.23 | 0.69 | 0.23 | 0.69 | 0.23 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.21

- Top 1% of name-days: -71% of the gross P&L (12% of the absolute contributions); top 10 names: 42%.
- Returns clipped at ±30%: gross Sharpe 0.24 (return a year 0.35% against 0.31%).
- Against the market: long side 0.56% a year (Sharpe 0.32), short side -0.24% (Sharpe -0.16; positive = its names lagged the market); long share 179%. Raw: long 8.43%, short -8.12%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 98% | 0.31% | 0.38 | 0.27 |
| mid | -123% | -0.38% | -0.36 | 0.34 |
| high | 125% | 0.39% | 0.43 | 0.38 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ALGN@2004-01-02 | ALGN | 0.084% | 26.9% | 2310 |
| ETSY@2015-04-16 | ETSY | -0.082% | -26.3% | 918 |
| CRVL@2004-01-02 | CRVL | 0.062% | 19.8% | 1671 |
| ADBE@2004-01-02 | ADBE | 0.061% | 19.6% | 2221 |
| TWP@2004-01-02 | TREX | 0.058% | 18.5% | 1756 |
| ADPT@2014-06-25 | ADPT | -0.056% | -18.0% | 420 |
| REGI@2012-01-19 | REGI | 0.056% | 17.8% | 1236 |
| AMD@2004-01-02 | AMD | 0.054% | 17.5% | 1006 |
| TMHC@2013-04-10 | TMHC | -0.053% | -16.9% | 902 |
| AAOI@2013-09-26 | AAOI | -0.052% | -16.8% | 856 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-03-19 | UCO@2004-01-02 | AROC | 0.00505 | 66.2% | 0.3346% | 10.7% |  |
| 2019-05-09 | STMP@2004-01-02 | STMP | 0.00461 | -55.8% | -0.2571% | -8.3% |  |
| 2016-11-02 | ADPT@2014-06-25 | ADPT | 0.00354 | -68.0% | -0.2405% | -7.7% |  |
| 2020-03-18 | UCO@2004-01-02 | AROC | 0.00509 | -44.4% | -0.2260% | -7.3% |  |
| 2019-02-22 | STMP@2004-01-02 | STMP | 0.00350 | -57.8% | -0.2019% | -6.5% |  |
| 2012-06-06 | TPX@2004-01-02 | TPX | 0.00371 | -48.7% | -0.1809% | -5.8% |  |
| 2012-01-25 | ILMN@2004-01-02 | ILMN | 0.00352 | 46.3% | 0.1630% | 5.2% |  |
| 2016-04-04 | VA@2014-11-14 | VA | -0.00368 | 41.7% | -0.1535% | -4.9% |  |
| 2012-09-19 | QSC@2004-01-02 | QCOR | 0.00309 | -47.8% | -0.1478% | -4.7% |  |
| 2019-08-07 | CBM@2004-01-02 | CBM | -0.00313 | 47.1% | -0.1477% | -4.7% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.08 | 0.04 | 0.21 |

## Trials

Trials in this window, every evaluation counted: **88,405**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
