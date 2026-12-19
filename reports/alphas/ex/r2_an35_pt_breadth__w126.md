# r2_an35_pt_breadth__w126

As main over the last 126 sessions.

Family AN, catalogue idea AN35; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.65** |
| Sharpe, gross, unsmoothed | 0.49 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.66 / 0.37 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.64 / 0.46 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -46% / 14% / 18% |
| rank IC (1 session ahead), mean | 0.0050 |
| IC information ratio, annualised | 1.34 |
| IC t-stat (Newey-West, 10 lags) | 4.26 |
| years with positive IC | 80% |
| share of names scored exactly 0 (sparse above 50%) | 39% |
| event IC (scored names only), mean / t-stat | 0.0083 / 4.78 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.62 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.65 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.47 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.47 |
| Sharpe, net, traded one session later | 0.47 |
| Sharpe, net of the cost model ($100M) | 0.33 |
| annual return, net of 5 bps | 1.44% |
| daily turnover | 2.4% |
| cost-model cost a year | 0.73% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.36% / 0.64% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.90.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.65 | 0.48 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | 0.49 | 0.32 |
| residual Sharpe after momentum and reversal | 0.66 | 0.79 |
| Sharpe, gross, returns clipped at ±30% | 0.64 | 0.51 |
| rank IC x 100 | 0.50 | 0.68 |
| IC t-stat | 4.26 | 4.80 |
| P&L t-stat, gross, unsmoothed | 1.62 | 1.01 |
| Sharpe, gross, best-net half-life | 0.65 | 0.48 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.47 | 0.34 |
| best-net half-life | 60 | 60 |
| style R² | 0.78 | 0.82 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.65 | **0.66** | 0.61 | 0.02 | 0.81 |
| unsmoothed (h0) | 0.49 | 0.37 | 0.55 | -0.02 | 0.76 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.05 | -0.15 | 0.15 | 0.03 | -0.03 | -0.04 | 0.84 | -0.05 | 0.39 | 0.17 | -0.40 | -0.34 | -0.28 | -0.27 | 0.29 | 0.78 | 0.43 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.18 | 0.49 | 0.51% | 0.63% | 5.0% |
| 2 | 0.21 | 0.47 | 0.61% | 0.49% | 3.9% |
| 5 | 0.25 | 0.48 | 0.71% | 0.43% | 3.4% |
| 10 | 0.28 | 0.50 | 0.82% | 0.39% | 3.1% |
| 20 | 0.34 | 0.55 | 1.01% | 0.35% | 2.8% |
| 40 | 0.42 | 0.61 | 1.28% | 0.32% | 2.6% |
| 60 | 0.47 | 0.65 | 1.44% | 0.31% | 2.4% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.50 | 0.48 | 0.48 | 0.48 | 0.48 | 0.48 | 0.48 | 0.48 | 0.47 | 0.48 | 0.47 | 0.48 | 0.49 | 0.50 | 0.50 | 0.50 | 0.51 | 0.50 | 0.50 | 0.51 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.26 | 0.28 | 0.06 | -0.09 | -0.48 | 0.28 | 0.06 |
| 2013 | 0.97 | 0.85 | 0.58 | 1.83 | 1.38 | 0.85 | 0.58 |
| 2014 | 0.52 | 1.42 | 1.11 | 1.51 | 0.98 | 1.42 | 1.11 |
| 2015 | 0.59 | 1.34 | 1.12 | 1.47 | 1.11 | 1.34 | 1.12 |
| 2016 | -0.07 | -0.50 | -0.75 | -1.13 | -1.57 | -0.50 | -0.75 |
| 2017 | -0.45 | 0.98 | 0.72 | 0.46 | 0.05 | 0.98 | 0.72 |
| 2018 | 0.49 | 0.90 | 0.71 | 1.11 | 0.80 | 0.90 | 0.71 |
| 2019 | 0.29 | -0.41 | -0.58 | -0.68 | -0.96 | -0.41 | -0.58 |
| 2020 | 0.93 | 0.70 | 0.58 | 0.17 | -0.02 | 0.70 | 0.58 |
| 2021 | 1.42 | 1.50 | 1.35 | 1.32 | 1.05 | 1.50 | 1.35 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.65

- Top 1% of name-days: -46% of the gross P&L (14% of the absolute contributions); top 10 names: 18%.
- Returns clipped at ±30%: gross Sharpe 0.64 (return a year 1.95% against 1.99%).
- Against the market: long side 1.36% a year (Sharpe 0.70), short side 0.64% (Sharpe 0.40; positive = its names lagged the market); long share 68%. Raw: long 9.22%, short -7.23%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 14% | 0.28% | 0.36 | 0.21 |
| mid | 39% | 0.78% | 0.66 | 0.33 |
| high | 47% | 0.94% | 0.45 | 0.45 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| SHOP@2015-05-21 | SHOP | 0.056% | 2.8% | 1407 |
| SQ@2015-11-19 | SQ | 0.055% | 2.8% | 1279 |
| AMD@2004-01-02 | AMD | 0.051% | 2.6% | 1532 |
| RNG@2013-09-27 | RNG | 0.046% | 2.3% | 1616 |
| INHX@2004-06-04 |  | 0.045% | 2.3% | 40 |
| PAYC@2014-04-15 | PAYC | 0.044% | 2.2% | 1701 |
| AMC@2013-12-18 | AMC | -0.041% | -2.1% | 1491 |
| ICPT@2012-10-11 | ICPT | 0.035% | 1.7% | 2014 |
| CLVS@2011-11-16 | CLVS | 0.034% | 1.7% | 1913 |
| SDRL@2010-04-15 | SDRL | 0.034% | 1.7% | 1151 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-01-09 | INHX@2004-06-04 | INHX | 0.00307 | 140.1% | 0.4308% | 2.2% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00268 | 145.0% | 0.3880% | 1.9% |  |
| 2014-01-09 | ICPT@2012-10-11 | ICPT | 0.00129 | 281.1% | 0.3628% | 1.8% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00145 | 199.7% | 0.2897% | 1.5% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00079 | 295.4% | -0.2329% | -1.2% |  |
| 2017-12-22 | RXDX@2014-03-14 | RXDX | 0.00307 | 72.7% | 0.2230% | 1.1% |  |
| 2018-02-14 | FOSL@2004-01-02 | FOSL | -0.00231 | 87.7% | -0.2024% | -1.0% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00113 | 171.6% | -0.1939% | -1.0% |  |
| 2018-09-18 | VKTX@2015-04-29 | VKTX | 0.00216 | 87.3% | 0.1885% | 0.9% |  |
| 2021-06-08 | IPOC@2020-06-12 | CLOV | -0.00193 | 85.8% | -0.1659% | -0.8% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.49

- Top 1% of name-days: -65% of the gross P&L (13% of the absolute contributions); top 10 names: 13%.
- Returns clipped at ±30%: gross Sharpe 0.46 (return a year 1.31% against 1.39%).
- Against the market: long side 0.99% a year (Sharpe 0.57), short side 0.41% (Sharpe 0.25; positive = its names lagged the market); long share 71%. Raw: long 8.85%, short -7.46%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 4% | 0.05% | 0.07 | 0.20 |
| mid | 51% | 0.71% | 0.63 | 0.33 |
| high | 45% | 0.63% | 0.32 | 0.47 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ZYNE@2015-08-05 | ZYNE | -0.060% | -4.3% | 632 |
| SQ@2015-11-19 | SQ | 0.053% | 3.8% | 1279 |
| TRGP@2010-12-07 | TRGP | 0.046% | 3.3% | 2487 |
| ESPR@2013-06-26 | ESPR | 0.045% | 3.3% | 1762 |
| SOLR@2008-07-24 |  | 0.044% | 3.2% | 506 |
| NVDA@2004-01-02 | NVDA | 0.044% | 3.2% | 2517 |
| CLVS@2011-11-16 | CLVS | 0.043% | 3.1% | 1893 |
| CWEI@2004-01-02 | CWEI | -0.042% | -3.0% | 1281 |
| SHOP@2015-05-21 | SHOP | 0.041% | 3.0% | 1407 |
| BE@2018-07-25 | BE | -0.039% | -2.8% | 547 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-01-09 | INHX@2004-06-04 | INHX | 0.00216 | 140.1% | 0.3028% | 2.2% |  |
| 2014-01-09 | ICPT@2012-10-11 | ICPT | 0.00093 | 281.1% | 0.2604% | 1.9% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00174 | 145.0% | 0.2522% | 1.8% |  |
| 2017-09-07 | NLNK@2011-11-11 | NLNK | 0.00330 | 74.6% | 0.2460% | 1.8% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00109 | 199.7% | 0.2187% | 1.6% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00120 | 171.6% | -0.2063% | -1.5% |  |
| 2017-09-28 | ZYNE@2015-08-05 | ZYNE | -0.00378 | 52.5% | -0.1985% | -1.4% |  |
| 2015-12-07 | GMCR@2004-01-02 | GMCR | -0.00262 | 71.9% | -0.1888% | -1.4% |  |
| 2017-11-07 | MNK@2013-07-01 | MNK | -0.00521 | -35.5% | 0.1850% | 1.3% |  |
| 2018-02-14 | FOSL@2004-01-02 | FOSL | -0.00200 | 87.7% | -0.1753% | -1.3% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.14 | 0.56 | 0.81 |

## Trials

Trials in this window, every evaluation counted: **92,479**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
