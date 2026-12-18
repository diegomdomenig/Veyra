# r2_nw1_nonews_reversal__d3_av

__d3 only where the mean dollar volume of t-3 .. t-1 over its 63-session mean is at least 1.25 (volume without news over the quiet days).

Family NW, catalogue idea NW1; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=10)** | **0.97** |
| Sharpe, gross, unsmoothed | 0.52 |
| Sharpe, gross, after momentum and reversal (h=10 / h0) | 0.63 / 0.12 |
| Sharpe, gross, returns clipped at ±30% (h=10 / h0) | 0.96 / 0.54 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 43% / 21% / 7% |
| rank IC (1 session ahead), mean | 0.0010 |
| IC information ratio, annualised | 0.59 |
| IC t-stat (Newey-West, 10 lags) | 1.85 |
| years with positive IC | 70% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0021 / 0.99 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.55 |
| best-net smoothing half-life (sessions) | 20 |
| Sharpe, gross, best-net half-life | 0.88 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.19 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.06 |
| Sharpe, net, traded one session later | 0.04 |
| Sharpe, net of the cost model ($100M) | -1.04 |
| annual return, net of 5 bps | 0.44% |
| daily turnover | 10.4% |
| cost-model cost a year | 4.10% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.63% / 1.38% |
| beta to the equal-weighted market | 0.03 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.84.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.97 | 0.82 |
| best-gross half-life | 10 | 2 |
| Sharpe, gross, unsmoothed | 0.52 | 0.60 |
| residual Sharpe after momentum and reversal | 0.63 | 0.48 |
| Sharpe, gross, returns clipped at ±30% | 0.96 | 0.84 |
| rank IC x 100 | 0.10 | 0.21 |
| IC t-stat | 1.85 | 3.11 |
| P&L t-stat, gross, unsmoothed | 1.55 | 1.93 |
| Sharpe, gross, best-net half-life | 0.88 | 0.71 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.19 | 0.36 |
| best-net half-life | 20 | 60 |
| style R² | 0.36 | 0.47 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=10) | 0.97 | **0.63** | -0.02 | 0.41 | 0.38 |
| unsmoothed (h0) | 0.52 | 0.12 | 0.01 | 0.80 | 0.29 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.27 | 0.23 | -0.02 | -0.06 | 0.04 | 0.20 | -0.12 | -0.52 | 0.03 | -0.16 | 0.10 | 0.20 | 0.14 | 0.15 | 0.06 | 0.36 | -0.67 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -2.44 | 0.52 | -13.62% | 16.29% | 129.3% |
| 2 | -0.92 | 0.82 | -3.39% | 6.18% | 49.0% |
| 5 | -0.27 | 0.95 | -0.77% | 3.29% | 26.1% |
| 10 | 0.06 | 0.97 | 0.14% | 2.03% | 16.1% |
| 20 | 0.19 | 0.88 | 0.44% | 1.31% | 10.4% |
| 40 | 0.17 | 0.72 | 0.36% | 0.94% | 7.5% |
| 60 | 0.16 | 0.66 | 0.33% | 0.82% | 6.5% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.10 | 0.06 | 0.04 | 0.02 | 0.03 | 0.07 | 0.04 | 0.03 | 0.09 | 0.08 | 0.18 | 0.07 | 0.04 | -0.00 | -0.00 | 0.06 | 0.05 | 0.02 | -0.03 | -0.08 |

## By year

Sharpe gross / net at the best-gross half-life (h=10), unsmoothed (h0) and at the best-net half-life (h=20).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.08 | 1.92 | 0.66 | 1.17 | -2.90 | 1.76 | 0.81 |
| 2013 | 0.33 | 0.89 | -0.66 | 0.87 | -4.19 | 0.51 | -0.61 |
| 2014 | 0.10 | -0.01 | -0.92 | -1.12 | -4.80 | 0.05 | -0.59 |
| 2015 | 0.20 | 2.40 | 1.22 | 1.41 | -1.83 | 1.77 | 0.92 |
| 2016 | 0.20 | 0.56 | -0.50 | 0.34 | -2.79 | 0.68 | -0.11 |
| 2017 | -0.06 | 1.76 | 0.69 | -0.37 | -3.92 | 1.96 | 1.16 |
| 2018 | 0.14 | 0.64 | -0.62 | 0.78 | -3.33 | 0.28 | -0.64 |
| 2019 | -0.21 | 1.04 | -0.09 | -0.16 | -3.33 | 1.24 | 0.39 |
| 2020 | 0.30 | 0.96 | 0.46 | 1.74 | 0.03 | 0.77 | 0.37 |
| 2021 | -0.07 | 0.69 | -0.02 | -0.05 | -2.63 | 0.77 | 0.20 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=10), gross Sharpe 0.97

- Top 1% of name-days: 43% of the gross P&L (21% of the absolute contributions); top 10 names: 7%.
- Returns clipped at ±30%: gross Sharpe 0.96 (return a year 2.33% against 2.41%).
- Against the market: long side 0.82% a year (Sharpe 0.55), short side 1.60% (Sharpe 0.82; positive = its names lagged the market); long share 34%. Raw: long 8.69%, short -6.27%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 40% | 0.96% | 0.72 | 0.42 |
| mid | 30% | 0.73% | 0.56 | 0.36 |
| high | 30% | 0.72% | 0.78 | 0.22 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| CNSL@2005-07-22 | CNSL | -0.078% | -3.2% | 1865 |
| ZGNX@2010-11-23 | ZGNX | 0.069% | 2.8% | 1519 |
| SGMS@2004-01-02 | SGMS | -0.061% | -2.5% | 2517 |
| ARNA@2004-01-02 | ARNA | 0.057% | 2.3% | 1577 |
| DERM@2014-10-03 |  | 0.054% | 2.3% | 747 |
| TCK@2006-06-29 | TECK | 0.053% | 2.2% | 2431 |
| INSM@2004-01-02 | INSM | 0.052% | 2.1% | 2005 |
| ITCI@2014-01-31 | ITCI | -0.050% | -2.1% | 1396 |
| WVE@2015-11-11 | WVE | 0.042% | 1.7% | 632 |
| SA@2004-04-20 | SA | 0.039% | 1.6% | 2386 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | 0.00421 | 172.2% | 0.7244% | 3.0% |  |
| 2019-03-18 | DERM@2014-10-03 | DERM | 0.00550 | 84.4% | 0.4641% | 1.9% |  |
| 2019-04-25 | CNSL@2005-07-22 | CNSL | 0.01112 | -34.2% | -0.3803% | -1.6% |  |
| 2013-07-15 | LEAP@2005-06-29 | LEAP | -0.00293 | 112.4% | -0.3295% | -1.4% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | 0.00257 | 119.6% | 0.3079% | 1.3% |  |
| 2020-02-10 | TCO@2004-01-02 | TCO | -0.00577 | 53.2% | -0.3069% | -1.3% |  |
| 2019-06-17 | BID@2004-01-02 | BID | 0.00465 | 58.6% | 0.2722% | 1.1% |  |
| 2017-09-07 | NLNK@2011-11-11 | NLNK | -0.00338 | 74.6% | -0.2520% | -1.0% |  |
| 2018-08-09 | TTGT@2007-05-17 | TTGT | 0.01388 | -16.9% | -0.2352% | -1.0% |  |
| 2019-02-06 | STNG@2010-03-31 | STNG | 0.04145 | -5.6% | -0.2340% | -1.0% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.52

- Top 1% of name-days: 11% of the gross P&L (18% of the absolute contributions); top 10 names: -5%.
- Returns clipped at ±30%: gross Sharpe 0.54 (return a year 2.95% against 2.92%).
- Against the market: long side 1.01% a year (Sharpe 0.26), short side 1.87% (Sharpe 0.42; positive = its names lagged the market); long share 35%. Raw: long 8.97%, short -6.05%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 45% | 1.31% | 0.35 | 0.45 |
| mid | 14% | 0.42% | 0.12 | 0.36 |
| high | 41% | 1.19% | 0.65 | 0.19 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| LOCK@2012-10-03 | LOCK | 0.254% | 8.7% | 83 |
| ARCE@2018-09-26 | ARCE | 0.250% | 8.6% | 57 |
| CNSL@2005-07-22 | CNSL | -0.178% | -6.1% | 281 |
| TCO@2004-01-02 | TCO | -0.165% | -5.6% | 262 |
| XENT@2014-07-24 | XENT | -0.155% | -5.3% | 175 |
| TK@2004-01-02 | TK | -0.151% | -5.2% | 213 |
| CTMX@2015-10-08 | CTMX | 0.149% | 5.1% | 101 |
| SSYS@2004-01-02 | SSYS | -0.148% | -5.0% | 195 |
| SAGE@2014-07-18 | SAGE | -0.146% | -5.0% | 78 |
| TGI@2004-01-02 | TGI | 0.145% | 5.0% | 199 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2015-01-02 | LOCK@2012-10-03 | LOCK | -0.14428 | -14.2% | 2.0422% | 7.0% |  |
| 2020-04-29 | CTMX@2015-10-08 | CTMX | 0.07837 | 25.3% | 1.9839% | 6.8% |  |
| 2020-02-10 | TCO@2004-01-02 | TCO | -0.03166 | 53.2% | -1.6848% | -5.8% |  |
| 2019-03-18 | DERM@2014-10-03 | DERM | 0.01989 | 84.4% | 1.6774% | 5.7% |  |
| 2020-05-08 | PAMT@2012-03-22 | HEAR | -0.07928 | -18.2% | 1.4422% | 4.9% |  |
| 2021-07-14 | GKOS@2015-06-25 | GKOS | 0.06002 | -21.4% | -1.2850% | -4.4% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | 0.00641 | 193.5% | 1.2394% | 4.2% |  |
| 2020-04-16 | CGEN@2004-01-02 | CGEN | -0.06069 | 20.1% | -1.2191% | -4.2% |  |
| 2019-04-25 | CNSL@2005-07-22 | CNSL | 0.03062 | -34.2% | -1.0472% | -3.6% |  |
| 2019-03-01 | IMGN@2004-01-02 | IMGN | 0.02184 | -46.8% | -1.0225% | -3.5% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.05 | 0.12 | 0.20 |

## Trials

Trials in this window, every evaluation counted: **16,970**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
