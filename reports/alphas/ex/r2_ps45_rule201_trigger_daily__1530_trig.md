# r2_ps45_rule201_trigger_daily__1530_trig

__1530, the triggered names alone (+1; every other name 0): catalogue variant.

Family PS, catalogue idea PS45; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=40)** | **-0.10** |
| Sharpe, gross, unsmoothed | -1.06 |
| Sharpe, gross, after momentum and reversal (h=40 / h0) | -0.33 / -1.10 |
| Sharpe, gross, returns clipped at ±30% (h=40 / h0) | -0.26 / -1.13 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -616% / 27% / -77% |
| rank IC (1 session ahead), mean | 0.0073 |
| IC information ratio, annualised | 0.86 |
| IC t-stat (Newey-West, 10 lags) | 2.61 |
| years with positive IC | 80% |
| share of names scored exactly 0 (sparse above 50%) | 99% |
| event IC (scored names only), mean / t-stat | 0.0025 / 0.23 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -3.24 |
| best-net smoothing half-life (sessions) | 40 |
| Sharpe, gross, best-net half-life | -0.10 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.37 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.37 |
| Sharpe, net, traded one session later | -0.24 |
| Sharpe, net of the cost model ($100M) | -1.35 |
| annual return, net of 5 bps | -1.75% |
| daily turnover | 8.2% |
| cost-model cost a year | 5.70% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -0.72% / 0.24% |
| beta to the equal-weighted market | 0.07 |
| universe coverage | 80% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.79.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | -0.10 | 0.03 |
| best-gross half-life | 40 | 40 |
| Sharpe, gross, unsmoothed | -1.06 | -1.04 |
| residual Sharpe after momentum and reversal | -0.33 | -0.20 |
| Sharpe, gross, returns clipped at ±30% | -0.26 | -0.10 |
| rank IC x 100 | 0.73 | 0.07 |
| IC t-stat | 2.61 | 0.35 |
| P&L t-stat, gross, unsmoothed | -3.24 | -3.27 |
| Sharpe, gross, best-net half-life | -0.10 | 0.03 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.37 | -0.07 |
| best-net half-life | 40 | 60 |
| style R² | 0.35 | 0.78 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=40) | -0.10 | **-0.33** | -0.06 | 0.38 | 0.10 |
| unsmoothed (h0) | -1.06 | -1.10 | 0.04 | 0.10 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.28 | 0.26 | 0.38 | -0.19 | -0.02 | 0.36 | 0.00 | -0.32 | -0.05 | -0.15 | 0.10 | 0.09 | -0.07 | 0.02 | 0.02 | 0.35 | -0.91 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -2.60 | -1.06 | -26.83% | 15.73% | 124.9% |
| 2 | -2.15 | -1.33 | -12.96% | 4.73% | 37.5% |
| 5 | -1.32 | -0.77 | -6.60% | 2.49% | 19.8% |
| 10 | -0.77 | -0.37 | -3.62% | 1.64% | 13.0% |
| 20 | -0.45 | -0.13 | -2.09% | 1.22% | 9.7% |
| 40 | -0.37 | -0.10 | -1.75% | 1.03% | 8.2% |
| 60 | -0.39 | -0.13 | -1.85% | 0.97% | 7.7% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.73 | 0.73 | 0.56 | 0.44 | 0.50 | 0.63 | 0.71 | 0.52 | 0.55 | 0.74 | 0.60 | 0.87 | 0.79 | 0.44 | 0.64 | 0.64 | 0.66 | 0.51 | 0.43 | 0.53 |

## By year

Sharpe gross / net at the best-gross half-life (h=40), unsmoothed (h0) and at the best-net half-life (h=40).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.71 | -1.65 | -1.95 | -2.78 | -4.56 | -1.65 | -1.95 |
| 2013 | 1.08 | -0.49 | -0.88 | -1.67 | -3.08 | -0.49 | -0.88 |
| 2014 | -0.43 | -0.89 | -1.15 | -2.09 | -3.71 | -0.89 | -1.15 |
| 2015 | 1.81 | -0.99 | -1.27 | -2.26 | -3.78 | -0.99 | -1.27 |
| 2016 | -0.19 | 1.55 | 1.24 | 0.76 | -0.92 | 1.55 | 1.24 |
| 2017 | 0.32 | -0.94 | -1.33 | -1.09 | -2.45 | -0.94 | -1.33 |
| 2018 | 0.59 | 0.40 | -0.01 | 0.87 | -1.00 | 0.40 | -0.01 |
| 2019 | 0.21 | 0.17 | -0.24 | -0.82 | -2.56 | 0.17 | -0.24 |
| 2020 | 0.91 | 1.06 | 0.81 | -2.56 | -4.06 | 1.06 | 0.81 |
| 2021 | 2.15 | -0.05 | -0.21 | 0.66 | -0.60 | -0.05 | -0.21 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=40), gross Sharpe -0.10

- Top 1% of name-days: -616% of the gross P&L (27% of the absolute contributions); top 10 names: -77%.
- Returns clipped at ±30%: gross Sharpe -0.26 (return a year -1.15% against -0.47%).
- Against the market: long side -0.72% a year (Sharpe -0.14), short side 0.24% (Sharpe 0.11; positive = its names lagged the market); long share 150%. Raw: long 7.15%, short -7.62%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 115% | -0.54% | -0.27 | 0.34 |
| mid | 57% | -0.27% | -0.10 | 0.36 |
| high | -72% | 0.34% | 0.12 | 0.31 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| BVSN@2004-01-02 | BVSN | -0.314% | 66.7% | 231 |
| INHX@2004-06-04 |  | 0.252% | -53.6% | 40 |
| CWEI@2004-01-02 |  | 0.211% | -44.8% | 1340 |
| CSIQ@2006-11-09 | CSIQ | 0.205% | -43.6% | 2141 |
| VNDA@2006-04-12 | VNDA | 0.162% | -34.4% | 2096 |
| MOXC@2016-11-15 | MOXC | -0.161% | 34.2% | 85 |
| NLNK@2011-11-11 | NLNK | -0.155% | 32.9% | 1049 |
| STRP@2013-08-01 |  | 0.145% | -30.9% | 565 |
| PBYI@2012-10-19 | PBYI | 0.138% | -29.3% | 1949 |
| ARWR@2004-09-03 | ARWR | -0.119% | 25.4% | 1429 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-01-09 | INHX@2004-06-04 | INHX | 0.01664 | 140.1% | 2.3317% | -49.6% |  |
| 2013-11-12 | VNDA@2006-04-12 | VNDA | 0.01399 | 95.9% | 1.3423% | -28.6% |  |
| 2016-07-06 | CCw@2015-06-19 | CC | 0.05334 | -22.5% | -1.1993% | 25.5% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00368 | 295.4% | 1.0859% | -23.1% |  |
| 2017-11-06 | TACX@2004-01-27 | HMNY | 0.02149 | 47.2% | 1.0133% | -21.6% |  |
| 2021-09-07 | XSPL@2018-05-03 | BBIG | 0.04769 | 21.1% | 1.0040% | -21.4% |  |
| 2019-06-04 | ZYNE@2015-08-05 | ZYNE | 0.07702 | 12.7% | 0.9793% | -20.8% |  |
| 2021-08-04 | MOXC@2016-11-15 | MOXC | 0.02714 | -35.6% | -0.9672% | 20.6% |  |
| 2017-11-02 | NTLA@2016-05-06 | NTLA | 0.05328 | -17.6% | -0.9350% | 19.9% |  |
| 2016-07-08 | CCw@2015-06-19 | CC | 0.05261 | 17.1% | 0.8982% | -19.1% |  |

### Book at the unsmoothed (h=0), gross Sharpe -1.06

- Top 1% of name-days: 87% of the gross P&L (59% of the absolute contributions); top 10 names: -3%.
- Returns clipped at ±30%: gross Sharpe -1.13 (return a year -11.28% against -10.89%).
- Against the market: long side -12.91% a year (Sharpe -1.17), short side 2.04% (Sharpe 0.62; positive = its names lagged the market); long share 119%. Raw: long -5.72%, short -5.17%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 50% | -5.47% | -0.85 | 0.29 |
| mid | 26% | -2.86% | -0.44 | 0.29 |
| high | 24% | -2.56% | -0.51 | 0.25 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| UNXLD@2010-12-10 | UNXL | 0.502% | -4.6% | 278 |
| RJET@2004-05-27 | RJET | 0.451% | -4.1% | 502 |
| GEB@2004-01-02 | INO | -0.396% | 3.6% | 1106 |
| BLNK@2018-02-14 | BLNK | 0.391% | -3.6% | 289 |
| MNK@2013-07-01 | MNK | -0.379% | 3.5% | 1107 |
| CRC@2014-12-01 | CRC | 0.378% | -3.5% | 816 |
| ESPR@2013-06-26 | ESPR | 0.361% | -3.3% | 1533 |
| NLNK@2011-11-11 | NLNK | -0.333% | 3.1% | 862 |
| IPOA@2017-09-29 | SPCE | -0.326% | 3.0% | 480 |
| OSTK@2004-01-02 | OSTK | -0.323% | 3.0% | 1784 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2016-09-06 | DVAX@2004-02-19 | DVAX | 0.13102 | 28.3% | 3.7107% | -3.4% |  |
| 2017-03-20 | ESPR@2013-06-26 | ESPR | 0.04481 | 74.1% | 3.3226% | -3.1% |  |
| 2013-12-05 | METH@2004-01-09 | MEI | 0.07403 | 43.1% | 3.1882% | -2.9% |  |
| 2021-12-23 | ALLK@2018-07-19 | ALLK | 0.14230 | 22.2% | 3.1622% | -2.9% |  |
| 2020-11-16 | BLNK@2018-02-14 | BLNK | 0.11637 | 25.7% | 2.9873% | -2.7% |  |
| 2016-11-30 | CRC@2014-12-01 | CRC | 0.05980 | 44.4% | 2.6551% | -2.4% |  |
| 2017-09-14 | PLSE@2016-05-18 | PLSE | 0.05742 | 45.9% | 2.6361% | -2.4% |  |
| 2018-05-17 | BOLD@2016-07-20 | BOLD | 0.11603 | 21.9% | 2.5427% | -2.3% |  |
| 2015-07-29 | RJET@2004-05-27 | RJET | 0.04525 | 52.9% | 2.3942% | -2.2% |  |
| 2014-09-10 | NPSP@2004-01-02 | NPSP | 0.09525 | 25.1% | 2.3913% | -2.2% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.87 | 0.62 | 0.69 |

## Trials

Trials in this window, every evaluation counted: **46,020**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
