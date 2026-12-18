# r2_fc3_fund_breadth__xprof

The main score minus its cross-sectional fit on the rank of the profitability level (NI ttm / assets): breadth beyond being profitable.

Family FU-C, catalogue idea FC3; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.48** |
| Sharpe, gross, unsmoothed | 0.48 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.27 / 0.27 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.51 / 0.51 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -137% / 12% / 11% |
| rank IC (1 session ahead), mean | 0.0074 |
| IC information ratio, annualised | 2.19 |
| IC t-stat (Newey-West, 10 lags) | 6.51 |
| years with positive IC | 90% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0074 / 6.51 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.48 |
| best-net smoothing half-life (sessions) | 0 |
| Sharpe, gross, best-net half-life | 0.48 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.12 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.12 |
| Sharpe, net, traded one session later | -0.00 |
| Sharpe, net of the cost model ($100M) | -0.37 |
| annual return, net of 5 bps | 0.26% |
| daily turnover | 4.3% |
| cost-model cost a year | 1.61% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.69% / 0.35% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 78% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.97.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.48 | 0.45 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.48 | 0.45 |
| residual Sharpe after momentum and reversal | 0.27 | 0.57 |
| Sharpe, gross, returns clipped at ±30% | 0.51 | 0.48 |
| rank IC x 100 | 0.74 | 0.81 |
| IC t-stat | 6.51 | 6.42 |
| P&L t-stat, gross, unsmoothed | 1.48 | 1.38 |
| Sharpe, gross, best-net half-life | 0.48 | 0.45 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.12 | 0.15 |
| best-net half-life | 0 | 0 |
| style R² | 0.60 | 0.65 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.48 | **0.27** | 0.37 | 0.01 | 0.59 |
| unsmoothed (h0) | 0.48 | 0.27 | 0.37 | 0.01 | 0.59 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.07 | -0.20 | 0.09 | 0.01 | -0.02 | -0.04 | 0.67 | -0.05 | 0.23 | 0.21 | -0.31 | -0.29 | -0.20 | -0.16 | 0.42 | 0.60 | -0.23 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.12 | 0.48 | 0.26% | 0.54% | 4.3% |
| 2 | 0.03 | 0.35 | 0.07% | 0.45% | 3.6% |
| 5 | 0.00 | 0.30 | 0.00% | 0.42% | 3.3% |
| 10 | -0.00 | 0.28 | -0.00% | 0.39% | 3.1% |
| 20 | 0.01 | 0.27 | 0.02% | 0.36% | 2.8% |
| 40 | 0.04 | 0.29 | 0.10% | 0.33% | 2.6% |
| 60 | 0.06 | 0.31 | 0.15% | 0.31% | 2.5% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.74 | 0.69 | 0.67 | 0.66 | 0.65 | 0.63 | 0.63 | 0.63 | 0.62 | 0.61 | 0.62 | 0.61 | 0.60 | 0.59 | 0.58 | 0.57 | 0.58 | 0.58 | 0.56 | 0.55 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=0).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.93 | 1.47 | 1.00 | 1.47 | 1.00 | 1.47 | 1.00 |
| 2013 | 0.57 | 0.78 | 0.19 | 0.78 | 0.19 | 0.78 | 0.19 |
| 2014 | 0.72 | 1.56 | 0.91 | 1.56 | 0.91 | 1.56 | 0.91 |
| 2015 | 1.38 | 1.30 | 0.94 | 1.30 | 0.94 | 1.30 | 0.94 |
| 2016 | 0.32 | -1.29 | -1.65 | -1.29 | -1.65 | -1.29 | -1.65 |
| 2017 | 1.72 | 2.86 | 2.45 | 2.86 | 2.45 | 2.86 | 2.45 |
| 2018 | 0.64 | 0.52 | 0.02 | 0.52 | 0.02 | 0.52 | 0.02 |
| 2019 | -0.01 | -0.68 | -1.11 | -0.68 | -1.11 | -0.68 | -1.11 |
| 2020 | 0.29 | -0.65 | -0.86 | -0.65 | -0.86 | -0.65 | -0.86 |
| 2021 | 0.86 | 1.28 | 0.93 | 1.28 | 0.93 | 1.28 | 0.93 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.48

- Top 1% of name-days: -137% of the gross P&L (12% of the absolute contributions); top 10 names: 11%.
- Returns clipped at ±30%: gross Sharpe 0.51 (return a year 1.11% against 1.05%).
- Against the market: long side 0.69% a year (Sharpe 0.44), short side 0.35% (Sharpe 0.30; positive = its names lagged the market); long share 67%. Raw: long 8.57%, short -7.52%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 16% | 0.17% | 0.18 | 0.33 |
| mid | 56% | 0.59% | 0.59 | 0.33 |
| high | 27% | 0.29% | 0.27 | 0.35 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | -0.062% | -5.9% | 2285 |
| NVAX@2004-01-02 | NVAX | 0.044% | 4.2% | 985 |
| NVCR@2015-10-02 | NVCR | 0.039% | 3.7% | 1113 |
| DXCM@2005-04-14 | DXCM | 0.035% | 3.4% | 2517 |
| TSLA@2010-06-29 | TSLA | 0.033% | 3.2% | 2517 |
| IMGN@2004-01-02 | IMGN | 0.032% | 3.1% | 1340 |
| STRP@2013-08-01 |  | -0.031% | -2.9% | 565 |
| SM@2004-01-02 | SM | -0.031% | -2.9% | 2307 |
| SGMO@2004-01-02 | SGMO | 0.030% | 2.8% | 1890 |
| LE@2014-04-07 | LE | 0.029% | 2.8% | 1696 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | 0.00160 | 172.2% | 0.2749% | 2.6% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00085 | 230.9% | 0.1957% | 1.9% |  |
| 2021-01-27 | GME@2004-01-02 | GME | -0.00124 | 134.8% | -0.1673% | -1.6% |  |
| 2014-10-06 | SOLR@2008-07-24 | GTAT | -0.00161 | -92.8% | 0.1490% | 1.4% | yes |
| 2021-02-24 | GME@2004-01-02 | GME | -0.00142 | 103.9% | -0.1479% | -1.4% |  |
| 2016-11-11 | PTCT@2013-06-20 | PTCT | 0.00160 | 88.3% | 0.1417% | 1.3% |  |
| 2015-05-06 | GEVA@2011-11-04 | GEVA | -0.00119 | 112.2% | -0.1333% | -1.3% |  |
| 2017-09-07 | NLNK@2011-11-11 | NLNK | 0.00176 | 74.6% | 0.1309% | 1.2% |  |
| 2019-02-25 | ONCE@2015-01-30 | ONCE | 0.00108 | 120.1% | 0.1293% | 1.2% |  |
| 2013-07-15 | LEAP@2005-06-29 | LEAP | -0.00109 | 112.4% | -0.1221% | -1.2% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.63 | 0.76 | 0.86 |

## Trials

Trials in this window, every evaluation counted: **20,372**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
