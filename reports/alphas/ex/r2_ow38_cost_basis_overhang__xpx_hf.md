# r2_ow38_cost_basis_overhang__xpx_hf

Institutional capital-gains overhang: ACT 13F filers' (10-500 positions) average cost rebuilt from quarterly share changes (13 quarters), share-weighted RP, CGO = 1 - RP / P; __xpx, hedge-fund advisers only.

Family OW, catalogue idea OW38; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=20)** | **0.97** |
| Sharpe, gross, unsmoothed | 0.86 |
| Sharpe, gross, after momentum and reversal (h=20 / h0) | 0.92 / 0.70 |
| Sharpe, gross, returns clipped at ±30% (h=20 / h0) | 0.99 / 0.83 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -11% / 16% / -0% |
| rank IC (1 session ahead), mean | 0.0012 |
| IC information ratio, annualised | 0.57 |
| IC t-stat (Newey-West, 10 lags) | 1.67 |
| years with positive IC | 60% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0012 / 1.67 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.34 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.96 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.66 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.64 |
| Sharpe, net, traded one session later | 0.66 |
| Sharpe, net of the cost model ($100M) | 0.28 |
| annual return, net of 5 bps | 1.25% |
| daily turnover | 2.5% |
| cost-model cost a year | 1.04% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.92% / 0.90% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 97% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.91.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.97 | 0.67 |
| best-gross half-life | 20 | 60 |
| Sharpe, gross, unsmoothed | 0.86 | 0.53 |
| residual Sharpe after momentum and reversal | 0.92 | 0.77 |
| Sharpe, gross, returns clipped at ±30% | 0.99 | 0.73 |
| rank IC x 100 | 0.12 | 0.17 |
| IC t-stat | 1.67 | 1.85 |
| P&L t-stat, gross, unsmoothed | 2.34 | 1.55 |
| Sharpe, gross, best-net half-life | 0.96 | 0.67 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.66 | 0.43 |
| best-net half-life | 60 | 60 |
| style R² | 0.39 | 0.48 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=20) | 0.97 | **0.92** | 0.17 | -0.02 | 0.16 |
| unsmoothed (h0) | 0.86 | 0.70 | 0.15 | 0.05 | 0.13 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.10 | -0.13 | 0.04 | 0.10 | -0.05 | -0.09 | 0.40 | 0.05 | 0.48 | 0.16 | -0.34 | -0.28 | -0.21 | -0.21 | 0.19 | 0.39 | 0.66 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.14 | 0.86 | 0.29% | 1.18% | 9.3% |
| 2 | 0.47 | 0.92 | 0.93% | 0.62% | 4.9% |
| 5 | 0.55 | 0.92 | 1.06% | 0.48% | 3.8% |
| 10 | 0.60 | 0.94 | 1.15% | 0.41% | 3.3% |
| 20 | 0.64 | 0.97 | 1.23% | 0.37% | 2.9% |
| 40 | 0.65 | 0.96 | 1.24% | 0.33% | 2.6% |
| 60 | 0.66 | 0.96 | 1.25% | 0.31% | 2.5% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.12 | 0.14 | 0.15 | 0.15 | 0.15 | 0.16 | 0.17 | 0.16 | 0.17 | 0.17 | 0.17 | 0.16 | 0.17 | 0.16 | 0.17 | 0.17 | 0.16 | 0.18 | 0.20 | 0.20 |

## By year

Sharpe gross / net at the best-gross half-life (h=20), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.25 | -1.07 | -1.44 | -1.52 | -2.38 | -0.50 | -0.83 |
| 2013 | -0.13 | 0.70 | 0.26 | 0.88 | -0.10 | 0.98 | 0.60 |
| 2014 | 0.02 | 1.45 | 1.00 | 1.14 | 0.22 | 1.36 | 0.96 |
| 2015 | -0.30 | 1.14 | 0.75 | 0.49 | -0.39 | 1.71 | 1.35 |
| 2016 | -0.32 | 1.04 | 0.73 | 1.21 | 0.50 | 0.68 | 0.38 |
| 2017 | 0.37 | 1.16 | 0.84 | 1.09 | 0.36 | 0.61 | 0.33 |
| 2018 | 0.18 | -0.20 | -0.52 | -0.10 | -0.81 | -0.54 | -0.84 |
| 2019 | 0.55 | 1.50 | 1.19 | 1.02 | 0.29 | 1.56 | 1.27 |
| 2020 | 0.78 | 2.84 | 2.54 | 3.41 | 2.79 | 2.94 | 2.67 |
| 2021 | 0.33 | 0.61 | 0.37 | 0.00 | -0.50 | 0.51 | 0.27 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=20), gross Sharpe 0.97

- Top 1% of name-days: -11% of the gross P&L (16% of the absolute contributions); top 10 names: -0%.
- Returns clipped at ±30%: gross Sharpe 0.99 (return a year 1.82% against 1.84%).
- Against the market: long side 0.93% a year (Sharpe 0.57), short side 0.93% (Sharpe 0.47; positive = its names lagged the market); long share 50%. Raw: long 8.78%, short -6.94%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 21% | 0.38% | 0.35 | 0.37 |
| mid | 48% | 0.88% | 0.80 | 0.34 |
| high | 32% | 0.58% | 0.58 | 0.29 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | 0.060% | 3.3% | 2285 |
| TGTX@2013-05-30 | TGTX | -0.059% | -3.2% | 1579 |
| ATRA@2014-10-16 | ATRA | -0.057% | -3.1% | 1562 |
| SDRL@2010-04-15 | SDRL | -0.054% | -2.9% | 1151 |
| GEVA@2011-11-04 |  | 0.051% | 2.8% | 664 |
| TASR@2004-01-02 | AXON | 0.050% | 2.7% | 2266 |
| AXSM@2015-11-19 | AXSM | -0.050% | -2.7% | 695 |
| PTCT@2013-06-20 | PTCT | 0.049% | 2.7% | 1826 |
| BLUE@2013-06-19 | BLUE | 0.048% | 2.6% | 1868 |
| TUSK@2016-10-14 | TUSK | -0.048% | -2.6% | 294 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00216 | 199.7% | 0.4315% | 2.3% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | -0.00191 | 168.1% | -0.3208% | -1.7% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00096 | 295.4% | 0.2835% | 1.5% |  |
| 2012-01-09 | INHX@2004-06-04 | INHX | 0.00186 | 140.1% | 0.2610% | 1.4% |  |
| 2015-05-06 | GEVA@2011-11-04 | GEVA | 0.00228 | 112.2% | 0.2554% | 1.4% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00117 | 193.5% | -0.2265% | -1.2% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | 0.00142 | 151.2% | 0.2149% | 1.2% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00117 | 171.6% | -0.2002% | -1.1% |  |
| 2020-04-06 | IMMU@2004-01-02 | IMMU | 0.00196 | 99.8% | 0.1952% | 1.1% |  |
| 2016-11-11 | PTCT@2013-06-20 | PTCT | 0.00210 | 88.3% | 0.1851% | 1.0% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.86

- Top 1% of name-days: -16% of the gross P&L (17% of the absolute contributions); top 10 names: -0%.
- Returns clipped at ±30%: gross Sharpe 0.83 (return a year 1.60% against 1.72%).
- Against the market: long side 1.07% a year (Sharpe 0.56), short side 0.65% (Sharpe 0.30; positive = its names lagged the market); long share 62%. Raw: long 8.95%, short -7.23%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 32% | 0.55% | 0.47 | 0.36 |
| mid | 46% | 0.79% | 0.66 | 0.35 |
| high | 22% | 0.38% | 0.36 | 0.29 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| AXSM@2015-11-19 | AXSM | -0.058% | -3.4% | 695 |
| SDRL@2010-04-15 | SDRL | -0.057% | -3.3% | 1151 |
| AMC@2013-12-18 | AMC | 0.055% | 3.2% | 1491 |
| CWEI@2004-01-02 |  | 0.054% | 3.1% | 1327 |
| ATRA@2014-10-16 | ATRA | -0.053% | -3.1% | 1562 |
| PBYI@2012-10-19 | PBYI | 0.053% | 3.1% | 1951 |
| XENT@2014-07-24 | XENT | -0.048% | -2.8% | 1616 |
| BLUE@2013-06-19 | BLUE | 0.048% | 2.8% | 1868 |
| TUSK@2016-10-14 | TUSK | -0.047% | -2.8% | 294 |
| GEVA@2011-11-04 |  | 0.047% | 2.7% | 659 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00202 | 199.7% | 0.4025% | 2.3% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | -0.00219 | 168.1% | -0.3673% | -2.1% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | 0.00237 | 146.0% | 0.3460% | 2.0% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00107 | 295.4% | 0.3148% | 1.8% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00171 | 171.6% | -0.2928% | -1.7% |  |
| 2012-01-09 | INHX@2004-06-04 | INHX | 0.00201 | 140.1% | 0.2818% | 1.6% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | 0.00166 | 151.2% | 0.2505% | 1.5% |  |
| 2015-05-06 | GEVA@2011-11-04 | GEVA | 0.00214 | 112.2% | 0.2404% | 1.4% |  |
| 2013-02-25 | AFFY@2006-12-15 | AFFY | -0.00245 | -85.4% | 0.2095% | 1.2% | yes |
| 2016-11-11 | PTCT@2013-06-20 | PTCT | 0.00229 | 88.3% | 0.2020% | 1.2% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.13 | 0.04 | 0.26 |

## Trials

Trials in this window, every evaluation counted: **35,576**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
