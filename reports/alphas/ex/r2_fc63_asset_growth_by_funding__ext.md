# r2_fc63_asset_growth_by_funding__ext

-ext alone (external funding over AX[4]); growers only (SD4(AX) / AX[4] > 0.05); state of the latest 10-Q; other names neutral; no position with fewer than 30 live names (FC63 b).

Family FU-C, catalogue idea FC63; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **-0.03** |
| Sharpe, gross, unsmoothed | -0.03 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.03 / 0.03 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.10 / 0.10 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 1977% / 12% / 500% |
| rank IC (1 session ahead), mean | 0.0018 |
| IC information ratio, annualised | 0.99 |
| IC t-stat (Newey-West, 10 lags) | 3.10 |
| years with positive IC | 80% |
| share of names scored exactly 0 (sparse above 50%) | 5% |
| event IC (scored names only), mean / t-stat | 0.0033 / 3.71 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.09 |
| best-net smoothing half-life (sessions) | 0 |
| Sharpe, gross, best-net half-life | -0.03 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.47 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.47 |
| Sharpe, net, traded one session later | -0.63 |
| Sharpe, net of the cost model ($100M) | -1.07 |
| annual return, net of 5 bps | -0.78% |
| daily turnover | 3.9% |
| cost-model cost a year | 1.48% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.35% / -0.41% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.81.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | -0.03 | -0.04 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | -0.03 | -0.04 |
| residual Sharpe after momentum and reversal | 0.03 | 0.18 |
| Sharpe, gross, returns clipped at ±30% | 0.10 | 0.08 |
| rank IC x 100 | 0.18 | 0.19 |
| IC t-stat | 3.10 | 2.48 |
| P&L t-stat, gross, unsmoothed | -0.09 | -0.11 |
| Sharpe, gross, best-net half-life | -0.03 | -0.04 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.47 | -0.32 |
| best-net half-life | 0 | 0 |
| style R² | 0.15 | 0.51 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | -0.03 | **0.03** | 0.00 | -0.03 | 0.01 |
| unsmoothed (h0) | -0.03 | 0.03 | 0.00 | -0.03 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.14 | -0.15 | -0.19 | 0.03 | 0.02 | -0.19 | -0.04 | 0.06 | -0.14 | 0.13 | 0.06 | -0.00 | 0.28 | -0.04 | -0.14 | 0.15 | -0.41 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.47 | -0.03 | -0.78% | 0.49% | 3.9% |
| 2 | -0.58 | -0.18 | -0.95% | 0.41% | 3.3% |
| 5 | -0.64 | -0.25 | -1.05% | 0.38% | 3.0% |
| 10 | -0.68 | -0.31 | -1.12% | 0.36% | 2.8% |
| 20 | -0.73 | -0.37 | -1.19% | 0.33% | 2.6% |
| 40 | -0.74 | -0.40 | -1.19% | 0.30% | 2.4% |
| 60 | -0.71 | -0.37 | -1.12% | 0.29% | 2.3% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.18 | 0.15 | 0.14 | 0.14 | 0.13 | 0.13 | 0.13 | 0.13 | 0.12 | 0.12 | 0.11 | 0.12 | 0.11 | 0.12 | 0.12 | 0.11 | 0.10 | 0.10 | 0.11 | 0.10 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=0).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.42 | -0.15 | -0.72 | -0.15 | -0.72 | -0.15 | -0.72 |
| 2013 | 0.10 | -1.50 | -2.05 | -1.50 | -2.05 | -1.50 | -2.05 |
| 2014 | 0.26 | 0.73 | 0.30 | 0.73 | 0.30 | 0.73 | 0.30 |
| 2015 | 0.36 | 0.76 | 0.30 | 0.76 | 0.30 | 0.76 | 0.30 |
| 2016 | 0.17 | -0.23 | -0.70 | -0.23 | -0.70 | -0.23 | -0.70 |
| 2017 | 0.13 | -0.24 | -0.78 | -0.24 | -0.78 | -0.24 | -0.78 |
| 2018 | 0.21 | 0.51 | 0.02 | 0.51 | 0.02 | 0.51 | 0.02 |
| 2019 | -0.37 | -1.84 | -2.28 | -1.84 | -2.28 | -1.84 | -2.28 |
| 2020 | -0.15 | -0.23 | -0.59 | -0.23 | -0.59 | -0.23 | -0.59 |
| 2021 | 0.66 | 1.25 | 0.88 | 1.25 | 0.88 | 1.25 | 0.88 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe -0.03

- Top 1% of name-days: 1977% of the gross P&L (12% of the absolute contributions); top 10 names: 500%.
- Returns clipped at ±30%: gross Sharpe 0.10 (return a year 0.16% against -0.05%).
- Against the market: long side 0.35% a year (Sharpe 0.20), short side -0.41% (Sharpe -0.21; positive = its names lagged the market); long share -625%. Raw: long 8.22%, short -8.27%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -340% | 0.16% | 0.18 | 0.29 |
| mid | 634% | -0.30% | -0.25 | 0.35 |
| high | -194% | 0.09% | 0.10 | 0.37 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| TSLA@2010-06-29 | TSLA | -0.086% | 181.3% | 2238 |
| ALGN@2004-01-02 | ALGN | 0.073% | -152.7% | 2373 |
| AMD@2004-01-02 | AMD | 0.071% | -148.6% | 1199 |
| ACAD@2004-05-27 | ACAD | -0.066% | 137.8% | 1287 |
| CVNA@2017-04-28 | CVNA | -0.065% | 137.4% | 855 |
| Z@2011-07-20 | Z | -0.059% | 123.8% | 1736 |
| ADBE@2004-01-02 | ADBE | 0.054% | -113.6% | 2221 |
| ETSY@2015-04-16 | ETSY | -0.054% | 113.2% | 1128 |
| ICPT@2012-10-11 | ICPT | -0.054% | 112.8% | 1269 |
| PTLA@2013-05-22 |  | -0.052% | 109.0% | 815 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00209 | 281.1% | -0.5862% | 123.3% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00136 | 295.4% | -0.4032% | 84.8% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00181 | 171.6% | -0.3108% | 65.4% |  |
| 2020-03-19 | UCO@2004-01-02 | AROC | 0.00388 | 66.2% | 0.2571% | -54.1% |  |
| 2019-05-09 | STMP@2004-01-02 | STMP | 0.00384 | -55.8% | -0.2144% | 45.1% |  |
| 2016-11-02 | ADPT@2014-06-25 | ADPT | 0.00298 | -68.0% | -0.2025% | 42.6% |  |
| 2020-03-18 | UCO@2004-01-02 | AROC | 0.00398 | -44.4% | -0.1767% | 37.2% |  |
| 2012-06-06 | TPX@2004-01-02 | TPX | 0.00362 | -48.7% | -0.1766% | 37.1% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00121 | 145.0% | 0.1747% | -36.8% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | -0.00127 | 130.0% | -0.1652% | 34.8% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.15 | 0.21 | 0.20 |

## Trials

Trials in this window, every evaluation counted: **87,397**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
