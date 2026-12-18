# r2_nw2_news_day_continuation__ctrl_1530_all

Control for __1530: the same score on every name with |z1530[t]| >= 0.5.

Family NW, catalogue idea NW2; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **-0.26** |
| Sharpe, gross, unsmoothed | -0.29 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | -0.37 / 0.12 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | -0.27 / -0.32 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 276% / 15% / -32% |
| rank IC (1 session ahead), mean | -0.0037 |
| IC information ratio, annualised | -0.97 |
| IC t-stat (Newey-West, 10 lags) | -2.49 |
| years with positive IC | 10% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | -0.0039 / -2.49 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.83 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | -0.26 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.70 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.70 |
| Sharpe, net, traded one session later | -0.67 |
| Sharpe, net of the cost model ($100M) | -1.36 |
| annual return, net of 5 bps | -2.85% |
| daily turnover | 12.3% |
| cost-model cost a year | 4.29% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -0.21% / -0.84% |
| beta to the equal-weighted market | -0.06 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.92.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | -0.26 | 0.01 |
| best-gross half-life | 60 | 0 |
| Sharpe, gross, unsmoothed | -0.29 | 0.01 |
| residual Sharpe after momentum and reversal | -0.37 | 0.32 |
| Sharpe, gross, returns clipped at ±30% | -0.27 | -0.02 |
| rank IC x 100 | -0.37 | -0.42 |
| IC t-stat | -2.49 | -2.41 |
| P&L t-stat, gross, unsmoothed | -0.83 | 0.03 |
| Sharpe, gross, best-net half-life | -0.26 | -0.14 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.70 | -0.49 |
| best-net half-life | 60 | 60 |
| style R² | 0.76 | 0.71 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | -0.26 | **-0.37** | 0.66 | -0.48 | 0.74 |
| unsmoothed (h0) | -0.29 | 0.12 | -0.04 | -0.43 | 0.23 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.29 | -0.34 | 0.02 | 0.09 | -0.07 | -0.17 | 0.67 | 0.43 | 0.24 | 0.32 | -0.30 | -0.38 | -0.26 | -0.27 | 0.17 | 0.76 | -0.82 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -3.91 | -0.29 | -13.23% | 12.01% | 95.3% |
| 2 | -2.48 | -0.68 | -9.57% | 6.69% | 53.1% |
| 5 | -2.04 | -0.80 | -8.00% | 4.59% | 36.5% |
| 10 | -1.76 | -0.82 | -6.80% | 3.37% | 26.8% |
| 20 | -1.39 | -0.68 | -5.33% | 2.46% | 19.5% |
| 40 | -0.94 | -0.42 | -3.74% | 1.82% | 14.5% |
| 60 | -0.70 | -0.26 | -2.85% | 1.55% | 12.3% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.37 | 0.04 | -0.05 | -0.10 | 0.15 | 0.08 | -0.01 | 0.02 | 0.10 | 0.18 | 0.06 | -0.09 | -0.15 | -0.04 | 0.15 | 0.05 | -0.02 | -0.04 | -0.04 | 0.04 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.09 | -2.02 | -2.63 | 0.23 | -6.90 | -2.02 | -2.63 |
| 2013 | -0.13 | 0.22 | -0.52 | 0.34 | -7.42 | 0.22 | -0.52 |
| 2014 | -0.33 | 0.87 | 0.28 | 0.42 | -5.00 | 0.87 | 0.28 |
| 2015 | -0.50 | 1.07 | 0.68 | 0.06 | -4.87 | 1.07 | 0.68 |
| 2016 | -0.66 | -1.57 | -2.20 | -1.16 | -5.50 | -1.57 | -2.20 |
| 2017 | -0.73 | 0.11 | -0.52 | -0.90 | -7.24 | 0.11 | -0.52 |
| 2018 | -0.55 | 0.72 | 0.14 | -2.01 | -8.14 | 0.72 | 0.14 |
| 2019 | -0.08 | -1.46 | -2.04 | 0.81 | -4.25 | -1.46 | -2.04 |
| 2020 | -0.61 | -0.69 | -0.92 | -0.55 | -2.20 | -0.69 | -0.92 |
| 2021 | -0.21 | 0.05 | -0.39 | -0.09 | -2.92 | 0.05 | -0.39 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe -0.26

- Top 1% of name-days: 276% of the gross P&L (15% of the absolute contributions); top 10 names: -32%.
- Returns clipped at ±30%: gross Sharpe -0.27 (return a year -1.07% against -1.05%).
- Against the market: long side -0.21% a year (Sharpe -0.10), short side -0.84% (Sharpe -0.39; positive = its names lagged the market); long share 20%. Raw: long 7.65%, short -8.70%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 89% | -0.93% | -0.65 | 0.32 |
| mid | -18% | 0.19% | 0.12 | 0.34 |
| high | 30% | -0.31% | -0.17 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| IPOC@2020-06-12 | CLOV | 0.084% | -8.0% | 128 |
| STRP@2013-08-01 |  | 0.063% | -6.0% | 565 |
| ICPT@2012-10-11 | ICPT | 0.059% | -5.6% | 2011 |
| INHX@2004-06-04 |  | -0.057% | 5.5% | 40 |
| CCw@2015-06-19 | CC | 0.051% | -4.9% | 1385 |
| APHA@2018-11-02 |  | 0.050% | -4.8% | 143 |
| AXSM@2015-11-19 | AXSM | 0.049% | -4.6% | 695 |
| AVII@2004-01-02 | SRPT | -0.045% | 4.3% | 2326 |
| MVIS@2004-01-02 | MVIS | 0.042% | -4.0% | 232 |
| PCYC@2004-01-02 |  | 0.042% | -4.0% | 857 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-06-08 | IPOC@2020-06-12 | CLOV | 0.00950 | 85.8% | 0.8155% | -7.8% |  |
| 2012-01-09 | INHX@2004-06-04 | INHX | -0.00448 | 140.1% | -0.6282% | 6.0% |  |
| 2014-01-09 | ICPT@2012-10-11 | ICPT | 0.00179 | 281.1% | 0.5042% | -4.8% |  |
| 2019-08-05 | ALLK@2018-07-19 | ALLK | -0.00441 | 110.5% | -0.4869% | 4.6% |  |
| 2021-02-02 | RIMM@2004-01-02 | BB | -0.01663 | -21.1% | 0.3500% | -3.3% |  |
| 2014-01-10 | ICPT@2012-10-11 | ICPT | 0.00537 | 61.6% | 0.3310% | -3.2% |  |
| 2021-06-07 | IPOC@2020-06-12 | CLOV | 0.00919 | 32.4% | 0.2980% | -2.8% |  |
| 2017-11-02 | NTLA@2016-05-06 | NTLA | -0.01473 | -17.6% | 0.2585% | -2.5% |  |
| 2012-05-04 | BODY@2010-10-15 | BODY | -0.00530 | -48.6% | 0.2574% | -2.5% |  |
| 2021-06-09 | IPOC@2020-06-12 | CLOV | 0.01050 | -23.6% | -0.2480% | 2.4% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.29

- Top 1% of name-days: -127% of the gross P&L (13% of the absolute contributions); top 10 names: -15%.
- Returns clipped at ±30%: gross Sharpe -0.32 (return a year -1.05% against -0.97%).
- Against the market: long side -1.09% a year (Sharpe -0.63), short side 0.12% (Sharpe 0.06; positive = its names lagged the market); long share 112%. Raw: long 6.79%, short -7.76%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 158% | -1.53% | -1.15 | 0.33 |
| mid | -6% | 0.06% | 0.04 | 0.34 |
| high | -53% | 0.51% | 0.38 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ASPS@2009-08-10 | ASPS | 0.046% | -4.8% | 2027 |
| ICPT@2012-10-11 | ICPT | 0.038% | -3.9% | 1845 |
| GES@2004-01-02 | GES | -0.037% | 3.9% | 2319 |
| OCN@2004-01-02 | OCN | 0.037% | -3.8% | 1045 |
| MBI@2004-01-02 | MBI | 0.035% | -3.6% | 2323 |
| CLVS@2011-11-16 | CLVS | 0.034% | -3.6% | 1709 |
| HNI@2004-01-02 | HNI | -0.033% | 3.4% | 2351 |
| OMER@2009-10-08 | OMER | 0.027% | -2.8% | 1533 |
| ZAGG@2009-11-10 | ZAGG | -0.027% | 2.8% | 1018 |
| CWEI@2004-01-02 |  | 0.027% | -2.8% | 1216 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-06-02 | AMC@2013-12-18 | AMC | 0.00218 | 95.2% | 0.2074% | -2.1% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00090 | 230.9% | 0.2074% | -2.1% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00121 | 171.6% | 0.2071% | -2.1% |  |
| 2019-08-01 | TCB@2004-01-02 | TCF | -0.00192 | 92.6% | -0.1780% | 1.8% |  |
| 2014-01-10 | ICPT@2012-10-11 | ICPT | 0.00271 | 61.6% | 0.1671% | -1.7% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00086 | 193.5% | -0.1668% | 1.7% |  |
| 2014-09-15 | AVN@2004-01-02 | AVNR | 0.00194 | 85.3% | 0.1659% | -1.7% |  |
| 2020-04-06 | IMMU@2004-01-02 | IMMU | -0.00163 | 99.8% | -0.1628% | 1.7% |  |
| 2012-08-03 | NITE@2004-01-02 | KCG | -0.00279 | 57.0% | -0.1588% | 1.6% |  |
| 2016-06-29 | TSRO@2012-06-28 | TSRO | -0.00147 | 108.0% | -0.1584% | 1.6% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.60 | -0.18 | -0.32 |

## Trials

Trials in this window, every evaluation counted: **24,334**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
