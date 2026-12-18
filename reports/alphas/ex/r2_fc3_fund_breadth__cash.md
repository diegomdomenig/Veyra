# r2_fc3_fund_breadth__cash

Breadth over the cash and working-capital signals only (CFO change, receivables and inventory vs revenue, CFO > NI; at least 3).

Family FU-C, catalogue idea FC3; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.63** |
| Sharpe, gross, unsmoothed | 0.61 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.49 / 0.47 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.62 / 0.67 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -50% / 12% / 7% |
| rank IC (1 session ahead), mean | 0.0051 |
| IC information ratio, annualised | 2.21 |
| IC t-stat (Newey-West, 10 lags) | 6.49 |
| years with positive IC | 80% |
| share of names scored exactly 0 (sparse above 50%) | 16% |
| event IC (scored names only), mean / t-stat | 0.0054 / 6.41 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.91 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.63 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.28 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.28 |
| Sharpe, net, traded one session later | 0.30 |
| Sharpe, net of the cost model ($100M) | -0.06 |
| annual return, net of 5 bps | 0.47% |
| daily turnover | 2.6% |
| cost-model cost a year | 0.90% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.86% / 0.19% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 68% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.95.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.63 | 0.55 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | 0.61 | 0.49 |
| residual Sharpe after momentum and reversal | 0.49 | 0.59 |
| Sharpe, gross, returns clipped at ±30% | 0.62 | 0.56 |
| rank IC x 100 | 0.51 | 0.55 |
| IC t-stat | 6.49 | 6.36 |
| P&L t-stat, gross, unsmoothed | 1.91 | 1.47 |
| Sharpe, gross, best-net half-life | 0.63 | 0.55 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.28 | 0.24 |
| best-net half-life | 60 | 60 |
| style R² | 0.36 | 0.42 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.63 | **0.49** | 0.22 | 0.01 | 0.34 |
| unsmoothed (h0) | 0.61 | 0.47 | 0.18 | 0.00 | 0.29 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.05 | -0.15 | 0.02 | 0.02 | -0.02 | -0.06 | 0.50 | -0.04 | 0.13 | 0.15 | -0.25 | -0.22 | -0.07 | -0.11 | 0.33 | 0.36 | 0.11 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.07 | 0.61 | 0.11% | 0.58% | 4.6% |
| 2 | -0.07 | 0.39 | -0.12% | 0.49% | 3.9% |
| 5 | -0.08 | 0.36 | -0.13% | 0.46% | 3.6% |
| 10 | -0.01 | 0.40 | -0.02% | 0.43% | 3.4% |
| 20 | 0.09 | 0.48 | 0.15% | 0.40% | 3.1% |
| 40 | 0.23 | 0.60 | 0.39% | 0.35% | 2.8% |
| 60 | 0.28 | 0.63 | 0.47% | 0.33% | 2.6% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.51 | 0.44 | 0.42 | 0.42 | 0.42 | 0.41 | 0.41 | 0.41 | 0.41 | 0.41 | 0.41 | 0.41 | 0.42 | 0.41 | 0.40 | 0.39 | 0.39 | 0.38 | 0.37 | 0.36 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.75 | 2.06 | 1.61 | 2.27 | 1.57 | 2.06 | 1.61 |
| 2013 | 0.27 | 0.35 | -0.17 | 0.54 | -0.28 | 0.35 | -0.17 |
| 2014 | 0.52 | 1.37 | 0.89 | 1.27 | 0.54 | 1.37 | 0.89 |
| 2015 | 0.73 | 0.88 | 0.47 | 0.78 | 0.14 | 0.88 | 0.47 |
| 2016 | 0.45 | -0.75 | -1.14 | -0.87 | -1.49 | -0.75 | -1.14 |
| 2017 | 1.04 | 2.26 | 1.93 | 2.74 | 2.18 | 2.26 | 1.93 |
| 2018 | 0.76 | 1.43 | 1.07 | 1.86 | 1.27 | 1.43 | 1.07 |
| 2019 | -0.03 | -1.12 | -1.46 | 0.22 | -0.34 | -1.12 | -1.46 |
| 2020 | -0.18 | -1.30 | -1.54 | -1.91 | -2.23 | -1.30 | -1.54 |
| 2021 | 0.80 | 2.76 | 2.45 | 2.25 | 1.74 | 2.76 | 2.45 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.63

- Top 1% of name-days: -50% of the gross P&L (12% of the absolute contributions); top 10 names: 7%.
- Returns clipped at ±30%: gross Sharpe 0.62 (return a year 1.02% against 1.06%).
- Against the market: long side 0.86% a year (Sharpe 0.57), short side 0.19% (Sharpe 0.16; positive = its names lagged the market); long share 82%. Raw: long 8.73%, short -7.68%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -8% | -0.08% | -0.09 | 0.33 |
| mid | 87% | 0.92% | 0.95 | 0.32 |
| high | 21% | 0.22% | 0.23 | 0.35 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | -0.056% | -5.3% | 2285 |
| ADPT@2014-06-25 | ADPT | 0.051% | 4.8% | 420 |
| IMMU@2004-01-02 |  | -0.047% | -4.5% | 840 |
| ALGN@2004-01-02 | ALGN | -0.042% | -4.0% | 2517 |
| ABMD@2004-01-02 | ABMD | 0.042% | 3.9% | 2410 |
| CWH@2016-10-07 | CWH | 0.042% | 3.9% | 1070 |
| TROX@2012-06-18 | TROX | 0.041% | 3.9% | 1491 |
| SNAP@2017-03-02 | SNAP | 0.040% | 3.8% | 967 |
| RUN@2015-08-05 | RUN | -0.039% | -3.7% | 1300 |
| SOLR@2008-07-24 |  | 0.039% | 3.7% | 404 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-03-19 | PVAC@2016-12-28 | PVAC | 0.00137 | 146.0% | 0.2000% | 1.9% |  |
| 2014-10-06 | SOLR@2008-07-24 | GTAT | -0.00202 | -92.8% | 0.1871% | 1.8% | yes |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | 0.00133 | 130.0% | 0.1731% | 1.6% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | -0.00126 | 130.4% | -0.1644% | -1.6% |  |
| 2014-09-15 | AVN@2004-01-02 | AVNR | -0.00179 | 85.3% | -0.1525% | -1.4% |  |
| 2013-11-12 | VNDA@2006-04-12 | VNDA | 0.00141 | 95.9% | 0.1352% | 1.3% |  |
| 2020-09-14 | IMMU@2004-01-02 | IMMU | -0.00136 | 98.0% | -0.1332% | -1.3% |  |
| 2021-02-24 | GME@2004-01-02 | GME | -0.00126 | 103.9% | -0.1307% | -1.2% |  |
| 2015-12-10 | BLT@2004-01-02 | BLT | -0.00154 | 84.2% | -0.1299% | -1.2% |  |
| 2021-10-11 | FLXN@2014-02-12 | FLXN | 0.00219 | 58.7% | 0.1283% | 1.2% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.61

- Top 1% of name-days: -91% of the gross P&L (11% of the absolute contributions); top 10 names: -3%.
- Returns clipped at ±30%: gross Sharpe 0.67 (return a year 1.01% against 0.94%).
- Against the market: long side 0.78% a year (Sharpe 0.57), short side 0.15% (Sharpe 0.14; positive = its names lagged the market); long share 84%. Raw: long 8.64%, short -7.71%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 22% | 0.20% | 0.25 | 0.32 |
| mid | 49% | 0.46% | 0.52 | 0.32 |
| high | 29% | 0.28% | 0.32 | 0.36 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | -0.059% | -6.3% | 2285 |
| ADPT@2014-06-25 | ADPT | 0.036% | 3.9% | 420 |
| LPSN@2004-01-02 | LPSN | -0.036% | -3.8% | 2404 |
| MGNX@2013-10-10 | MGNX | -0.035% | -3.7% | 1742 |
| TUP@2004-01-02 | TUP | 0.034% | 3.6% | 2368 |
| PPC@2009-12-29 | PPC | 0.032% | 3.4% | 2333 |
| EBIX@2004-01-02 | EBIX | -0.032% | -3.4% | 2402 |
| MTW@2004-01-02 | MTW | -0.032% | -3.4% | 2412 |
| ABMD@2004-01-02 | ABMD | 0.032% | 3.4% | 2410 |
| MDCA@2004-01-02 | MDCA | 0.032% | 3.4% | 692 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | 0.00150 | 172.2% | 0.2581% | 2.8% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | -0.00129 | 130.4% | -0.1677% | -1.8% |  |
| 2021-01-27 | GME@2004-01-02 | GME | -0.00108 | 134.8% | -0.1459% | -1.6% |  |
| 2021-02-24 | GME@2004-01-02 | GME | -0.00137 | 103.9% | -0.1428% | -1.5% |  |
| 2014-10-06 | SOLR@2008-07-24 | GTAT | -0.00152 | -92.8% | 0.1408% | 1.5% | yes |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00059 | 230.9% | -0.1371% | -1.5% |  |
| 2016-06-27 | HTWR@2009-02-25 | HTWR | -0.00128 | 92.8% | -0.1187% | -1.3% |  |
| 2019-07-31 | TWOU@2014-03-28 | TWOU | -0.00174 | -64.9% | 0.1130% | 1.2% |  |
| 2016-11-02 | ADPT@2014-06-25 | ADPT | -0.00163 | -68.0% | 0.1111% | 1.2% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | 0.00066 | 168.1% | 0.1102% | 1.2% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.49 | 0.51 | 0.54 |

## Trials

Trials in this window, every evaluation counted: **20,946**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
