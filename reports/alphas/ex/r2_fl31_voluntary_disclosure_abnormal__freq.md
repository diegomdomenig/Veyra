# r2_fl31_voluntary_disclosure_abnormal__freq

FL31 abnormal voluntary disclosure: (V - base) / sqrt(base + 1), V the firm's count of voluntary 8-Ks (items within 7.01, 8.01, 9.01; no earnings 2.02 within a session, no M&A event within 5 sessions before) known on rows t-W .. t-1, base its count over the 504 sessions before scaled to W; W = 63; only firms that usually file often (base >= 1, i.e. 8+ voluntary 8-Ks in the 504 sessions; others neutral).

Family FL, catalogue idea FL31; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=40)** | **0.54** |
| Sharpe, gross, unsmoothed | 0.29 |
| Sharpe, gross, after momentum and reversal (h=40 / h0) | 0.47 / 0.26 |
| Sharpe, gross, returns clipped at ±30% (h=40 / h0) | 0.47 / 0.29 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -21% / 17% / 10% |
| rank IC (1 session ahead), mean | 0.0007 |
| IC information ratio, annualised | 0.53 |
| IC t-stat (Newey-West, 10 lags) | 1.67 |
| years with positive IC | 70% |
| share of names scored exactly 0 (sparse above 50%) | 8% |
| event IC (scored names only), mean / t-stat | 0.0011 / 1.19 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.93 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.53 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.20 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.19 |
| Sharpe, net, traded one session later | 0.21 |
| Sharpe, net of the cost model ($100M) | -0.14 |
| annual return, net of 5 bps | 0.37% |
| daily turnover | 3.0% |
| cost-model cost a year | 1.02% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -0.93% / 1.92% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.95.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.54 | 0.40 |
| best-gross half-life | 40 | 20 |
| Sharpe, gross, unsmoothed | 0.29 | 0.19 |
| residual Sharpe after momentum and reversal | 0.47 | 0.39 |
| Sharpe, gross, returns clipped at ±30% | 0.47 | 0.33 |
| rank IC x 100 | 0.07 | 0.06 |
| IC t-stat | 1.67 | 1.27 |
| P&L t-stat, gross, unsmoothed | 0.93 | 0.62 |
| Sharpe, gross, best-net half-life | 0.53 | 0.39 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.20 | 0.07 |
| best-net half-life | 60 | 40 |
| style R² | 0.07 | 0.10 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=40) | 0.54 | **0.47** | 0.08 | 0.00 | 0.04 |
| unsmoothed (h0) | 0.29 | 0.26 | 0.05 | -0.01 | 0.02 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.04 | -0.06 | 0.01 | -0.03 | 0.05 | -0.09 | 0.18 | -0.03 | 0.11 | 0.05 | -0.08 | -0.16 | -0.08 | -0.15 | 0.08 | 0.07 | 0.20 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.54 | 0.29 | -0.98% | 1.24% | 9.9% |
| 2 | -0.28 | 0.31 | -0.50% | 0.80% | 6.4% |
| 5 | -0.15 | 0.35 | -0.27% | 0.65% | 5.1% |
| 10 | -0.00 | 0.44 | -0.01% | 0.55% | 4.4% |
| 20 | 0.11 | 0.51 | 0.21% | 0.47% | 3.7% |
| 40 | 0.19 | 0.54 | 0.35% | 0.41% | 3.2% |
| 60 | 0.20 | 0.53 | 0.37% | 0.37% | 3.0% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.07 | 0.06 | 0.08 | 0.06 | 0.07 | 0.06 | 0.04 | 0.03 | 0.03 | 0.04 | 0.03 | 0.05 | 0.05 | 0.06 | 0.06 | 0.06 | 0.06 | 0.08 | 0.08 | 0.09 |

## By year

Sharpe gross / net at the best-gross half-life (h=40), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.30 | 1.77 | 1.43 | 1.97 | 1.07 | 1.63 | 1.32 |
| 2013 | 0.05 | 0.84 | 0.42 | -0.02 | -1.06 | 0.99 | 0.60 |
| 2014 | 0.13 | 0.14 | -0.29 | 0.94 | -0.10 | -0.07 | -0.46 |
| 2015 | 0.22 | 0.44 | 0.11 | 0.17 | -0.66 | 0.60 | 0.28 |
| 2016 | 0.16 | 0.45 | 0.10 | 0.55 | -0.26 | 0.28 | -0.05 |
| 2017 | -0.24 | 0.18 | -0.21 | -0.75 | -1.59 | 0.31 | -0.05 |
| 2018 | 0.25 | 0.67 | 0.31 | 0.94 | 0.15 | 0.67 | 0.33 |
| 2019 | 0.11 | -0.70 | -1.07 | -0.41 | -1.14 | -0.41 | -0.76 |
| 2020 | -0.09 | 0.93 | 0.62 | 0.13 | -0.64 | 0.73 | 0.43 |
| 2021 | -0.17 | 0.51 | 0.21 | -0.31 | -1.04 | 0.44 | 0.16 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=40), gross Sharpe 0.54

- Top 1% of name-days: -21% of the gross P&L (17% of the absolute contributions); top 10 names: 10%.
- Returns clipped at ±30%: gross Sharpe 0.47 (return a year 0.82% against 1.01%).
- Against the market: long side -0.95% a year (Sharpe -0.56), short side 1.95% (Sharpe 1.03; positive = its names lagged the market); long share -95%. Raw: long 6.92%, short -5.91%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 93% | 0.93% | 0.84 | 0.28 |
| mid | -34% | -0.35% | -0.24 | 0.31 |
| high | 42% | 0.42% | 0.36 | 0.41 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| AXSM@2015-11-19 | AXSM | 0.138% | 13.7% | 695 |
| FOLD@2007-05-31 | FOLD | 0.122% | 12.1% | 1783 |
| AMC@2013-12-18 | AMC | -0.101% | -10.1% | 1385 |
| ZONA@2004-01-02 | RPRX | 0.093% | 9.3% | 674 |
| CHRS@2014-11-06 | CHRS | -0.077% | -7.7% | 1426 |
| CEMP@2012-02-03 | CEMP | -0.077% | -7.6% | 484 |
| FIZ@2004-01-02 | FIZZ | -0.077% | -7.6% | 1109 |
| CYTK@2004-04-29 | CYTK | 0.076% | 7.6% | 1155 |
| WFR@2004-01-02 | SUNE | -0.075% | -7.4% | 331 |
| ALLY@2014-04-10 | ALLY | 0.075% | 7.4% | 1701 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00447 | 199.7% | 0.8930% | 8.9% |  |
| 2012-12-05 | MMR@2004-01-02 | MMR | 0.00501 | 87.0% | 0.4358% | 4.3% |  |
| 2019-06-06 | LJPC@2004-01-02 | LJPC | -0.00449 | 92.5% | -0.4148% | -4.1% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | -0.00386 | 95.2% | -0.3678% | -3.7% |  |
| 2019-12-16 | AXSM@2015-11-19 | AXSM | 0.00521 | 70.5% | 0.3677% | 3.7% |  |
| 2015-12-28 | CMRX@2013-04-11 | CMRX | -0.00434 | -81.4% | 0.3530% | 3.5% | yes |
| 2017-12-22 | RXDX@2014-03-14 | RXDX | 0.00474 | 72.7% | 0.3443% | 3.4% |  |
| 2017-04-20 | OCN@2004-01-02 | OCN | -0.00534 | -53.9% | 0.2880% | 2.9% |  |
| 2012-01-09 | INHX@2004-06-04 | INHX | -0.00200 | 140.1% | -0.2799% | -2.8% |  |
| 2015-07-13 | ANAC@2010-11-24 | ANAC | -0.00489 | 55.9% | -0.2735% | -2.7% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.29

- Top 1% of name-days: 25% of the gross P&L (12% of the absolute contributions); top 10 names: -23%.
- Returns clipped at ±30%: gross Sharpe 0.29 (return a year 0.48% against 0.51%).
- Against the market: long side -1.00% a year (Sharpe -0.57), short side 1.51% (Sharpe 0.81; positive = its names lagged the market); long share -199%. Raw: long 6.88%, short -6.36%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 145% | 0.74% | 0.64 | 0.27 |
| mid | -56% | -0.29% | -0.23 | 0.31 |
| high | 11% | 0.06% | 0.05 | 0.42 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| AXSM@2015-11-19 | AXSM | 0.113% | 22.0% | 695 |
| ZONA@2004-01-02 | RPRX | 0.095% | 18.5% | 674 |
| ZGNX@2010-11-23 | ZGNX | -0.091% | -17.6% | 1574 |
| LCC@2005-09-27 | AAL | -0.087% | -16.9% | 2516 |
| DAR@2004-01-02 | DAR | -0.083% | -16.1% | 1833 |
| AMC@2013-12-18 | AMC | -0.081% | -15.8% | 1385 |
| VIA.B@2004-01-02 | VIAC | 0.081% | 15.7% | 749 |
| LINTA@2006-05-10 | QRTEA | 0.077% | 15.0% | 2423 |
| WFR@2004-01-02 | SUNE | -0.073% | -14.2% | 331 |
| ATI@2004-01-02 | ATI | -0.071% | -13.9% | 2094 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00375 | 193.5% | -0.7259% | -14.1% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | -0.00389 | 172.2% | -0.6697% | -13.0% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00331 | 199.7% | 0.6619% | 12.9% |  |
| 2019-08-01 | TCB@2004-01-02 | TCF | 0.00397 | 92.6% | 0.3676% | 7.2% |  |
| 2020-09-14 | IMMU@2004-01-02 | IMMU | 0.00330 | 98.0% | 0.3229% | 6.3% |  |
| 2019-12-16 | AXSM@2015-11-19 | AXSM | 0.00455 | 70.5% | 0.3207% | 6.2% |  |
| 2013-02-25 | AFFY@2006-12-15 | AFFY | 0.00357 | -85.4% | -0.3045% | -5.9% | yes |
| 2020-03-19 | UCO@2004-01-02 | AROC | 0.00445 | 66.2% | 0.2943% | 5.7% |  |
| 2015-12-28 | CMRX@2013-04-11 | CMRX | -0.00340 | -81.4% | 0.2766% | 5.4% | yes |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00090 | 295.4% | 0.2662% | 5.2% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.20 | 0.06 | -0.02 |

## Trials

Trials in this window, every evaluation counted: **31,908**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
