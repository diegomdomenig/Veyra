# r2_fc8_profit_trend__ctrl_yoy

Control: the latest year-on-year change of gross_profit_q / assets[1], y - y[4] (same rows and dating as the main).

Family FU-C, catalogue idea FC8; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.59** |
| Sharpe, gross, unsmoothed | 0.52 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.50 / 0.44 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.63 / 0.56 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -21% / 13% / 35% |
| rank IC (1 session ahead), mean | 0.0054 |
| IC information ratio, annualised | 1.79 |
| IC t-stat (Newey-West, 10 lags) | 5.32 |
| years with positive IC | 80% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0054 / 5.32 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.53 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.59 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.29 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.29 |
| Sharpe, net, traded one session later | 0.30 |
| Sharpe, net of the cost model ($100M) | 0.01 |
| annual return, net of 5 bps | 0.56% |
| daily turnover | 2.5% |
| cost-model cost a year | 0.85% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.55% / -0.44% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 54% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.86.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.59 | 0.39 |
| best-gross half-life | 60 | 0 |
| Sharpe, gross, unsmoothed | 0.52 | 0.39 |
| residual Sharpe after momentum and reversal | 0.50 | 0.54 |
| Sharpe, gross, returns clipped at ±30% | 0.63 | 0.43 |
| rank IC x 100 | 0.54 | 0.59 |
| IC t-stat | 5.32 | 5.24 |
| P&L t-stat, gross, unsmoothed | 1.53 | 1.16 |
| Sharpe, gross, best-net half-life | 0.59 | 0.37 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.29 | 0.12 |
| best-net half-life | 60 | 20 |
| style R² | 0.27 | 0.44 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.59 | **0.50** | 0.21 | -0.02 | 0.24 |
| unsmoothed (h0) | 0.52 | 0.44 | 0.23 | -0.03 | 0.31 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.00 | -0.09 | 0.02 | 0.02 | -0.01 | -0.07 | 0.45 | 0.03 | 0.11 | 0.12 | -0.12 | -0.14 | -0.07 | -0.07 | 0.27 | 0.27 | 0.18 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.14 | 0.52 | 0.26% | 0.48% | 3.8% |
| 2 | 0.16 | 0.50 | 0.30% | 0.41% | 3.2% |
| 5 | 0.17 | 0.50 | 0.32% | 0.38% | 3.0% |
| 10 | 0.18 | 0.50 | 0.34% | 0.36% | 2.8% |
| 20 | 0.22 | 0.52 | 0.41% | 0.34% | 2.7% |
| 40 | 0.25 | 0.55 | 0.49% | 0.32% | 2.5% |
| 60 | 0.29 | 0.59 | 0.56% | 0.31% | 2.5% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.54 | 0.54 | 0.52 | 0.51 | 0.52 | 0.51 | 0.50 | 0.49 | 0.49 | 0.48 | 0.48 | 0.47 | 0.45 | 0.44 | 0.43 | 0.43 | 0.44 | 0.44 | 0.43 | 0.43 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 1.44 | 1.83 | 1.52 | 2.31 | 1.90 | 1.83 | 1.52 |
| 2013 | 0.35 | 0.95 | 0.56 | 0.73 | 0.19 | 0.95 | 0.56 |
| 2014 | 0.73 | 2.11 | 1.76 | 1.52 | 1.02 | 2.11 | 1.76 |
| 2015 | 0.71 | 0.95 | 0.62 | 0.77 | 0.33 | 0.95 | 0.62 |
| 2016 | 0.33 | -0.64 | -0.92 | -0.30 | -0.71 | -0.64 | -0.92 |
| 2017 | 1.12 | 1.57 | 1.34 | 2.31 | 1.96 | 1.57 | 1.34 |
| 2018 | 0.21 | -0.25 | -0.55 | -0.59 | -1.03 | -0.25 | -0.55 |
| 2019 | -0.12 | -0.81 | -1.17 | -0.44 | -0.90 | -0.81 | -1.17 |
| 2020 | -0.34 | -1.90 | -2.18 | -2.03 | -2.32 | -1.90 | -2.18 |
| 2021 | 0.98 | 2.20 | 1.96 | 1.97 | 1.64 | 2.20 | 1.96 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.59

- Top 1% of name-days: -21% of the gross P&L (13% of the absolute contributions); top 10 names: 35%.
- Returns clipped at ±30%: gross Sharpe 0.63 (return a year 1.17% against 1.12%).
- Against the market: long side 1.55% a year (Sharpe 0.81), short side -0.44% (Sharpe -0.26; positive = its names lagged the market); long share 140%. Raw: long 9.43%, short -8.31%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 26% | 0.29% | 0.28 | 0.31 |
| mid | 31% | 0.35% | 0.34 | 0.32 |
| high | 43% | 0.48% | 0.49 | 0.37 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | -0.150% | -13.4% | 2285 |
| EXAS@2004-01-02 | EXAS | 0.072% | 6.5% | 1974 |
| NVCR@2015-10-02 | NVCR | 0.071% | 6.3% | 1051 |
| LE@2014-04-07 | LE | 0.063% | 5.7% | 1653 |
| SPWRA@2008-09-30 | SPWR | 0.060% | 5.3% | 2205 |
| HZNP@2011-07-28 | HZNP | 0.058% | 5.2% | 1993 |
| GPAC@2015-10-29 | PRPL | 0.055% | 4.9% | 442 |
| ZGNX@2010-11-23 | ZGNX | 0.054% | 4.8% | 780 |
| FLGT@2016-09-29 | FLGT | 0.053% | 4.7% | 442 |
| WTW@2004-01-02 | WW | 0.053% | 4.7% | 2257 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-01-27 | GME@2004-01-02 | GME | -0.00278 | 134.8% | -0.3755% | -3.4% |  |
| 2012-04-30 | BKS@2004-01-02 | BKS | 0.00694 | 51.7% | 0.3587% | 3.2% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | 0.00201 | 172.2% | 0.3465% | 3.1% |  |
| 2021-02-24 | GME@2004-01-02 | GME | -0.00313 | 103.9% | -0.3249% | -2.9% |  |
| 2021-01-26 | GME@2004-01-02 | GME | -0.00276 | 92.7% | -0.2559% | -2.3% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | 0.00130 | 170.8% | 0.2225% | 2.0% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | -0.00143 | 146.0% | -0.2090% | -1.9% |  |
| 2018-10-30 | ESIO@2004-01-02 | ESIO | 0.00224 | 91.1% | 0.2041% | 1.8% |  |
| 2014-09-15 | AVN@2004-01-02 | AVNR | 0.00236 | 85.3% | 0.2016% | 1.8% |  |
| 2021-01-29 | GME@2004-01-02 | GME | -0.00284 | 67.9% | -0.1924% | -1.7% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.52

- Top 1% of name-days: -59% of the gross P&L (12% of the absolute contributions); top 10 names: 13%.
- Returns clipped at ±30%: gross Sharpe 0.56 (return a year 1.04% against 1.00%).
- Against the market: long side 1.50% a year (Sharpe 0.78), short side -0.52% (Sharpe -0.32; positive = its names lagged the market); long share 152%. Raw: long 9.38%, short -8.38%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 30% | 0.30% | 0.31 | 0.31 |
| mid | 17% | 0.17% | 0.17 | 0.32 |
| high | 52% | 0.52% | 0.54 | 0.37 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | -0.128% | -12.9% | 2285 |
| NVCR@2015-10-02 | NVCR | 0.067% | 6.8% | 1051 |
| WTW@2004-01-02 | WW | 0.053% | 5.3% | 2257 |
| NIHD@2004-01-02 | NIHD | 0.051% | 5.2% | 383 |
| FOSL@2004-01-02 | FOSL | 0.047% | 4.7% | 1899 |
| NFLX@2004-01-02 | NFLX | -0.046% | -4.6% | 2294 |
| KMRT@2004-01-02 | SHLD | 0.045% | 4.5% | 1490 |
| OSTK@2004-01-02 | OSTK | 0.045% | 4.5% | 1788 |
| PBF@2012-12-13 | PBF | -0.044% | -4.4% | 660 |
| UNFI@2004-01-02 | UNFI | 0.044% | 4.4% | 2330 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-01-27 | GME@2004-01-02 | GME | -0.00259 | 134.8% | -0.3493% | -3.5% |  |
| 2012-04-30 | BKS@2004-01-02 | BKS | 0.00560 | 51.7% | 0.2892% | 2.9% |  |
| 2021-02-24 | GME@2004-01-02 | GME | -0.00278 | 103.9% | -0.2889% | -2.9% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | 0.00153 | 172.2% | 0.2639% | 2.7% |  |
| 2021-01-26 | GME@2004-01-02 | GME | -0.00258 | 92.7% | -0.2389% | -2.4% |  |
| 2012-05-21 | CBE@2004-01-02 | CBE | 0.00871 | 25.1% | 0.2191% | 2.2% |  |
| 2021-01-29 | GME@2004-01-02 | GME | -0.00263 | 67.9% | -0.1788% | -1.8% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | -0.00122 | 146.0% | -0.1775% | -1.8% |  |
| 2014-10-06 | SOLR@2008-07-24 | GTAT | -0.00187 | -92.8% | 0.1733% | 1.7% | yes |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | 0.00099 | 170.8% | 0.1692% | 1.7% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.30 | 0.59 | 0.62 |

## Trials

Trials in this window, every evaluation counted: **48,624**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
