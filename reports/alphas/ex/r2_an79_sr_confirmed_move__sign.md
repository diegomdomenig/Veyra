# r2_an79_sr_confirmed_move__sign

As main with equal weights: s confirmed, -s unconfirmed.

Family AN, catalogue idea AN79; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=20)** | **0.73** |
| Sharpe, gross, unsmoothed | 0.26 |
| Sharpe, gross, after momentum and reversal (h=20 / h0) | 0.53 / -0.12 |
| Sharpe, gross, returns clipped at ±30% (h=20 / h0) | 0.79 / 0.36 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 36% / 18% / 3% |
| rank IC (1 session ahead), mean | 0.0019 |
| IC information ratio, annualised | 1.09 |
| IC t-stat (Newey-West, 10 lags) | 3.52 |
| years with positive IC | 90% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0042 / 3.15 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.81 |
| best-net smoothing half-life (sessions) | 40 |
| Sharpe, gross, best-net half-life | 0.69 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.24 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.21 |
| Sharpe, net, traded one session later | 0.23 |
| Sharpe, net of the cost model ($100M) | -0.08 |
| annual return, net of 5 bps | 0.42% |
| daily turnover | 4.3% |
| cost-model cost a year | 1.11% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.72% / 0.50% |
| beta to the equal-weighted market | 0.02 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.81.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.73 | 0.61 |
| best-gross half-life | 20 | 60 |
| Sharpe, gross, unsmoothed | 0.26 | 0.13 |
| residual Sharpe after momentum and reversal | 0.53 | 0.48 |
| Sharpe, gross, returns clipped at ±30% | 0.79 | 0.66 |
| rank IC x 100 | 0.19 | 0.21 |
| IC t-stat | 3.52 | 3.14 |
| P&L t-stat, gross, unsmoothed | 0.81 | 0.41 |
| Sharpe, gross, best-net half-life | 0.69 | 0.61 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.24 | 0.31 |
| best-net half-life | 40 | 60 |
| style R² | 0.10 | 0.19 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=20) | 0.73 | **0.53** | 0.04 | 0.12 | 0.06 |
| unsmoothed (h0) | 0.26 | -0.12 | 0.12 | 0.31 | 0.18 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.19 | 0.12 | 0.04 | -0.06 | 0.01 | 0.11 | 0.07 | -0.19 | 0.12 | -0.09 | -0.02 | 0.03 | 0.09 | 0.03 | 0.12 | 0.10 | -0.22 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.86 | 0.26 | -2.62% | 3.15% | 25.0% |
| 2 | -0.50 | 0.29 | -1.42% | 1.98% | 15.7% |
| 5 | -0.23 | 0.45 | -0.57% | 1.44% | 11.4% |
| 10 | 0.02 | 0.61 | 0.03% | 1.05% | 8.3% |
| 20 | 0.21 | 0.73 | 0.41% | 0.74% | 5.9% |
| 40 | 0.24 | 0.69 | 0.42% | 0.55% | 4.3% |
| 60 | 0.20 | 0.62 | 0.33% | 0.47% | 3.8% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.19 | 0.22 | 0.21 | 0.17 | 0.17 | 0.12 | 0.13 | 0.11 | 0.14 | 0.17 | 0.15 | 0.17 | 0.16 | 0.18 | 0.15 | 0.10 | 0.11 | 0.08 | 0.09 | 0.12 |

## By year

Sharpe gross / net at the best-gross half-life (h=20), unsmoothed (h0) and at the best-net half-life (h=40).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.19 | 1.96 | 1.30 | 0.80 | -0.64 | 1.72 | 1.17 |
| 2013 | 0.13 | 1.33 | 0.56 | -0.39 | -2.02 | 1.24 | 0.59 |
| 2014 | 0.15 | 0.12 | -0.38 | -0.42 | -1.73 | 0.14 | -0.29 |
| 2015 | -0.22 | 0.47 | -0.03 | -0.81 | -2.04 | 0.49 | 0.07 |
| 2016 | 0.33 | 0.10 | -0.39 | 0.93 | -0.17 | -0.12 | -0.55 |
| 2017 | 0.07 | 0.38 | -0.18 | 0.70 | -0.71 | 0.46 | -0.02 |
| 2018 | 0.23 | 2.03 | 1.42 | 0.07 | -1.42 | 1.74 | 1.22 |
| 2019 | 0.32 | -0.20 | -0.74 | 0.18 | -1.10 | -0.37 | -0.83 |
| 2020 | 0.05 | 0.68 | 0.31 | -0.66 | -1.31 | 0.85 | 0.48 |
| 2021 | 0.68 | 1.17 | 0.71 | 2.61 | 1.56 | 1.22 | 0.83 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=20), gross Sharpe 0.73

- Top 1% of name-days: 36% of the gross P&L (18% of the absolute contributions); top 10 names: 3%.
- Returns clipped at ±30%: gross Sharpe 0.79 (return a year 1.50% against 1.41%).
- Against the market: long side 0.89% a year (Sharpe 0.51), short side 0.52% (Sharpe 0.35; positive = its names lagged the market); long share 63%. Raw: long 8.75%, short -7.34%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 9% | 0.12% | 0.14 | 0.16 |
| mid | 28% | 0.40% | 0.35 | 0.35 |
| high | 63% | 0.89% | 0.76 | 0.49 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| TSLA@2010-06-29 | TSLA | 0.071% | 5.1% | 2517 |
| SOLR@2008-07-24 |  | 0.057% | 4.0% | 438 |
| CWEI@2004-01-02 |  | -0.055% | -3.9% | 1194 |
| MNTA@2004-06-22 |  | 0.053% | 3.8% | 2224 |
| ICPT@2012-10-11 | ICPT | 0.053% | 3.7% | 2006 |
| EDMC@2009-10-02 | EDMC | -0.051% | -3.6% | 147 |
| AVII@2004-01-02 | SRPT | -0.046% | -3.3% | 2323 |
| JUNO@2014-12-19 |  | 0.046% | 3.3% | 541 |
| URBN@2004-01-02 | URBN | -0.046% | -3.3% | 2517 |
| BE@2018-07-25 | BE | -0.045% | -3.2% | 461 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2017-03-20 | ESPR@2013-06-26 | ESPR | -0.00478 | 74.1% | -0.3543% | -2.5% |  |
| 2020-08-19 | MNTA@2004-06-22 | MNTA | 0.00481 | 69.2% | 0.3328% | 2.4% |  |
| 2014-10-06 | SOLR@2008-07-24 | GTAT | -0.00288 | -92.8% | 0.2671% | 1.9% | yes |
| 2019-12-03 | BOLD@2016-07-20 | BOLD | -0.00216 | 106.0% | -0.2291% | -1.6% |  |
| 2020-08-06 | DNLI@2017-12-08 | DNLI | 0.00632 | 36.2% | 0.2288% | 1.6% |  |
| 2021-06-30 | HAQ.U@2005-07-29 | ALT | 0.00566 | -38.1% | -0.2154% | -1.5% |  |
| 2020-09-23 | WVE@2015-11-11 | WVE | -0.00580 | -36.7% | 0.2130% | 1.5% |  |
| 2016-01-22 | GLNG@2004-01-02 | GLNG | 0.00420 | 50.7% | 0.2129% | 1.5% |  |
| 2020-01-08 | CLVS@2011-11-16 | CLVS | 0.00752 | 27.2% | 0.2046% | 1.5% |  |
| 2018-02-14 | FOSL@2004-01-02 | FOSL | -0.00232 | 87.7% | -0.2033% | -1.4% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.26

- Top 1% of name-days: -101% of the gross P&L (13% of the absolute contributions); top 10 names: -49%.
- Returns clipped at ±30%: gross Sharpe 0.36 (return a year 1.05% against 0.79%).
- Against the market: long side 0.93% a year (Sharpe 0.35), short side -0.11% (Sharpe -0.04; positive = its names lagged the market); long share 113%. Raw: long 8.77%, short -7.99%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 5% | 0.04% | 0.03 | 0.15 |
| mid | -19% | -0.15% | -0.08 | 0.35 |
| high | 114% | 0.90% | 0.47 | 0.49 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| AVII@2004-01-02 | SRPT | -0.150% | -19.1% | 713 |
| SPWRA@2008-09-30 | SPWR | 0.088% | 11.2% | 982 |
| FD@2004-01-02 | M | -0.088% | -11.2% | 662 |
| MYOK@2015-10-29 | MYOK | -0.081% | -10.3% | 189 |
| ALLO@2018-10-11 | ALLO | -0.081% | -10.3% | 215 |
| BCEI@2011-12-15 | BCEI | 0.081% | 10.2% | 410 |
| MEOH@2004-01-02 | MEOH | -0.078% | -10.0% | 638 |
| HZNP@2011-07-28 | HZNP | 0.078% | 9.9% | 512 |
| PCRX@2011-02-03 | PCRX | -0.078% | -9.9% | 812 |
| MYGN@2004-01-02 | MYGN | -0.077% | -9.8% | 836 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00403 | 230.9% | -0.9311% | -11.8% |  |
| 2019-08-01 | TCB@2004-01-02 | TCF | -0.00661 | 92.6% | -0.6125% | -7.8% |  |
| 2016-05-02 | AVII@2004-01-02 | SRPT | -0.01994 | 26.3% | -0.5240% | -6.7% |  |
| 2016-12-12 | OPHT@2013-09-25 | OPHT | 0.00606 | -86.4% | -0.5231% | -6.6% | yes |
| 2012-10-22 | OSG@2004-01-02 | OSG | 0.00822 | -62.2% | -0.5110% | -6.5% |  |
| 2014-09-17 | AUXL@2004-07-23 | AUXL | -0.01084 | 44.9% | -0.4866% | -6.2% |  |
| 2020-01-14 | DNLI@2017-12-08 | DNLI | -0.01636 | 29.4% | -0.4801% | -6.1% |  |
| 2020-06-22 | SONO@2018-08-02 | SONO | -0.02684 | 17.8% | -0.4777% | -6.1% |  |
| 2020-07-15 | BE@2018-07-25 | BE | -0.01236 | 34.8% | -0.4305% | -5.5% |  |
| 2015-12-07 | GMCR@2004-01-02 | GMCR | 0.00598 | 71.9% | 0.4300% | 5.5% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.08 | 0.22 | 0.28 |

## Trials

Trials in this window, every evaluation counted: **94,397**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
