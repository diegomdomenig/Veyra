# r2_xs18_ea_drift_news_silence__rev_large

revenue_sue only, catalogue multiplier, large half only.

Family XS, catalogue idea XS18; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=40)** | **0.79** |
| Sharpe, gross, unsmoothed | 0.37 |
| Sharpe, gross, after momentum and reversal (h=40 / h0) | 0.70 / 0.13 |
| Sharpe, gross, returns clipped at ±30% (h=40 / h0) | 0.82 / 0.37 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 0% / 15% / 30% |
| rank IC (1 session ahead), mean | 0.0025 |
| IC information ratio, annualised | 1.27 |
| IC t-stat (Newey-West, 10 lags) | 3.89 |
| years with positive IC | 100% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0064 / 4.08 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.16 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.79 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.60 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.59 |
| Sharpe, net, traded one session later | 0.60 |
| Sharpe, net of the cost model ($100M) | 0.57 |
| annual return, net of 5 bps | 1.72% |
| daily turnover | 2.4% |
| cost-model cost a year | 0.39% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 2.01% / 0.27% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.93.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.79 | 0.58 |
| best-gross half-life | 40 | 40 |
| Sharpe, gross, unsmoothed | 0.37 | 0.31 |
| residual Sharpe after momentum and reversal | 0.70 | 0.59 |
| Sharpe, gross, returns clipped at ±30% | 0.82 | 0.59 |
| rank IC x 100 | 0.25 | 0.19 |
| IC t-stat | 3.89 | 2.76 |
| P&L t-stat, gross, unsmoothed | 1.16 | 1.00 |
| Sharpe, gross, best-net half-life | 0.79 | 0.58 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.60 | 0.45 |
| best-net half-life | 60 | 60 |
| style R² | 0.65 | 0.68 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=40) | 0.79 | **0.70** | 0.45 | 0.03 | 0.50 |
| unsmoothed (h0) | 0.37 | 0.13 | 0.44 | 0.03 | 0.41 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.05 | -0.12 | 0.25 | 0.02 | -0.04 | 0.08 | 0.63 | -0.05 | 0.50 | 0.04 | -0.44 | -0.41 | -0.33 | -0.34 | 0.49 | 0.65 | 0.63 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.46 | 0.37 | -1.43% | 2.34% | 18.6% |
| 2 | -0.04 | 0.52 | -0.13% | 1.48% | 11.7% |
| 5 | 0.21 | 0.64 | 0.63% | 0.99% | 7.9% |
| 10 | 0.38 | 0.69 | 1.09% | 0.65% | 5.2% |
| 20 | 0.51 | 0.75 | 1.46% | 0.45% | 3.5% |
| 40 | 0.59 | 0.79 | 1.70% | 0.34% | 2.7% |
| 60 | 0.60 | 0.79 | 1.72% | 0.31% | 2.4% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.25 | 0.23 | 0.22 | 0.24 | 0.24 | 0.27 | 0.29 | 0.28 | 0.25 | 0.26 | 0.27 | 0.23 | 0.19 | 0.21 | 0.20 | 0.20 | 0.21 | 0.18 | 0.20 | 0.17 |

## By year

Sharpe gross / net at the best-gross half-life (h=40), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.09 | 0.78 | 0.49 | 0.38 | -0.81 | 0.79 | 0.51 |
| 2013 | 0.05 | -1.02 | -1.39 | -0.94 | -2.45 | -1.27 | -1.61 |
| 2014 | 0.37 | 1.01 | 0.67 | 0.72 | -0.62 | 1.00 | 0.69 |
| 2015 | 0.62 | 1.60 | 1.37 | 0.95 | 0.08 | 1.64 | 1.41 |
| 2016 | 0.10 | -1.17 | -1.38 | -1.53 | -2.39 | -1.17 | -1.37 |
| 2017 | 0.40 | 2.55 | 2.27 | 2.48 | 1.43 | 2.44 | 2.18 |
| 2018 | 0.16 | 2.67 | 2.44 | 0.41 | -0.56 | 2.69 | 2.48 |
| 2019 | 0.21 | 0.03 | -0.18 | 0.75 | -0.12 | -0.02 | -0.21 |
| 2020 | 0.08 | 0.75 | 0.61 | 0.28 | -0.21 | 0.88 | 0.75 |
| 2021 | 0.39 | 1.08 | 0.91 | 0.42 | -0.22 | 0.98 | 0.83 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=40), gross Sharpe 0.79

- Top 1% of name-days: 0% of the gross P&L (15% of the absolute contributions); top 10 names: 30%.
- Returns clipped at ±30%: gross Sharpe 0.82 (return a year 2.34% against 2.29%).
- Against the market: long side 2.00% a year (Sharpe 0.61), short side 0.28% (Sharpe 0.14; positive = its names lagged the market); long share 88%. Raw: long 9.87%, short -7.58%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 3% | 0.06% | 0.30 | 0.03 |
| mid | 38% | 0.86% | 0.85 | 0.31 |
| high | 59% | 1.36% | 0.58 | 0.65 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| FTNT@2009-11-18 | FTNT | 0.141% | 6.2% | 2372 |
| PANW@2012-07-20 | PANW | 0.132% | 5.8% | 2036 |
| HUBS@2014-10-09 | HUBS | 0.106% | 4.7% | 975 |
| VEEV@2013-10-16 | VEEV | 0.103% | 4.5% | 1784 |
| NOW@2012-06-29 | NOW | 0.096% | 4.2% | 2118 |
| CRM@2004-06-23 | CRM | 0.091% | 4.0% | 2517 |
| EPAM@2012-02-08 | EPAM | 0.086% | 3.8% | 1674 |
| CSC@2004-01-02 |  | -0.073% | -3.2% | 1340 |
| ADSK@2004-01-02 | ADSK | -0.073% | -3.2% | 2517 |
| DXCM@2005-04-14 | DXCM | 0.072% | 3.2% | 1978 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-06-02 | KOSS@2004-01-02 | KOSS | -0.00771 | 68.6% | -0.5293% | -2.3% |  |
| 2020-09-14 | IMMU@2004-01-02 | IMMU | 0.00456 | 98.0% | 0.4470% | 2.0% |  |
| 2020-03-18 | ESNT@2013-10-31 | ESNT | 0.00612 | -42.9% | -0.2623% | -1.1% |  |
| 2015-05-06 | GEVA@2011-11-04 | GEVA | -0.00224 | 112.2% | -0.2516% | -1.1% |  |
| 2018-01-10 | TACX@2004-01-27 | HMNY | -0.00891 | 28.1% | -0.2502% | -1.1% |  |
| 2021-01-29 | NVAX@2004-01-02 | NVAX | 0.00383 | 64.9% | 0.2482% | 1.1% |  |
| 2017-12-13 | TACX@2004-01-27 | HMNY | -0.00738 | -32.6% | 0.2410% | 1.1% |  |
| 2020-03-19 | ESNT@2013-10-31 | ESNT | 0.00614 | 38.8% | 0.2383% | 1.0% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | -0.00243 | 95.2% | -0.2318% | -1.0% |  |
| 2017-12-28 | TACX@2004-01-27 | HMNY | -0.00819 | 28.0% | -0.2294% | -1.0% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.37

- Top 1% of name-days: -9% of the gross P&L (18% of the absolute contributions); top 10 names: 56%.
- Returns clipped at ±30%: gross Sharpe 0.37 (return a year 1.17% against 1.16%).
- Against the market: long side 0.95% a year (Sharpe 0.25), short side 0.20% (Sharpe 0.08; positive = its names lagged the market); long share 82%. Raw: long 8.82%, short -7.66%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -12% | -0.13% | -0.42 | 0.03 |
| mid | 57% | 0.67% | 0.51 | 0.30 |
| high | 54% | 0.63% | 0.24 | 0.67 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| LULU@2007-07-30 | LULU | 0.200% | 17.3% | 1594 |
| ZS@2018-03-16 | ZS | -0.153% | -13.2% | 419 |
| ORCL@2004-01-02 | ORCL | -0.132% | -11.4% | 1608 |
| VEEV@2013-10-16 | VEEV | 0.116% | 10.0% | 1138 |
| OKTA@2017-04-07 | OKTA | 0.112% | 9.7% | 578 |
| PANW@2012-07-20 | PANW | 0.111% | 9.6% | 1306 |
| FDS@2004-01-02 | FDS | 0.106% | 9.1% | 1235 |
| WDAY@2012-10-12 | WDAY | 0.099% | 8.6% | 1306 |
| MDLA@2019-07-19 |  | 0.098% | 8.4% | 118 |
| TWST@2018-10-31 | TWST | 0.094% | 8.1% | 120 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-09-14 | IMMU@2004-01-02 | IMMU | 0.00800 | 98.0% | 0.7836% | 6.8% |  |
| 2021-10-19 | RIMM@2004-01-02 | BB | -0.05005 | 14.1% | -0.7036% | -6.1% |  |
| 2020-07-15 | RCL@2004-01-02 | RCL | 0.02805 | 21.2% | 0.5948% | 5.1% |  |
| 2021-06-02 | KOSS@2004-01-02 | KOSS | -0.00684 | 68.6% | -0.4691% | -4.1% |  |
| 2018-01-10 | TACX@2004-01-27 | HMNY | -0.01653 | 28.1% | -0.4641% | -4.0% |  |
| 2020-07-15 | CCL@2004-01-02 | CCL | -0.02805 | 16.2% | -0.4550% | -3.9% |  |
| 2015-04-27 | AKN@2004-11-24 | AKRX | 0.02028 | -22.0% | -0.4457% | -3.9% |  |
| 2015-10-27 | RAD@2004-01-02 | RAD | 0.01030 | 42.6% | 0.4386% | 3.8% |  |
| 2014-10-10 | PANW@2012-07-20 | PANW | 0.05152 | -8.1% | -0.4198% | -3.6% |  |
| 2014-10-10 | AVGO@2009-08-06 | AVGO | 0.03430 | -11.5% | -0.3932% | -3.4% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.07 | 0.23 | 0.40 |

## Trials

Trials in this window, every evaluation counted: **27,260**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
