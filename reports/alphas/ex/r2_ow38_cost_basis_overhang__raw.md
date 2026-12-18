# r2_ow38_cost_basis_overhang__raw

Institutional capital-gains overhang: ACT 13F filers' (10-500 positions) average cost rebuilt from quarterly share changes (13 quarters), share-weighted RP, CGO = 1 - RP / P; raw z(CGO), no momentum control (variant b).

Family OW, catalogue idea OW38; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.53** |
| Sharpe, gross, unsmoothed | 0.16 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.52 / 0.03 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.54 / 0.16 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -90% / 16% / 16% |
| rank IC (1 session ahead), mean | 0.0088 |
| IC information ratio, annualised | 1.36 |
| IC t-stat (Newey-West, 10 lags) | 4.34 |
| years with positive IC | 90% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0088 / 4.34 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.48 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.53 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.41 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.41 |
| Sharpe, net, traded one session later | 0.42 |
| Sharpe, net of the cost model ($100M) | 0.26 |
| annual return, net of 5 bps | 2.04% |
| daily turnover | 2.5% |
| cost-model cost a year | 1.06% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.43% / 1.18% |
| beta to the equal-weighted market | -0.02 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.89.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.53 | 0.25 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | 0.16 | -0.02 |
| residual Sharpe after momentum and reversal | 0.52 | 0.51 |
| Sharpe, gross, returns clipped at ±30% | 0.54 | 0.29 |
| rank IC x 100 | 0.88 | 1.10 |
| IC t-stat | 4.34 | 4.04 |
| P&L t-stat, gross, unsmoothed | 0.48 | -0.07 |
| Sharpe, gross, best-net half-life | 0.53 | 0.25 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.41 | 0.17 |
| best-net half-life | 60 | 60 |
| style R² | 0.92 | 0.90 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.53 | **0.52** | 1.00 | -0.03 | 0.85 |
| unsmoothed (h0) | 0.16 | 0.03 | 1.08 | -0.35 | 0.86 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.08 | -0.19 | 0.14 | 0.03 | -0.02 | -0.06 | 0.89 | 0.01 | 0.55 | 0.16 | -0.40 | -0.44 | -0.27 | -0.36 | 0.31 | 0.92 | 0.44 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.05 | 0.16 | -0.26% | 0.88% | 7.0% |
| 2 | 0.10 | 0.24 | 0.56% | 0.50% | 3.9% |
| 5 | 0.19 | 0.31 | 1.02% | 0.41% | 3.2% |
| 10 | 0.26 | 0.38 | 1.39% | 0.37% | 2.9% |
| 20 | 0.33 | 0.44 | 1.71% | 0.34% | 2.7% |
| 40 | 0.38 | 0.50 | 1.94% | 0.32% | 2.6% |
| 60 | 0.41 | 0.53 | 2.04% | 0.32% | 2.5% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.88 | 0.90 | 0.91 | 0.93 | 0.94 | 0.95 | 0.98 | 0.98 | 0.98 | 0.96 | 0.96 | 0.97 | 0.98 | 0.99 | 0.98 | 1.00 | 1.01 | 1.01 | 1.02 | 1.03 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.34 | 0.38 | 0.22 | -0.30 | -0.60 | 0.38 | 0.22 |
| 2013 | 0.73 | 0.72 | 0.55 | 0.88 | 0.56 | 0.72 | 0.55 |
| 2014 | 0.52 | 0.91 | 0.74 | 1.07 | 0.76 | 0.91 | 0.74 |
| 2015 | 2.02 | 1.60 | 1.50 | 1.29 | 1.12 | 1.60 | 1.50 |
| 2016 | -0.12 | -1.23 | -1.35 | -1.27 | -1.51 | -1.23 | -1.35 |
| 2017 | 0.96 | 1.06 | 0.92 | 0.65 | 0.39 | 1.06 | 0.92 |
| 2018 | 1.30 | 0.73 | 0.59 | 0.64 | 0.38 | 0.73 | 0.59 |
| 2019 | 0.67 | 0.09 | -0.02 | -0.13 | -0.34 | 0.09 | -0.02 |
| 2020 | 1.28 | 0.66 | 0.57 | -0.40 | -0.53 | 0.66 | 0.57 |
| 2021 | 1.14 | 0.73 | 0.63 | 0.13 | -0.08 | 0.73 | 0.63 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.53

- Top 1% of name-days: -90% of the gross P&L (16% of the absolute contributions); top 10 names: 16%.
- Returns clipped at ±30%: gross Sharpe 0.54 (return a year 2.62% against 2.61%).
- Against the market: long side 1.43% a year (Sharpe 0.54), short side 1.18% (Sharpe 0.38; positive = its names lagged the market); long share 55%. Raw: long 9.29%, short -6.69%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 8% | 0.21% | 0.12 | 0.35 |
| mid | 68% | 1.78% | 0.81 | 0.34 |
| high | 24% | 0.62% | 0.29 | 0.30 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| IMMU@2004-01-02 |  | 0.063% | 2.4% | 926 |
| PCYC@2004-01-02 |  | 0.062% | 2.4% | 857 |
| ENPH@2012-03-30 | ENPH | 0.056% | 2.1% | 989 |
| SDRL@2010-04-15 | SDRL | 0.056% | 2.1% | 1151 |
| MGNX@2013-10-10 | MGNX | -0.054% | -2.1% | 1742 |
| AEGR@2010-10-22 | AEGR | 0.053% | 2.0% | 817 |
| AXSM@2015-11-19 | AXSM | 0.050% | 1.9% | 695 |
| OCN@2004-01-02 | OCN | 0.046% | 1.8% | 1125 |
| ICPT@2012-10-11 | ICPT | 0.045% | 1.7% | 2014 |
| STRP@2013-08-01 |  | 0.044% | 1.7% | 565 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00206 | 199.7% | 0.4123% | 1.6% |  |
| 2014-01-09 | ICPT@2012-10-11 | ICPT | 0.00146 | 281.1% | 0.4110% | 1.6% |  |
| 2012-01-09 | INHX@2004-06-04 | INHX | 0.00262 | 140.1% | 0.3669% | 1.4% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00159 | 230.9% | -0.3663% | -1.4% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00158 | 193.5% | -0.3050% | -1.2% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | -0.00174 | 170.8% | -0.2971% | -1.1% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00168 | 145.0% | 0.2440% | 0.9% |  |
| 2016-06-29 | TSRO@2012-06-28 | TSRO | 0.00199 | 108.0% | 0.2149% | 0.8% |  |
| 2013-07-15 | LEAP@2005-06-29 | LEAP | -0.00190 | 112.4% | -0.2136% | -0.8% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | 0.00138 | 151.2% | 0.2090% | 0.8% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.16

- Top 1% of name-days: -469% of the gross P&L (16% of the absolute contributions); top 10 names: 24%.
- Returns clipped at ±30%: gross Sharpe 0.16 (return a year 0.88% against 0.87%).
- Against the market: long side 0.72% a year (Sharpe 0.28), short side 0.16% (Sharpe 0.04; positive = its names lagged the market); long share 82%. Raw: long 8.59%, short -7.72%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -27% | -0.23% | -0.12 | 0.36 |
| mid | 116% | 1.01% | 0.44 | 0.34 |
| high | 11% | 0.10% | 0.04 | 0.30 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| MGNX@2013-10-10 | MGNX | -0.065% | -7.5% | 1742 |
| SDRL@2010-04-15 | SDRL | 0.061% | 7.0% | 1151 |
| PCYC@2004-01-02 |  | 0.060% | 6.9% | 857 |
| IMMU@2004-01-02 |  | 0.056% | 6.4% | 926 |
| ENPH@2012-03-30 | ENPH | 0.050% | 5.7% | 989 |
| AEGR@2010-10-22 | AEGR | 0.050% | 5.7% | 817 |
| GLNG@2004-01-02 | GLNG | -0.045% | -5.2% | 2517 |
| SOLR@2008-07-24 |  | 0.045% | 5.2% | 500 |
| ICPT@2012-10-11 | ICPT | 0.045% | 5.2% | 2014 |
| WATT@2014-03-28 | WATT | -0.043% | -5.0% | 669 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2012-10-11 | ICPT | 0.00136 | 281.1% | 0.3816% | 4.4% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00187 | 199.7% | 0.3736% | 4.3% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | -0.00255 | 130.0% | -0.3315% | -3.8% |  |
| 2012-01-09 | INHX@2004-06-04 | INHX | 0.00228 | 140.1% | 0.3197% | 3.7% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00163 | 171.6% | -0.2796% | -3.2% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00118 | 230.9% | -0.2720% | -3.1% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | -0.00149 | 170.8% | -0.2553% | -2.9% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | -0.00189 | 130.4% | -0.2460% | -2.8% |  |
| 2021-07-26 | DNJR@2018-03-20 | BTBT | -0.00224 | 109.7% | -0.2460% | -2.8% |  |
| 2012-04-19 | HGSI@2004-01-02 | HGSI | -0.00215 | 97.6% | -0.2096% | -2.4% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.82 | 0.93 | 1.14 |

## Trials

Trials in this window, every evaluation counted: **33,658**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
