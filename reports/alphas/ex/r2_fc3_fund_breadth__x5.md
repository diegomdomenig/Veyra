# r2_fc3_fund_breadth__x5

The main score minus its cross-sectional fit on the rank of the CFO change: breadth beyond its strongest line.

Family FU-C, catalogue idea FC3; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.28** |
| Sharpe, gross, unsmoothed | 0.28 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.00 / 0.00 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.29 / 0.29 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -167% / 12% / 0% |
| rank IC (1 session ahead), mean | 0.0049 |
| IC information ratio, annualised | 1.58 |
| IC t-stat (Newey-West, 10 lags) | 4.77 |
| years with positive IC | 90% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0049 / 4.77 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.88 |
| best-net smoothing half-life (sessions) | 0 |
| Sharpe, gross, best-net half-life | 0.28 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.14 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.14 |
| Sharpe, net, traded one session later | -0.16 |
| Sharpe, net of the cost model ($100M) | -0.70 |
| annual return, net of 5 bps | -0.26% |
| daily turnover | 4.4% |
| cost-model cost a year | 1.64% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.38% / 0.14% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 79% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.83.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.28 | 0.28 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.28 | 0.28 |
| residual Sharpe after momentum and reversal | 0.00 | 0.34 |
| Sharpe, gross, returns clipped at ±30% | 0.29 | 0.30 |
| rank IC x 100 | 0.49 | 0.59 |
| IC t-stat | 4.77 | 5.04 |
| P&L t-stat, gross, unsmoothed | 0.88 | 0.87 |
| Sharpe, gross, best-net half-life | 0.28 | 0.16 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.14 | -0.05 |
| best-net half-life | 0 | 60 |
| style R² | 0.52 | 0.59 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.28 | **0.00** | 0.31 | 0.00 | 0.53 |
| unsmoothed (h0) | 0.28 | 0.00 | 0.31 | 0.00 | 0.53 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.06 | -0.17 | 0.07 | 0.02 | -0.02 | -0.03 | 0.63 | -0.02 | 0.23 | 0.20 | -0.29 | -0.28 | -0.20 | -0.16 | 0.38 | 0.52 | -0.56 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.14 | 0.28 | -0.26% | 0.55% | 4.4% |
| 2 | -0.15 | 0.22 | -0.28% | 0.45% | 3.6% |
| 5 | -0.18 | 0.16 | -0.36% | 0.42% | 3.3% |
| 10 | -0.21 | 0.11 | -0.43% | 0.39% | 3.1% |
| 20 | -0.25 | 0.06 | -0.50% | 0.36% | 2.9% |
| 40 | -0.22 | 0.06 | -0.45% | 0.33% | 2.6% |
| 60 | -0.17 | 0.10 | -0.35% | 0.31% | 2.5% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.49 | 0.47 | 0.45 | 0.44 | 0.44 | 0.43 | 0.43 | 0.43 | 0.41 | 0.41 | 0.42 | 0.40 | 0.38 | 0.37 | 0.36 | 0.35 | 0.37 | 0.37 | 0.36 | 0.34 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=0).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.63 | 1.03 | 0.52 | 1.03 | 0.52 | 1.03 | 0.52 |
| 2013 | 0.41 | 0.44 | -0.18 | 0.44 | -0.18 | 0.44 | -0.18 |
| 2014 | 0.55 | 1.82 | 1.07 | 1.82 | 1.07 | 1.82 | 1.07 |
| 2015 | 1.09 | 1.03 | 0.64 | 1.03 | 0.64 | 1.03 | 0.64 |
| 2016 | 0.07 | -1.60 | -2.01 | -1.60 | -2.01 | -1.60 | -2.01 |
| 2017 | 1.31 | 2.83 | 2.36 | 2.83 | 2.36 | 2.83 | 2.36 |
| 2018 | 0.12 | -1.09 | -1.67 | -1.09 | -1.67 | -1.09 | -1.67 |
| 2019 | -0.07 | -0.92 | -1.39 | -0.92 | -1.39 | -0.92 | -1.39 |
| 2020 | 0.33 | -0.21 | -0.48 | -0.21 | -0.48 | -0.21 | -0.48 |
| 2021 | 0.43 | 0.79 | 0.38 | 0.79 | 0.38 | 0.79 | 0.38 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.28

- Top 1% of name-days: -167% of the gross P&L (12% of the absolute contributions); top 10 names: 0%.
- Returns clipped at ±30%: gross Sharpe 0.29 (return a year 0.55% against 0.54%).
- Against the market: long side 0.38% a year (Sharpe 0.27), short side 0.14% (Sharpe 0.14; positive = its names lagged the market); long share 73%. Raw: long 8.26%, short -7.72%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 4% | 0.02% | 0.02 | 0.33 |
| mid | 95% | 0.51% | 0.55 | 0.33 |
| high | 1% | 0.01% | 0.01 | 0.34 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | -0.034% | -6.3% | 2285 |
| TSLA@2010-06-29 | TSLA | 0.034% | 6.3% | 2517 |
| SFIX@2017-11-17 | SFIX | -0.034% | -6.3% | 796 |
| BECN@2004-09-23 | BECN | 0.033% | 6.1% | 2517 |
| MGNX@2013-10-10 | MGNX | 0.033% | 6.1% | 1742 |
| BCRX@2004-01-02 | BCRX | -0.030% | -5.6% | 987 |
| GDP@2004-01-02 | GDP | 0.029% | 5.3% | 755 |
| CLVS@2011-11-16 | CLVS | -0.028% | -5.3% | 739 |
| ANGI@2011-11-17 | ANGI | -0.028% | -5.2% | 1957 |
| NVCR@2015-10-02 | NVCR | 0.028% | 5.2% | 1113 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00133 | 230.9% | 0.3060% | 5.7% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | 0.00154 | 172.2% | 0.2659% | 5.0% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | 0.00103 | 170.8% | 0.1754% | 3.3% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | 0.00120 | 130.0% | 0.1556% | 2.9% |  |
| 2013-07-15 | LEAP@2005-06-29 | LEAP | -0.00130 | 112.4% | -0.1461% | -2.7% |  |
| 2016-11-11 | PTCT@2013-06-20 | PTCT | 0.00142 | 88.3% | 0.1252% | 2.3% |  |
| 2014-10-06 | SOLR@2008-07-24 | GTAT | -0.00130 | -92.8% | 0.1209% | 2.3% | yes |
| 2012-04-19 | HGSI@2004-01-02 | HGSI | 0.00118 | 97.6% | 0.1155% | 2.2% |  |
| 2015-05-06 | GEVA@2011-11-04 | GEVA | -0.00102 | 112.2% | -0.1143% | -2.1% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | -0.00067 | 168.1% | -0.1123% | -2.1% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.35 | 0.58 | 0.55 |

## Trials

Trials in this window, every evaluation counted: **60,062**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
