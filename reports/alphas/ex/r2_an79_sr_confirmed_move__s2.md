# r2_an79_sr_confirmed_move__s2

As main started one session earlier, DECAY(x, d+2, 21): items known by 15:30 of d+2 are usable at the close of d+2.

Family AN, catalogue idea AN79; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=40)** | **0.56** |
| Sharpe, gross, unsmoothed | 0.56 |
| Sharpe, gross, after momentum and reversal (h=40 / h0) | 0.33 / 0.22 |
| Sharpe, gross, returns clipped at ±30% (h=40 / h0) | 0.61 / 0.60 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -51% / 17% / -8% |
| rank IC (1 session ahead), mean | 0.0017 |
| IC information ratio, annualised | 0.93 |
| IC t-stat (Newey-West, 10 lags) | 3.03 |
| years with positive IC | 90% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0045 / 3.42 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.85 |
| best-net smoothing half-life (sessions) | 40 |
| Sharpe, gross, best-net half-life | 0.56 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.15 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.15 |
| Sharpe, net, traded one session later | 0.14 |
| Sharpe, net of the cost model ($100M) | -0.13 |
| annual return, net of 5 bps | 0.30% |
| daily turnover | 4.3% |
| cost-model cost a year | 1.09% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.98% / 0.10% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.84.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.56 | 0.59 |
| best-gross half-life | 40 | 60 |
| Sharpe, gross, unsmoothed | 0.56 | 0.40 |
| residual Sharpe after momentum and reversal | 0.33 | 0.45 |
| Sharpe, gross, returns clipped at ±30% | 0.61 | 0.65 |
| rank IC x 100 | 0.17 | 0.21 |
| IC t-stat | 3.03 | 3.22 |
| P&L t-stat, gross, unsmoothed | 1.85 | 1.33 |
| Sharpe, gross, best-net half-life | 0.56 | 0.59 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.15 | 0.29 |
| best-net half-life | 40 | 60 |
| style R² | 0.18 | 0.20 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=40) | 0.56 | **0.33** | 0.15 | 0.08 | 0.14 |
| unsmoothed (h0) | 0.56 | 0.22 | 0.18 | 0.28 | 0.18 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.14 | 0.06 | 0.11 | -0.05 | 0.01 | 0.06 | 0.34 | -0.18 | 0.21 | 0.00 | -0.16 | -0.10 | -0.04 | -0.07 | 0.20 | 0.18 | -0.29 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.52 | 0.56 | -1.62% | 3.12% | 24.7% |
| 2 | -0.51 | 0.26 | -1.48% | 1.97% | 15.7% |
| 5 | -0.36 | 0.29 | -0.93% | 1.43% | 11.4% |
| 10 | -0.14 | 0.43 | -0.32% | 1.04% | 8.3% |
| 20 | 0.08 | 0.56 | 0.17% | 0.73% | 5.8% |
| 40 | 0.15 | 0.56 | 0.30% | 0.54% | 4.3% |
| 60 | 0.13 | 0.51 | 0.25% | 0.47% | 3.7% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.17 | 0.14 | 0.13 | 0.15 | 0.13 | 0.11 | 0.10 | 0.10 | 0.09 | 0.11 | 0.13 | 0.13 | 0.16 | 0.12 | 0.16 | 0.16 | 0.13 | 0.10 | 0.08 | 0.09 |

## By year

Sharpe gross / net at the best-gross half-life (h=40), unsmoothed (h0) and at the best-net half-life (h=40).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.15 | 0.94 | 0.52 | 0.30 | -0.91 | 0.94 | 0.52 |
| 2013 | 0.07 | 1.59 | 0.99 | 0.16 | -1.36 | 1.59 | 0.99 |
| 2014 | 0.13 | 0.43 | -0.00 | -0.54 | -1.85 | 0.43 | -0.00 |
| 2015 | -0.12 | 0.49 | 0.05 | 0.33 | -0.88 | 0.49 | 0.05 |
| 2016 | 0.21 | -0.21 | -0.63 | 1.47 | 0.45 | -0.21 | -0.63 |
| 2017 | 0.08 | 0.49 | 0.01 | 0.57 | -0.74 | 0.49 | 0.01 |
| 2018 | 0.05 | 1.97 | 1.50 | -0.46 | -1.75 | 1.97 | 1.50 |
| 2019 | 0.33 | -1.07 | -1.48 | 0.76 | -0.46 | -1.07 | -1.48 |
| 2020 | 0.11 | 0.54 | 0.17 | 0.41 | -0.27 | 0.54 | 0.17 |
| 2021 | 0.65 | 0.95 | 0.65 | 2.14 | 1.16 | 0.95 | 0.65 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=40), gross Sharpe 0.56

- Top 1% of name-days: -51% of the gross P&L (17% of the absolute contributions); top 10 names: -8%.
- Returns clipped at ±30%: gross Sharpe 0.61 (return a year 1.15% against 1.08%).
- Against the market: long side 0.98% a year (Sharpe 0.54), short side 0.10% (Sharpe 0.07; positive = its names lagged the market); long share 91%. Raw: long 8.85%, short -7.76%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 3% | 0.04% | 0.05 | 0.15 |
| mid | 31% | 0.33% | 0.31 | 0.33 |
| high | 66% | 0.71% | 0.53 | 0.52 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| AVII@2004-01-02 | SRPT | -0.093% | -8.6% | 2324 |
| TSLA@2010-06-29 | TSLA | 0.093% | 8.6% | 2517 |
| SOLR@2008-07-24 |  | 0.083% | 7.7% | 439 |
| CWEI@2004-01-02 |  | -0.063% | -5.8% | 1195 |
| BE@2018-07-25 | BE | -0.053% | -4.9% | 537 |
| ESPR@2013-06-26 | ESPR | -0.048% | -4.5% | 1651 |
| ICPT@2012-10-11 | ICPT | 0.048% | 4.4% | 2007 |
| URBN@2004-01-02 | URBN | -0.047% | -4.4% | 2517 |
| SFIX@2017-11-17 | SFIX | -0.047% | -4.4% | 768 |
| FB@2012-05-18 | FB | 0.046% | 4.3% | 2123 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-10-06 | SOLR@2008-07-24 | GTAT | -0.00404 | -92.8% | 0.3750% | 3.5% | yes |
| 2017-03-20 | ESPR@2013-06-26 | ESPR | -0.00456 | 74.1% | -0.3383% | -3.1% |  |
| 2014-10-16 | SOLR@2008-07-24 |  | -0.00444 | -55.0% | 0.2441% | 2.3% |  |
| 2013-10-31 | ARIA@2004-01-02 | ARIA | -0.00480 | -44.4% | 0.2134% | 2.0% |  |
| 2014-10-13 | SOLR@2008-07-24 | GTAT | -0.00410 | -51.9% | 0.2128% | 2.0% |  |
| 2014-10-07 | SOLR@2008-07-24 | GTAT | -0.00411 | 51.2% | -0.2106% | -1.9% |  |
| 2015-06-16 | AERI@2013-10-25 | AERI | -0.00409 | 50.0% | -0.2049% | -1.9% |  |
| 2020-08-19 | MNTA@2004-06-22 | MNTA | 0.00293 | 69.2% | 0.2027% | 1.9% |  |
| 2019-01-24 | PCG@2004-01-02 | PCG | -0.00269 | 74.6% | -0.2007% | -1.9% |  |
| 2018-02-14 | FOSL@2004-01-02 | FOSL | -0.00212 | 87.7% | -0.1857% | -1.7% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.56

- Top 1% of name-days: -31% of the gross P&L (14% of the absolute contributions); top 10 names: 7%.
- Returns clipped at ±30%: gross Sharpe 0.60 (return a year 1.82% against 1.75%).
- Against the market: long side 0.92% a year (Sharpe 0.32), short side 0.84% (Sharpe 0.32; positive = its names lagged the market); long share 52%. Raw: long 8.78%, short -7.03%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 19% | 0.33% | 0.23 | 0.14 |
| mid | 38% | 0.66% | 0.35 | 0.33 |
| high | 44% | 0.76% | 0.36 | 0.52 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| AVII@2004-01-02 | SRPT | -0.169% | -9.7% | 713 |
| SPLK@2012-04-19 | SPLK | -0.116% | -6.6% | 640 |
| SOLR@2008-07-24 |  | 0.102% | 5.8% | 162 |
| FTCH@2018-09-21 | FTCH | 0.100% | 5.8% | 126 |
| TSLA@2010-06-29 | TSLA | 0.100% | 5.7% | 425 |
| HZNP@2011-07-28 | HZNP | 0.094% | 5.4% | 512 |
| BCEI@2011-12-15 | BCEI | 0.093% | 5.3% | 412 |
| FTNT@2009-11-18 | FTNT | 0.092% | 5.3% | 858 |
| FD@2004-01-02 | M | -0.091% | -5.2% | 663 |
| ALLO@2018-10-11 | ALLO | -0.087% | -5.0% | 215 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2015-01-20 | FXCM@2010-12-02 | FXCM | -0.01172 | -87.3% | 1.0236% | 5.9% | yes |
| 2014-10-06 | SOLR@2008-07-24 | GTAT | -0.00704 | -92.8% | 0.6533% | 3.7% | yes |
| 2015-01-21 | FXCM@2010-12-02 | FXCM | -0.01292 | 45.6% | -0.5896% | -3.4% |  |
| 2016-03-15 | VRX@2004-01-02 | VRX | -0.01075 | -51.5% | 0.5535% | 3.2% |  |
| 2012-10-22 | OSG@2004-01-02 | OSG | 0.00864 | -62.2% | -0.5368% | -3.1% |  |
| 2016-05-02 | AVII@2004-01-02 | SRPT | -0.02029 | 26.3% | -0.5335% | -3.1% |  |
| 2013-10-18 | ARIA@2004-01-02 | ARIA | -0.01241 | -40.7% | 0.5047% | 2.9% |  |
| 2016-04-06 | VRX@2004-01-02 | VRX | -0.02571 | 18.9% | -0.4868% | -2.8% |  |
| 2021-06-30 | HAQ.U@2005-07-29 | ALT | 0.01278 | -38.1% | -0.4864% | -2.8% |  |
| 2016-12-12 | OPHT@2013-09-25 | OPHT | 0.00560 | -86.4% | -0.4833% | -2.8% | yes |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.04 | 0.17 | 0.28 |

## Trials

Trials in this window, every evaluation counted: **94,537**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
