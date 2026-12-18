# r2_ow38_cost_basis_overhang__loss

Institutional capital-gains overhang: ACT 13F filers' (10-500 positions) average cost rebuilt from quarterly share changes (13 quarters), share-weighted RP, CGO = 1 - RP / P; loss side only: min(zc, 0).

Family OW, catalogue idea OW38; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.71** |
| Sharpe, gross, unsmoothed | -0.12 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.69 / 0.06 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.77 / -0.08 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -133% / 18% / 5% |
| rank IC (1 session ahead), mean | 0.0018 |
| IC information ratio, annualised | 0.47 |
| IC t-stat (Newey-West, 10 lags) | 1.54 |
| years with positive IC | 70% |
| share of names scored exactly 0 (sparse above 50%) | 59% |
| event IC (scored names only), mean / t-stat | 0.0070 / 5.14 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.31 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.71 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.51 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.51 |
| Sharpe, net, traded one session later | 0.52 |
| Sharpe, net of the cost model ($100M) | 0.23 |
| annual return, net of 5 bps | 1.61% |
| daily turnover | 2.9% |
| cost-model cost a year | 1.26% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.53% / 1.69% |
| beta to the equal-weighted market | -0.02 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.73.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.71 | 0.30 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | -0.12 | -0.14 |
| residual Sharpe after momentum and reversal | 0.69 | 0.47 |
| Sharpe, gross, returns clipped at ±30% | 0.77 | 0.41 |
| rank IC x 100 | 0.18 | 0.58 |
| IC t-stat | 1.54 | 4.02 |
| P&L t-stat, gross, unsmoothed | -0.31 | -0.42 |
| Sharpe, gross, best-net half-life | 0.71 | 0.30 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.51 | 0.19 |
| best-net half-life | 60 | 60 |
| style R² | 0.73 | 0.88 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.71 | **0.69** | 0.46 | -0.06 | 0.44 |
| unsmoothed (h0) | -0.12 | 0.06 | 0.34 | -0.39 | 0.40 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.12 | -0.24 | -0.10 | 0.10 | 0.00 | -0.25 | 0.60 | 0.04 | 0.58 | 0.26 | -0.37 | -0.36 | -0.14 | -0.26 | 0.22 | 0.73 | 0.32 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.70 | -0.12 | -2.38% | 1.74% | 13.8% |
| 2 | -0.33 | -0.00 | -1.10% | 0.84% | 6.7% |
| 5 | -0.15 | 0.12 | -0.48% | 0.62% | 4.9% |
| 10 | 0.04 | 0.27 | 0.13% | 0.50% | 4.0% |
| 20 | 0.24 | 0.45 | 0.79% | 0.42% | 3.4% |
| 40 | 0.42 | 0.62 | 1.34% | 0.38% | 3.0% |
| 60 | 0.51 | 0.71 | 1.61% | 0.37% | 2.9% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.18 | 0.21 | 0.23 | 0.24 | 0.26 | 0.25 | 0.27 | 0.26 | 0.27 | 0.29 | 0.28 | 0.29 | 0.31 | 0.34 | 0.33 | 0.34 | 0.35 | 0.35 | 0.36 | 0.37 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.31 | 0.04 | -0.23 | -1.63 | -2.67 | 0.04 | -0.23 |
| 2013 | 0.31 | 0.86 | 0.59 | 0.96 | 0.14 | 0.86 | 0.59 |
| 2014 | -0.24 | 1.63 | 1.42 | 1.16 | 0.54 | 1.63 | 1.42 |
| 2015 | -0.05 | 1.87 | 1.67 | 0.69 | -0.02 | 1.87 | 1.67 |
| 2016 | 0.15 | -0.68 | -0.89 | -0.30 | -0.95 | -0.68 | -0.89 |
| 2017 | 0.18 | 1.31 | 1.11 | 0.23 | -0.44 | 1.31 | 1.11 |
| 2018 | 0.41 | 0.74 | 0.51 | -0.31 | -1.05 | 0.74 | 0.51 |
| 2019 | 0.60 | 0.58 | 0.35 | 0.26 | -0.51 | 0.58 | 0.35 |
| 2020 | 0.59 | 0.54 | 0.39 | -0.79 | -1.16 | 0.54 | 0.39 |
| 2021 | 0.10 | 0.54 | 0.39 | -0.75 | -1.19 | 0.54 | 0.39 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.71

- Top 1% of name-days: -133% of the gross P&L (18% of the absolute contributions); top 10 names: 5%.
- Returns clipped at ±30%: gross Sharpe 0.77 (return a year 2.38% against 2.23%).
- Against the market: long side 0.53% a year (Sharpe 0.34), short side 1.69% (Sharpe 0.55; positive = its names lagged the market); long share 24%. Raw: long 8.39%, short -6.17%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 25% | 0.56% | 0.37 | 0.39 |
| mid | 63% | 1.40% | 0.96 | 0.33 |
| high | 12% | 0.27% | 0.19 | 0.28 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | 0.069% | 3.1% | 2285 |
| ITMN@2004-01-02 |  | -0.055% | -2.5% | 691 |
| AXSM@2015-11-19 | AXSM | -0.055% | -2.5% | 695 |
| MGNX@2013-10-10 | MGNX | -0.054% | -2.4% | 1742 |
| DPII@2004-01-02 | INFI | 0.053% | 2.4% | 962 |
| ESI@2004-01-02 | ESI | 0.052% | 2.3% | 691 |
| ICPT@2012-10-11 | ICPT | 0.051% | 2.3% | 2014 |
| TGTX@2013-05-30 | TGTX | -0.050% | -2.3% | 1579 |
| BLUE@2013-06-19 | BLUE | 0.050% | 2.2% | 1868 |
| AEGR@2010-10-22 | AEGR | 0.048% | 2.1% | 817 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2012-10-11 | ICPT | 0.00147 | 281.1% | 0.4122% | 1.9% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00199 | 199.7% | 0.3969% | 1.8% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | -0.00256 | 145.0% | -0.3705% | -1.7% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | -0.00190 | 170.8% | -0.3240% | -1.5% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00134 | 230.9% | -0.3085% | -1.4% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00133 | 193.5% | -0.2573% | -1.2% |  |
| 2012-01-09 | INHX@2004-06-04 | INHX | -0.00177 | 140.1% | -0.2485% | -1.1% |  |
| 2016-06-14 | DPII@2004-01-02 | INFI | -0.00336 | -69.2% | 0.2322% | 1.0% |  |
| 2013-07-15 | LEAP@2005-06-29 | LEAP | -0.00206 | 112.4% | -0.2312% | -1.0% |  |
| 2018-09-18 | VKTX@2015-04-29 | VKTX | -0.00245 | 87.3% | -0.2137% | -1.0% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.12

- Top 1% of name-days: 1189% of the gross P&L (18% of the absolute contributions); top 10 names: 22%.
- Returns clipped at ±30%: gross Sharpe -0.08 (return a year -0.26% against -0.39%).
- Against the market: long side -0.45% a year (Sharpe -0.29), short side 0.06% (Sharpe 0.02; positive = its names lagged the market); long share 114%. Raw: long 7.42%, short -7.82%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -17% | 0.07% | 0.04 | 0.39 |
| mid | -25% | 0.10% | 0.07 | 0.33 |
| high | 142% | -0.56% | -0.38 | 0.27 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ICPT@2012-10-11 | ICPT | 0.073% | -18.5% | 2012 |
| SOLR@2008-07-24 |  | 0.058% | -14.8% | 500 |
| FOSL@2004-01-02 | FOSL | 0.058% | -14.7% | 2053 |
| NVAX@2004-01-02 | NVAX | -0.058% | 14.7% | 985 |
| TGI@2004-01-02 | TGI | -0.058% | 14.6% | 2517 |
| SAGE@2014-07-18 | SAGE | 0.057% | -14.4% | 1623 |
| ITMN@2004-01-02 |  | -0.056% | 14.1% | 691 |
| AXSM@2015-11-19 | AXSM | -0.055% | 14.0% | 695 |
| GLNG@2004-01-02 | GLNG | -0.054% | 13.8% | 2517 |
| MGNX@2013-10-10 | MGNX | -0.054% | 13.6% | 1742 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-02-25 | ITMN@2004-01-02 | ITMN | -0.00236 | 170.8% | -0.4029% | 10.2% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | 0.00275 | 146.0% | 0.4021% | -10.2% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00210 | 171.6% | -0.3607% | 9.2% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | -0.00216 | 145.0% | -0.3130% | 7.9% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | -0.00235 | 130.4% | -0.3065% | 7.8% |  |
| 2014-01-09 | ICPT@2012-10-11 | ICPT | 0.00106 | 281.1% | 0.2977% | -7.6% |  |
| 2021-07-26 | DNJR@2018-03-20 | BTBT | -0.00238 | 109.7% | -0.2607% | 6.6% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00128 | 199.7% | 0.2556% | -6.5% |  |
| 2014-10-06 | SOLR@2008-07-24 | GTAT | -0.00256 | -92.8% | 0.2372% | -6.0% | yes |
| 2020-03-19 | GES@2004-01-02 | GES | -0.00175 | 124.5% | -0.2175% | 5.5% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.32 | 0.18 | 0.24 |

## Trials

Trials in this window, every evaluation counted: **34,260**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
