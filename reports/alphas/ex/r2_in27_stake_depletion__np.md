# r2_in27_stake_depletion__np

IN27: how much of their stakes insiders sold over the year. DEP = shares sold (code S, plans and exercise-linked sales included, sell-to-cover excluded) by officers and directors who are people on the roster with a known stake, with K in the last W sessions, over the sum of (stake + those sales); stake = the latest shares after of each common-stock account reported on a Form 3/4/5 in the last 400 days, split-adjusted; score -DEP, carried (0 where no counted owner sold; no score where none counts); numerator: sales without a 10b5-1 flag only (variant d; denominator unchanged), W = 252 sessions.

Family IN, catalogue idea IN27; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=40)** | **0.01** |
| Sharpe, gross, unsmoothed | -0.09 |
| Sharpe, gross, after momentum and reversal (h=40 / h0) | 0.29 / 0.26 |
| Sharpe, gross, returns clipped at ±30% (h=40 / h0) | -0.08 / -0.19 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 5088% / 12% / 374% |
| rank IC (1 session ahead), mean | -0.0036 |
| IC information ratio, annualised | -1.65 |
| IC t-stat (Newey-West, 10 lags) | -4.98 |
| years with positive IC | 0% |
| share of names scored exactly 0 (sparse above 50%) | 19% |
| event IC (scored names only), mean / t-stat | -0.0009 / -1.31 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.28 |
| best-net smoothing half-life (sessions) | 40 |
| Sharpe, gross, best-net half-life | 0.01 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.36 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.36 |
| Sharpe, net, traded one session later | -0.37 |
| Sharpe, net of the cost model ($100M) | -0.67 |
| annual return, net of 5 bps | -0.49% |
| daily turnover | 2.0% |
| cost-model cost a year | 0.68% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.18% / -0.15% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 93% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.75.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.01 | 0.16 |
| best-gross half-life | 40 | 40 |
| Sharpe, gross, unsmoothed | -0.09 | 0.14 |
| residual Sharpe after momentum and reversal | 0.29 | 0.14 |
| Sharpe, gross, returns clipped at ±30% | -0.08 | 0.04 |
| rank IC x 100 | -0.36 | -0.54 |
| IC t-stat | -4.98 | -4.88 |
| P&L t-stat, gross, unsmoothed | -0.28 | 0.44 |
| Sharpe, gross, best-net half-life | 0.01 | 0.16 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.36 | -0.07 |
| best-net half-life | 40 | 40 |
| style R² | 0.46 | 0.73 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=40) | 0.01 | **0.29** | -0.17 | -0.01 | 0.31 |
| unsmoothed (h0) | -0.09 | 0.26 | -0.20 | -0.02 | 0.41 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.01 | 0.08 | -0.02 | -0.10 | 0.09 | -0.01 | -0.54 | 0.02 | -0.48 | -0.05 | 0.30 | 0.31 | 0.09 | 0.24 | -0.23 | 0.46 | 0.04 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.53 | -0.09 | -0.75% | 0.37% | 2.9% |
| 2 | -0.48 | -0.09 | -0.68% | 0.31% | 2.5% |
| 5 | -0.45 | -0.07 | -0.64% | 0.29% | 2.3% |
| 10 | -0.42 | -0.05 | -0.59% | 0.27% | 2.2% |
| 20 | -0.38 | -0.01 | -0.53% | 0.26% | 2.1% |
| 40 | -0.36 | 0.01 | -0.49% | 0.25% | 2.0% |
| 60 | -0.36 | 0.01 | -0.49% | 0.25% | 2.0% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.36 | -0.37 | -0.36 | -0.36 | -0.36 | -0.35 | -0.35 | -0.35 | -0.35 | -0.35 | -0.35 | -0.34 | -0.35 | -0.34 | -0.34 | -0.34 | -0.35 | -0.35 | -0.35 | -0.35 |

## By year

Sharpe gross / net at the best-gross half-life (h=40), unsmoothed (h0) and at the best-net half-life (h=40).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.23 | 0.90 | 0.49 | 0.80 | 0.30 | 0.90 | 0.49 |
| 2013 | -0.18 | 1.67 | 1.18 | 1.48 | 0.85 | 1.67 | 1.18 |
| 2014 | -0.42 | -0.38 | -0.85 | -0.93 | -1.51 | -0.38 | -0.85 |
| 2015 | -0.50 | -0.16 | -0.55 | -0.64 | -1.10 | -0.16 | -0.55 |
| 2016 | -0.08 | 0.98 | 0.60 | 1.02 | 0.54 | 0.98 | 0.60 |
| 2017 | -0.48 | -0.50 | -0.95 | -0.39 | -0.92 | -0.50 | -0.95 |
| 2018 | -0.30 | -0.53 | -0.92 | -0.50 | -0.97 | -0.53 | -0.92 |
| 2019 | -0.34 | 0.52 | 0.16 | 0.96 | 0.53 | 0.52 | 0.16 |
| 2020 | -0.47 | -0.69 | -1.01 | -0.59 | -0.92 | -0.69 | -1.01 |
| 2021 | -0.63 | -0.70 | -0.98 | -1.20 | -1.55 | -0.70 | -0.98 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=40), gross Sharpe 0.01

- Top 1% of name-days: 5088% of the gross P&L (12% of the absolute contributions); top 10 names: 374%.
- Returns clipped at ±30%: gross Sharpe -0.08 (return a year -0.11% against 0.02%).
- Against the market: long side 0.18% a year (Sharpe 0.27), short side -0.15% (Sharpe -0.16; positive = its names lagged the market); long share 612%. Raw: long 8.03%, short -8.01%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 4473% | 0.68% | 0.75 | 0.33 |
| mid | -4808% | -0.74% | -0.77 | 0.33 |
| high | 435% | 0.07% | 0.11 | 0.34 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| NVAX@2004-01-02 | NVAX | -0.062% | -406.6% | 985 |
| AMZN@2004-01-02 | AMZN | 0.045% | 291.1% | 2517 |
| BAS@2005-12-09 | BAS | 0.039% | 258.1% | 1383 |
| ALNY@2004-05-28 | ALNY | 0.037% | 244.9% | 2517 |
| BOOT@2014-10-30 | BOOT | -0.036% | -232.3% | 1471 |
| AEIS@2004-01-02 | AEIS | 0.035% | 226.7% | 2517 |
| TTD@2016-09-21 | TTD | -0.034% | -221.4% | 1070 |
| MHO@2004-01-02 | MHO | -0.033% | -215.6% | 2517 |
| FB@2012-05-18 | FB | 0.033% | 214.9% | 2162 |
| FTNT@2009-11-18 | FTNT | 0.033% | 214.5% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00091 | 295.4% | 0.2676% | 175.1% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | -0.00159 | 146.0% | -0.2322% | -151.9% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | -0.00091 | 199.7% | -0.1818% | -119.0% |  |
| 2016-09-16 | NVAX@2004-01-02 | NVAX | -0.00165 | -84.5% | 0.1392% | 91.0% | yes |
| 2017-09-05 | INSM@2004-01-02 | INSM | -0.00116 | 119.6% | -0.1389% | -90.9% |  |
| 2015-01-20 | FXCM@2010-12-02 | FXCM | -0.00153 | -87.3% | 0.1336% | 87.4% | yes |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00053 | 230.9% | 0.1213% | 79.4% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00066 | 171.6% | 0.1140% | 74.6% |  |
| 2015-12-10 | BLT@2004-01-02 | BLT | -0.00132 | 84.2% | -0.1113% | -72.8% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | 0.00063 | 172.2% | 0.1084% | 70.9% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.09

- Top 1% of name-days: -541% of the gross P&L (12% of the absolute contributions); top 10 names: 70%.
- Returns clipped at ±30%: gross Sharpe -0.19 (return a year -0.26% against -0.13%).
- Against the market: long side 0.09% a year (Sharpe 0.13), short side -0.20% (Sharpe -0.21; positive = its names lagged the market); long share -75%. Raw: long 7.95%, short -8.08%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -524% | 0.67% | 0.82 | 0.33 |
| mid | 539% | -0.69% | -0.73 | 0.33 |
| high | 84% | -0.11% | -0.17 | 0.34 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| NVAX@2004-01-02 | NVAX | -0.057% | 44.5% | 985 |
| GME@2004-01-02 | GME | -0.049% | 38.1% | 2285 |
| AMZN@2004-01-02 | AMZN | 0.042% | -32.6% | 2517 |
| ALNY@2004-05-28 | ALNY | 0.035% | -27.5% | 2517 |
| BOOT@2014-10-30 | BOOT | -0.034% | 26.7% | 1471 |
| BAS@2005-12-09 | BAS | 0.034% | -26.3% | 1383 |
| AEIS@2004-01-02 | AEIS | 0.033% | -25.8% | 2517 |
| RGEN@2004-01-02 | RGEN | -0.033% | 25.5% | 1911 |
| MHO@2004-01-02 | MHO | -0.031% | 24.1% | 2517 |
| ALGN@2004-01-02 | ALGN | -0.030% | 23.4% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-03-19 | PVAC@2016-12-28 | PVAC | -0.00178 | 146.0% | -0.2593% | 20.2% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00085 | 295.4% | 0.2515% | -19.6% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | -0.00086 | 199.7% | -0.1723% | 13.4% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | -0.00119 | 119.6% | -0.1421% | 11.1% |  |
| 2016-09-16 | NVAX@2004-01-02 | NVAX | -0.00162 | -84.5% | 0.1365% | -10.6% | yes |
| 2021-01-27 | GME@2004-01-02 | GME | -0.00097 | 134.8% | -0.1313% | 10.2% |  |
| 2015-01-20 | FXCM@2010-12-02 | FXCM | -0.00144 | -87.3% | 0.1255% | -9.8% | yes |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | 0.00058 | 193.5% | 0.1126% | -8.8% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00046 | 230.9% | 0.1068% | -8.3% |  |
| 2018-02-14 | FOSL@2004-01-02 | FOSL | -0.00121 | 87.7% | -0.1065% | 8.3% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.30 | -0.42 | -0.32 |

## Trials

Trials in this window, every evaluation counted: **63,989**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
