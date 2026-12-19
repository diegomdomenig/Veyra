# r2_fc63_asset_growth_by_funding__cfo_g0

rc - ext over AX[4], rc = cfo_ttm - dividends - buyback (retained operating cash), ext = SD4(debt) + equity issued + option proceeds - buyback (TTM), firms with dA > 0 (gate plateau); state of the latest 10-Q; other names neutral; no position with fewer than 30 live names.

Family FU-C, catalogue idea FC63; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.53** |
| Sharpe, gross, unsmoothed | 0.53 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.55 / 0.55 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.65 / 0.65 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -112% / 12% / 0% |
| rank IC (1 session ahead), mean | 0.0051 |
| IC information ratio, annualised | 2.26 |
| IC t-stat (Newey-West, 10 lags) | 6.94 |
| years with positive IC | 90% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0060 / 6.65 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.57 |
| best-net smoothing half-life (sessions) | 0 |
| Sharpe, gross, best-net half-life | 0.53 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.18 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.18 |
| Sharpe, net, traded one session later | 0.05 |
| Sharpe, net of the cost model ($100M) | -0.23 |
| annual return, net of 5 bps | 0.36% |
| daily turnover | 3.5% |
| cost-model cost a year | 1.27% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.96% / 0.09% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.83.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.53 | 0.29 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.53 | 0.29 |
| residual Sharpe after momentum and reversal | 0.55 | 0.51 |
| Sharpe, gross, returns clipped at ±30% | 0.65 | 0.39 |
| rank IC x 100 | 0.51 | 0.57 |
| IC t-stat | 6.94 | 5.78 |
| P&L t-stat, gross, unsmoothed | 1.57 | 0.83 |
| Sharpe, gross, best-net half-life | 0.53 | 0.29 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.18 | 0.07 |
| best-net half-life | 0 | 0 |
| style R² | 0.32 | 0.57 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.53 | **0.55** | 0.04 | -0.03 | 0.01 |
| unsmoothed (h0) | 0.53 | 0.55 | 0.04 | -0.03 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.13 | -0.21 | -0.32 | 0.04 | 0.03 | -0.26 | 0.01 | 0.02 | -0.11 | 0.22 | 0.00 | -0.02 | 0.42 | 0.01 | -0.07 | 0.32 | 0.03 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.18 | 0.53 | 0.36% | 0.44% | 3.5% |
| 2 | 0.07 | 0.39 | 0.15% | 0.37% | 3.0% |
| 5 | -0.00 | 0.30 | -0.00% | 0.35% | 2.8% |
| 10 | -0.06 | 0.23 | -0.12% | 0.33% | 2.6% |
| 20 | -0.09 | 0.19 | -0.18% | 0.31% | 2.4% |
| 40 | -0.07 | 0.21 | -0.14% | 0.29% | 2.3% |
| 60 | -0.03 | 0.24 | -0.06% | 0.28% | 2.2% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.51 | 0.47 | 0.45 | 0.44 | 0.43 | 0.42 | 0.42 | 0.41 | 0.40 | 0.40 | 0.40 | 0.39 | 0.38 | 0.39 | 0.39 | 0.39 | 0.38 | 0.37 | 0.36 | 0.36 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=0).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.29 | -0.52 | -1.06 | -0.52 | -1.06 | -0.52 | -1.06 |
| 2013 | 0.17 | -0.15 | -0.63 | -0.15 | -0.63 | -0.15 | -0.63 |
| 2014 | 0.58 | 0.55 | 0.18 | 0.55 | 0.18 | 0.55 | 0.18 |
| 2015 | 0.49 | 1.25 | 0.87 | 1.25 | 0.87 | 1.25 | 0.87 |
| 2016 | 0.50 | 1.16 | 0.76 | 1.16 | 0.76 | 1.16 | 0.76 |
| 2017 | 0.60 | -0.66 | -1.12 | -0.66 | -1.12 | -0.66 | -1.12 |
| 2018 | 1.02 | 2.09 | 1.74 | 2.09 | 1.74 | 2.09 | 1.74 |
| 2019 | -0.10 | -2.21 | -2.62 | -2.21 | -2.62 | -2.21 | -2.62 |
| 2020 | 0.15 | -0.52 | -0.79 | -0.52 | -0.79 | -0.52 | -0.79 |
| 2021 | 1.45 | 2.77 | 2.54 | 2.77 | 2.54 | 2.77 | 2.54 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.53

- Top 1% of name-days: -112% of the gross P&L (12% of the absolute contributions); top 10 names: 0%.
- Returns clipped at ±30%: gross Sharpe 0.65 (return a year 1.26% against 1.05%).
- Against the market: long side 0.96% a year (Sharpe 0.59), short side 0.09% (Sharpe 0.04; positive = its names lagged the market); long share 92%. Raw: long 8.83%, short -7.77%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 85% | 0.90% | 0.86 | 0.30 |
| mid | -5% | -0.06% | -0.05 | 0.35 |
| high | 20% | 0.22% | 0.23 | 0.35 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| STMP@2004-01-02 |  | 0.062% | 5.9% | 2286 |
| EXAS@2004-01-02 | EXAS | -0.062% | -5.9% | 2280 |
| ALGN@2004-01-02 | ALGN | 0.062% | 5.9% | 2170 |
| TSLA@2010-06-29 | TSLA | -0.060% | -5.7% | 2420 |
| SEDG@2015-03-26 | SEDG | 0.047% | 4.5% | 1421 |
| ABMD@2004-01-02 | ABMD | 0.046% | 4.4% | 2410 |
| ACAD@2004-05-27 | ACAD | -0.046% | -4.4% | 1351 |
| CVNA@2017-04-28 | CVNA | -0.044% | -4.2% | 855 |
| Z@2011-07-20 | Z | -0.044% | -4.2% | 1980 |
| SWKS@2004-01-02 | SWKS | 0.044% | 4.2% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00138 | 281.1% | -0.3880% | -3.7% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00115 | 295.4% | -0.3405% | -3.2% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00125 | 171.6% | -0.2142% | -2.0% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | 0.00136 | 146.0% | 0.1981% | 1.9% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | -0.00113 | 170.8% | -0.1936% | -1.8% |  |
| 2020-03-19 | UCO@2004-01-02 | AROC | 0.00282 | 66.2% | 0.1868% | 1.8% |  |
| 2012-04-19 | HGSI@2004-01-02 | HGSI | -0.00163 | 97.6% | -0.1595% | -1.5% |  |
| 2014-10-06 | SOLR@2008-07-24 | GTAT | -0.00165 | -92.8% | 0.1530% | 1.5% | yes |
| 2020-03-09 | OXY@2004-01-02 | OXY | -0.00293 | -50.5% | 0.1479% | 1.4% |  |
| 2019-01-07 | LOXO@2014-08-01 | LOXO | 0.00215 | 66.3% | 0.1428% | 1.4% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.64 | 0.41 | 0.55 |

## Trials

Trials in this window, every evaluation counted: **88,797**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
