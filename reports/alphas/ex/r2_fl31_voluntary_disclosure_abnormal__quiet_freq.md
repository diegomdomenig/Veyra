# r2_fl31_voluntary_disclosure_abnormal__quiet_freq

FL31 abnormal voluntary disclosure: min(V - base, 0) / sqrt(base + 1) (the going-quiet side only), V the firm's count of voluntary 8-Ks (items within 7.01, 8.01, 9.01; no earnings 2.02 within a session, no M&A event within 5 sessions before) known on rows t-W .. t-1, base its count over the 504 sessions before scaled to W; W = 63; only firms with base >= 1 (others neutral).

Family FL, catalogue idea FL31; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=40)** | **0.68** |
| Sharpe, gross, unsmoothed | 0.45 |
| Sharpe, gross, after momentum and reversal (h=40 / h0) | 0.60 / 0.42 |
| Sharpe, gross, returns clipped at ±30% (h=40 / h0) | 0.62 / 0.45 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 21% / 17% / 6% |
| rank IC (1 session ahead), mean | 0.0005 |
| IC information ratio, annualised | 0.41 |
| IC t-stat (Newey-West, 10 lags) | 1.29 |
| years with positive IC | 70% |
| share of names scored exactly 0 (sparse above 50%) | 40% |
| event IC (scored names only), mean / t-stat | 0.0021 / 1.70 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.46 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.68 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.34 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.32 |
| Sharpe, net, traded one session later | 0.34 |
| Sharpe, net of the cost model ($100M) | -0.00 |
| annual return, net of 5 bps | 0.64% |
| daily turnover | 3.0% |
| cost-model cost a year | 1.02% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -0.69% / 1.95% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.95.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.68 | 0.53 |
| best-gross half-life | 40 | 40 |
| Sharpe, gross, unsmoothed | 0.45 | 0.34 |
| residual Sharpe after momentum and reversal | 0.60 | 0.54 |
| Sharpe, gross, returns clipped at ±30% | 0.62 | 0.46 |
| rank IC x 100 | 0.05 | 0.06 |
| IC t-stat | 1.29 | 1.27 |
| P&L t-stat, gross, unsmoothed | 1.46 | 1.12 |
| Sharpe, gross, best-net half-life | 0.68 | 0.53 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.34 | 0.21 |
| best-net half-life | 60 | 40 |
| style R² | 0.10 | 0.13 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=40) | 0.68 | **0.60** | 0.10 | 0.00 | 0.06 |
| unsmoothed (h0) | 0.45 | 0.42 | 0.06 | -0.02 | 0.03 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.03 | -0.05 | 0.02 | -0.03 | 0.05 | -0.12 | 0.23 | -0.03 | 0.13 | 0.06 | -0.09 | -0.17 | -0.08 | -0.16 | 0.09 | 0.10 | 0.35 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.38 | 0.45 | -0.67% | 1.21% | 9.6% |
| 2 | -0.13 | 0.46 | -0.24% | 0.80% | 6.4% |
| 5 | -0.03 | 0.49 | -0.04% | 0.65% | 5.2% |
| 10 | 0.11 | 0.57 | 0.19% | 0.55% | 4.4% |
| 20 | 0.23 | 0.64 | 0.42% | 0.48% | 3.8% |
| 40 | 0.32 | 0.68 | 0.60% | 0.41% | 3.2% |
| 60 | 0.34 | 0.68 | 0.64% | 0.38% | 3.0% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.05 | 0.06 | 0.09 | 0.07 | 0.06 | 0.05 | 0.04 | 0.03 | 0.02 | 0.05 | 0.05 | 0.07 | 0.06 | 0.07 | 0.06 | 0.06 | 0.07 | 0.09 | 0.08 | 0.10 |

## By year

Sharpe gross / net at the best-gross half-life (h=40), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.28 | 1.95 | 1.57 | 1.83 | 0.89 | 1.79 | 1.45 |
| 2013 | 0.05 | 1.11 | 0.68 | 0.34 | -0.68 | 1.26 | 0.86 |
| 2014 | 0.12 | 0.14 | -0.29 | 0.94 | -0.03 | -0.01 | -0.40 |
| 2015 | 0.17 | 0.32 | -0.01 | 0.27 | -0.56 | 0.45 | 0.13 |
| 2016 | 0.12 | 1.02 | 0.66 | 0.95 | 0.12 | 0.94 | 0.59 |
| 2017 | -0.26 | 0.23 | -0.16 | -0.83 | -1.68 | 0.34 | -0.02 |
| 2018 | 0.23 | 0.97 | 0.61 | 0.99 | 0.19 | 1.00 | 0.66 |
| 2019 | 0.09 | -0.51 | -0.89 | -0.24 | -0.99 | -0.26 | -0.62 |
| 2020 | -0.10 | 0.92 | 0.61 | 0.47 | -0.25 | 0.75 | 0.44 |
| 2021 | -0.15 | 0.66 | 0.36 | -0.01 | -0.76 | 0.60 | 0.33 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=40), gross Sharpe 0.68

- Top 1% of name-days: 21% of the gross P&L (17% of the absolute contributions); top 10 names: 6%.
- Returns clipped at ±30%: gross Sharpe 0.62 (return a year 1.07% against 1.26%).
- Against the market: long side -0.70% a year (Sharpe -0.44), short side 1.95% (Sharpe 1.03; positive = its names lagged the market); long share -56%. Raw: long 7.17%, short -5.91%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 82% | 1.03% | 0.94 | 0.28 |
| mid | -15% | -0.19% | -0.14 | 0.31 |
| high | 33% | 0.42% | 0.36 | 0.41 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| AXSM@2015-11-19 | AXSM | 0.121% | 9.7% | 695 |
| AMC@2013-12-18 | AMC | -0.108% | -8.6% | 1385 |
| FOLD@2007-05-31 | FOLD | 0.096% | 7.7% | 1783 |
| ZONA@2004-01-02 | RPRX | 0.092% | 7.3% | 674 |
| TDW@2004-01-02 | TDW | 0.081% | 6.5% | 1465 |
| LCC@2005-09-27 | AAL | -0.072% | -5.7% | 2516 |
| AFFY@2006-12-15 | AFFY | 0.071% | 5.7% | 290 |
| DAR@2004-01-02 | DAR | -0.071% | -5.7% | 2517 |
| CHRS@2014-11-06 | CHRS | -0.069% | -5.5% | 1426 |
| FIZ@2004-01-02 | FIZZ | -0.069% | -5.5% | 1109 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00315 | 199.7% | 0.6301% | 5.0% |  |
| 2019-06-06 | LJPC@2004-01-02 | LJPC | -0.00450 | 92.5% | -0.4164% | -3.3% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | -0.00428 | 95.2% | -0.4077% | -3.2% |  |
| 2015-12-28 | CMRX@2013-04-11 | CMRX | -0.00442 | -81.4% | 0.3596% | 2.9% | yes |
| 2012-12-05 | MMR@2004-01-02 | MMR | 0.00396 | 87.0% | 0.3447% | 2.7% |  |
| 2017-12-22 | RXDX@2014-03-14 | RXDX | 0.00443 | 72.7% | 0.3219% | 2.6% |  |
| 2019-12-16 | AXSM@2015-11-19 | AXSM | 0.00446 | 70.5% | 0.3145% | 2.5% |  |
| 2021-10-08 | CCXI@2012-02-08 | CCXI | 0.00319 | 96.0% | 0.3058% | 2.4% |  |
| 2017-04-20 | OCN@2004-01-02 | OCN | -0.00545 | -53.9% | 0.2935% | 2.3% |  |
| 2015-07-13 | ANAC@2010-11-24 | ANAC | -0.00524 | 55.9% | -0.2933% | -2.3% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.45

- Top 1% of name-days: 20% of the gross P&L (11% of the absolute contributions); top 10 names: -36%.
- Returns clipped at ±30%: gross Sharpe 0.45 (return a year 0.73% against 0.79%).
- Against the market: long side -0.79% a year (Sharpe -0.47), short side 1.57% (Sharpe 0.84; positive = its names lagged the market); long share -101%. Raw: long 7.09%, short -6.30%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 98% | 0.77% | 0.67 | 0.28 |
| mid | -19% | -0.15% | -0.12 | 0.31 |
| high | 21% | 0.16% | 0.16 | 0.42 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| AXSM@2015-11-19 | AXSM | 0.107% | 13.6% | 695 |
| ZGNX@2010-11-23 | ZGNX | -0.091% | -11.6% | 1574 |
| AMC@2013-12-18 | AMC | -0.091% | -11.5% | 1385 |
| ZONA@2004-01-02 | RPRX | 0.090% | 11.5% | 674 |
| LCC@2005-09-27 | AAL | -0.083% | -10.5% | 2516 |
| DAR@2004-01-02 | DAR | -0.079% | -10.0% | 1833 |
| CRC@2014-12-01 | CRC | -0.072% | -9.1% | 588 |
| LINTA@2006-05-10 | QRTEA | 0.070% | 8.9% | 2423 |
| FPTB@2004-01-02 | BANC | -0.070% | -8.9% | 1384 |
| ATI@2004-01-02 | ATI | -0.070% | -8.9% | 2094 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00367 | 193.5% | -0.7109% | -9.0% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00229 | 295.4% | 0.6775% | 8.6% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | -0.00383 | 172.2% | -0.6594% | -8.4% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00227 | 199.7% | 0.4537% | 5.8% |  |
| 2020-09-14 | IMMU@2004-01-02 | IMMU | 0.00362 | 98.0% | 0.3547% | 4.5% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | -0.00308 | 95.2% | -0.2934% | -3.7% |  |
| 2020-03-09 | SM@2004-01-02 | SM | -0.00476 | -61.3% | 0.2916% | 3.7% |  |
| 2013-02-25 | AFFY@2006-12-15 | AFFY | 0.00334 | -85.4% | -0.2854% | -3.6% | yes |
| 2019-12-16 | AXSM@2015-11-19 | AXSM | 0.00390 | 70.5% | 0.2751% | 3.5% |  |
| 2015-12-28 | CMRX@2013-04-11 | CMRX | -0.00330 | -81.4% | 0.2690% | 3.4% | yes |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.17 | 0.03 | -0.02 |

## Trials

Trials in this window, every evaluation counted: **32,160**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
