# r2_fc3_fund_breadth__xesue

The main score minus its cross-sectional fit on the rank of EPS SUE (the headline surprise the market reacts to).

Family FU-C, catalogue idea FC3; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.66** |
| Sharpe, gross, unsmoothed | 0.66 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.51 / 0.51 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.72 / 0.72 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -70% / 12% / 8% |
| rank IC (1 session ahead), mean | 0.0057 |
| IC information ratio, annualised | 2.08 |
| IC t-stat (Newey-West, 10 lags) | 6.02 |
| years with positive IC | 100% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0057 / 6.02 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.00 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.47 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.18 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.14 |
| Sharpe, net, traded one session later | 0.18 |
| Sharpe, net of the cost model ($100M) | -0.09 |
| annual return, net of 5 bps | 0.37% |
| daily turnover | 2.5% |
| cost-model cost a year | 0.87% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.60% / 0.32% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 79% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.95.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.66 | 0.57 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.66 | 0.57 |
| residual Sharpe after momentum and reversal | 0.51 | 0.63 |
| Sharpe, gross, returns clipped at ±30% | 0.72 | 0.62 |
| rank IC x 100 | 0.57 | 0.61 |
| IC t-stat | 6.02 | 5.87 |
| P&L t-stat, gross, unsmoothed | 2.00 | 1.72 |
| Sharpe, gross, best-net half-life | 0.47 | 0.48 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.18 | 0.24 |
| best-net half-life | 60 | 60 |
| style R² | 0.52 | 0.57 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.66 | **0.51** | 0.27 | 0.02 | 0.45 |
| unsmoothed (h0) | 0.66 | 0.51 | 0.27 | 0.02 | 0.45 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.05 | -0.15 | 0.09 | 0.04 | -0.02 | -0.01 | 0.57 | -0.07 | 0.33 | 0.14 | -0.32 | -0.28 | -0.19 | -0.18 | 0.50 | 0.52 | -0.18 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.14 | 0.66 | 0.24% | 0.68% | 5.4% |
| 2 | 0.13 | 0.55 | 0.23% | 0.51% | 4.1% |
| 5 | 0.11 | 0.49 | 0.19% | 0.46% | 3.6% |
| 10 | 0.11 | 0.47 | 0.21% | 0.42% | 3.3% |
| 20 | 0.12 | 0.45 | 0.24% | 0.38% | 3.0% |
| 40 | 0.16 | 0.46 | 0.32% | 0.34% | 2.7% |
| 60 | 0.18 | 0.47 | 0.37% | 0.32% | 2.5% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.57 | 0.55 | 0.52 | 0.51 | 0.52 | 0.49 | 0.49 | 0.49 | 0.48 | 0.48 | 0.49 | 0.47 | 0.47 | 0.47 | 0.45 | 0.45 | 0.45 | 0.45 | 0.44 | 0.42 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.71 | 1.59 | 0.97 | 1.59 | 0.97 | 0.90 | 0.54 |
| 2013 | 0.27 | 0.31 | -0.52 | 0.31 | -0.52 | 0.17 | -0.27 |
| 2014 | 0.59 | 1.73 | 0.93 | 1.73 | 0.93 | 1.33 | 0.88 |
| 2015 | 0.85 | 1.12 | 0.56 | 1.12 | 0.56 | 1.15 | 0.83 |
| 2016 | 0.08 | -1.70 | -2.20 | -1.70 | -2.20 | -1.60 | -1.86 |
| 2017 | 1.42 | 3.24 | 2.70 | 3.24 | 2.70 | 2.60 | 2.35 |
| 2018 | 0.67 | 1.08 | 0.44 | 1.08 | 0.44 | 0.87 | 0.53 |
| 2019 | 0.08 | 0.07 | -0.52 | 0.07 | -0.52 | -1.15 | -1.48 |
| 2020 | 0.35 | -0.42 | -0.77 | -0.42 | -0.77 | -0.36 | -0.57 |
| 2021 | 0.72 | 1.37 | 0.91 | 1.37 | 0.91 | 1.58 | 1.33 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.66

- Top 1% of name-days: -70% of the gross P&L (12% of the absolute contributions); top 10 names: 8%.
- Returns clipped at ±30%: gross Sharpe 0.72 (return a year 1.26% against 1.18%).
- Against the market: long side 0.75% a year (Sharpe 0.54), short side 0.42% (Sharpe 0.41; positive = its names lagged the market); long share 64%. Raw: long 8.62%, short -7.45%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 24% | 0.28% | 0.32 | 0.32 |
| mid | 51% | 0.60% | 0.66 | 0.33 |
| high | 26% | 0.30% | 0.34 | 0.35 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | -0.080% | -6.8% | 2285 |
| NVAX@2004-01-02 | NVAX | 0.054% | 4.6% | 985 |
| FLGT@2016-09-29 | FLGT | 0.032% | 2.7% | 442 |
| DXCM@2005-04-14 | DXCM | 0.032% | 2.7% | 2517 |
| ENPH@2012-03-30 | ENPH | 0.031% | 2.6% | 989 |
| SM@2004-01-02 | SM | -0.031% | -2.6% | 2307 |
| SGMO@2004-01-02 | SGMO | 0.030% | 2.5% | 1890 |
| NVCR@2015-10-02 | NVCR | 0.029% | 2.5% | 1113 |
| REGN@2004-01-02 | REGN | -0.029% | -2.5% | 2517 |
| FIZ@2004-01-02 | FIZZ | 0.029% | 2.5% | 1471 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | 0.00151 | 172.2% | 0.2609% | 2.2% |  |
| 2021-01-27 | GME@2004-01-02 | GME | -0.00154 | 134.8% | -0.2081% | -1.8% |  |
| 2021-02-24 | GME@2004-01-02 | GME | -0.00180 | 103.9% | -0.1874% | -1.6% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00065 | 230.9% | 0.1512% | 1.3% |  |
| 2021-01-26 | GME@2004-01-02 | GME | -0.00153 | 92.7% | -0.1421% | -1.2% |  |
| 2013-07-15 | LEAP@2005-06-29 | LEAP | -0.00122 | 112.4% | -0.1372% | -1.2% |  |
| 2014-10-06 | SOLR@2008-07-24 | GTAT | -0.00147 | -92.8% | 0.1361% | 1.2% | yes |
| 2019-02-25 | ONCE@2015-01-30 | ONCE | 0.00109 | 120.1% | 0.1313% | 1.1% |  |
| 2016-06-27 | HTWR@2009-02-25 | HTWR | -0.00140 | 92.8% | -0.1301% | -1.1% |  |
| 2020-12-14 | ARVN@2018-09-27 | ARVN | -0.00126 | 95.1% | -0.1201% | -1.0% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.58 | 0.57 | 0.61 |

## Trials

Trials in this window, every evaluation counted: **60,202**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
