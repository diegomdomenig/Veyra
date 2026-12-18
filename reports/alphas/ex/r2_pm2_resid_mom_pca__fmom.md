# r2_pm2_resid_mom_pca__fmom

Loadings at the last refit x in-window factor returns over 12-1, T-stat (factor momentum).

Family PM, catalogue idea PM2; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.53** |
| Sharpe, gross, unsmoothed | 0.49 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.36 / 0.26 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.56 / 0.52 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -23% / 14% / 5% |
| rank IC (1 session ahead), mean | 0.0083 |
| IC information ratio, annualised | 1.25 |
| IC t-stat (Newey-West, 10 lags) | 4.22 |
| years with positive IC | 90% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0083 / 4.22 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.64 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.53 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.41 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.41 |
| Sharpe, net, traded one session later | 0.41 |
| Sharpe, net of the cost model ($100M) | 0.28 |
| annual return, net of 5 bps | 1.81% |
| daily turnover | 2.5% |
| cost-model cost a year | 0.87% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.24% / 1.12% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.85.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.53 | 0.18 |
| best-gross half-life | 60 | 5 |
| Sharpe, gross, unsmoothed | 0.49 | 0.16 |
| residual Sharpe after momentum and reversal | 0.36 | 0.33 |
| Sharpe, gross, returns clipped at ±30% | 0.56 | 0.22 |
| rank IC x 100 | 0.83 | 1.00 |
| IC t-stat | 4.22 | 3.64 |
| P&L t-stat, gross, unsmoothed | 1.64 | 0.52 |
| Sharpe, gross, best-net half-life | 0.53 | 0.18 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.41 | 0.09 |
| best-net half-life | 60 | 60 |
| style R² | 0.71 | 0.70 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.53 | **0.36** | 0.81 | 0.03 | 0.67 |
| unsmoothed (h0) | 0.49 | 0.26 | 0.90 | 0.06 | 0.77 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.05 | -0.16 | 0.16 | 0.04 | -0.03 | 0.01 | 0.76 | -0.03 | 0.51 | 0.08 | -0.38 | -0.40 | -0.30 | -0.31 | 0.35 | 0.71 | 0.23 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.31 | 0.49 | 1.44% | 0.61% | 4.9% |
| 2 | 0.33 | 0.49 | 1.55% | 0.50% | 3.9% |
| 5 | 0.35 | 0.50 | 1.60% | 0.44% | 3.5% |
| 10 | 0.35 | 0.49 | 1.59% | 0.39% | 3.1% |
| 20 | 0.36 | 0.49 | 1.61% | 0.35% | 2.8% |
| 40 | 0.38 | 0.51 | 1.69% | 0.32% | 2.5% |
| 60 | 0.41 | 0.53 | 1.81% | 0.31% | 2.5% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.83 | 0.82 | 0.82 | 0.83 | 0.84 | 0.84 | 0.84 | 0.86 | 0.84 | 0.83 | 0.84 | 0.82 | 0.80 | 0.79 | 0.77 | 0.77 | 0.79 | 0.77 | 0.78 | 0.77 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.81 | 0.95 | 0.72 | 0.79 | 0.48 | 0.95 | 0.72 |
| 2013 | 0.76 | 1.37 | 1.14 | 1.17 | 0.84 | 1.37 | 1.14 |
| 2014 | 0.32 | -0.11 | -0.33 | 0.32 | -0.01 | -0.11 | -0.33 |
| 2015 | 2.26 | 2.24 | 2.14 | 1.93 | 1.78 | 2.24 | 2.14 |
| 2016 | -0.01 | -0.72 | -0.84 | -0.55 | -0.78 | -0.72 | -0.84 |
| 2017 | 0.53 | 0.48 | 0.28 | 0.46 | 0.18 | 0.48 | 0.28 |
| 2018 | 0.76 | 0.98 | 0.83 | 0.92 | 0.69 | 0.98 | 0.83 |
| 2019 | 0.65 | -0.29 | -0.42 | -0.30 | -0.48 | -0.29 | -0.42 |
| 2020 | 1.30 | 0.78 | 0.69 | 0.47 | 0.35 | 0.78 | 0.69 |
| 2021 | 0.92 | 0.12 | 0.01 | 0.21 | 0.03 | 0.12 | 0.01 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.53

- Top 1% of name-days: -23% of the gross P&L (14% of the absolute contributions); top 10 names: 5%.
- Returns clipped at ±30%: gross Sharpe 0.56 (return a year 2.47% against 2.37%).
- Against the market: long side 1.24% a year (Sharpe 0.48), short side 1.12% (Sharpe 0.51; positive = its names lagged the market); long share 52%. Raw: long 9.11%, short -6.74%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 15% | 0.34% | 0.25 | 0.33 |
| mid | 52% | 1.23% | 0.69 | 0.34 |
| high | 34% | 0.80% | 0.39 | 0.34 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | -0.100% | -4.2% | 2285 |
| STRP@2013-08-01 |  | 0.067% | 2.8% | 565 |
| AMC@2013-12-18 | AMC | -0.054% | -2.3% | 1491 |
| TROX@2012-06-18 | TROX | 0.051% | 2.2% | 1658 |
| PCYC@2004-01-02 |  | 0.046% | 2.0% | 857 |
| MRNA@2018-12-07 | MRNA | -0.046% | -1.9% | 525 |
| CCw@2015-06-19 | CC | 0.041% | 1.7% | 1385 |
| ZONA@2004-01-02 | RPRX | 0.038% | 1.6% | 674 |
| SHOP@2015-05-21 | SHOP | 0.038% | 1.6% | 1407 |
| GPRO@2014-06-26 | GPRO | 0.038% | 1.6% | 1244 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00201 | 145.0% | 0.2911% | 1.2% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00088 | 295.4% | -0.2590% | -1.1% |  |
| 2021-06-02 | KOSS@2004-01-02 | KOSS | -0.00353 | 68.6% | -0.2420% | -1.0% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | -0.00227 | 95.2% | -0.2159% | -0.9% |  |
| 2021-01-27 | GME@2004-01-02 | GME | -0.00149 | 134.8% | -0.2011% | -0.8% |  |
| 2021-02-24 | GME@2004-01-02 | GME | -0.00192 | 103.9% | -0.1994% | -0.8% |  |
| 2013-01-31 | CLN@2004-01-02 | CLSN | -0.00243 | -81.2% | 0.1976% | 0.8% | yes |
| 2017-04-10 | STRP@2013-08-01 | STRP | 0.00120 | 151.2% | 0.1808% | 0.8% |  |
| 2020-09-14 | NABI@2004-01-02 | VXRT | -0.00375 | 46.8% | -0.1755% | -0.7% |  |
| 2013-03-28 | ZONA@2004-01-02 | RPRX | 0.00227 | 76.3% | 0.1731% | 0.7% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.49

- Top 1% of name-days: -31% of the gross P&L (14% of the absolute contributions); top 10 names: -2%.
- Returns clipped at ±30%: gross Sharpe 0.52 (return a year 2.43% against 2.30%).
- Against the market: long side 1.07% a year (Sharpe 0.40), short side 1.21% (Sharpe 0.52; positive = its names lagged the market); long share 47%. Raw: long 8.94%, short -6.64%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 18% | 0.40% | 0.28 | 0.32 |
| mid | 47% | 1.09% | 0.60 | 0.34 |
| high | 35% | 0.81% | 0.38 | 0.34 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | -0.090% | -3.9% | 2285 |
| PCYC@2004-01-02 |  | 0.048% | 2.1% | 857 |
| PBYI@2012-10-19 | PBYI | -0.046% | -2.0% | 1951 |
| TROX@2012-06-18 | TROX | 0.046% | 2.0% | 1658 |
| CCw@2015-06-19 | CC | 0.039% | 1.7% | 1385 |
| LE@2014-04-07 | LE | 0.037% | 1.6% | 1701 |
| KRA@2009-12-17 | KRA | -0.037% | -1.6% | 2517 |
| TCK@2006-06-29 | TECK | 0.037% | 1.6% | 2434 |
| EROS@2013-11-13 | EROS | -0.036% | -1.5% | 963 |
| XONE@2013-02-07 |  | -0.034% | -1.5% | 1195 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00121 | 295.4% | -0.3583% | -1.6% |  |
| 2021-02-24 | GME@2004-01-02 | GME | -0.00297 | 103.9% | -0.3082% | -1.3% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | -0.00140 | 168.1% | -0.2362% | -1.0% |  |
| 2012-04-19 | HGSI@2004-01-02 | HGSI | -0.00195 | 97.6% | -0.1902% | -0.8% |  |
| 2013-07-15 | LEAP@2005-06-29 | LEAP | -0.00161 | 112.4% | -0.1814% | -0.8% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00121 | 145.0% | 0.1761% | 0.8% |  |
| 2015-12-07 | GMCR@2004-01-02 | GMCR | -0.00231 | 71.9% | -0.1663% | -0.7% |  |
| 2018-02-14 | FOSL@2004-01-02 | FOSL | -0.00182 | 87.7% | -0.1600% | -0.7% |  |
| 2013-03-28 | ZONA@2004-01-02 | RPRX | 0.00209 | 76.3% | 0.1596% | 0.7% |  |
| 2020-09-14 | NABI@2004-01-02 | VXRT | -0.00316 | 46.8% | -0.1476% | -0.6% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.51 | 0.77 | 1.29 |

## Trials

Trials in this window, every evaluation counted: **9,662**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
