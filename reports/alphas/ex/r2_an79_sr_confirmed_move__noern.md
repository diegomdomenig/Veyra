# r2_an79_sr_confirmed_move__noern

As main on shocks without an earnings / guidance article known in d-1 .. d.

Family AN, catalogue idea AN79; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=20)** | **0.64** |
| Sharpe, gross, unsmoothed | 0.23 |
| Sharpe, gross, after momentum and reversal (h=20 / h0) | 0.47 / -0.08 |
| Sharpe, gross, returns clipped at ±30% (h=20 / h0) | 0.72 / 0.34 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 7% / 21% / 13% |
| rank IC (1 session ahead), mean | 0.0021 |
| IC information ratio, annualised | 1.18 |
| IC t-stat (Newey-West, 10 lags) | 3.76 |
| years with positive IC | 80% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0056 / 3.69 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.72 |
| best-net smoothing half-life (sessions) | 40 |
| Sharpe, gross, best-net half-life | 0.61 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.20 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.19 |
| Sharpe, net, traded one session later | 0.19 |
| Sharpe, net of the cost model ($100M) | -0.11 |
| annual return, net of 5 bps | 0.38% |
| daily turnover | 4.3% |
| cost-model cost a year | 1.14% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.53% / 0.63% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.81.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.64 | 0.52 |
| best-gross half-life | 20 | 40 |
| Sharpe, gross, unsmoothed | 0.23 | 0.08 |
| residual Sharpe after momentum and reversal | 0.47 | 0.35 |
| Sharpe, gross, returns clipped at ±30% | 0.72 | 0.58 |
| rank IC x 100 | 0.21 | 0.20 |
| IC t-stat | 3.76 | 2.99 |
| P&L t-stat, gross, unsmoothed | 0.72 | 0.26 |
| Sharpe, gross, best-net half-life | 0.61 | 0.52 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.20 | 0.24 |
| best-net half-life | 40 | 60 |
| style R² | 0.10 | 0.21 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=20) | 0.64 | **0.47** | 0.03 | 0.12 | 0.05 |
| unsmoothed (h0) | 0.23 | -0.08 | 0.12 | 0.33 | 0.12 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.15 | 0.10 | 0.03 | -0.06 | 0.01 | 0.11 | 0.04 | -0.18 | 0.11 | -0.08 | -0.01 | 0.02 | 0.11 | 0.02 | 0.13 | 0.10 | -0.23 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.68 | 0.23 | -2.61% | 3.23% | 25.6% |
| 2 | -0.41 | 0.24 | -1.43% | 2.02% | 16.0% |
| 5 | -0.17 | 0.40 | -0.50% | 1.47% | 11.7% |
| 10 | 0.04 | 0.55 | 0.11% | 1.07% | 8.5% |
| 20 | 0.19 | 0.64 | 0.43% | 0.75% | 5.9% |
| 40 | 0.20 | 0.61 | 0.38% | 0.54% | 4.3% |
| 60 | 0.14 | 0.54 | 0.26% | 0.46% | 3.7% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.21 | 0.19 | 0.19 | 0.16 | 0.16 | 0.14 | 0.17 | 0.17 | 0.20 | 0.21 | 0.18 | 0.20 | 0.20 | 0.17 | 0.15 | 0.14 | 0.12 | 0.13 | 0.14 | 0.15 |

## By year

Sharpe gross / net at the best-gross half-life (h=20), unsmoothed (h0) and at the best-net half-life (h=40).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.23 | 1.22 | 0.63 | 1.68 | 0.54 | 1.25 | 0.74 |
| 2013 | 0.18 | 1.45 | 0.78 | 0.02 | -1.31 | 1.38 | 0.78 |
| 2014 | 0.20 | 0.95 | 0.53 | 0.41 | -0.65 | 0.94 | 0.56 |
| 2015 | -0.02 | 0.68 | 0.23 | -0.30 | -1.30 | 0.53 | 0.15 |
| 2016 | 0.39 | -0.25 | -0.64 | 0.90 | 0.11 | -0.37 | -0.71 |
| 2017 | 0.19 | 0.49 | 0.01 | 0.18 | -0.94 | 0.51 | 0.08 |
| 2018 | 0.22 | 1.98 | 1.46 | -0.48 | -1.65 | 1.60 | 1.14 |
| 2019 | 0.33 | -0.82 | -1.26 | 0.08 | -0.86 | -1.31 | -1.72 |
| 2020 | -0.05 | 0.45 | 0.10 | -1.22 | -1.80 | 0.91 | 0.55 |
| 2021 | 0.43 | 1.16 | 0.71 | 1.84 | 0.99 | 1.20 | 0.79 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=20), gross Sharpe 0.64

- Top 1% of name-days: 7% of the gross P&L (21% of the absolute contributions); top 10 names: 13%.
- Returns clipped at ±30%: gross Sharpe 0.72 (return a year 1.53% against 1.42%).
- Against the market: long side 0.77% a year (Sharpe 0.39), short side 0.65% (Sharpe 0.35; positive = its names lagged the market); long share 54%. Raw: long 8.63%, short -7.21%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 6% | 0.08% | 0.08 | 0.15 |
| mid | 8% | 0.11% | 0.08 | 0.35 |
| high | 86% | 1.23% | 0.90 | 0.50 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| SOLR@2008-07-24 |  | 0.127% | 8.9% | 438 |
| AVII@2004-01-02 | SRPT | -0.104% | -7.3% | 2192 |
| TSLA@2010-06-29 | TSLA | 0.091% | 6.4% | 2504 |
| SAGE@2014-07-18 | SAGE | 0.073% | 5.1% | 1039 |
| ENDP@2004-01-02 | ENDP | -0.070% | -4.9% | 1888 |
| GME@2004-01-02 | GME | 0.068% | 4.8% | 2175 |
| URBN@2004-01-02 | URBN | -0.066% | -4.6% | 2517 |
| JUNO@2014-12-19 |  | 0.064% | 4.5% | 541 |
| ICPT@2012-10-11 | ICPT | 0.062% | 4.4% | 2006 |
| ESPR@2013-06-26 | ESPR | -0.062% | -4.3% | 1650 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-10-06 | SOLR@2008-07-24 | GTAT | -0.00677 | -92.8% | 0.6280% | 4.4% | yes |
| 2017-03-20 | ESPR@2013-06-26 | ESPR | -0.00844 | 74.1% | -0.6259% | -4.4% |  |
| 2017-12-07 | SAGE@2014-07-18 | SAGE | 0.00659 | 70.0% | 0.4616% | 3.2% |  |
| 2020-08-19 | MNTA@2004-06-22 | MNTA | 0.00640 | 69.2% | 0.4426% | 3.1% |  |
| 2014-10-16 | SOLR@2008-07-24 |  | -0.00734 | -55.0% | 0.4035% | 2.8% |  |
| 2019-12-03 | BOLD@2016-07-20 | BOLD | -0.00379 | 106.0% | -0.4013% | -2.8% |  |
| 2021-06-30 | HAQ.U@2005-07-29 | ALT | 0.01009 | -38.1% | -0.3838% | -2.7% |  |
| 2015-06-16 | AERI@2013-10-25 | AERI | -0.00753 | 50.0% | -0.3767% | -2.6% |  |
| 2014-10-07 | SOLR@2008-07-24 | GTAT | -0.00694 | 51.2% | -0.3556% | -2.5% |  |
| 2014-10-13 | SOLR@2008-07-24 | GTAT | -0.00685 | -51.9% | 0.3554% | 2.5% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.23

- Top 1% of name-days: -142% of the gross P&L (15% of the absolute contributions); top 10 names: -71%.
- Returns clipped at ±30%: gross Sharpe 0.34 (return a year 1.27% against 0.87%).
- Against the market: long side 0.61% a year (Sharpe 0.19), short side 0.30% (Sharpe 0.09; positive = its names lagged the market); long share 67%. Raw: long 8.45%, short -7.58%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -12% | -0.10% | -0.05 | 0.16 |
| mid | -32% | -0.28% | -0.11 | 0.35 |
| high | 144% | 1.25% | 0.51 | 0.49 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| AVII@2004-01-02 | SRPT | -0.234% | -26.9% | 572 |
| MYOK@2015-10-29 | MYOK | -0.158% | -18.1% | 168 |
| SOLR@2008-07-24 |  | 0.153% | 17.5% | 143 |
| ALLO@2018-10-11 | ALLO | -0.153% | -17.5% | 187 |
| TSLA@2010-06-29 | TSLA | 0.141% | 16.2% | 246 |
| MYGN@2004-01-02 | MYGN | -0.139% | -15.9% | 442 |
| ALXN@2004-01-02 | ALXN | -0.117% | -13.4% | 677 |
| CTMX@2015-10-08 | CTMX | 0.114% | 13.1% | 253 |
| URBN@2004-01-02 | URBN | -0.113% | -13.0% | 404 |
| MGNX@2013-10-10 | MGNX | -0.110% | -12.7% | 338 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2016-05-02 | AVII@2004-01-02 | SRPT | -0.05748 | 26.3% | -1.5109% | -17.4% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00646 | 230.9% | -1.4909% | -17.1% |  |
| 2014-10-06 | SOLR@2008-07-24 | GTAT | -0.01070 | -92.8% | 0.9923% | 11.4% | yes |
| 2020-05-18 | NVAX@2004-01-02 | NVAX | 0.02594 | 30.6% | 0.7927% | 9.1% |  |
| 2012-10-22 | OSG@2004-01-02 | OSG | 0.01266 | -62.2% | -0.7869% | -9.0% |  |
| 2019-01-24 | PCG@2004-01-02 | PCG | -0.01025 | 74.6% | -0.7645% | -8.8% |  |
| 2014-09-17 | AUXL@2004-07-23 | AUXL | -0.01497 | 44.9% | -0.6718% | -7.7% |  |
| 2021-06-30 | HAQ.U@2005-07-29 | ALT | 0.01682 | -38.1% | -0.6400% | -7.4% |  |
| 2020-05-14 | CTMX@2015-10-08 | CTMX | -0.01700 | -36.1% | 0.6134% | 7.1% |  |
| 2014-01-07 | NBIX@2004-01-02 | NBIX | -0.00672 | 89.7% | -0.6029% | -6.9% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.17 | 0.31 | 0.21 |

## Trials

Trials in this window, every evaluation counted: **94,481**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
