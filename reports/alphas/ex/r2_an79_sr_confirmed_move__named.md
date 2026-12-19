# r2_an79_sr_confirmed_move__named

As main with conf counted on named brokers only.

Family AN, catalogue idea AN79; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=40)** | **0.55** |
| Sharpe, gross, unsmoothed | 0.13 |
| Sharpe, gross, after momentum and reversal (h=40 / h0) | 0.34 / -0.22 |
| Sharpe, gross, returns clipped at ±30% (h=40 / h0) | 0.60 / 0.18 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -50% / 17% / -7% |
| rank IC (1 session ahead), mean | 0.0015 |
| IC information ratio, annualised | 0.85 |
| IC t-stat (Newey-West, 10 lags) | 2.71 |
| years with positive IC | 90% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0041 / 3.16 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.42 |
| best-net smoothing half-life (sessions) | 40 |
| Sharpe, gross, best-net half-life | 0.55 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.13 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.13 |
| Sharpe, net, traded one session later | 0.13 |
| Sharpe, net of the cost model ($100M) | -0.16 |
| annual return, net of 5 bps | 0.25% |
| daily turnover | 4.3% |
| cost-model cost a year | 1.09% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.00% / 0.04% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.83.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.55 | 0.59 |
| best-gross half-life | 40 | 60 |
| Sharpe, gross, unsmoothed | 0.13 | 0.05 |
| residual Sharpe after momentum and reversal | 0.34 | 0.46 |
| Sharpe, gross, returns clipped at ±30% | 0.60 | 0.65 |
| rank IC x 100 | 0.15 | 0.18 |
| IC t-stat | 2.71 | 2.82 |
| P&L t-stat, gross, unsmoothed | 0.42 | 0.18 |
| Sharpe, gross, best-net half-life | 0.55 | 0.59 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.13 | 0.28 |
| best-net half-life | 40 | 60 |
| style R² | 0.17 | 0.18 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=40) | 0.55 | **0.34** | 0.14 | 0.07 | 0.13 |
| unsmoothed (h0) | 0.13 | -0.22 | 0.18 | 0.24 | 0.16 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.14 | 0.06 | 0.11 | -0.05 | 0.00 | 0.06 | 0.32 | -0.16 | 0.21 | -0.00 | -0.15 | -0.10 | -0.04 | -0.07 | 0.20 | 0.17 | -0.27 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.98 | 0.13 | -2.98% | 3.12% | 24.8% |
| 2 | -0.68 | 0.11 | -1.92% | 1.97% | 15.7% |
| 5 | -0.42 | 0.25 | -1.06% | 1.44% | 11.4% |
| 10 | -0.17 | 0.41 | -0.37% | 1.04% | 8.3% |
| 20 | 0.06 | 0.55 | 0.12% | 0.73% | 5.8% |
| 40 | 0.13 | 0.55 | 0.25% | 0.54% | 4.3% |
| 60 | 0.11 | 0.50 | 0.21% | 0.47% | 3.7% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.15 | 0.13 | 0.15 | 0.14 | 0.11 | 0.10 | 0.10 | 0.09 | 0.11 | 0.14 | 0.12 | 0.14 | 0.12 | 0.15 | 0.16 | 0.13 | 0.11 | 0.09 | 0.09 | 0.11 |

## By year

Sharpe gross / net at the best-gross half-life (h=40), unsmoothed (h0) and at the best-net half-life (h=40).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.05 | 0.83 | 0.41 | -0.17 | -1.45 | 0.83 | 0.41 |
| 2013 | 0.07 | 1.64 | 1.04 | -0.18 | -1.69 | 1.64 | 1.04 |
| 2014 | 0.12 | 0.53 | 0.10 | -0.35 | -1.64 | 0.53 | 0.10 |
| 2015 | -0.17 | 0.59 | 0.16 | -0.82 | -2.07 | 0.59 | 0.16 |
| 2016 | 0.28 | -0.27 | -0.69 | 0.76 | -0.23 | -0.27 | -0.69 |
| 2017 | 0.05 | 0.40 | -0.09 | 0.55 | -0.79 | 0.40 | -0.09 |
| 2018 | 0.14 | 2.12 | 1.64 | -0.67 | -2.08 | 2.12 | 1.64 |
| 2019 | 0.24 | -1.25 | -1.66 | -0.16 | -1.40 | -1.25 | -1.66 |
| 2020 | 0.05 | 0.53 | 0.14 | -0.41 | -1.13 | 0.53 | 0.14 |
| 2021 | 0.66 | 0.91 | 0.60 | 2.37 | 1.38 | 0.91 | 0.60 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=40), gross Sharpe 0.55

- Top 1% of name-days: -50% of the gross P&L (17% of the absolute contributions); top 10 names: -7%.
- Returns clipped at ±30%: gross Sharpe 0.60 (return a year 1.10% against 1.04%).
- Against the market: long side 1.00% a year (Sharpe 0.56), short side 0.04% (Sharpe 0.02; positive = its names lagged the market); long share 97%. Raw: long 8.87%, short -7.83%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 2% | 0.02% | 0.02 | 0.15 |
| mid | 30% | 0.31% | 0.29 | 0.33 |
| high | 69% | 0.71% | 0.53 | 0.52 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| TSLA@2010-06-29 | TSLA | 0.091% | 8.7% | 2517 |
| AVII@2004-01-02 | SRPT | -0.085% | -8.2% | 2323 |
| SOLR@2008-07-24 |  | 0.083% | 7.9% | 438 |
| CWEI@2004-01-02 |  | -0.064% | -6.1% | 1194 |
| BE@2018-07-25 | BE | -0.052% | -5.0% | 536 |
| ICPT@2012-10-11 | ICPT | 0.052% | 5.0% | 2006 |
| URBN@2004-01-02 | URBN | -0.049% | -4.7% | 2517 |
| ESPR@2013-06-26 | ESPR | -0.049% | -4.7% | 1650 |
| SFIX@2017-11-17 | SFIX | -0.047% | -4.6% | 767 |
| FB@2012-05-18 | FB | 0.047% | 4.5% | 2122 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-10-06 | SOLR@2008-07-24 | GTAT | -0.00394 | -92.8% | 0.3653% | 3.5% | yes |
| 2017-03-20 | ESPR@2013-06-26 | ESPR | -0.00460 | 74.1% | -0.3408% | -3.3% |  |
| 2014-10-16 | SOLR@2008-07-24 |  | -0.00446 | -55.0% | 0.2455% | 2.4% |  |
| 2014-10-13 | SOLR@2008-07-24 | GTAT | -0.00411 | -51.9% | 0.2133% | 2.1% |  |
| 2015-06-16 | AERI@2013-10-25 | AERI | -0.00418 | 50.0% | -0.2092% | -2.0% |  |
| 2014-10-07 | SOLR@2008-07-24 | GTAT | -0.00406 | 51.2% | -0.2079% | -2.0% |  |
| 2020-08-19 | MNTA@2004-06-22 | MNTA | 0.00295 | 69.2% | 0.2043% | 2.0% |  |
| 2013-10-31 | ARIA@2004-01-02 | ARIA | -0.00458 | -44.4% | 0.2034% | 2.0% |  |
| 2019-01-24 | PCG@2004-01-02 | PCG | -0.00265 | 74.6% | -0.1980% | -1.9% |  |
| 2018-02-14 | FOSL@2004-01-02 | FOSL | -0.00217 | 87.7% | -0.1907% | -1.8% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.13

- Top 1% of name-days: -422% of the gross P&L (14% of the absolute contributions); top 10 names: 13%.
- Returns clipped at ±30%: gross Sharpe 0.18 (return a year 0.52% against 0.39%).
- Against the market: long side 0.70% a year (Sharpe 0.25), short side -0.28% (Sharpe -0.11; positive = its names lagged the market); long share 168%. Raw: long 8.55%, short -8.16%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 22% | 0.09% | 0.06 | 0.14 |
| mid | -11% | -0.04% | -0.02 | 0.33 |
| high | 89% | 0.35% | 0.16 | 0.52 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| AVII@2004-01-02 | SRPT | -0.236% | -60.1% | 713 |
| SOLR@2008-07-24 |  | 0.123% | 31.2% | 160 |
| SPLK@2012-04-19 | SPLK | -0.114% | -29.1% | 640 |
| FTCH@2018-09-21 | FTCH | 0.114% | 29.1% | 126 |
| FD@2004-01-02 | M | -0.108% | -27.5% | 662 |
| SPWRA@2008-09-30 | SPWR | 0.104% | 26.5% | 982 |
| BCEI@2011-12-15 | BCEI | 0.095% | 24.1% | 410 |
| P@2011-06-15 |  | -0.092% | -23.4% | 437 |
| TSLA@2010-06-29 | TSLA | 0.086% | 21.9% | 372 |
| FTNT@2009-11-18 | FTNT | 0.081% | 20.6% | 857 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-10-06 | SOLR@2008-07-24 | GTAT | -0.00920 | -92.8% | 0.8532% | 21.7% | yes |
| 2016-05-02 | AVII@2004-01-02 | SRPT | -0.02998 | 26.3% | -0.7882% | -20.1% |  |
| 2019-01-24 | PCG@2004-01-02 | PCG | -0.00750 | 74.6% | -0.5593% | -14.3% |  |
| 2015-01-21 | FXCM@2010-12-02 | FXCM | -0.01179 | 45.6% | -0.5380% | -13.7% |  |
| 2016-12-12 | OPHT@2013-09-25 | OPHT | 0.00597 | -86.4% | -0.5151% | -13.1% | yes |
| 2013-10-18 | ARIA@2004-01-02 | ARIA | -0.01263 | -40.7% | 0.5137% | 13.1% |  |
| 2016-03-15 | VRX@2004-01-02 | VRX | -0.00990 | -51.5% | 0.5097% | 13.0% |  |
| 2012-10-22 | OSG@2004-01-02 | OSG | 0.00808 | -62.2% | -0.5020% | -12.8% |  |
| 2016-04-06 | VRX@2004-01-02 | VRX | -0.02638 | 18.9% | -0.4995% | -12.7% |  |
| 2014-09-17 | AUXL@2004-07-23 | AUXL | -0.01095 | 44.9% | -0.4914% | -12.5% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.05 | 0.17 | 0.23 |

## Trials

Trials in this window, every evaluation counted: **94,467**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
