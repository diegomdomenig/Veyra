# r2_ow38_cost_basis_overhang__xlt_hf

Institutional capital-gains overhang: ACT 13F filers' (10-500 positions) average cost rebuilt from quarterly share changes (13 quarters), share-weighted RP, CGO = 1 - RP / P; __xlt, hedge-fund advisers only.

Family OW, catalogue idea OW38; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=2)** | **0.89** |
| Sharpe, gross, unsmoothed | 0.85 |
| Sharpe, gross, after momentum and reversal (h=2 / h0) | 0.82 / 0.73 |
| Sharpe, gross, returns clipped at ±30% (h=2 / h0) | 0.85 / 0.79 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 50% / 17% / 23% |
| rank IC (1 session ahead), mean | -0.0008 |
| IC information ratio, annualised | -0.45 |
| IC t-stat (Newey-West, 10 lags) | -1.33 |
| years with positive IC | 40% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | -0.0008 / -1.33 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.39 |
| best-net smoothing half-life (sessions) | 20 |
| Sharpe, gross, best-net half-life | 0.88 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.51 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.40 |
| Sharpe, net, traded one session later | 0.53 |
| Sharpe, net of the cost model ($100M) | 0.02 |
| annual return, net of 5 bps | 0.82% |
| daily turnover | 2.8% |
| cost-model cost a year | 1.14% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.00% / 0.45% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 90% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.87.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.89 | 0.76 |
| best-gross half-life | 2 | 2 |
| Sharpe, gross, unsmoothed | 0.85 | 0.75 |
| residual Sharpe after momentum and reversal | 0.82 | 0.77 |
| Sharpe, gross, returns clipped at ±30% | 0.85 | 0.72 |
| rank IC x 100 | -0.08 | -0.08 |
| IC t-stat | -1.33 | -1.00 |
| P&L t-stat, gross, unsmoothed | 2.39 | 2.15 |
| Sharpe, gross, best-net half-life | 0.88 | 0.75 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.51 | 0.45 |
| best-net half-life | 20 | 60 |
| style R² | 0.15 | 0.25 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=2) | 0.89 | **0.82** | 0.09 | 0.00 | 0.06 |
| unsmoothed (h0) | 0.85 | 0.73 | 0.09 | 0.03 | 0.06 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.08 | -0.08 | 0.05 | 0.06 | -0.04 | -0.11 | 0.25 | 0.08 | 0.06 | 0.17 | -0.23 | -0.13 | -0.18 | -0.09 | 0.03 | 0.15 | 0.69 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.08 | 0.85 | 0.14% | 1.07% | 8.5% |
| 2 | 0.40 | 0.89 | 0.67% | 0.58% | 4.6% |
| 5 | 0.45 | 0.88 | 0.75% | 0.46% | 3.6% |
| 10 | 0.49 | 0.89 | 0.81% | 0.40% | 3.1% |
| 20 | 0.51 | 0.88 | 0.82% | 0.35% | 2.8% |
| 40 | 0.50 | 0.86 | 0.80% | 0.32% | 2.5% |
| 60 | 0.50 | 0.85 | 0.79% | 0.30% | 2.4% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.08 | -0.06 | -0.05 | -0.04 | -0.04 | -0.02 | -0.01 | -0.02 | -0.01 | -0.02 | -0.02 | -0.03 | -0.02 | -0.02 | -0.01 | -0.00 | -0.01 | 0.00 | -0.00 | 0.01 |

## By year

Sharpe gross / net at the best-gross half-life (h=2), unsmoothed (h0) and at the best-net half-life (h=20).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.42 | -1.58 | -2.11 | -1.55 | -2.37 | -1.09 | -1.49 |
| 2013 | -0.26 | 0.52 | -0.11 | 0.37 | -0.63 | 0.47 | 0.02 |
| 2014 | -0.04 | 0.98 | 0.37 | 0.73 | -0.22 | 1.00 | 0.50 |
| 2015 | -0.48 | -0.43 | -1.00 | -0.49 | -1.40 | 0.11 | -0.31 |
| 2016 | -0.33 | 2.89 | 2.38 | 2.84 | 2.04 | 2.46 | 2.09 |
| 2017 | -0.11 | 0.45 | -0.06 | -0.02 | -0.82 | 0.47 | 0.10 |
| 2018 | 0.11 | 0.36 | -0.10 | 0.26 | -0.46 | 0.12 | -0.24 |
| 2019 | 0.13 | 1.68 | 1.17 | 1.65 | 0.82 | 1.94 | 1.58 |
| 2020 | 0.29 | 2.36 | 1.92 | 2.98 | 2.32 | 1.71 | 1.35 |
| 2021 | 0.26 | 0.89 | 0.51 | 0.57 | -0.00 | 1.09 | 0.79 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=2), gross Sharpe 0.89

- Top 1% of name-days: 50% of the gross P&L (17% of the absolute contributions); top 10 names: 23%.
- Returns clipped at ±30%: gross Sharpe 0.85 (return a year 1.35% against 1.50%).
- Against the market: long side 1.27% a year (Sharpe 0.78), short side 0.24% (Sharpe 0.13; positive = its names lagged the market); long share 84%. Raw: long 9.14%, short -7.64%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 45% | 0.67% | 0.62 | 0.36 |
| mid | 33% | 0.49% | 0.47 | 0.34 |
| high | 22% | 0.33% | 0.38 | 0.29 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| CWEI@2004-01-02 |  | 0.065% | 4.3% | 1334 |
| X@2004-01-02 | X | 0.065% | 4.3% | 2517 |
| NVAX@2004-01-02 | NVAX | 0.060% | 4.0% | 985 |
| SDRL@2010-04-15 | SDRL | -0.059% | -4.0% | 828 |
| ATRA@2014-10-16 | ATRA | -0.059% | -3.9% | 1059 |
| APPY@2007-08-28 | RIOT | 0.058% | 3.8% | 410 |
| GME@2004-01-02 | GME | 0.055% | 3.7% | 2285 |
| FOSL@2004-01-02 | FOSL | 0.055% | 3.6% | 2053 |
| AMC@2013-12-18 | AMC | 0.054% | 3.6% | 1057 |
| OCN@2004-01-02 | OCN | 0.053% | 3.5% | 1125 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00212 | 199.7% | 0.4231% | 2.8% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | -0.00240 | 168.1% | -0.4039% | -2.7% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | 0.00246 | 146.0% | 0.3589% | 2.4% |  |
| 2012-01-09 | INHX@2004-06-04 | INHX | 0.00231 | 140.1% | 0.3230% | 2.2% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00181 | 171.6% | -0.3114% | -2.1% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | 0.00206 | 130.0% | 0.2674% | 1.8% |  |
| 2015-05-06 | GEVA@2011-11-04 | GEVA | 0.00229 | 112.2% | 0.2565% | 1.7% |  |
| 2016-11-11 | PTCT@2013-06-20 | PTCT | 0.00263 | 88.3% | 0.2323% | 1.6% |  |
| 2018-02-14 | FOSL@2004-01-02 | FOSL | 0.00225 | 87.7% | 0.1973% | 1.3% |  |
| 2014-10-06 | SOLR@2008-07-24 | GTAT | 0.00205 | -92.8% | -0.1900% | -1.3% | yes |

### Book at the unsmoothed (h=0), gross Sharpe 0.85

- Top 1% of name-days: 56% of the gross P&L (17% of the absolute contributions); top 10 names: 23%.
- Returns clipped at ±30%: gross Sharpe 0.79 (return a year 1.28% against 1.46%).
- Against the market: long side 1.32% a year (Sharpe 0.77), short side 0.15% (Sharpe 0.08; positive = its names lagged the market); long share 90%. Raw: long 9.20%, short -7.74%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 49% | 0.71% | 0.65 | 0.36 |
| mid | 32% | 0.47% | 0.44 | 0.34 |
| high | 19% | 0.28% | 0.32 | 0.29 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| X@2004-01-02 | X | 0.063% | 4.3% | 2517 |
| SDRL@2010-04-15 | SDRL | -0.061% | -4.2% | 828 |
| CWEI@2004-01-02 |  | 0.060% | 4.1% | 1327 |
| PBYI@2012-10-19 | PBYI | 0.058% | 4.0% | 1495 |
| APPY@2007-08-28 | RIOT | 0.057% | 3.9% | 410 |
| AMC@2013-12-18 | AMC | 0.057% | 3.9% | 1057 |
| NVAX@2004-01-02 | NVAX | 0.056% | 3.8% | 985 |
| ATRA@2014-10-16 | ATRA | -0.056% | -3.8% | 1059 |
| ABMD@2004-01-02 | ABMD | 0.055% | 3.7% | 2512 |
| OCN@2004-01-02 | OCN | 0.053% | 3.7% | 1125 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00213 | 199.7% | 0.4249% | 2.9% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | -0.00241 | 168.1% | -0.4051% | -2.8% |  |
| 2012-01-09 | INHX@2004-06-04 | INHX | 0.00245 | 140.1% | 0.3434% | 2.4% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00194 | 171.6% | -0.3324% | -2.3% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | 0.00226 | 146.0% | 0.3293% | 2.3% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | 0.00219 | 130.0% | 0.2854% | 2.0% |  |
| 2015-05-06 | GEVA@2011-11-04 | GEVA | 0.00232 | 112.2% | 0.2605% | 1.8% |  |
| 2016-11-11 | PTCT@2013-06-20 | PTCT | 0.00260 | 88.3% | 0.2293% | 1.6% |  |
| 2013-02-25 | AFFY@2006-12-15 | AFFY | -0.00263 | -85.4% | 0.2244% | 1.5% | yes |
| 2018-02-14 | FOSL@2004-01-02 | FOSL | 0.00220 | 87.7% | 0.1932% | 1.3% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.00 | -0.23 | -0.01 |

## Trials

Trials in this window, every evaluation counted: **36,920**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
