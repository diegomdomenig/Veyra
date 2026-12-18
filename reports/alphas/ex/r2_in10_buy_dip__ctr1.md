# r2_in10_buy_dip__ctr1

IN10: a purchase after a sharp fall. Discretionary open-market purchase owner-days (IN1's EV_BUY: code P, no 10b5-1 flag, priced within 20% of the close, officers and directors who are people) of at least $25,000, known by 15:30; Z = the industry-adjusted log return over the L sessions before the first trade date / (sigma63 sqrt(L)); signed size ln((1 + bps of market cap at K-1) / 2) (IN1's scale: purchases above 1 bp count for, smaller ones against) on the events with Z <= -2, L = 10, decayed over 20 sessions.

Family IN, catalogue idea IN10; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=10)** | **0.49** |
| Sharpe, gross, unsmoothed | 0.43 |
| Sharpe, gross, after momentum and reversal (h=10 / h0) | 0.58 / 0.53 |
| Sharpe, gross, returns clipped at ±30% (h=10 / h0) | 0.50 / 0.41 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 200% / 47% / 64% |
| rank IC (1 session ahead), mean | 0.0018 |
| IC information ratio, annualised | 0.30 |
| IC t-stat (Newey-West, 10 lags) | 0.49 |
| years with positive IC | 60% |
| share of names scored exactly 0 (sparse above 50%) | 98% |
| event IC (scored names only), mean / t-stat | -0.0086 / -1.21 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.31 |
| best-net smoothing half-life (sessions) | 10 |
| Sharpe, gross, best-net half-life | 0.49 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.14 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.14 |
| Sharpe, net, traded one session later | 0.05 |
| Sharpe, net of the cost model ($100M) | -1.10 |
| annual return, net of 5 bps | 0.31% |
| daily turnover | 4.9% |
| cost-model cost a year | 3.54% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -0.00% / 1.06% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 29% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.93.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.49 | 0.54 |
| best-gross half-life | 10 | 10 |
| Sharpe, gross, unsmoothed | 0.43 | 0.48 |
| residual Sharpe after momentum and reversal | 0.58 | 0.57 |
| Sharpe, gross, returns clipped at ±30% | 0.50 | 0.53 |
| rank IC x 100 | 0.18 | 0.13 |
| IC t-stat | 0.49 | 0.46 |
| P&L t-stat, gross, unsmoothed | 1.31 | 1.57 |
| Sharpe, gross, best-net half-life | 0.49 | 0.54 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.14 | 0.25 |
| best-net half-life | 10 | 10 |
| style R² | 0.03 | 0.08 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=10) | 0.49 | **0.58** | -0.00 | -0.06 | 0.01 |
| unsmoothed (h0) | 0.43 | 0.53 | 0.01 | -0.06 | 0.02 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.05 | -0.04 | 0.02 | -0.01 | -0.03 | -0.07 | -0.01 | 0.10 | 0.01 | -0.02 | -0.03 | -0.04 | -0.11 | -0.03 | 0.01 | 0.03 | 0.37 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.10 | 0.43 | -0.18% | 0.89% | 7.1% |
| 2 | -0.05 | 0.35 | -0.10% | 0.68% | 5.4% |
| 5 | -0.01 | 0.36 | -0.02% | 0.62% | 4.9% |
| 10 | 0.14 | 0.49 | 0.31% | 0.61% | 4.9% |
| 20 | -0.08 | 0.20 | -0.19% | 0.52% | 4.1% |
| 40 | -0.23 | 0.01 | -0.58% | 0.39% | 3.1% |
| 60 | -0.23 | 0.02 | -0.54% | 0.36% | 2.8% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.18 | 0.09 | -0.11 | -0.26 | -0.27 | -0.45 | -0.46 | -0.63 | -0.57 | -0.49 | -0.20 | -0.04 | -0.04 | 0.26 | 0.40 | 0.44 | 0.52 | 0.66 | 0.55 | 0.37 |

## By year

Sharpe gross / net at the best-gross half-life (h=10), unsmoothed (h0) and at the best-net half-life (h=10).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.40 | -0.20 | -0.57 | -1.30 | -1.85 | -0.20 | -0.57 |
| 2013 | 0.50 | 0.68 | 0.41 | 0.43 | 0.02 | 0.68 | 0.41 |
| 2014 | -0.43 | 0.72 | 0.33 | 0.01 | -0.67 | 0.72 | 0.33 |
| 2015 | 1.74 | 2.38 | 2.04 | 1.98 | 1.47 | 2.38 | 2.04 |
| 2016 | -2.18 | -0.69 | -1.09 | 0.52 | -0.12 | -0.69 | -1.09 |
| 2017 | -0.50 | -0.39 | -0.75 | -0.81 | -1.35 | -0.39 | -0.75 |
| 2018 | -0.42 | -0.36 | -0.82 | -0.71 | -1.48 | -0.36 | -0.82 |
| 2019 | 0.55 | 1.56 | 1.12 | 1.47 | 0.73 | 1.56 | 1.12 |
| 2020 | 2.97 | 0.64 | 0.44 | 1.42 | 1.16 | 0.64 | 0.44 |
| 2021 | 1.45 | -0.15 | -0.35 | -0.31 | -0.60 | -0.15 | -0.35 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=10), gross Sharpe 0.49

- Top 1% of name-days: 200% of the gross P&L (47% of the absolute contributions); top 10 names: 64%.
- Returns clipped at ±30%: gross Sharpe 0.50 (return a year 1.09% against 1.06%).
- Against the market: long side -0.00% a year (Sharpe -0.00), short side 1.06% (Sharpe 0.42; positive = its names lagged the market); long share -0%. Raw: long 3.76%, short -2.70%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 45% | 0.48% | 0.27 | 0.19 |
| mid | -12% | -0.12% | -0.07 | 0.17 |
| high | 67% | 0.71% | 0.50 | 0.18 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| CRR@2004-01-02 | CRR | 0.135% | 12.7% | 973 |
| APC@2004-01-02 |  | 0.128% | 12.1% | 1142 |
| VVI@2004-01-02 | VVI | 0.116% | 11.0% | 1349 |
| EXTR@2004-01-02 | EXTR | -0.116% | -10.9% | 578 |
| FOSL@2004-01-02 | FOSL | 0.113% | 10.7% | 1223 |
| KMI@2011-02-11 | KMI | 0.110% | 10.4% | 1347 |
| SGMS@2004-01-02 | SGMS | -0.104% | -9.8% | 1349 |
| CRC@2014-12-01 | CRC | 0.104% | 9.8% | 624 |
| KNw@2014-02-14 | KN | 0.096% | 9.0% | 991 |
| AMRX@2018-05-07 | AMRX | 0.094% | 8.9% | 34 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-03-09 | MRC@2012-04-12 | MRC | 0.01311 | -51.4% | -0.6734% | -6.4% |  |
| 2013-04-09 | ANV@2007-05-10 | ANV | -0.01864 | 30.2% | -0.5628% | -5.3% |  |
| 2014-11-28 | OAS@2010-06-17 | OAS | -0.01908 | -27.2% | 0.5186% | 4.9% |  |
| 2019-11-13 | PRTY@2015-04-16 | PRTY | 0.02226 | -22.2% | -0.4947% | -4.7% |  |
| 2019-07-22 | LCI@2004-01-02 | LCI | 0.01201 | 40.8% | 0.4901% | 4.6% |  |
| 2013-04-26 | LOGM@2009-07-01 | LOGM | 0.02236 | 21.3% | 0.4770% | 4.5% |  |
| 2020-03-19 | CNK@2007-04-24 | CNK | 0.00646 | 73.1% | 0.4721% | 4.5% |  |
| 2018-01-10 | AFSI@2006-11-13 | AFSI | -0.01832 | 25.0% | -0.4584% | -4.3% |  |
| 2012-07-10 | MAKO@2008-02-14 | MAKO | 0.01036 | -43.1% | -0.4463% | -4.2% |  |
| 2019-07-10 | AMRX@2018-05-07 | AMRX | -0.01206 | -36.0% | 0.4339% | 4.1% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.43

- Top 1% of name-days: 175% of the gross P&L (51% of the absolute contributions); top 10 names: 44%.
- Returns clipped at ±30%: gross Sharpe 0.41 (return a year 0.75% against 0.78%).
- Against the market: long side -0.05% a year (Sharpe -0.02), short side 0.83% (Sharpe 0.37; positive = its names lagged the market); long share -6%. Raw: long 1.31%, short -0.53%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 20% | 0.16% | 0.11 | 0.10 |
| mid | 49% | 0.38% | 0.24 | 0.09 |
| high | 31% | 0.24% | 0.20 | 0.10 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| MTDR@2012-02-02 | MTDR | 0.172% | 22.0% | 631 |
| OAS@2010-06-17 | OAS | 0.165% | 21.1% | 598 |
| CRC@2014-12-01 | CRC | 0.132% | 16.9% | 361 |
| HEES@2006-01-31 | HEES | -0.114% | -14.6% | 717 |
| MINI@2004-01-02 | MINI | -0.098% | -12.5% | 693 |
| IVC@2004-01-02 | IVC | -0.093% | -11.9% | 549 |
| SCTY@2012-12-13 |  | 0.090% | 11.5% | 247 |
| APC@2004-01-02 |  | 0.089% | 11.3% | 616 |
| MRC@2012-04-12 | MRC | -0.086% | -11.0% | 594 |
| VVI@2004-01-02 | VVI | 0.085% | 10.9% | 731 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-03-09 | MTDR@2012-02-02 | MTDR | -0.01083 | -64.1% | 0.6946% | 8.9% |  |
| 2020-03-09 | SM@2004-01-02 | SM | -0.01071 | -61.3% | 0.6563% | 8.4% |  |
| 2014-12-17 | CRK@2004-01-02 | CRK | 0.02398 | 23.6% | 0.5670% | 7.2% |  |
| 2020-03-09 | CLR@2007-05-15 | CLR | 0.01069 | -52.5% | -0.5614% | -7.2% |  |
| 2019-09-16 | CRC@2014-12-01 | CRC | 0.01460 | 38.0% | 0.5544% | 7.1% |  |
| 2020-03-09 | MRC@2012-04-12 | MRC | 0.01001 | -51.4% | -0.5142% | -6.6% |  |
| 2019-11-13 | PRTY@2015-04-16 | PRTY | 0.02226 | -22.2% | -0.4947% | -6.3% |  |
| 2014-11-28 | OAS@2010-06-17 | OAS | -0.01789 | -27.2% | 0.4861% | 6.2% |  |
| 2021-12-13 | TRHC@2016-09-29 | TRHC | 0.02701 | 17.5% | 0.4739% | 6.1% |  |
| 2014-12-19 | CRK@2004-01-02 | CRK | 0.02037 | 22.5% | 0.4593% | 5.9% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.44 | -0.04 | -0.17 |

## Trials

Trials in this window, every evaluation counted: **40,868**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
