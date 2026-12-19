# r2_pa37_small_vs_large_twin__n10

PA37 with the residual summed over 10 sessions.

Family PX-A, catalogue idea PA37; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=5)** | **0.72** |
| Sharpe, gross, unsmoothed | 0.65 |
| Sharpe, gross, after momentum and reversal (h=5 / h0) | 0.45 / 0.09 |
| Sharpe, gross, returns clipped at ±30% (h=5 / h0) | 0.82 / 0.74 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 83% / 12% / -5% |
| rank IC (1 session ahead), mean | -0.0014 |
| IC information ratio, annualised | -0.37 |
| IC t-stat (Newey-West, 10 lags) | -0.99 |
| years with positive IC | 30% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | -0.0014 / -0.99 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.62 |
| best-net smoothing half-life (sessions) | 10 |
| Sharpe, gross, best-net half-life | 0.71 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.08 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.10 |
| Sharpe, net, traded one session later | 0.03 |
| Sharpe, net of the cost model ($100M) | -1.47 |
| annual return, net of 5 bps | 0.22% |
| daily turnover | 12.6% |
| cost-model cost a year | 6.03% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.16% / 0.91% |
| beta to the equal-weighted market | 0.05 |
| universe coverage | 49% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.95.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.72 | 0.63 |
| best-gross half-life | 5 | 10 |
| Sharpe, gross, unsmoothed | 0.65 | 0.56 |
| residual Sharpe after momentum and reversal | 0.45 | 0.48 |
| Sharpe, gross, returns clipped at ±30% | 0.82 | 0.68 |
| rank IC x 100 | -0.14 | -0.22 |
| IC t-stat | -0.99 | -1.48 |
| P&L t-stat, gross, unsmoothed | 1.62 | 1.48 |
| Sharpe, gross, best-net half-life | 0.71 | 0.63 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.08 | 0.11 |
| best-net half-life | 10 | 10 |
| style R² | 0.40 | 0.49 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=5) | 0.72 | **0.45** | -0.14 | 0.43 | 0.38 |
| unsmoothed (h0) | 0.65 | 0.09 | -0.05 | 0.64 | 0.65 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.31 | 0.33 | 0.01 | -0.12 | 0.06 | 0.22 | -0.31 | -0.41 | -0.07 | -0.31 | 0.17 | 0.25 | 0.14 | 0.19 | -0.05 | 0.40 | -0.51 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.22 | 0.65 | -3.66% | 5.38% | 42.7% |
| 2 | -0.44 | 0.63 | -1.24% | 2.74% | 21.8% |
| 5 | -0.10 | 0.72 | -0.28% | 2.04% | 16.2% |
| 10 | 0.08 | 0.71 | 0.22% | 1.59% | 12.6% |
| 20 | 0.03 | 0.51 | 0.09% | 1.24% | 9.8% |
| 40 | -0.09 | 0.28 | -0.29% | 0.97% | 7.7% |
| 60 | -0.14 | 0.18 | -0.48% | 0.85% | 6.7% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.14 | -0.13 | -0.10 | -0.10 | -0.06 | 0.00 | 0.02 | 0.04 | 0.05 | 0.12 | 0.16 | 0.03 | -0.05 | -0.10 | -0.10 | -0.06 | -0.09 | -0.11 | -0.06 | -0.08 |

## By year

Sharpe gross / net at the best-gross half-life (h=5), unsmoothed (h0) and at the best-net half-life (h=10).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.14 | 0.79 | -0.38 | 1.20 | -2.09 | 1.23 | 0.38 |
| 2013 | -0.81 | -2.37 | -3.77 | -1.48 | -5.15 | -1.94 | -3.01 |
| 2014 | -0.34 | 0.29 | -0.72 | -0.62 | -3.23 | 0.01 | -0.73 |
| 2015 | -0.34 | -0.03 | -1.04 | 0.13 | -2.41 | -0.54 | -1.27 |
| 2016 | -0.11 | 1.74 | 0.76 | 0.57 | -2.09 | 2.00 | 1.23 |
| 2017 | 0.26 | 0.74 | -0.39 | 0.38 | -2.52 | 0.84 | -0.03 |
| 2018 | 0.03 | 0.50 | -0.65 | 1.52 | -1.41 | 0.26 | -0.59 |
| 2019 | -0.19 | 1.11 | 0.10 | -0.58 | -3.32 | 1.35 | 0.58 |
| 2020 | 0.28 | 1.32 | 0.92 | 1.91 | 1.04 | 1.11 | 0.78 |
| 2021 | -0.00 | 1.65 | 0.88 | 1.16 | -0.50 | 1.88 | 1.27 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=5), gross Sharpe 0.72

- Top 1% of name-days: 83% of the gross P&L (12% of the absolute contributions); top 10 names: -5%.
- Returns clipped at ±30%: gross Sharpe 0.82 (return a year 2.23% against 2.01%).
- Against the market: long side 1.14% a year (Sharpe 0.53), short side 0.88% (Sharpe 0.43; positive = its names lagged the market); long share 57%. Raw: long 9.02%, short -7.01%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 37% | 0.75% | 0.38 | 0.65 |
| mid | 62% | 1.24% | 0.85 | 0.35 |
| high | 1% | 0.02% | 0.29 | 0.00 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ICPT@2012-10-11 | ICPT | -0.075% | -3.7% | 322 |
| ASPS@2009-08-10 | ASPS | 0.062% | 3.1% | 1907 |
| AXSM@2015-11-19 | AXSM | -0.050% | -2.5% | 479 |
| BTE@2006-03-27 | BTE | -0.050% | -2.5% | 971 |
| INSM@2004-01-02 | INSM | 0.050% | 2.5% | 1973 |
| HRTX@2014-01-23 | HRTX | 0.049% | 2.5% | 1414 |
| CCXI@2012-02-08 | CCXI | -0.046% | -2.3% | 282 |
| GLNG@2004-01-02 | GLNG | 0.045% | 2.2% | 1034 |
| ANGI@2011-11-17 | ANGI | -0.044% | -2.2% | 1758 |
| LPSN@2004-01-02 | LPSN | -0.044% | -2.2% | 2212 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00265 | 281.1% | -0.7460% | -3.7% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00261 | 193.5% | -0.5055% | -2.5% |  |
| 2021-07-26 | DNJR@2018-03-20 | BTBT | 0.00323 | 109.7% | 0.3541% | 1.8% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00188 | 171.6% | 0.3234% | 1.6% |  |
| 2013-07-15 | LEAP@2005-06-29 | LEAP | -0.00284 | 112.4% | -0.3192% | -1.6% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | -0.00187 | 168.1% | -0.3149% | -1.6% |  |
| 2021-10-08 | CCXI@2012-02-08 | CCXI | -0.00251 | 96.0% | -0.2408% | -1.2% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.00177 | 130.4% | 0.2308% | 1.1% |  |
| 2020-09-08 | CRBP@2015-04-16 | CRBP | -0.00299 | -75.9% | 0.2269% | 1.1% |  |
| 2019-02-25 | ONCE@2015-01-30 | ONCE | -0.00180 | 120.1% | -0.2156% | -1.1% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.65

- Top 1% of name-days: 90% of the gross P&L (12% of the absolute contributions); top 10 names: -7%.
- Returns clipped at ±30%: gross Sharpe 0.74 (return a year 2.15% against 1.96%).
- Against the market: long side 1.16% a year (Sharpe 0.54), short side 0.80% (Sharpe 0.34; positive = its names lagged the market); long share 59%. Raw: long 9.05%, short -7.08%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 34% | 0.67% | 0.32 | 0.66 |
| mid | 66% | 1.29% | 0.90 | 0.34 |
| high | -0% | -0.00% | -0.01 | 0.00 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| CWEI@2004-01-02 | CWEI | -0.076% | -3.8% | 1186 |
| ITCI@2014-01-31 | ITCI | -0.055% | -2.8% | 1394 |
| EROS@2013-11-13 | EROS | -0.052% | -2.6% | 940 |
| ICPT@2012-10-11 | ICPT | -0.051% | -2.6% | 312 |
| AAVL@2014-07-31 | ADVM | 0.051% | 2.6% | 644 |
| BTE@2006-03-27 | BTE | -0.049% | -2.5% | 946 |
| GCO@2004-01-02 | GCO | 0.047% | 2.4% | 2208 |
| MXWL@2004-01-02 | MXWL | -0.046% | -2.4% | 901 |
| HOLI@2008-08-01 | HOLI | 0.046% | 2.3% | 2378 |
| MGNX@2013-10-10 | MGNX | 0.044% | 2.3% | 1459 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00177 | 281.1% | -0.4968% | -2.5% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00202 | 193.5% | -0.3908% | -2.0% |  |
| 2013-07-15 | LEAP@2005-06-29 | LEAP | -0.00278 | 112.4% | -0.3129% | -1.6% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00171 | 171.6% | 0.2934% | 1.5% |  |
| 2021-07-26 | DNJR@2018-03-20 | BTBT | 0.00229 | 109.7% | 0.2511% | 1.3% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | -0.00165 | 130.0% | -0.2152% | -1.1% |  |
| 2020-12-14 | ARVN@2018-09-27 | ARVN | -0.00226 | 95.1% | -0.2145% | -1.1% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00146 | 145.0% | 0.2115% | 1.1% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00087 | 230.9% | 0.2020% | 1.0% |  |
| 2015-01-20 | FXCM@2010-12-02 | FXCM | 0.00224 | -87.3% | -0.1952% | -1.0% | yes |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.18 | -0.08 | nan |

## Trials

Trials in this window, every evaluation counted: **80,306**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
