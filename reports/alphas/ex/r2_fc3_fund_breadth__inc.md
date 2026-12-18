# r2_fc3_fund_breadth__inc

Breadth over the five income-statement signals only (revenue growth, gross and operating margin, NI change, SG&A ratio; at least 3 available) (FC3 c).

Family FU-C, catalogue idea FC3; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.37** |
| Sharpe, gross, unsmoothed | 0.37 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.11 / 0.11 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.41 / 0.41 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -212% / 11% / 6% |
| rank IC (1 session ahead), mean | 0.0070 |
| IC information ratio, annualised | 2.09 |
| IC t-stat (Newey-West, 10 lags) | 6.34 |
| years with positive IC | 100% |
| share of names scored exactly 0 (sparse above 50%) | 8% |
| event IC (scored names only), mean / t-stat | 0.0074 / 6.38 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.16 |
| best-net smoothing half-life (sessions) | 0 |
| Sharpe, gross, best-net half-life | 0.37 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.01 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.01 |
| Sharpe, net, traded one session later | -0.03 |
| Sharpe, net of the cost model ($100M) | -0.47 |
| annual return, net of 5 bps | 0.03% |
| daily turnover | 4.1% |
| cost-model cost a year | 1.55% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.57% / 0.21% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 78% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.95.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.37 | 0.29 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.37 | 0.29 |
| residual Sharpe after momentum and reversal | 0.11 | 0.36 |
| Sharpe, gross, returns clipped at ±30% | 0.41 | 0.33 |
| rank IC x 100 | 0.70 | 0.81 |
| IC t-stat | 6.34 | 6.32 |
| P&L t-stat, gross, unsmoothed | 1.16 | 0.89 |
| Sharpe, gross, best-net half-life | 0.37 | 0.29 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.01 | 0.01 |
| best-net half-life | 0 | 0 |
| style R² | 0.61 | 0.67 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.37 | **0.11** | 0.37 | 0.01 | 0.60 |
| unsmoothed (h0) | 0.37 | 0.11 | 0.37 | 0.01 | 0.60 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.08 | -0.21 | 0.04 | 0.04 | -0.02 | -0.05 | 0.68 | -0.02 | 0.28 | 0.23 | -0.31 | -0.29 | -0.16 | -0.15 | 0.41 | 0.61 | -0.51 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.01 | 0.37 | 0.03% | 0.52% | 4.1% |
| 2 | -0.02 | 0.30 | -0.04% | 0.44% | 3.5% |
| 5 | -0.03 | 0.27 | -0.07% | 0.41% | 3.2% |
| 10 | -0.04 | 0.24 | -0.10% | 0.38% | 3.1% |
| 20 | -0.05 | 0.22 | -0.12% | 0.36% | 2.8% |
| 40 | -0.03 | 0.23 | -0.06% | 0.32% | 2.6% |
| 60 | 0.00 | 0.25 | 0.00% | 0.31% | 2.5% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.70 | 0.68 | 0.66 | 0.65 | 0.65 | 0.64 | 0.63 | 0.63 | 0.61 | 0.61 | 0.61 | 0.60 | 0.59 | 0.58 | 0.57 | 0.56 | 0.57 | 0.56 | 0.55 | 0.54 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=0).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.70 | 0.76 | 0.31 | 0.76 | 0.31 | 0.76 | 0.31 |
| 2013 | 0.58 | 0.09 | -0.50 | 0.09 | -0.50 | 0.09 | -0.50 |
| 2014 | 0.59 | 1.34 | 0.65 | 1.34 | 0.65 | 1.34 | 0.65 |
| 2015 | 1.48 | 1.51 | 1.16 | 1.51 | 1.16 | 1.51 | 1.16 |
| 2016 | 0.11 | -1.46 | -1.81 | -1.46 | -1.81 | -1.46 | -1.81 |
| 2017 | 1.70 | 2.72 | 2.30 | 2.72 | 2.30 | 2.72 | 2.30 |
| 2018 | 0.38 | -0.35 | -0.87 | -0.35 | -0.87 | -0.35 | -0.87 |
| 2019 | 0.00 | -1.03 | -1.45 | -1.03 | -1.45 | -1.03 | -1.45 |
| 2020 | 0.49 | -0.15 | -0.37 | -0.15 | -0.37 | -0.15 | -0.37 |
| 2021 | 0.97 | 1.37 | 1.04 | 1.37 | 1.04 | 1.37 | 1.04 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.37

- Top 1% of name-days: -212% of the gross P&L (11% of the absolute contributions); top 10 names: 6%.
- Returns clipped at ±30%: gross Sharpe 0.41 (return a year 0.86% against 0.79%).
- Against the market: long side 0.57% a year (Sharpe 0.37), short side 0.21% (Sharpe 0.18; positive = its names lagged the market); long share 74%. Raw: long 8.45%, short -7.65%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 19% | 0.15% | 0.16 | 0.33 |
| mid | 64% | 0.50% | 0.52 | 0.33 |
| high | 17% | 0.14% | 0.13 | 0.34 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | -0.059% | -7.5% | 2285 |
| DXCM@2005-04-14 | DXCM | 0.038% | 4.8% | 2517 |
| FGEN@2014-11-14 | FGEN | -0.038% | -4.7% | 1552 |
| WTW@2004-01-02 | WW | 0.036% | 4.5% | 2411 |
| LE@2014-04-07 | LE | 0.035% | 4.5% | 1696 |
| FIVE@2012-07-19 | FIVE | 0.035% | 4.4% | 2120 |
| STRP@2013-08-01 |  | -0.034% | -4.3% | 565 |
| NVCR@2015-10-02 | NVCR | 0.034% | 4.3% | 1113 |
| ANGI@2011-11-17 | ANGI | -0.032% | -4.1% | 2034 |
| ENPH@2012-03-30 | ENPH | 0.032% | 4.1% | 989 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00130 | 230.9% | 0.3012% | 3.8% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.00114 | 130.4% | 0.1491% | 1.9% |  |
| 2014-10-06 | SOLR@2008-07-24 | GTAT | -0.00154 | -92.8% | 0.1428% | 1.8% | yes |
| 2015-05-06 | GEVA@2011-11-04 | GEVA | -0.00127 | 112.2% | -0.1422% | -1.8% |  |
| 2021-01-27 | GME@2004-01-02 | GME | -0.00103 | 134.8% | -0.1393% | -1.8% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | 0.00078 | 172.2% | 0.1341% | 1.7% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | -0.00078 | 168.1% | -0.1315% | -1.7% |  |
| 2016-11-11 | PTCT@2013-06-20 | PTCT | 0.00145 | 88.3% | 0.1284% | 1.6% |  |
| 2021-02-24 | GME@2004-01-02 | GME | -0.00120 | 103.9% | -0.1250% | -1.6% |  |
| 2013-07-15 | LEAP@2005-06-29 | LEAP | -0.00107 | 112.4% | -0.1208% | -1.5% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.59 | 0.71 | 0.86 |

## Trials

Trials in this window, every evaluation counted: **20,078**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
