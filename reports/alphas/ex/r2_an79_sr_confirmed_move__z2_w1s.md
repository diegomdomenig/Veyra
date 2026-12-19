# r2_an79_sr_confirmed_move__z2_w1s

As w1s with |z[d]| >= 2.

Family AN, catalogue idea AN79; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=20)** | **0.79** |
| Sharpe, gross, unsmoothed | 0.74 |
| Sharpe, gross, after momentum and reversal (h=20 / h0) | 0.53 / 0.24 |
| Sharpe, gross, returns clipped at ±30% (h=20 / h0) | 0.82 / 0.73 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 1% / 17% / -1% |
| rank IC (1 session ahead), mean | 0.0020 |
| IC information ratio, annualised | 0.98 |
| IC t-stat (Newey-West, 10 lags) | 3.02 |
| years with positive IC | 80% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0037 / 3.10 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.25 |
| best-net smoothing half-life (sessions) | 20 |
| Sharpe, gross, best-net half-life | 0.79 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.28 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.28 |
| Sharpe, net, traded one session later | 0.24 |
| Sharpe, net of the cost model ($100M) | -0.06 |
| annual return, net of 5 bps | 0.55% |
| daily turnover | 6.2% |
| cost-model cost a year | 1.46% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.05% / 0.54% |
| beta to the equal-weighted market | 0.02 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.81.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.79 | 0.65 |
| best-gross half-life | 20 | 40 |
| Sharpe, gross, unsmoothed | 0.74 | 0.46 |
| residual Sharpe after momentum and reversal | 0.53 | 0.46 |
| Sharpe, gross, returns clipped at ±30% | 0.82 | 0.67 |
| rank IC x 100 | 0.20 | 0.24 |
| IC t-stat | 3.02 | 3.02 |
| P&L t-stat, gross, unsmoothed | 2.25 | 1.52 |
| Sharpe, gross, best-net half-life | 0.79 | 0.65 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.28 | 0.34 |
| best-net half-life | 20 | 40 |
| style R² | 0.16 | 0.21 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=20) | 0.79 | **0.53** | 0.07 | 0.16 | 0.12 |
| unsmoothed (h0) | 0.74 | 0.24 | 0.16 | 0.49 | 0.40 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.21 | 0.15 | 0.08 | -0.06 | 0.03 | 0.15 | 0.15 | -0.29 | 0.14 | -0.06 | -0.08 | 0.03 | 0.04 | 0.03 | 0.16 | 0.16 | -0.30 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.36 | 0.74 | -1.09% | 3.09% | 24.5% |
| 2 | -0.05 | 0.77 | -0.13% | 1.95% | 15.5% |
| 5 | 0.06 | 0.76 | 0.14% | 1.44% | 11.4% |
| 10 | 0.17 | 0.79 | 0.38% | 1.07% | 8.5% |
| 20 | 0.28 | 0.79 | 0.55% | 0.78% | 6.2% |
| 40 | 0.26 | 0.70 | 0.48% | 0.58% | 4.6% |
| 60 | 0.17 | 0.58 | 0.31% | 0.51% | 4.0% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.20 | 0.23 | 0.21 | 0.23 | 0.21 | 0.22 | 0.18 | 0.20 | 0.19 | 0.17 | 0.20 | 0.18 | 0.17 | 0.17 | 0.19 | 0.18 | 0.17 | 0.12 | 0.12 | 0.11 |

## By year

Sharpe gross / net at the best-gross half-life (h=20), unsmoothed (h0) and at the best-net half-life (h=20).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.05 | 0.94 | 0.27 | -0.51 | -2.11 | 0.94 | 0.27 |
| 2013 | 0.41 | 2.29 | 1.46 | 1.57 | -0.43 | 2.29 | 1.46 |
| 2014 | 0.06 | -0.43 | -0.87 | -0.83 | -2.23 | -0.43 | -0.87 |
| 2015 | -0.30 | -0.11 | -0.61 | -0.74 | -2.02 | -0.11 | -0.61 |
| 2016 | 0.51 | 0.78 | 0.24 | 1.81 | 0.57 | 0.78 | 0.24 |
| 2017 | 0.21 | 0.24 | -0.32 | 0.96 | -0.57 | 0.24 | -0.32 |
| 2018 | -0.00 | 2.11 | 1.44 | -0.47 | -2.11 | 2.11 | 1.44 |
| 2019 | 0.22 | 0.24 | -0.34 | 1.72 | 0.31 | 0.24 | -0.34 |
| 2020 | 0.29 | 1.42 | 1.03 | 1.07 | 0.52 | 1.42 | 1.03 |
| 2021 | 0.57 | 1.28 | 0.87 | 2.31 | 1.36 | 1.28 | 0.87 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=20), gross Sharpe 0.79

- Top 1% of name-days: 1% of the gross P&L (17% of the absolute contributions); top 10 names: -1%.
- Returns clipped at ±30%: gross Sharpe 0.82 (return a year 1.60% against 1.58%).
- Against the market: long side 1.05% a year (Sharpe 0.56), short side 0.54% (Sharpe 0.38; positive = its names lagged the market); long share 66%. Raw: long 8.91%, short -7.32%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 18% | 0.29% | 0.39 | 0.14 |
| mid | 24% | 0.38% | 0.36 | 0.33 |
| high | 58% | 0.91% | 0.70 | 0.52 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| TSLA@2010-06-29 | TSLA | 0.120% | 7.6% | 2517 |
| AVII@2004-01-02 | SRPT | -0.068% | -4.3% | 2325 |
| SOLR@2008-07-24 |  | 0.061% | 3.8% | 502 |
| GME@2004-01-02 | GME | 0.057% | 3.6% | 2242 |
| X@2004-01-02 | X | -0.052% | -3.3% | 2517 |
| FOSL@2004-01-02 | FOSL | -0.049% | -3.1% | 2053 |
| URBN@2004-01-02 | URBN | -0.046% | -2.9% | 2517 |
| HOS@2004-03-26 | HOS | 0.046% | 2.9% | 1112 |
| RUBI@2014-04-02 | MGNI | -0.045% | -2.8% | 753 |
| ESPR@2013-06-26 | ESPR | -0.045% | -2.8% | 1652 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2017-03-20 | ESPR@2013-06-26 | ESPR | -0.00548 | 74.1% | -0.4065% | -2.6% |  |
| 2014-10-06 | SOLR@2008-07-24 | GTAT | -0.00424 | -92.8% | 0.3936% | 2.5% | yes |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00147 | 171.6% | 0.2524% | 1.6% |  |
| 2014-10-16 | SOLR@2008-07-24 |  | -0.00444 | -55.0% | 0.2444% | 1.5% |  |
| 2014-10-13 | SOLR@2008-07-24 | GTAT | -0.00451 | -51.9% | 0.2336% | 1.5% |  |
| 2017-01-25 | ACAT@2004-01-02 | ACAT | 0.00551 | 41.7% | 0.2299% | 1.5% |  |
| 2014-10-07 | SOLR@2008-07-24 | GTAT | -0.00426 | 51.2% | -0.2183% | -1.4% |  |
| 2020-10-05 | MYOK@2015-10-29 | MYOK | -0.00364 | 57.8% | -0.2107% | -1.3% |  |
| 2013-10-31 | ARIA@2004-01-02 | ARIA | -0.00456 | -44.4% | 0.2025% | 1.3% |  |
| 2018-02-14 | FOSL@2004-01-02 | FOSL | -0.00226 | 87.7% | -0.1986% | -1.3% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.74

- Top 1% of name-days: -15% of the gross P&L (13% of the absolute contributions); top 10 names: 12%.
- Returns clipped at ±30%: gross Sharpe 0.73 (return a year 2.20% against 2.26%).
- Against the market: long side 1.12% a year (Sharpe 0.42), short side 1.15% (Sharpe 0.56; positive = its names lagged the market); long share 49%. Raw: long 8.98%, short -6.73%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 24% | 0.55% | 0.52 | 0.14 |
| mid | 37% | 0.83% | 0.56 | 0.33 |
| high | 39% | 0.87% | 0.46 | 0.53 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| TSLA@2010-06-29 | TSLA | 0.108% | 4.8% | 771 |
| AVII@2004-01-02 | SRPT | -0.082% | -3.6% | 999 |
| W@2014-10-02 | W | 0.081% | 3.6% | 743 |
| BLUE@2013-06-19 | BLUE | -0.068% | -3.0% | 991 |
| RUN@2015-08-05 | RUN | -0.066% | -2.9% | 706 |
| SPWRA@2008-09-30 | SPWR | 0.065% | 2.9% | 1427 |
| SOLR@2008-07-24 |  | 0.063% | 2.8% | 235 |
| FTNT@2009-11-18 | FTNT | 0.058% | 2.6% | 1288 |
| EAT@2004-01-02 | EAT | 0.054% | 2.4% | 1226 |
| CRZO@2004-01-02 |  | 0.053% | 2.4% | 1188 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2015-01-20 | FXCM@2010-12-02 | FXCM | -0.00548 | -87.3% | 0.4782% | 2.1% | yes |
| 2014-10-06 | SOLR@2008-07-24 | GTAT | -0.00387 | -92.8% | 0.3589% | 1.6% | yes |
| 2012-02-23 | VVUS@2004-01-02 | VVUS | 0.00446 | 77.5% | 0.3461% | 1.5% |  |
| 2016-05-02 | AVII@2004-01-02 | SRPT | -0.01300 | 26.3% | -0.3419% | -1.5% |  |
| 2016-04-26 | AVII@2004-01-02 | SRPT | -0.01246 | -26.3% | 0.3276% | 1.5% |  |
| 2016-04-28 | AVII@2004-01-02 | SRPT | -0.01573 | 19.5% | -0.3064% | -1.4% |  |
| 2015-12-07 | GMCR@2004-01-02 | GMCR | 0.00423 | 71.9% | 0.3045% | 1.4% |  |
| 2020-06-09 | CLDR@2017-04-28 | CLDR | 0.01625 | 18.7% | 0.3037% | 1.3% |  |
| 2019-01-24 | PCG@2004-01-02 | PCG | -0.00361 | 74.6% | -0.2696% | -1.2% |  |
| 2012-10-22 | OSG@2004-01-02 | OSG | 0.00434 | -62.2% | -0.2695% | -1.2% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.13 | 0.19 | 0.27 |

## Trials

Trials in this window, every evaluation counted: **94,747**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
