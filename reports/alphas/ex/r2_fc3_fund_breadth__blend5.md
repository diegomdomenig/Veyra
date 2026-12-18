# r2_fc3_fund_breadth__blend5

Mean of the centred ranks of the breadth score and the CFO change (line 5): the strongest line, confirmed by breadth.

Family FU-C, catalogue idea FC3; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.84** |
| Sharpe, gross, unsmoothed | 0.84 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.78 / 0.78 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.93 / 0.93 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -95% / 12% / 3% |
| rank IC (1 session ahead), mean | 0.0088 |
| IC information ratio, annualised | 3.06 |
| IC t-stat (Newey-West, 10 lags) | 8.84 |
| years with positive IC | 100% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0088 / 8.83 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.61 |
| best-net smoothing half-life (sessions) | 0 |
| Sharpe, gross, best-net half-life | 0.84 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.42 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.42 |
| Sharpe, net, traded one session later | 0.22 |
| Sharpe, net of the cost model ($100M) | -0.17 |
| annual return, net of 5 bps | 0.84% |
| daily turnover | 4.5% |
| cost-model cost a year | 1.74% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.14% / 0.50% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 85% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.95.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.84 | 0.68 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.84 | 0.68 |
| residual Sharpe after momentum and reversal | 0.78 | 0.87 |
| Sharpe, gross, returns clipped at ±30% | 0.93 | 0.76 |
| rank IC x 100 | 0.88 | 0.94 |
| IC t-stat | 8.84 | 8.37 |
| P&L t-stat, gross, unsmoothed | 2.61 | 2.04 |
| Sharpe, gross, best-net half-life | 0.84 | 0.68 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.42 | 0.34 |
| best-net half-life | 0 | 0 |
| style R² | 0.53 | 0.60 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.84 | **0.78** | 0.30 | 0.01 | 0.48 |
| unsmoothed (h0) | 0.84 | 0.78 | 0.30 | 0.01 | 0.48 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.08 | -0.22 | 0.01 | 0.01 | 0.00 | -0.11 | 0.60 | -0.07 | 0.17 | 0.23 | -0.26 | -0.25 | -0.07 | -0.12 | 0.36 | 0.53 | 0.20 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.42 | 0.84 | 0.84% | 0.57% | 4.5% |
| 2 | 0.28 | 0.64 | 0.56% | 0.48% | 3.8% |
| 5 | 0.23 | 0.57 | 0.47% | 0.45% | 3.6% |
| 10 | 0.24 | 0.57 | 0.50% | 0.42% | 3.4% |
| 20 | 0.30 | 0.61 | 0.64% | 0.39% | 3.1% |
| 40 | 0.36 | 0.63 | 0.77% | 0.35% | 2.8% |
| 60 | 0.36 | 0.63 | 0.80% | 0.34% | 2.7% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.88 | 0.80 | 0.77 | 0.76 | 0.75 | 0.73 | 0.71 | 0.71 | 0.71 | 0.70 | 0.70 | 0.69 | 0.71 | 0.70 | 0.69 | 0.69 | 0.68 | 0.68 | 0.66 | 0.66 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=0).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.98 | 1.74 | 1.19 | 1.74 | 1.19 | 1.74 | 1.19 |
| 2013 | 0.59 | 0.80 | 0.11 | 0.80 | 0.11 | 0.80 | 0.11 |
| 2014 | 0.84 | 1.33 | 0.65 | 1.33 | 0.65 | 1.33 | 0.65 |
| 2015 | 1.37 | 1.90 | 1.44 | 1.90 | 1.44 | 1.90 | 1.44 |
| 2016 | 0.60 | -0.80 | -1.25 | -0.80 | -1.25 | -0.80 | -1.25 |
| 2017 | 1.76 | 3.08 | 2.64 | 3.08 | 2.64 | 3.08 | 2.64 |
| 2018 | 1.04 | 2.15 | 1.60 | 2.15 | 1.60 | 2.15 | 1.60 |
| 2019 | 0.05 | -0.37 | -0.88 | -0.37 | -0.88 | -0.37 | -0.88 |
| 2020 | 0.30 | -0.88 | -1.12 | -0.88 | -1.12 | -0.88 | -1.12 |
| 2021 | 1.28 | 2.23 | 1.86 | 2.23 | 1.86 | 2.23 | 1.86 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.84

- Top 1% of name-days: -95% of the gross P&L (12% of the absolute contributions); top 10 names: 3%.
- Returns clipped at ±30%: gross Sharpe 0.93 (return a year 1.78% against 1.66%).
- Against the market: long side 1.14% a year (Sharpe 0.76), short side 0.50% (Sharpe 0.45; positive = its names lagged the market); long share 69%. Raw: long 9.01%, short -7.35%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 33% | 0.54% | 0.60 | 0.33 |
| mid | 41% | 0.68% | 0.72 | 0.34 |
| high | 26% | 0.44% | 0.42 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | -0.073% | -4.4% | 2285 |
| NVAX@2004-01-02 | NVAX | 0.056% | 3.4% | 985 |
| IMGN@2004-01-02 | IMGN | 0.038% | 2.3% | 1340 |
| STRP@2013-08-01 |  | -0.038% | -2.3% | 565 |
| SOLR@2008-07-24 |  | 0.036% | 2.1% | 506 |
| DXCM@2005-04-14 | DXCM | 0.035% | 2.1% | 2517 |
| IMMU@2004-01-02 |  | -0.035% | -2.1% | 926 |
| ITCI@2014-01-31 | ITCI | -0.034% | -2.1% | 1348 |
| NVCR@2015-10-02 | NVCR | 0.033% | 2.0% | 1113 |
| ENPH@2012-03-30 | ENPH | 0.033% | 2.0% | 989 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00131 | 171.6% | -0.2244% | -1.4% |  |
| 2021-01-27 | GME@2004-01-02 | GME | -0.00144 | 134.8% | -0.1939% | -1.2% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | 0.00108 | 172.2% | 0.1867% | 1.1% |  |
| 2021-02-24 | GME@2004-01-02 | GME | -0.00164 | 103.9% | -0.1709% | -1.0% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | -0.00095 | 151.2% | -0.1436% | -0.9% |  |
| 2014-10-06 | SOLR@2008-07-24 | GTAT | -0.00150 | -92.8% | 0.1396% | 0.8% | yes |
| 2019-02-25 | ONCE@2015-01-30 | ONCE | 0.00112 | 120.1% | 0.1346% | 0.8% |  |
| 2021-01-26 | GME@2004-01-02 | GME | -0.00143 | 92.7% | -0.1326% | -0.8% |  |
| 2019-06-06 | LJPC@2004-01-02 | LJPC | 0.00135 | 92.5% | 0.1247% | 0.8% |  |
| 2015-05-06 | GEVA@2011-11-04 | GEVA | -0.00111 | 112.2% | -0.1241% | -0.7% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.86 | 0.82 | 1.01 |

## Trials

Trials in this window, every evaluation counted: **22,206**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
