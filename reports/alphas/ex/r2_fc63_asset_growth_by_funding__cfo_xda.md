# r2_fc63_asset_growth_by_funding__cfo_xda

rc - ext over AX[4], rc = cfo_ttm - dividends - buyback (retained operating cash), ext = SD4(debt) + equity issued + option proceeds - buyback (TTM), residualised each session (OLS) on dA over growers (equal growth); state of the latest 10-Q; other names neutral; no position with fewer than 30 live names.

Family FU-C, catalogue idea FC63; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.45** |
| Sharpe, gross, unsmoothed | 0.45 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.38 / 0.38 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.62 / 0.62 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -163% / 13% / 1% |
| rank IC (1 session ahead), mean | 0.0045 |
| IC information ratio, annualised | 2.11 |
| IC t-stat (Newey-West, 10 lags) | 6.74 |
| years with positive IC | 90% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0066 / 7.10 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.42 |
| best-net smoothing half-life (sessions) | 0 |
| Sharpe, gross, best-net half-life | 0.45 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.10 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.10 |
| Sharpe, net, traded one session later | -0.03 |
| Sharpe, net of the cost model ($100M) | -0.42 |
| annual return, net of 5 bps | 0.21% |
| daily turnover | 4.0% |
| cost-model cost a year | 1.63% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.95% / 0.02% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.90.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.45 | 0.26 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.45 | 0.26 |
| residual Sharpe after momentum and reversal | 0.38 | 0.39 |
| Sharpe, gross, returns clipped at ±30% | 0.62 | 0.39 |
| rank IC x 100 | 0.45 | 0.43 |
| IC t-stat | 6.74 | 5.74 |
| P&L t-stat, gross, unsmoothed | 1.42 | 0.81 |
| Sharpe, gross, best-net half-life | 0.45 | 0.26 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.10 | -0.03 |
| best-net half-life | 0 | 0 |
| style R² | 0.23 | 0.36 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.45 | **0.38** | 0.15 | -0.02 | 0.11 |
| unsmoothed (h0) | 0.45 | 0.38 | 0.15 | -0.02 | 0.11 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.13 | -0.19 | -0.07 | 0.02 | 0.01 | -0.09 | 0.26 | 0.01 | 0.12 | 0.11 | -0.16 | -0.21 | 0.18 | -0.19 | 0.16 | 0.23 | -0.04 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.10 | 0.45 | 0.21% | 0.51% | 4.0% |
| 2 | -0.00 | 0.31 | -0.01% | 0.42% | 3.3% |
| 5 | -0.06 | 0.24 | -0.13% | 0.39% | 3.1% |
| 10 | -0.08 | 0.21 | -0.17% | 0.37% | 2.9% |
| 20 | -0.08 | 0.21 | -0.16% | 0.34% | 2.7% |
| 40 | -0.05 | 0.23 | -0.09% | 0.31% | 2.5% |
| 60 | -0.01 | 0.26 | -0.02% | 0.30% | 2.4% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.45 | 0.42 | 0.40 | 0.39 | 0.39 | 0.38 | 0.38 | 0.37 | 0.36 | 0.36 | 0.35 | 0.35 | 0.35 | 0.35 | 0.34 | 0.33 | 0.33 | 0.32 | 0.33 | 0.33 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=0).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.06 | -1.00 | -1.50 | -1.00 | -1.50 | -1.00 | -1.50 |
| 2013 | 0.00 | -0.19 | -0.65 | -0.19 | -0.65 | -0.19 | -0.65 |
| 2014 | 0.29 | -0.05 | -0.39 | -0.05 | -0.39 | -0.05 | -0.39 |
| 2015 | 0.60 | 1.17 | 0.77 | 1.17 | 0.77 | 1.17 | 0.77 |
| 2016 | 0.34 | 0.25 | -0.09 | 0.25 | -0.09 | 0.25 | -0.09 |
| 2017 | 0.65 | -0.07 | -0.49 | -0.07 | -0.49 | -0.07 | -0.49 |
| 2018 | 0.96 | 1.94 | 1.58 | 1.94 | 1.58 | 1.94 | 1.58 |
| 2019 | -0.04 | -2.99 | -3.37 | -2.99 | -3.37 | -2.99 | -3.37 |
| 2020 | 0.62 | 1.10 | 0.83 | 1.10 | 0.83 | 1.10 | 0.83 |
| 2021 | 1.03 | 2.89 | 2.58 | 2.89 | 2.58 | 2.89 | 2.58 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.45

- Top 1% of name-days: -163% of the gross P&L (13% of the absolute contributions); top 10 names: 1%.
- Returns clipped at ±30%: gross Sharpe 0.62 (return a year 1.26% against 0.97%).
- Against the market: long side 0.95% a year (Sharpe 0.36), short side 0.02% (Sharpe 0.01; positive = its names lagged the market); long share 98%. Raw: long 8.82%, short -7.85%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 71% | 0.69% | 0.59 | 0.30 |
| mid | 11% | 0.10% | 0.07 | 0.36 |
| high | 18% | 0.17% | 0.15 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ALGN@2004-01-02 | ALGN | 0.077% | 7.9% | 2170 |
| ACAD@2004-05-27 | ACAD | -0.076% | -7.8% | 1287 |
| STMP@2004-01-02 |  | 0.069% | 7.1% | 2171 |
| SEDG@2015-03-26 | SEDG | 0.066% | 6.8% | 1421 |
| ROKU@2017-09-28 | ROKU | 0.062% | 6.4% | 789 |
| CVNA@2017-04-28 | CVNA | -0.061% | -6.3% | 855 |
| HTI@2004-11-01 | HALO | -0.061% | -6.3% | 1538 |
| RUN@2015-08-05 | RUN | -0.060% | -6.2% | 1300 |
| NKTR@2004-01-02 | NKTR | -0.059% | -6.1% | 733 |
| REGI@2012-01-19 | REGI | 0.057% | 5.8% | 1318 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00256 | 295.4% | -0.7557% | -7.8% |  |
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00222 | 281.1% | -0.6253% | -6.5% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00242 | 145.0% | 0.3511% | 3.6% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00161 | 171.6% | -0.2754% | -2.8% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | 0.00178 | 146.0% | 0.2597% | 2.7% |  |
| 2014-10-06 | SOLR@2008-07-24 | GTAT | -0.00270 | -92.8% | 0.2500% | 2.6% | yes |
| 2020-03-19 | UCO@2004-01-02 | AROC | 0.00375 | 66.2% | 0.2485% | 2.6% |  |
| 2012-04-19 | HGSI@2004-01-02 | HGSI | -0.00226 | 97.6% | -0.2205% | -2.3% |  |
| 2016-11-02 | ADPT@2014-06-25 | ADPT | 0.00313 | -68.0% | -0.2127% | -2.2% |  |
| 2015-05-06 | GEVA@2011-11-04 | GEVA | -0.00183 | 112.2% | -0.2050% | -2.1% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.54 | 0.45 | 0.40 |

## Trials

Trials in this window, every evaluation counted: **88,979**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
