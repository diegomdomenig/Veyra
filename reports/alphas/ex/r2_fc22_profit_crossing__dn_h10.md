# r2_fc22_profit_crossing__dn_h10

Down-crossings only: Up-event at the release (t_R) of a quarter with net_income_q > 0 after at least four consecutive losses (each as first reported and public by then), down-event at net_income_q < 0 after at least four profits; score +-min(|net_income_q| / assets[1] / 0.01, 1); held 10 sessions; up-events and other universe names 0; no position on sessions with fewer than 30 live events.

Family FU-C, catalogue idea FC22; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=10)** | **0.98** |
| Sharpe, gross, unsmoothed | 0.60 |
| Sharpe, gross, after momentum and reversal (h=10 / h0) | 1.01 / 0.58 |
| Sharpe, gross, returns clipped at ±30% (h=10 / h0) | 0.96 / 0.60 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 193% / 36% / 54% |
| rank IC (1 session ahead), mean | -0.0002 |
| IC information ratio, annualised | -0.04 |
| IC t-stat (Newey-West, 10 lags) | -0.03 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 98% |
| event IC (scored names only), mean / t-stat | -0.0184 / -1.31 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.87 |
| best-net smoothing half-life (sessions) | 10 |
| Sharpe, gross, best-net half-life | 0.98 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.70 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.70 |
| Sharpe, net, traded one session later | 0.60 |
| Sharpe, net of the cost model ($100M) | -0.28 |
| annual return, net of 5 bps | 1.03% |
| daily turnover | 2.8% |
| cost-model cost a year | 1.82% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -0.13% / 1.57% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 7% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.95.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.98 | 1.00 |
| best-gross half-life | 10 | 10 |
| Sharpe, gross, unsmoothed | 0.60 | 0.58 |
| residual Sharpe after momentum and reversal | 1.01 | 1.13 |
| Sharpe, gross, returns clipped at ±30% | 0.96 | 1.00 |
| rank IC x 100 | -0.02 | 0.75 |
| IC t-stat | -0.03 | 1.50 |
| P&L t-stat, gross, unsmoothed | 1.87 | 1.87 |
| Sharpe, gross, best-net half-life | 0.98 | 1.00 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.70 | 0.76 |
| best-net half-life | 10 | 10 |
| style R² | 0.09 | 0.14 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=10) | 0.98 | **1.01** | 0.07 | -0.04 | 0.05 |
| unsmoothed (h0) | 0.60 | 0.58 | 0.02 | -0.01 | 0.02 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.07 | -0.07 | 0.08 | 0.02 | -0.00 | 0.02 | 0.19 | 0.15 | 0.12 | 0.01 | -0.14 | -0.13 | -0.20 | -0.10 | 0.10 | 0.09 | 0.89 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.03 | 0.60 | 0.03% | 0.44% | 3.5% |
| 2 | 0.49 | 0.86 | 0.50% | 0.35% | 2.8% |
| 5 | 0.55 | 0.84 | 0.70% | 0.34% | 2.7% |
| 10 | 0.70 | 0.98 | 1.03% | 0.36% | 2.8% |
| 20 | 0.46 | 0.72 | 0.85% | 0.38% | 3.0% |
| 40 | -0.24 | -0.01 | -0.51% | 0.33% | 2.6% |
| 60 | -0.28 | -0.04 | -0.61% | 0.35% | 2.7% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.02 | -0.69 | -0.95 | -0.60 | -0.15 | -0.41 | -0.42 | 0.39 | 0.29 | 0.52 | 1.17 | 1.40 | 1.17 | 0.39 | 0.54 | 0.29 | 0.33 | 0.09 | 0.15 | 0.20 |

## By year

Sharpe gross / net at the best-gross half-life (h=10), unsmoothed (h0) and at the best-net half-life (h=10).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.88 | 2.63 | 2.27 | 1.55 | 0.94 | 2.63 | 2.27 |
| 2013 | -0.11 | 1.75 | 1.27 | 1.24 | 0.51 | 1.75 | 1.27 |
| 2014 | 1.00 | 0.30 | -0.02 | 1.00 | -0.16 | 0.30 | -0.02 |
| 2015 | 0.89 | 1.91 | 1.45 | -0.34 | -1.12 | 1.91 | 1.45 |
| 2016 | -2.58 | 0.13 | -0.22 | -0.75 | -1.18 | 0.13 | -0.22 |
| 2017 | 5.16 | 1.05 | 0.73 | 0.45 | -0.59 | 1.05 | 0.73 |
| 2018 | 1.08 | 1.01 | 0.39 | 0.54 | -0.15 | 1.01 | 0.39 |
| 2019 | 0.79 | 2.77 | 2.46 | 2.00 | 1.36 | 2.77 | 2.46 |
| 2020 | -1.49 | 0.71 | 0.47 | 1.36 | 0.75 | 0.71 | 0.47 |
| 2021 | -4.10 | -1.21 | -1.33 | -1.49 | -1.62 | -1.21 | -1.33 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=10), gross Sharpe 0.98

- Top 1% of name-days: 193% of the gross P&L (36% of the absolute contributions); top 10 names: 54%.
- Returns clipped at ±30%: gross Sharpe 0.96 (return a year 1.37% against 1.45%).
- Against the market: long side -0.13% a year (Sharpe -0.12), short side 1.57% (Sharpe 0.80; positive = its names lagged the market); long share -9%. Raw: long -1.09%, short 2.54%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 34% | 0.50% | 0.53 | 0.09 |
| mid | 24% | 0.35% | 0.41 | 0.08 |
| high | 42% | 0.60% | 0.82 | 0.08 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| CCw@2015-06-19 | CC | 0.097% | 6.7% | 283 |
| FANG@2012-10-12 | FANG | 0.097% | 6.7% | 482 |
| MRC@2012-04-12 | MRC | 0.087% | 6.0% | 440 |
| LPX@2004-01-02 | LPX | 0.082% | 5.7% | 641 |
| NMRK@2017-12-15 | NMRK | 0.076% | 5.3% | 89 |
| LBRT@2018-01-12 | LBRT | 0.075% | 5.2% | 90 |
| DLPH@2017-12-05 | DLPH | 0.075% | 5.2% | 163 |
| RNT@2004-01-02 | PRG | 0.064% | 4.4% | 641 |
| DNOWw@2014-05-20 | DNOW | 0.063% | 4.4% | 340 |
| XEC@2004-01-02 | XEC | 0.060% | 4.2% | 617 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-03-09 | MRC@2012-04-12 | MRC | -0.01236 | -51.4% | 0.6349% | 4.4% |  |
| 2020-03-19 | NMRK@2017-12-15 | NMRK | -0.00947 | 66.0% | -0.6252% | -4.3% |  |
| 2020-03-19 | ANK@2004-01-02 | ATNI | -0.00926 | 62.9% | -0.5831% | -4.0% |  |
| 2020-03-09 | FANG@2012-10-12 | FANG | -0.01118 | -44.6% | 0.4992% | 3.5% |  |
| 2020-03-18 | NMRK@2017-12-15 | NMRK | -0.00948 | -45.4% | 0.4305% | 3.0% |  |
| 2020-03-12 | AMHC@2004-01-02 | TVTY | -0.00977 | -37.6% | 0.3672% | 2.5% |  |
| 2020-03-09 | XEC@2004-01-02 | XEC | -0.00940 | -38.2% | 0.3592% | 2.5% |  |
| 2020-03-18 | DLPH@2017-12-05 | DLPH | -0.01217 | -29.5% | 0.3587% | 2.5% |  |
| 2020-03-18 | ANK@2004-01-02 | ATNI | -0.00928 | -38.6% | 0.3585% | 2.5% |  |
| 2020-03-09 | MRO@2004-01-02 | MRO | -0.00745 | -46.9% | 0.3489% | 2.4% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.60

- Top 1% of name-days: 139% of the gross P&L (35% of the absolute contributions); top 10 names: 13%.
- Returns clipped at ±30%: gross Sharpe 0.60 (return a year 0.49% against 0.49%).
- Against the market: long side -0.11% a year (Sharpe -0.18), short side 0.60% (Sharpe 0.53; positive = its names lagged the market); long share -23%. Raw: long -0.09%, short 0.58%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 56% | 0.28% | 0.53 | 0.02 |
| mid | -3% | -0.01% | -0.03 | 0.02 |
| high | 46% | 0.23% | 0.59 | 0.02 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| CRZO@2004-01-02 | CRZO | 0.034% | 6.9% | 137 |
| BYD@2004-01-02 | BYD | 0.032% | 6.5% | 183 |
| DAR@2004-01-02 | DAR | 0.028% | 5.7% | 183 |
| JRCC@2005-01-25 | JRCC | -0.027% | -5.5% | 11 |
| CENX@2004-01-02 | CENX | -0.027% | -5.4% | 138 |
| AMHC@2004-01-02 | TVTY | -0.025% | -5.0% | 183 |
| BZH@2004-01-02 | BZH | 0.024% | 4.9% | 175 |
| WLT@2004-01-02 | WLT | 0.024% | 4.9% | 48 |
| TNET@2014-03-27 | TNET | -0.023% | -4.7% | 129 |
| AFSI@2006-11-13 | AFSI | 0.023% | 4.7% | 123 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2015-05-11 | ROSE@2006-02-13 | ROSE | -0.00987 | 27.2% | -0.2683% | -5.5% |  |
| 2015-08-10 | CENX@2004-01-02 | CENX | -0.01168 | 21.8% | -0.2548% | -5.2% |  |
| 2020-04-29 | CLB@2004-01-02 | CLB | -0.01427 | 16.4% | -0.2343% | -4.8% |  |
| 2020-04-29 | SC@2014-01-23 | SC | -0.01285 | 16.1% | -0.2075% | -4.2% |  |
| 2015-11-06 | FARO@2004-01-02 | FARO | -0.01450 | 14.0% | -0.2029% | -4.1% |  |
| 2015-08-06 | TMSTw@2014-06-19 | TMST | -0.01465 | 12.8% | -0.1869% | -3.8% |  |
| 2020-04-29 | DFSw@2007-06-14 | DFS | -0.01275 | 14.6% | -0.1861% | -3.8% |  |
| 2018-02-20 | UBNT@2011-10-14 | UBNT | -0.00706 | -25.3% | 0.1788% | 3.7% |  |
| 2014-03-04 | WWE@2004-01-02 | WWE | -0.01268 | 13.1% | -0.1661% | -3.4% |  |
| 2015-08-05 | AEIS@2004-01-02 | AEIS | -0.01545 | 10.5% | -0.1622% | -3.3% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.13 | 0.26 | -0.26 |

## Trials

Trials in this window, every evaluation counted: **69,232**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
