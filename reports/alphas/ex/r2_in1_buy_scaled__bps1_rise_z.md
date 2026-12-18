# r2_in1_buy_scaled__bps1_rise_z

IN1: discretionary open-market purchases (code P, no 10b5-1 flag, priced within 20% of the close) by officers and directors who are people, per owner and known session, of at least $10,000; only purchases of at least 1 bp of market cap made after a rise (21 sessions before K); size LB, decayed over 40 sessions, z-scored.

Family IN, catalogue idea IN1; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=20)** | **0.38** |
| Sharpe, gross, unsmoothed | 0.29 |
| Sharpe, gross, after momentum and reversal (h=20 / h0) | 0.42 / 0.33 |
| Sharpe, gross, returns clipped at ±30% (h=20 / h0) | 0.44 / 0.31 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 478% / 38% / 82% |
| rank IC (1 session ahead), mean | 0.0057 |
| IC information ratio, annualised | 0.82 |
| IC t-stat (Newey-West, 10 lags) | 2.01 |
| years with positive IC | 80% |
| share of names scored exactly 0 (sparse above 50%) | 99% |
| event IC (scored names only), mean / t-stat | -0.0020 / -0.35 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.89 |
| best-net smoothing half-life (sessions) | 20 |
| Sharpe, gross, best-net half-life | 0.38 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.15 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.15 |
| Sharpe, net, traded one session later | 0.15 |
| Sharpe, net of the cost model ($100M) | -0.40 |
| annual return, net of 5 bps | 0.48% |
| daily turnover | 3.7% |
| cost-model cost a year | 2.19% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.39% / -0.24% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 53% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.88.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.38 | 0.46 |
| best-gross half-life | 20 | 20 |
| Sharpe, gross, unsmoothed | 0.29 | 0.41 |
| residual Sharpe after momentum and reversal | 0.42 | 0.42 |
| Sharpe, gross, returns clipped at ±30% | 0.44 | 0.47 |
| rank IC x 100 | 0.57 | 0.12 |
| IC t-stat | 2.01 | 0.63 |
| P&L t-stat, gross, unsmoothed | 0.89 | 1.32 |
| Sharpe, gross, best-net half-life | 0.38 | 0.46 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.15 | 0.30 |
| best-net half-life | 20 | 20 |
| style R² | 0.03 | 0.25 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=20) | 0.38 | **0.42** | -0.04 | -0.01 | 0.00 |
| unsmoothed (h0) | 0.29 | 0.33 | -0.03 | -0.01 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.04 | 0.07 | -0.01 | -0.03 | 0.04 | 0.05 | -0.06 | 0.01 | -0.06 | 0.03 | 0.04 | 0.07 | -0.00 | 0.09 | 0.02 | 0.03 | 0.11 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.14 | 0.29 | -0.36% | 1.00% | 7.9% |
| 2 | -0.17 | 0.16 | -0.47% | 0.76% | 6.0% |
| 5 | -0.08 | 0.21 | -0.22% | 0.66% | 5.2% |
| 10 | 0.10 | 0.36 | 0.33% | 0.61% | 4.8% |
| 20 | 0.15 | 0.38 | 0.48% | 0.46% | 3.7% |
| 40 | 0.04 | 0.25 | 0.11% | 0.40% | 3.2% |
| 60 | 0.10 | 0.30 | 0.29% | 0.36% | 2.8% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.57 | 0.64 | 0.72 | 0.76 | 0.72 | 0.72 | 0.80 | 0.61 | 0.65 | 0.68 | 0.70 | 0.69 | 0.77 | 0.86 | 0.84 | 0.84 | 0.70 | 0.54 | 0.61 | 0.65 |

## By year

Sharpe gross / net at the best-gross half-life (h=20), unsmoothed (h0) and at the best-net half-life (h=20).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 1.02 | 1.44 | 1.28 | 0.96 | 0.68 | 1.44 | 1.28 |
| 2013 | -0.04 | -0.04 | -0.26 | 0.82 | 0.35 | -0.04 | -0.26 |
| 2014 | 1.76 | -1.75 | -1.99 | -1.97 | -2.40 | -1.75 | -1.99 |
| 2015 | 0.02 | 2.01 | 1.76 | 0.15 | -0.21 | 2.01 | 1.76 |
| 2016 | 0.29 | 0.44 | 0.19 | 0.55 | 0.06 | 0.44 | 0.19 |
| 2017 | -0.12 | 0.15 | -0.09 | 0.72 | 0.22 | 0.15 | -0.09 |
| 2018 | 0.61 | 0.05 | -0.20 | -0.42 | -0.91 | 0.05 | -0.20 |
| 2019 | 1.03 | 0.77 | 0.56 | 0.62 | 0.14 | 0.77 | 0.56 |
| 2020 | 0.68 | 0.59 | 0.35 | 0.88 | 0.42 | 0.59 | 0.35 |
| 2021 | 1.39 | -0.53 | -0.76 | -0.70 | -1.10 | -0.53 | -0.76 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=20), gross Sharpe 0.38

- Top 1% of name-days: 478% of the gross P&L (38% of the absolute contributions); top 10 names: 82%.
- Returns clipped at ±30%: gross Sharpe 0.44 (return a year 1.22% against 1.17%).
- Against the market: long side 1.39% a year (Sharpe 0.40), short side -0.24% (Sharpe -0.13; positive = its names lagged the market); long share 121%. Raw: long 8.40%, short -7.24%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 24% | 0.28% | 0.12 | 0.41 |
| mid | 83% | 0.97% | 0.42 | 0.30 |
| high | -7% | -0.08% | -0.06 | 0.21 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| BLNK@2018-02-14 | BLNK | 0.307% | 26.3% | 280 |
| AVII@2004-01-02 | SRPT | 0.292% | 25.0% | 2157 |
| MDCO@2004-01-02 |  | 0.235% | 20.1% | 1904 |
| REXX@2007-07-25 | REXX | -0.191% | -16.3% | 771 |
| CUTR@2004-03-31 | CUTR | 0.159% | 13.6% | 864 |
| TCDA@2018-06-28 | TCDA | -0.153% | -13.1% | 433 |
| CD@2004-01-02 | CAR | 0.153% | 13.1% | 2301 |
| AXSM@2015-11-19 | AXSM | 0.148% | 12.7% | 609 |
| OMI@2004-01-02 | OMI | 0.148% | 12.6% | 2151 |
| CLN@2004-01-02 | CLSN | -0.139% | -11.9% | 21 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.01479 | 199.7% | 2.9542% | 25.3% |  |
| 2013-01-31 | CLN@2004-01-02 | CLSN | 0.01508 | -81.2% | -1.2239% | -10.5% | yes |
| 2013-11-12 | AVII@2004-01-02 | SRPT | 0.01742 | -64.0% | -1.1149% | -9.6% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | 0.00534 | 193.5% | 1.0325% | 8.8% |  |
| 2014-05-08 | LQDT@2006-02-23 | LQDT | 0.02694 | -29.7% | -0.7999% | -6.9% |  |
| 2020-11-23 | BLNK@2018-02-14 | BLNK | 0.01564 | 48.3% | 0.7553% | 6.5% |  |
| 2018-12-11 | CORT@2004-04-14 | CORT | 0.02024 | 32.3% | 0.6532% | 5.6% |  |
| 2017-09-20 | ALNY@2004-05-28 | ALNY | 0.01161 | 51.7% | 0.6005% | 5.1% |  |
| 2018-03-28 | SRNE@2013-10-25 | SRNE | 0.02210 | -27.0% | -0.5962% | -5.1% |  |
| 2012-11-06 | SREV@2011-03-25 | SREV | 0.01565 | -37.9% | -0.5936% | -5.1% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.29

- Top 1% of name-days: 591% of the gross P&L (45% of the absolute contributions); top 10 names: 40%.
- Returns clipped at ±30%: gross Sharpe 0.31 (return a year 0.77% against 0.77%).
- Against the market: long side 0.77% a year (Sharpe 0.26), short side -0.00% (Sharpe -0.00; positive = its names lagged the market); long share 101%. Raw: long 6.11%, short -5.34%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 91% | 0.70% | 0.37 | 0.24 |
| mid | 9% | 0.07% | 0.04 | 0.17 |
| high | 1% | 0.01% | 0.01 | 0.13 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| REXX@2007-07-25 | REXX | -0.327% | -42.5% | 431 |
| AVII@2004-01-02 | SRPT | 0.225% | 29.3% | 1262 |
| AAOI@2013-09-26 | AAOI | 0.180% | 23.4% | 848 |
| ITCI@2014-01-31 | ITCI | -0.167% | -21.7% | 871 |
| CLN@2004-01-02 | CLSN | -0.143% | -18.6% | 21 |
| AXK@2004-01-02 | AXDX | 0.116% | 15.1% | 774 |
| KMRT@2004-01-02 | SHLD | 0.113% | 14.7% | 806 |
| MDCO@2004-01-02 |  | 0.110% | 14.3% | 1123 |
| MELI@2007-08-10 | MELI | 0.101% | 13.2% | 1345 |
| MVSN@2004-01-02 |  | 0.099% | 12.9% | 655 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.01469 | 199.7% | 2.9342% | 38.2% |  |
| 2013-01-31 | CLN@2004-01-02 | CLSN | 0.01570 | -81.2% | -1.2745% | -16.6% | yes |
| 2019-07-23 | ITCI@2014-01-31 | ITCI | 0.02618 | -31.6% | -0.8284% | -10.8% |  |
| 2019-11-19 | ATNX@2017-06-14 | ATNX | 0.01891 | 35.7% | 0.6743% | 8.8% |  |
| 2016-04-21 | AVII@2004-01-02 | SRPT | 0.01509 | -44.1% | -0.6652% | -8.7% |  |
| 2018-03-28 | SRNE@2013-10-25 | SRNE | 0.02390 | -27.0% | -0.6449% | -8.4% |  |
| 2018-12-11 | CORT@2004-04-14 | CORT | 0.01900 | 32.3% | 0.6134% | 8.0% |  |
| 2015-01-12 | REXX@2007-07-25 | REXX | 0.02907 | -20.1% | -0.5846% | -7.6% |  |
| 2020-09-24 | OMI@2004-01-02 | OMI | 0.01209 | 47.3% | 0.5715% | 7.4% |  |
| 2015-12-23 | MVSN@2004-01-02 | ROVI | 0.01958 | 29.2% | 0.5711% | 7.4% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.52 | 0.41 | 0.60 |

## Trials

Trials in this window, every evaluation counted: **14,492**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
