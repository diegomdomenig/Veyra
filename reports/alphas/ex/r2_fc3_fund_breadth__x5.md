# r2_fc3_fund_breadth__x5

The main score minus its cross-sectional fit on the rank of the CFO change: breadth beyond its strongest line.

Family FU-C, catalogue idea FC3; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.27** |
| Sharpe, gross, unsmoothed | 0.27 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | -0.01 / -0.01 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.29 / 0.29 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -170% / 12% / 10% |
| rank IC (1 session ahead), mean | 0.0048 |
| IC information ratio, annualised | 1.57 |
| IC t-stat (Newey-West, 10 lags) | 4.75 |
| years with positive IC | 90% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0048 / 4.75 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.85 |
| best-net smoothing half-life (sessions) | 0 |
| Sharpe, gross, best-net half-life | 0.27 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.15 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.15 |
| Sharpe, net, traded one session later | -0.17 |
| Sharpe, net of the cost model ($100M) | -0.71 |
| annual return, net of 5 bps | -0.28% |
| daily turnover | 4.4% |
| cost-model cost a year | 1.64% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.37% / 0.15% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 78% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.84.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.27 | 0.27 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.27 | 0.27 |
| residual Sharpe after momentum and reversal | -0.01 | 0.32 |
| Sharpe, gross, returns clipped at ±30% | 0.29 | 0.29 |
| rank IC x 100 | 0.48 | 0.58 |
| IC t-stat | 4.75 | 5.02 |
| P&L t-stat, gross, unsmoothed | 0.85 | 0.85 |
| Sharpe, gross, best-net half-life | 0.27 | 0.15 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.15 | -0.06 |
| best-net half-life | 0 | 60 |
| style R² | 0.52 | 0.59 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.27 | **-0.01** | 0.31 | 0.00 | 0.53 |
| unsmoothed (h0) | 0.27 | -0.01 | 0.31 | 0.00 | 0.53 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.06 | -0.17 | 0.07 | 0.02 | -0.02 | -0.03 | 0.63 | -0.02 | 0.23 | 0.20 | -0.29 | -0.28 | -0.20 | -0.16 | 0.38 | 0.52 | -0.58 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.15 | 0.27 | -0.28% | 0.55% | 4.4% |
| 2 | -0.16 | 0.21 | -0.30% | 0.45% | 3.6% |
| 5 | -0.18 | 0.16 | -0.36% | 0.42% | 3.3% |
| 10 | -0.22 | 0.11 | -0.43% | 0.39% | 3.1% |
| 20 | -0.25 | 0.05 | -0.51% | 0.36% | 2.9% |
| 40 | -0.23 | 0.05 | -0.48% | 0.33% | 2.6% |
| 60 | -0.18 | 0.09 | -0.37% | 0.31% | 2.5% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.48 | 0.47 | 0.45 | 0.44 | 0.44 | 0.43 | 0.43 | 0.43 | 0.41 | 0.41 | 0.41 | 0.40 | 0.38 | 0.37 | 0.36 | 0.35 | 0.37 | 0.37 | 0.36 | 0.34 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=0).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.63 | 1.02 | 0.51 | 1.02 | 0.51 | 1.02 | 0.51 |
| 2013 | 0.40 | 0.44 | -0.18 | 0.44 | -0.18 | 0.44 | -0.18 |
| 2014 | 0.54 | 1.83 | 1.07 | 1.83 | 1.07 | 1.83 | 1.07 |
| 2015 | 1.09 | 1.01 | 0.62 | 1.01 | 0.62 | 1.01 | 0.62 |
| 2016 | 0.07 | -1.59 | -2.00 | -1.59 | -2.00 | -1.59 | -2.00 |
| 2017 | 1.31 | 2.81 | 2.33 | 2.81 | 2.33 | 2.81 | 2.33 |
| 2018 | 0.12 | -1.05 | -1.63 | -1.05 | -1.63 | -1.05 | -1.63 |
| 2019 | -0.06 | -0.91 | -1.38 | -0.91 | -1.38 | -0.91 | -1.38 |
| 2020 | 0.30 | -0.23 | -0.49 | -0.23 | -0.49 | -0.23 | -0.49 |
| 2021 | 0.43 | 0.75 | 0.34 | 0.75 | 0.34 | 0.75 | 0.34 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.27

- Top 1% of name-days: -170% of the gross P&L (12% of the absolute contributions); top 10 names: 10%.
- Returns clipped at ±30%: gross Sharpe 0.29 (return a year 0.54% against 0.52%).
- Against the market: long side 0.37% a year (Sharpe 0.26), short side 0.15% (Sharpe 0.14; positive = its names lagged the market); long share 71%. Raw: long 8.24%, short -7.72%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 3% | 0.02% | 0.02 | 0.33 |
| mid | 95% | 0.50% | 0.54 | 0.33 |
| high | 2% | 0.01% | 0.01 | 0.34 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| SFIX@2017-11-17 | SFIX | -0.037% | -7.0% | 796 |
| TSLA@2010-06-29 | TSLA | 0.034% | 6.5% | 2517 |
| GME@2004-01-02 | GME | -0.034% | -6.4% | 2285 |
| MGNX@2013-10-10 | MGNX | 0.033% | 6.3% | 1742 |
| BECN@2004-09-23 | BECN | 0.033% | 6.3% | 2517 |
| BCRX@2004-01-02 | BCRX | -0.031% | -6.0% | 987 |
| CLVS@2011-11-16 | CLVS | -0.029% | -5.5% | 739 |
| GDP@2004-01-02 | GDP | 0.028% | 5.4% | 755 |
| NVCR@2015-10-02 | NVCR | 0.028% | 5.3% | 1113 |
| GTN@2004-01-02 | GTN | 0.027% | 5.2% | 2014 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00133 | 230.9% | 0.3081% | 5.9% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | 0.00154 | 172.2% | 0.2657% | 5.1% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | 0.00102 | 170.8% | 0.1739% | 3.3% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | 0.00121 | 130.0% | 0.1570% | 3.0% |  |
| 2013-07-15 | LEAP@2005-06-29 | LEAP | -0.00131 | 112.4% | -0.1478% | -2.8% |  |
| 2016-11-11 | PTCT@2013-06-20 | PTCT | 0.00142 | 88.3% | 0.1253% | 2.4% |  |
| 2014-10-06 | SOLR@2008-07-24 | GTAT | -0.00130 | -92.8% | 0.1205% | 2.3% | yes |
| 2012-04-19 | HGSI@2004-01-02 | HGSI | 0.00118 | 97.6% | 0.1149% | 2.2% |  |
| 2015-05-06 | GEVA@2011-11-04 | GEVA | -0.00102 | 112.2% | -0.1143% | -2.2% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | -0.00067 | 168.1% | -0.1120% | -2.1% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.34 | 0.58 | 0.55 |

## Trials

Trials in this window, every evaluation counted: **22,262**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
