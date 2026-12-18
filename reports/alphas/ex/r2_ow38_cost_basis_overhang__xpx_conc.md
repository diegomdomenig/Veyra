# r2_ow38_cost_basis_overhang__xpx_conc

Institutional capital-gains overhang: ACT 13F filers' (10-500 positions) average cost rebuilt from quarterly share changes (13 quarters), share-weighted RP, CGO = 1 - RP / P; __xpx, filers with 10-60 positions.

Family OW, catalogue idea OW38; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.95** |
| Sharpe, gross, unsmoothed | 0.79 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.90 / 0.59 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 1.01 / 0.78 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -34% / 16% / 0% |
| rank IC (1 session ahead), mean | 0.0027 |
| IC information ratio, annualised | 1.13 |
| IC t-stat (Newey-West, 10 lags) | 3.40 |
| years with positive IC | 70% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0027 / 3.40 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.14 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.95 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.65 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.65 |
| Sharpe, net, traded one session later | 0.66 |
| Sharpe, net of the cost model ($100M) | 0.28 |
| annual return, net of 5 bps | 1.22% |
| daily turnover | 2.4% |
| cost-model cost a year | 0.99% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.74% / 1.02% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 98% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.81.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.95 | 0.49 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | 0.79 | 0.36 |
| residual Sharpe after momentum and reversal | 0.90 | 0.61 |
| Sharpe, gross, returns clipped at ±30% | 1.01 | 0.57 |
| rank IC x 100 | 0.27 | 0.38 |
| IC t-stat | 3.40 | 3.80 |
| P&L t-stat, gross, unsmoothed | 2.14 | 0.99 |
| Sharpe, gross, best-net half-life | 0.95 | 0.49 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.65 | 0.29 |
| best-net half-life | 60 | 60 |
| style R² | 0.47 | 0.67 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.95 | **0.90** | 0.13 | -0.02 | 0.10 |
| unsmoothed (h0) | 0.79 | 0.59 | 0.14 | 0.08 | 0.12 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.07 | -0.12 | -0.01 | 0.09 | -0.02 | -0.18 | 0.29 | 0.02 | 0.59 | 0.10 | -0.31 | -0.30 | -0.13 | -0.26 | 0.21 | 0.47 | 0.58 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.09 | 0.79 | 0.19% | 1.16% | 9.2% |
| 2 | 0.38 | 0.81 | 0.76% | 0.60% | 4.8% |
| 5 | 0.43 | 0.79 | 0.85% | 0.46% | 3.6% |
| 10 | 0.49 | 0.82 | 0.96% | 0.39% | 3.1% |
| 20 | 0.57 | 0.88 | 1.09% | 0.35% | 2.8% |
| 40 | 0.61 | 0.91 | 1.16% | 0.32% | 2.5% |
| 60 | 0.65 | 0.95 | 1.22% | 0.30% | 2.4% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.27 | 0.28 | 0.29 | 0.29 | 0.28 | 0.29 | 0.29 | 0.28 | 0.28 | 0.28 | 0.27 | 0.26 | 0.27 | 0.28 | 0.27 | 0.28 | 0.27 | 0.29 | 0.31 | 0.31 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.08 | 0.23 | -0.16 | -0.83 | -1.78 | 0.23 | -0.16 |
| 2013 | 0.19 | 0.19 | -0.20 | 1.11 | 0.16 | 0.19 | -0.20 |
| 2014 | 0.16 | 2.33 | 1.94 | 1.50 | 0.49 | 2.33 | 1.94 |
| 2015 | -0.02 | 2.60 | 2.20 | 1.72 | 0.74 | 2.60 | 2.20 |
| 2016 | -0.04 | 0.39 | 0.12 | 0.43 | -0.18 | 0.39 | 0.12 |
| 2017 | 0.56 | 1.35 | 1.06 | 1.62 | 0.90 | 1.35 | 1.06 |
| 2018 | 0.16 | -0.45 | -0.76 | -0.79 | -1.51 | -0.45 | -0.76 |
| 2019 | 0.49 | 0.66 | 0.35 | 0.20 | -0.51 | 0.66 | 0.35 |
| 2020 | 0.90 | 2.34 | 2.07 | 2.89 | 2.33 | 2.34 | 2.07 |
| 2021 | 0.32 | 0.24 | 0.02 | -0.33 | -0.86 | 0.24 | 0.02 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.95

- Top 1% of name-days: -34% of the gross P&L (16% of the absolute contributions); top 10 names: 0%.
- Returns clipped at ±30%: gross Sharpe 1.01 (return a year 1.83% against 1.77%).
- Against the market: long side 0.74% a year (Sharpe 0.55), short side 1.02% (Sharpe 0.58; positive = its names lagged the market); long share 42%. Raw: long 8.61%, short -6.84%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 23% | 0.41% | 0.38 | 0.37 |
| mid | 54% | 0.96% | 0.87 | 0.34 |
| high | 23% | 0.40% | 0.43 | 0.29 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| STRP@2013-08-01 |  | 0.060% | 3.4% | 565 |
| CWEI@2004-01-02 |  | 0.055% | 3.1% | 1331 |
| SDRL@2010-04-15 | SDRL | -0.051% | -2.9% | 1151 |
| MAXR@2017-10-10 | MAXR | -0.050% | -2.8% | 748 |
| AXSM@2015-11-19 | AXSM | -0.049% | -2.8% | 695 |
| TGTX@2013-05-30 | TGTX | -0.048% | -2.7% | 1579 |
| CONN@2004-01-02 | CONN | -0.047% | -2.7% | 1970 |
| SM@2004-01-02 | SM | 0.046% | 2.6% | 2307 |
| IMMU@2004-01-02 |  | 0.046% | 2.6% | 926 |
| CLVS@2011-11-16 | CLVS | 0.044% | 2.5% | 1913 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00244 | 199.7% | 0.4874% | 2.8% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00155 | 193.5% | -0.2994% | -1.7% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00099 | 295.4% | 0.2927% | 1.7% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | 0.00190 | 151.2% | 0.2869% | 1.6% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | -0.00159 | 170.8% | -0.2721% | -1.5% |  |
| 2016-06-29 | TSRO@2012-06-28 | TSRO | 0.00210 | 108.0% | 0.2272% | 1.3% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | -0.00150 | 145.0% | -0.2173% | -1.2% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | -0.00124 | 172.2% | -0.2131% | -1.2% |  |
| 2016-08-08 | MFRM@2011-11-18 | MFRM | 0.00177 | 114.4% | 0.2019% | 1.1% |  |
| 2021-11-29 | KRYS@2017-09-20 | KRYS | 0.00156 | 121.7% | 0.1897% | 1.1% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.79

- Top 1% of name-days: -45% of the gross P&L (16% of the absolute contributions); top 10 names: 12%.
- Returns clipped at ±30%: gross Sharpe 0.78 (return a year 1.51% against 1.60%).
- Against the market: long side 0.81% a year (Sharpe 0.47), short side 0.79% (Sharpe 0.38; positive = its names lagged the market); long share 50%. Raw: long 8.69%, short -7.09%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 28% | 0.44% | 0.38 | 0.36 |
| mid | 67% | 1.07% | 0.86 | 0.34 |
| high | 6% | 0.09% | 0.09 | 0.29 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| MAXR@2017-10-10 | MAXR | -0.066% | -4.1% | 748 |
| CWEI@2004-01-02 |  | 0.061% | 3.8% | 1140 |
| STRP@2013-08-01 |  | 0.058% | 3.6% | 565 |
| AXSM@2015-11-19 | AXSM | -0.054% | -3.4% | 695 |
| OVAS@2013-04-30 | OVAS | 0.050% | 3.2% | 463 |
| ENDP@2004-01-02 | ENDP | 0.050% | 3.1% | 1948 |
| SAGE@2014-07-18 | SAGE | 0.048% | 3.0% | 1622 |
| CCXI@2012-02-08 | CCXI | -0.047% | -2.9% | 481 |
| OCN@2004-01-02 | OCN | 0.046% | 2.8% | 1125 |
| X@2004-01-02 | X | 0.045% | 2.8% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00147 | 295.4% | 0.4341% | 2.7% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00198 | 199.7% | 0.3955% | 2.5% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | 0.00251 | 146.0% | 0.3662% | 2.3% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | 0.00208 | 151.2% | 0.3152% | 2.0% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | -0.00146 | 170.8% | -0.2490% | -1.6% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | -0.00163 | 145.0% | -0.2367% | -1.5% |  |
| 2019-09-16 | ALDR@2014-05-08 | ALDR | -0.00250 | 83.9% | -0.2096% | -1.3% |  |
| 2021-11-29 | KRYS@2017-09-20 | KRYS | 0.00169 | 121.7% | 0.2058% | 1.3% |  |
| 2016-06-29 | TSRO@2012-06-28 | TSRO | 0.00186 | 108.0% | 0.2008% | 1.3% |  |
| 2021-12-22 | ALLK@2018-07-19 | ALLK | 0.00216 | -89.9% | -0.1940% | -1.2% | yes |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.17 | 0.34 | 0.31 |

## Trials

Trials in this window, every evaluation counted: **35,632**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
