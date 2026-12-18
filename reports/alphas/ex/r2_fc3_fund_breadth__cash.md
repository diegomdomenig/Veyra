# r2_fc3_fund_breadth__cash

Breadth over the cash and working-capital signals only (CFO change, receivables and inventory vs revenue, CFO > NI; at least 3).

Family FU-C, catalogue idea FC3; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.62** |
| Sharpe, gross, unsmoothed | 0.61 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.48 / 0.48 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.62 / 0.67 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -56% / 12% / 7% |
| rank IC (1 session ahead), mean | 0.0052 |
| IC information ratio, annualised | 2.23 |
| IC t-stat (Newey-West, 10 lags) | 6.56 |
| years with positive IC | 80% |
| share of names scored exactly 0 (sparse above 50%) | 16% |
| event IC (scored names only), mean / t-stat | 0.0055 / 6.47 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.93 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.62 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.28 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.28 |
| Sharpe, net, traded one session later | 0.29 |
| Sharpe, net of the cost model ($100M) | -0.06 |
| annual return, net of 5 bps | 0.47% |
| daily turnover | 2.6% |
| cost-model cost a year | 0.91% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.85% / 0.19% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 68% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.95.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.62 | 0.54 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | 0.61 | 0.50 |
| residual Sharpe after momentum and reversal | 0.48 | 0.59 |
| Sharpe, gross, returns clipped at ±30% | 0.62 | 0.55 |
| rank IC x 100 | 0.52 | 0.56 |
| IC t-stat | 6.56 | 6.43 |
| P&L t-stat, gross, unsmoothed | 1.93 | 1.49 |
| Sharpe, gross, best-net half-life | 0.62 | 0.54 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.28 | 0.24 |
| best-net half-life | 60 | 60 |
| style R² | 0.36 | 0.42 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.62 | **0.48** | 0.22 | 0.01 | 0.34 |
| unsmoothed (h0) | 0.61 | 0.48 | 0.19 | 0.00 | 0.30 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.05 | -0.15 | 0.02 | 0.02 | -0.02 | -0.06 | 0.50 | -0.04 | 0.13 | 0.15 | -0.25 | -0.22 | -0.07 | -0.11 | 0.33 | 0.36 | 0.10 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.08 | 0.61 | 0.13% | 0.58% | 4.6% |
| 2 | -0.07 | 0.40 | -0.10% | 0.49% | 3.9% |
| 5 | -0.08 | 0.36 | -0.12% | 0.46% | 3.6% |
| 10 | -0.01 | 0.40 | -0.02% | 0.43% | 3.4% |
| 20 | 0.09 | 0.49 | 0.15% | 0.40% | 3.1% |
| 40 | 0.24 | 0.60 | 0.40% | 0.35% | 2.8% |
| 60 | 0.28 | 0.62 | 0.47% | 0.33% | 2.6% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.52 | 0.45 | 0.43 | 0.42 | 0.43 | 0.41 | 0.42 | 0.42 | 0.42 | 0.41 | 0.41 | 0.41 | 0.43 | 0.42 | 0.40 | 0.39 | 0.39 | 0.39 | 0.37 | 0.36 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.75 | 2.01 | 1.56 | 2.28 | 1.58 | 2.01 | 1.56 |
| 2013 | 0.29 | 0.41 | -0.11 | 0.51 | -0.31 | 0.41 | -0.11 |
| 2014 | 0.52 | 1.34 | 0.85 | 1.23 | 0.49 | 1.34 | 0.85 |
| 2015 | 0.73 | 0.90 | 0.48 | 0.76 | 0.13 | 0.90 | 0.48 |
| 2016 | 0.44 | -0.80 | -1.19 | -0.85 | -1.47 | -0.80 | -1.19 |
| 2017 | 1.04 | 2.26 | 1.94 | 2.74 | 2.18 | 2.26 | 1.94 |
| 2018 | 0.76 | 1.44 | 1.08 | 1.87 | 1.28 | 1.44 | 1.08 |
| 2019 | -0.01 | -1.15 | -1.49 | 0.22 | -0.33 | -1.15 | -1.49 |
| 2020 | -0.16 | -1.32 | -1.57 | -1.87 | -2.19 | -1.32 | -1.57 |
| 2021 | 0.81 | 2.81 | 2.51 | 2.37 | 1.86 | 2.81 | 2.51 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.62

- Top 1% of name-days: -56% of the gross P&L (12% of the absolute contributions); top 10 names: 7%.
- Returns clipped at ±30%: gross Sharpe 0.62 (return a year 1.01% against 1.05%).
- Against the market: long side 0.85% a year (Sharpe 0.57), short side 0.19% (Sharpe 0.17; positive = its names lagged the market); long share 82%. Raw: long 8.72%, short -7.67%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -7% | -0.07% | -0.09 | 0.33 |
| mid | 88% | 0.92% | 0.95 | 0.32 |
| high | 20% | 0.21% | 0.22 | 0.35 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | -0.056% | -5.3% | 2285 |
| ADPT@2014-06-25 | ADPT | 0.051% | 4.9% | 420 |
| IMMU@2004-01-02 |  | -0.048% | -4.5% | 840 |
| ALGN@2004-01-02 | ALGN | -0.042% | -4.0% | 2517 |
| ABMD@2004-01-02 | ABMD | 0.042% | 4.0% | 2410 |
| CWH@2016-10-07 | CWH | 0.042% | 4.0% | 1070 |
| TROX@2012-06-18 | TROX | 0.041% | 3.9% | 1491 |
| SNAP@2017-03-02 | SNAP | 0.040% | 3.8% | 967 |
| RUN@2015-08-05 | RUN | -0.039% | -3.8% | 1300 |
| SOLR@2008-07-24 |  | 0.039% | 3.7% | 404 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-03-19 | PVAC@2016-12-28 | PVAC | 0.00137 | 146.0% | 0.1996% | 1.9% |  |
| 2014-10-06 | SOLR@2008-07-24 | GTAT | -0.00202 | -92.8% | 0.1872% | 1.8% | yes |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | 0.00133 | 130.0% | 0.1730% | 1.6% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | -0.00126 | 130.4% | -0.1638% | -1.6% |  |
| 2014-09-15 | AVN@2004-01-02 | AVNR | -0.00179 | 85.3% | -0.1524% | -1.5% |  |
| 2013-11-12 | VNDA@2006-04-12 | VNDA | 0.00141 | 95.9% | 0.1350% | 1.3% |  |
| 2020-09-14 | IMMU@2004-01-02 | IMMU | -0.00137 | 98.0% | -0.1340% | -1.3% |  |
| 2021-02-24 | GME@2004-01-02 | GME | -0.00127 | 103.9% | -0.1320% | -1.3% |  |
| 2015-12-10 | BLT@2004-01-02 | BLT | -0.00154 | 84.2% | -0.1300% | -1.2% |  |
| 2021-10-11 | FLXN@2014-02-12 | FLXN | 0.00219 | 58.7% | 0.1284% | 1.2% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.61

- Top 1% of name-days: -89% of the gross P&L (11% of the absolute contributions); top 10 names: -10%.
- Returns clipped at ±30%: gross Sharpe 0.67 (return a year 1.02% against 0.96%).
- Against the market: long side 0.77% a year (Sharpe 0.56), short side 0.17% (Sharpe 0.16; positive = its names lagged the market); long share 82%. Raw: long 8.64%, short -7.69%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 22% | 0.21% | 0.25 | 0.32 |
| mid | 50% | 0.47% | 0.53 | 0.32 |
| high | 29% | 0.27% | 0.32 | 0.36 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | -0.059% | -6.1% | 2285 |
| ADPT@2014-06-25 | ADPT | 0.036% | 3.8% | 420 |
| LPSN@2004-01-02 | LPSN | -0.036% | -3.8% | 2404 |
| MGNX@2013-10-10 | MGNX | -0.035% | -3.7% | 1742 |
| TUP@2004-01-02 | TUP | 0.034% | 3.5% | 2368 |
| EBIX@2004-01-02 | EBIX | -0.032% | -3.3% | 2402 |
| MTW@2004-01-02 | MTW | -0.032% | -3.3% | 2412 |
| ABMD@2004-01-02 | ABMD | 0.032% | 3.3% | 2410 |
| MDCA@2004-01-02 | MDCA | 0.032% | 3.3% | 692 |
| REGN@2004-01-02 | REGN | -0.031% | -3.3% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | 0.00150 | 172.2% | 0.2585% | 2.7% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | -0.00128 | 130.4% | -0.1670% | -1.8% |  |
| 2021-01-27 | GME@2004-01-02 | GME | -0.00109 | 134.8% | -0.1464% | -1.5% |  |
| 2021-02-24 | GME@2004-01-02 | GME | -0.00137 | 103.9% | -0.1426% | -1.5% |  |
| 2014-10-06 | SOLR@2008-07-24 | GTAT | -0.00152 | -92.8% | 0.1407% | 1.5% | yes |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00060 | 230.9% | -0.1386% | -1.5% |  |
| 2016-06-27 | HTWR@2009-02-25 | HTWR | -0.00128 | 92.8% | -0.1188% | -1.2% |  |
| 2019-07-31 | TWOU@2014-03-28 | TWOU | -0.00174 | -64.9% | 0.1132% | 1.2% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | 0.00066 | 168.1% | 0.1114% | 1.2% |  |
| 2016-11-02 | ADPT@2014-06-25 | ADPT | -0.00164 | -68.0% | 0.1112% | 1.2% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.50 | 0.51 | 0.55 |

## Trials

Trials in this window, every evaluation counted: **58,102**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
