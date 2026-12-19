# r2_an79_sr_confirmed_move__post

As main with conf counted on responses only: items published before the open of d (the news that may have caused the move) left out.

Family AN, catalogue idea AN79; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=20)** | **0.52** |
| Sharpe, gross, unsmoothed | 0.16 |
| Sharpe, gross, after momentum and reversal (h=20 / h0) | 0.31 / -0.20 |
| Sharpe, gross, returns clipped at ±30% (h=20 / h0) | 0.56 / 0.21 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 27% / 18% / 5% |
| rank IC (1 session ahead), mean | 0.0013 |
| IC information ratio, annualised | 0.76 |
| IC t-stat (Newey-West, 10 lags) | 2.42 |
| years with positive IC | 80% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0034 / 2.60 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.51 |
| best-net smoothing half-life (sessions) | 40 |
| Sharpe, gross, best-net half-life | 0.51 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.07 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.02 |
| Sharpe, net, traded one session later | 0.05 |
| Sharpe, net of the cost model ($100M) | -0.22 |
| annual return, net of 5 bps | 0.13% |
| daily turnover | 4.3% |
| cost-model cost a year | 1.08% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.68% / 0.24% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.82.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.52 | 0.54 |
| best-gross half-life | 20 | 60 |
| Sharpe, gross, unsmoothed | 0.16 | 0.04 |
| residual Sharpe after momentum and reversal | 0.31 | 0.40 |
| Sharpe, gross, returns clipped at ±30% | 0.56 | 0.59 |
| rank IC x 100 | 0.13 | 0.16 |
| IC t-stat | 2.42 | 2.51 |
| P&L t-stat, gross, unsmoothed | 0.51 | 0.14 |
| Sharpe, gross, best-net half-life | 0.51 | 0.54 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.07 | 0.23 |
| best-net half-life | 40 | 60 |
| style R² | 0.10 | 0.15 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=20) | 0.52 | **0.31** | 0.08 | 0.10 | 0.07 |
| unsmoothed (h0) | 0.16 | -0.20 | 0.15 | 0.27 | 0.16 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.14 | 0.07 | 0.06 | -0.08 | 0.01 | 0.09 | 0.17 | -0.18 | 0.15 | -0.04 | -0.09 | -0.03 | 0.02 | -0.01 | 0.16 | 0.10 | -0.36 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.94 | 0.16 | -2.91% | 3.15% | 25.0% |
| 2 | -0.68 | 0.09 | -1.98% | 1.98% | 15.7% |
| 5 | -0.46 | 0.20 | -1.17% | 1.44% | 11.4% |
| 10 | -0.20 | 0.38 | -0.45% | 1.05% | 8.3% |
| 20 | 0.02 | 0.52 | 0.04% | 0.74% | 5.9% |
| 40 | 0.07 | 0.51 | 0.13% | 0.54% | 4.3% |
| 60 | 0.04 | 0.44 | 0.07% | 0.47% | 3.7% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.13 | 0.14 | 0.15 | 0.12 | 0.12 | 0.07 | 0.09 | 0.08 | 0.12 | 0.11 | 0.10 | 0.13 | 0.11 | 0.14 | 0.13 | 0.11 | 0.10 | 0.06 | 0.08 | 0.10 |

## By year

Sharpe gross / net at the best-gross half-life (h=20), unsmoothed (h0) and at the best-net half-life (h=40).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.11 | 0.96 | 0.38 | 0.26 | -1.08 | 0.73 | 0.25 |
| 2013 | 0.09 | 1.35 | 0.63 | -0.54 | -2.02 | 1.48 | 0.85 |
| 2014 | 0.04 | 0.33 | -0.17 | -0.34 | -1.63 | 0.26 | -0.17 |
| 2015 | -0.20 | 0.56 | 0.08 | -0.68 | -1.90 | 0.57 | 0.17 |
| 2016 | 0.40 | -0.16 | -0.62 | 0.79 | -0.17 | -0.43 | -0.83 |
| 2017 | 0.12 | 0.57 | 0.03 | 0.64 | -0.72 | 0.66 | 0.20 |
| 2018 | 0.12 | 2.07 | 1.48 | -0.26 | -1.66 | 1.79 | 1.29 |
| 2019 | 0.19 | -0.86 | -1.39 | 0.19 | -1.10 | -0.93 | -1.39 |
| 2020 | -0.09 | 0.40 | 0.01 | -0.50 | -1.18 | 0.63 | 0.26 |
| 2021 | 0.57 | 0.59 | 0.17 | 1.91 | 0.91 | 0.79 | 0.43 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=20), gross Sharpe 0.52

- Top 1% of name-days: 27% of the gross P&L (18% of the absolute contributions); top 10 names: 5%.
- Returns clipped at ±30%: gross Sharpe 0.56 (return a year 1.09% against 1.03%).
- Against the market: long side 0.80% a year (Sharpe 0.44), short side 0.23% (Sharpe 0.14; positive = its names lagged the market); long share 78%. Raw: long 8.66%, short -7.64%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -6% | -0.06% | -0.07 | 0.14 |
| mid | 28% | 0.29% | 0.25 | 0.34 |
| high | 78% | 0.80% | 0.61 | 0.52 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| AVII@2004-01-02 | SRPT | -0.090% | -8.8% | 2323 |
| CWEI@2004-01-02 |  | -0.090% | -8.8% | 1194 |
| TSLA@2010-06-29 | TSLA | 0.069% | 6.7% | 2426 |
| SOLR@2008-07-24 |  | 0.065% | 6.3% | 438 |
| ICPT@2012-10-11 | ICPT | 0.059% | 5.8% | 2006 |
| EDMC@2009-10-02 | EDMC | -0.057% | -5.6% | 147 |
| JUNO@2014-12-19 |  | 0.053% | 5.2% | 541 |
| ESPR@2013-06-26 | ESPR | -0.052% | -5.0% | 1650 |
| MNTA@2004-06-22 |  | 0.046% | 4.5% | 2224 |
| VRX@2004-01-02 | BHC | 0.044% | 4.3% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2017-03-20 | ESPR@2013-06-26 | ESPR | -0.00552 | 74.1% | -0.4091% | -4.0% |  |
| 2014-10-06 | SOLR@2008-07-24 | GTAT | -0.00361 | -92.8% | 0.3352% | 3.3% | yes |
| 2020-08-19 | MNTA@2004-06-22 | MNTA | 0.00438 | 69.2% | 0.3029% | 3.0% |  |
| 2013-10-31 | ARIA@2004-01-02 | ARIA | -0.00614 | -44.4% | 0.2730% | 2.7% |  |
| 2021-06-30 | HAQ.U@2005-07-29 | ALT | 0.00682 | -38.1% | -0.2594% | -2.5% |  |
| 2017-12-07 | SAGE@2014-07-18 | SAGE | 0.00353 | 70.0% | 0.2470% | 2.4% |  |
| 2016-01-22 | GLNG@2004-01-02 | GLNG | 0.00445 | 50.7% | 0.2254% | 2.2% |  |
| 2014-10-16 | SOLR@2008-07-24 |  | -0.00393 | -55.0% | 0.2161% | 2.1% |  |
| 2016-04-15 | PTCT@2013-06-20 | PTCT | -0.00500 | 43.2% | -0.2159% | -2.1% |  |
| 2018-01-17 | JUNO@2014-12-19 | JUNO | 0.00403 | 51.9% | 0.2092% | 2.0% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.16

- Top 1% of name-days: -235% of the gross P&L (14% of the absolute contributions); top 10 names: -4%.
- Returns clipped at ±30%: gross Sharpe 0.21 (return a year 0.64% against 0.49%).
- Against the market: long side 0.84% a year (Sharpe 0.30), short side -0.33% (Sharpe -0.13; positive = its names lagged the market); long share 165%. Raw: long 8.69%, short -8.20%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -29% | -0.14% | -0.10 | 0.14 |
| mid | 1% | 0.01% | 0.00 | 0.34 |
| high | 127% | 0.62% | 0.30 | 0.51 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| AVII@2004-01-02 | SRPT | -0.223% | -45.8% | 669 |
| FTCH@2018-09-21 | FTCH | 0.119% | 24.5% | 84 |
| FD@2004-01-02 | M | -0.119% | -24.4% | 639 |
| CWEI@2004-01-02 | CWEI | -0.110% | -22.5% | 235 |
| SPLK@2012-04-19 | SPLK | -0.095% | -19.5% | 619 |
| SPWRA@2008-09-30 | SPWR | 0.092% | 19.0% | 940 |
| PTCT@2013-06-20 | PTCT | 0.081% | 16.7% | 418 |
| SEMG@2010-11-11 | SEMG | 0.079% | 16.2% | 185 |
| SOLR@2008-07-24 |  | 0.078% | 15.9% | 137 |
| RETA@2016-05-26 | RETA | 0.075% | 15.5% | 142 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2018-07-25 | NVRO@2014-11-06 | NVRO | -0.01685 | 35.7% | -0.6016% | -12.4% |  |
| 2021-06-30 | HAQ.U@2005-07-29 | ALT | 0.01581 | -38.1% | -0.6016% | -12.4% |  |
| 2016-04-06 | VRX@2004-01-02 | VRX | -0.02955 | 18.9% | -0.5595% | -11.5% |  |
| 2013-10-18 | ARIA@2004-01-02 | ARIA | -0.01334 | -40.7% | 0.5426% | 11.1% |  |
| 2020-07-09 | FTCH@2018-09-21 | FTCH | 0.03869 | 13.9% | 0.5389% | 11.1% |  |
| 2015-01-21 | FXCM@2010-12-02 | FXCM | -0.01157 | 45.6% | -0.5280% | -10.8% |  |
| 2012-10-22 | OSG@2004-01-02 | OSG | 0.00849 | -62.2% | -0.5278% | -10.8% |  |
| 2016-12-12 | OPHT@2013-09-25 | OPHT | 0.00609 | -86.4% | -0.5259% | -10.8% | yes |
| 2014-09-17 | AUXL@2004-07-23 | AUXL | -0.01105 | 44.9% | -0.4962% | -10.2% |  |
| 2019-08-01 | TCB@2004-01-02 | TCF | -0.00520 | 92.6% | -0.4816% | -9.9% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.00 | 0.21 | 0.18 |

## Trials

Trials in this window, every evaluation counted: **94,439**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
