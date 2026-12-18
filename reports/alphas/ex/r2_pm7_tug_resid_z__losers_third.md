# r2_pm7_tug_resid_z__losers_third

Main among the bottom third by 12-1 total T-stat only.

Family PM, catalogue idea PM7; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **1.02** |
| Sharpe, gross, unsmoothed | 0.98 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 1.06 / 1.03 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 1.03 / 0.98 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 28% / 19% / 7% |
| rank IC (1 session ahead), mean | 0.0018 |
| IC information ratio, annualised | 1.03 |
| IC t-stat (Newey-West, 10 lags) | 3.06 |
| years with positive IC | 80% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0034 / 3.50 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 3.00 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 1.02 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.70 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.70 |
| Sharpe, net, traded one session later | 0.70 |
| Sharpe, net of the cost model ($100M) | 0.28 |
| annual return, net of 5 bps | 1.32% |
| daily turnover | 2.7% |
| cost-model cost a year | 1.13% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -0.09% / 2.01% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.72.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.02 | 0.47 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | 0.98 | 0.37 |
| residual Sharpe after momentum and reversal | 1.06 | 0.62 |
| Sharpe, gross, returns clipped at ±30% | 1.03 | 0.51 |
| rank IC x 100 | 0.18 | 0.27 |
| IC t-stat | 3.06 | 3.59 |
| P&L t-stat, gross, unsmoothed | 3.00 | 1.08 |
| Sharpe, gross, best-net half-life | 1.02 | 0.47 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.70 | 0.29 |
| best-net half-life | 60 | 60 |
| style R² | 0.16 | 0.58 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 1.02 | **1.06** | 0.05 | -0.05 | 0.02 |
| unsmoothed (h0) | 0.98 | 1.03 | 0.06 | -0.06 | 0.02 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.04 | -0.05 | -0.25 | 0.05 | 0.02 | -0.25 | 0.11 | 0.12 | -0.03 | 0.13 | -0.00 | -0.01 | 0.13 | -0.00 | -0.12 | 0.16 | 0.82 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.18 | 0.98 | -0.39% | 2.29% | 18.2% |
| 2 | 0.34 | 0.95 | 0.72% | 1.06% | 8.4% |
| 5 | 0.50 | 0.96 | 1.04% | 0.73% | 5.8% |
| 10 | 0.58 | 0.97 | 1.18% | 0.56% | 4.4% |
| 20 | 0.64 | 0.99 | 1.27% | 0.44% | 3.5% |
| 40 | 0.69 | 1.01 | 1.32% | 0.37% | 3.0% |
| 60 | 0.70 | 1.02 | 1.32% | 0.34% | 2.7% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.18 | 0.17 | 0.16 | 0.17 | 0.17 | 0.17 | 0.17 | 0.17 | 0.18 | 0.19 | 0.21 | 0.18 | 0.17 | 0.18 | 0.22 | 0.23 | 0.22 | 0.22 | 0.24 | 0.20 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.44 | 1.63 | 1.31 | 1.87 | 0.70 | 1.63 | 1.31 |
| 2013 | 0.09 | 1.71 | 1.38 | 1.53 | 0.19 | 1.71 | 1.38 |
| 2014 | 0.33 | 3.38 | 2.99 | 2.65 | 1.14 | 3.38 | 2.99 |
| 2015 | 0.14 | 0.23 | -0.09 | 1.16 | 0.08 | 0.23 | -0.09 |
| 2016 | 0.20 | 2.07 | 1.75 | 2.89 | 1.71 | 2.07 | 1.75 |
| 2017 | 0.09 | 1.78 | 1.47 | 1.69 | 0.53 | 1.78 | 1.47 |
| 2018 | 0.49 | 1.30 | 0.99 | 1.70 | 0.49 | 1.30 | 0.99 |
| 2019 | 0.33 | 0.36 | -0.00 | 0.85 | -0.39 | 0.36 | -0.00 |
| 2020 | -0.18 | -0.83 | -1.12 | -1.68 | -2.58 | -0.83 | -1.12 |
| 2021 | -0.19 | 0.03 | -0.28 | -1.02 | -2.21 | 0.03 | -0.28 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 1.02

- Top 1% of name-days: 28% of the gross P&L (19% of the absolute contributions); top 10 names: 7%.
- Returns clipped at ±30%: gross Sharpe 1.03 (return a year 1.86% against 1.91%).
- Against the market: long side -0.09% a year (Sharpe -0.03), short side 2.01% (Sharpe 0.66; positive = its names lagged the market); long share -5%. Raw: long 7.77%, short -5.86%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 55% | 1.06% | 0.85 | 0.41 |
| mid | 40% | 0.76% | 0.71 | 0.31 |
| high | 5% | 0.09% | 0.10 | 0.28 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| CLVS@2011-11-16 | CLVS | 0.078% | 4.1% | 1913 |
| BCEI@2011-12-15 |  | -0.066% | -3.5% | 1266 |
| VET@2013-03-12 | VET | 0.061% | 3.2% | 314 |
| APA@2004-01-02 | APA | -0.059% | -3.1% | 2496 |
| MCP@2010-07-29 | MCP | 0.057% | 3.0% | 524 |
| TGH@2007-10-10 | TGH | 0.056% | 2.9% | 2517 |
| PVAC@2016-12-28 | PVAC | 0.052% | 2.7% | 224 |
| CAND@2004-01-02 | ICON | 0.051% | 2.7% | 1469 |
| MRO@2004-01-02 | MRO | -0.051% | -2.7% | 2454 |
| NTN@2004-01-02 | BTX | -0.050% | -2.6% | 127 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-03-19 | PVAC@2016-12-28 | PVAC | -0.00455 | 146.0% | -0.6644% | -3.5% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | -0.00144 | 168.1% | -0.2413% | -1.3% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | 0.00173 | 130.0% | 0.2245% | 1.2% |  |
| 2020-03-18 | PVAC@2016-12-28 | PVAC | -0.00455 | -48.6% | 0.2212% | 1.2% |  |
| 2020-03-09 | PVAC@2016-12-28 | PVAC | -0.00438 | -48.9% | 0.2141% | 1.1% |  |
| 2013-01-31 | WMS@2004-01-02 | WMS | 0.00407 | 51.2% | 0.2084% | 1.1% |  |
| 2019-11-12 | SLDB@2018-01-26 | SLDB | 0.00274 | -74.4% | -0.2035% | -1.1% |  |
| 2021-06-02 | KOSS@2004-01-02 | KOSS | -0.00292 | 68.6% | -0.2000% | -1.0% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00116 | 171.6% | -0.1989% | -1.0% |  |
| 2018-11-27 | GSM@2009-07-30 | GSM | -0.00318 | -62.3% | 0.1981% | 1.0% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.98

- Top 1% of name-days: 51% of the gross P&L (12% of the absolute contributions); top 10 names: 5%.
- Returns clipped at ±30%: gross Sharpe 0.98 (return a year 2.05% against 2.15%).
- Against the market: long side -0.19% a year (Sharpe -0.05), short side 2.33% (Sharpe 0.58; positive = its names lagged the market); long share -9%. Raw: long 7.69%, short -5.54%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 70% | 1.50% | 1.02 | 0.41 |
| mid | 32% | 0.68% | 0.54 | 0.31 |
| high | -1% | -0.03% | -0.03 | 0.28 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| DERM@2014-10-03 | DERM | -0.076% | -3.5% | 517 |
| AIMT@2015-08-06 | AIMT | -0.074% | -3.4% | 311 |
| APA@2004-01-02 | APA | -0.072% | -3.4% | 1890 |
| CLR@2007-05-15 | CLR | 0.070% | 3.2% | 1132 |
| CAND@2004-01-02 | ICON | 0.067% | 3.1% | 810 |
| MTW@2004-01-02 | MTW | 0.064% | 3.0% | 1181 |
| HAL@2004-01-02 | HAL | -0.062% | -2.9% | 1384 |
| PVAC@2016-12-28 | PVAC | 0.062% | 2.9% | 224 |
| PETD@2004-01-02 | PDCE | 0.061% | 2.8% | 1252 |
| NEWR@2014-12-12 | NEWR | 0.060% | 2.8% | 523 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00388 | 171.6% | -0.6663% | -3.1% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | -0.00429 | 146.0% | -0.6262% | -2.9% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00143 | 230.9% | 0.3293% | 1.5% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | -0.00186 | 168.1% | -0.3132% | -1.5% |  |
| 2013-07-15 | LEAP@2005-06-29 | LEAP | 0.00272 | 112.4% | 0.3061% | 1.4% |  |
| 2019-11-12 | SLDB@2018-01-26 | SLDB | 0.00379 | -74.4% | -0.2819% | -1.3% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00095 | 295.4% | 0.2816% | 1.3% |  |
| 2021-05-07 | CCXI@2012-02-08 | CCXI | 0.00429 | -61.9% | -0.2657% | -1.2% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | 0.00194 | 130.0% | 0.2525% | 1.2% |  |
| 2020-03-17 | LE@2014-04-07 | LE | -0.00410 | 60.2% | -0.2471% | -1.2% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.30 | 0.09 | 0.17 |

## Trials

Trials in this window, every evaluation counted: **19,280**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
