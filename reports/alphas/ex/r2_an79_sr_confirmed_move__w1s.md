# r2_an79_sr_confirmed_move__w1s

As main with the response window d .. d+1 and the start at d+1: DECAY(x, d+1, 21) (items known by 15:30 of d+1).

Family AN, catalogue idea AN79; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=20)** | **0.75** |
| Sharpe, gross, unsmoothed | 0.55 |
| Sharpe, gross, after momentum and reversal (h=20 / h0) | 0.48 / 0.12 |
| Sharpe, gross, returns clipped at ±30% (h=20 / h0) | 0.78 / 0.54 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 15% / 18% / -5% |
| rank IC (1 session ahead), mean | 0.0017 |
| IC information ratio, annualised | 0.88 |
| IC t-stat (Newey-West, 10 lags) | 2.75 |
| years with positive IC | 70% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0039 / 2.80 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.68 |
| best-net smoothing half-life (sessions) | 40 |
| Sharpe, gross, best-net half-life | 0.71 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.30 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.27 |
| Sharpe, net, traded one session later | 0.27 |
| Sharpe, net of the cost model ($100M) | 0.01 |
| annual return, net of 5 bps | 0.57% |
| daily turnover | 4.3% |
| cost-model cost a year | 1.10% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.07% / 0.28% |
| beta to the equal-weighted market | 0.02 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.84.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.75 | 0.68 |
| best-gross half-life | 20 | 60 |
| Sharpe, gross, unsmoothed | 0.55 | 0.34 |
| residual Sharpe after momentum and reversal | 0.48 | 0.52 |
| Sharpe, gross, returns clipped at ±30% | 0.78 | 0.73 |
| rank IC x 100 | 0.17 | 0.20 |
| IC t-stat | 2.75 | 2.82 |
| P&L t-stat, gross, unsmoothed | 1.68 | 1.12 |
| Sharpe, gross, best-net half-life | 0.71 | 0.68 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.30 | 0.40 |
| best-net half-life | 40 | 60 |
| style R² | 0.17 | 0.20 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=20) | 0.75 | **0.48** | 0.12 | 0.14 | 0.14 |
| unsmoothed (h0) | 0.55 | 0.12 | 0.18 | 0.42 | 0.27 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.18 | 0.10 | 0.10 | -0.05 | 0.00 | 0.09 | 0.27 | -0.22 | 0.20 | -0.02 | -0.14 | -0.06 | -0.01 | -0.03 | 0.19 | 0.17 | -0.21 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.44 | 0.55 | -1.49% | 3.11% | 24.7% |
| 2 | -0.21 | 0.54 | -0.62% | 1.97% | 15.6% |
| 5 | -0.09 | 0.55 | -0.23% | 1.43% | 11.4% |
| 10 | 0.10 | 0.66 | 0.22% | 1.04% | 8.3% |
| 20 | 0.27 | 0.75 | 0.56% | 0.74% | 5.8% |
| 40 | 0.30 | 0.71 | 0.57% | 0.54% | 4.3% |
| 60 | 0.24 | 0.62 | 0.44% | 0.47% | 3.7% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.17 | 0.20 | 0.17 | 0.15 | 0.18 | 0.14 | 0.14 | 0.13 | 0.15 | 0.13 | 0.15 | 0.15 | 0.14 | 0.16 | 0.15 | 0.20 | 0.18 | 0.14 | 0.11 | 0.11 |

## By year

Sharpe gross / net at the best-gross half-life (h=20), unsmoothed (h0) and at the best-net half-life (h=40).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.13 | 0.91 | 0.36 | -0.57 | -1.77 | 0.73 | 0.30 |
| 2013 | -0.01 | 1.65 | 0.93 | -0.39 | -1.92 | 1.63 | 1.03 |
| 2014 | 0.05 | 0.30 | -0.17 | -0.97 | -2.24 | 0.25 | -0.16 |
| 2015 | -0.17 | 0.26 | -0.24 | 0.04 | -1.09 | 0.19 | -0.23 |
| 2016 | 0.36 | 0.61 | 0.14 | 1.77 | 0.77 | 0.28 | -0.13 |
| 2017 | -0.01 | 0.13 | -0.42 | 0.77 | -0.51 | 0.31 | -0.17 |
| 2018 | 0.26 | 2.38 | 1.80 | 0.03 | -1.33 | 2.14 | 1.65 |
| 2019 | 0.18 | -0.56 | -1.06 | 0.05 | -1.11 | -0.77 | -1.19 |
| 2020 | 0.21 | 1.01 | 0.65 | 0.71 | 0.17 | 1.22 | 0.86 |
| 2021 | 0.66 | 1.18 | 0.79 | 3.03 | 2.08 | 1.27 | 0.96 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=20), gross Sharpe 0.75

- Top 1% of name-days: 15% of the gross P&L (18% of the absolute contributions); top 10 names: -5%.
- Returns clipped at ±30%: gross Sharpe 0.78 (return a year 1.57% against 1.55%).
- Against the market: long side 1.21% a year (Sharpe 0.61), short side 0.35% (Sharpe 0.22; positive = its names lagged the market); long share 78%. Raw: long 9.07%, short -7.52%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 12% | 0.19% | 0.24 | 0.14 |
| mid | 27% | 0.41% | 0.37 | 0.33 |
| high | 61% | 0.95% | 0.68 | 0.53 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| AVII@2004-01-02 | SRPT | -0.098% | -6.3% | 2325 |
| SOLR@2008-07-24 |  | 0.097% | 6.3% | 440 |
| TSLA@2010-06-29 | TSLA | 0.080% | 5.1% | 2517 |
| CWEI@2004-01-02 |  | -0.060% | -3.9% | 1196 |
| JUNO@2014-12-19 |  | 0.058% | 3.8% | 543 |
| FB@2012-05-18 | FB | 0.058% | 3.7% | 2124 |
| URBN@2004-01-02 | URBN | -0.057% | -3.7% | 2517 |
| ESPR@2013-06-26 | ESPR | -0.053% | -3.4% | 1652 |
| BE@2018-07-25 | BE | -0.048% | -3.1% | 465 |
| EDMC@2009-10-02 | EDMC | -0.048% | -3.1% | 147 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-10-06 | SOLR@2008-07-24 | GTAT | -0.00552 | -92.8% | 0.5124% | 3.3% | yes |
| 2017-03-20 | ESPR@2013-06-26 | ESPR | -0.00497 | 74.1% | -0.3687% | -2.4% |  |
| 2014-10-16 | SOLR@2008-07-24 |  | -0.00543 | -55.0% | 0.2986% | 1.9% |  |
| 2020-08-19 | MNTA@2004-06-22 | MNTA | 0.00408 | 69.2% | 0.2823% | 1.8% |  |
| 2014-10-13 | SOLR@2008-07-24 | GTAT | -0.00543 | -51.9% | 0.2816% | 1.8% |  |
| 2014-10-07 | SOLR@2008-07-24 | GTAT | -0.00547 | 51.2% | -0.2803% | -1.8% |  |
| 2013-10-31 | ARIA@2004-01-02 | ARIA | -0.00609 | -44.4% | 0.2707% | 1.7% |  |
| 2021-06-30 | HAQ.U@2005-07-29 | ALT | 0.00650 | -38.1% | -0.2475% | -1.6% |  |
| 2015-12-07 | GMCR@2004-01-02 | GMCR | 0.00301 | 71.9% | 0.2166% | 1.4% |  |
| 2016-04-15 | PTCT@2013-06-20 | PTCT | -0.00483 | 43.2% | -0.2086% | -1.3% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.55

- Top 1% of name-days: -19% of the gross P&L (14% of the absolute contributions); top 10 names: 18%.
- Returns clipped at ±30%: gross Sharpe 0.54 (return a year 1.77% against 1.87%).
- Against the market: long side 1.05% a year (Sharpe 0.35), short side 0.83% (Sharpe 0.32; positive = its names lagged the market); long share 56%. Raw: long 8.91%, short -7.04%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 17% | 0.32% | 0.23 | 0.14 |
| mid | 40% | 0.74% | 0.39 | 0.33 |
| high | 43% | 0.81% | 0.36 | 0.52 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| AVII@2004-01-02 | SRPT | -0.149% | -8.0% | 755 |
| W@2014-10-02 | W | 0.103% | 5.5% | 485 |
| SPWRA@2008-09-30 | SPWR | 0.099% | 5.3% | 1005 |
| FTCH@2018-09-21 | FTCH | 0.096% | 5.1% | 131 |
| CCXI@2012-02-08 | CCXI | 0.094% | 5.1% | 159 |
| SOLR@2008-07-24 |  | 0.089% | 4.8% | 164 |
| FTNT@2009-11-18 | FTNT | 0.087% | 4.7% | 866 |
| GMCR@2004-01-02 | GMCR | 0.084% | 4.5% | 292 |
| MNK@2013-07-01 | MNK | -0.084% | -4.5% | 206 |
| PCRX@2011-02-03 | PCRX | -0.083% | -4.4% | 814 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2015-01-20 | FXCM@2010-12-02 | FXCM | -0.01101 | -87.3% | 0.9612% | 5.1% | yes |
| 2015-12-07 | GMCR@2004-01-02 | GMCR | 0.00888 | 71.9% | 0.6391% | 3.4% |  |
| 2016-04-28 | AVII@2004-01-02 | SRPT | -0.03088 | 19.5% | -0.6015% | -3.2% |  |
| 2016-05-02 | AVII@2004-01-02 | SRPT | -0.02152 | 26.3% | -0.5657% | -3.0% |  |
| 2012-02-23 | VVUS@2004-01-02 | VVUS | 0.00705 | 77.5% | 0.5467% | 2.9% |  |
| 2012-10-22 | OSG@2004-01-02 | OSG | 0.00784 | -62.2% | -0.4875% | -2.6% |  |
| 2019-01-24 | PCG@2004-01-02 | PCG | -0.00647 | 74.6% | -0.4827% | -2.6% |  |
| 2013-10-18 | ARIA@2004-01-02 | ARIA | -0.01177 | -40.7% | 0.4785% | 2.6% |  |
| 2016-12-12 | OPHT@2013-09-25 | OPHT | 0.00552 | -86.4% | -0.4771% | -2.6% | yes |
| 2015-01-21 | FXCM@2010-12-02 | FXCM | -0.01024 | 45.6% | -0.4671% | -2.5% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.11 | 0.16 | 0.24 |

## Trials

Trials in this window, every evaluation counted: **94,733**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
