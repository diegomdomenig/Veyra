# r2_sh13_long_seller_selloff_rebound__lowa_ctrl

SH13: a fall that short sellers did not join reverses; raw = dn * max(-A, 0), dn = max(-RR_w / (sigma_63 sqrt w), 0) with RR_w the industry-relative (leave-one-out SIC2) log return over w sessions, A = mean over the same w sessions of the abnormal FINRA short ratio a = Z_63(q*) (as SH12); 0 where RR_w >= 0 or A >= 0; FINRA files and bars through t-1; Control: max(-A, 0) alone (w = 3; the low-shorting half of the abnormal short ratio with no price condition), z transform.

Family SH, catalogue idea SH13; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **1.59** |
| Sharpe, gross, unsmoothed | 1.59 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 1.47 / 1.47 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 1.76 / 1.76 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 119% / 13% / 1% |
| rank IC (1 session ahead), mean | 0.0012 |
| IC information ratio, annualised | 0.63 |
| IC t-stat (Newey-West, 10 lags) | 1.85 |
| years with positive IC | 70% |
| share of names scored exactly 0 (sparse above 50%) | 51% |
| event IC (scored names only), mean / t-stat | 0.0017 / 2.53 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 4.43 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.79 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.06 |
| Sharpe, net of 5 bps/side, best-gross half-life | -4.59 |
| Sharpe, net, traded one session later | -0.20 |
| Sharpe, net of the cost model ($100M) | -1.27 |
| annual return, net of 5 bps | -0.10% |
| daily turnover | 8.4% |
| cost-model cost a year | 2.90% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.85% / 0.36% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 99% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.92.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.59 | 1.46 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 1.59 | 1.46 |
| residual Sharpe after momentum and reversal | 1.47 | 1.40 |
| Sharpe, gross, returns clipped at ±30% | 1.76 | 1.59 |
| rank IC x 100 | 0.12 | 0.13 |
| IC t-stat | 1.85 | 2.16 |
| P&L t-stat, gross, unsmoothed | 4.43 | 4.38 |
| Sharpe, gross, best-net half-life | 0.79 | 0.60 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.06 | -0.12 |
| best-net half-life | 60 | 60 |
| style R² | 0.13 | 0.18 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 1.59 | **1.47** | 0.01 | 0.05 | 0.03 |
| unsmoothed (h0) | 1.59 | 1.47 | 0.01 | 0.05 | 0.03 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.17 | -0.21 | -0.14 | 0.05 | -0.03 | -0.00 | -0.06 | -0.14 | -0.08 | 0.22 | 0.02 | 0.01 | 0.06 | 0.03 | -0.03 | 0.13 | -0.30 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -4.59 | 1.59 | -5.12% | 6.64% | 52.7% |
| 2 | -2.38 | 1.01 | -2.72% | 3.62% | 28.7% |
| 5 | -1.42 | 0.87 | -1.65% | 2.41% | 19.1% |
| 10 | -0.85 | 0.85 | -1.02% | 1.79% | 14.2% |
| 20 | -0.47 | 0.81 | -0.61% | 1.40% | 11.1% |
| 40 | -0.19 | 0.81 | -0.27% | 1.16% | 9.2% |
| 60 | -0.06 | 0.79 | -0.10% | 1.06% | 8.4% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.12 | 0.03 | -0.10 | -0.06 | -0.05 | -0.02 | -0.04 | -0.08 | -0.03 | -0.01 | 0.06 | 0.05 | 0.01 | 0.06 | 0.04 | 0.07 | 0.03 | 0.00 | -0.03 | -0.01 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.17 | 1.17 | -5.66 | 1.17 | -5.66 | 0.92 | -0.08 |
| 2013 | 0.16 | 3.02 | -5.52 | 3.02 | -5.52 | 0.74 | -0.43 |
| 2014 | 0.44 | 3.40 | -3.62 | 3.40 | -3.62 | 2.23 | 1.32 |
| 2015 | 0.50 | 2.67 | -3.99 | 2.67 | -3.99 | -0.70 | -1.70 |
| 2016 | 0.12 | 1.66 | -4.77 | 1.66 | -4.77 | 1.37 | 0.37 |
| 2017 | -0.09 | 2.61 | -5.28 | 2.61 | -5.28 | 0.57 | -0.54 |
| 2018 | 0.12 | 1.69 | -4.96 | 1.69 | -4.96 | 1.41 | 0.46 |
| 2019 | 0.23 | -0.16 | -6.59 | -0.16 | -6.59 | 0.06 | -0.85 |
| 2020 | 0.18 | 0.91 | -3.10 | 0.91 | -3.10 | -0.09 | -0.70 |
| 2021 | -0.28 | 0.51 | -4.63 | 0.51 | -4.63 | 1.59 | 1.00 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 1.59

- Top 1% of name-days: 119% of the gross P&L (13% of the absolute contributions); top 10 names: 1%.
- Returns clipped at ±30%: gross Sharpe 1.76 (return a year 1.88% against 1.77%).
- Against the market: long side 1.27% a year (Sharpe 1.45), short side 0.50% (Sharpe 1.06; positive = its names lagged the market); long share 72%. Raw: long 9.15%, short -7.38%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 0% | 0.01% | 0.01 | 0.33 |
| mid | 44% | 0.79% | 1.09 | 0.34 |
| high | 55% | 0.98% | 1.62 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | 0.035% | 2.0% | 2285 |
| SLCA@2012-02-01 | SLCA | 0.034% | 1.9% | 1740 |
| HP@2004-01-02 | HP | 0.032% | 1.8% | 2517 |
| YELL@2004-01-02 | YRCW | -0.032% | -1.8% | 1386 |
| LXU@2004-01-02 | LXU | -0.028% | -1.6% | 1592 |
| ZGNX@2010-11-23 | ZGNX | -0.027% | -1.6% | 1574 |
| ESPR@2013-06-26 | ESPR | -0.026% | -1.5% | 1762 |
| DLPH@2017-12-05 |  | 0.026% | 1.5% | 463 |
| SNCR@2006-06-15 | SNCR | -0.025% | -1.4% | 1603 |
| CONN@2004-01-02 | CONN | 0.025% | 1.4% | 1970 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-10-10 | RARX@2016-10-26 | RARX | 0.00201 | 101.1% | 0.2032% | 1.1% |  |
| 2021-12-22 | ALLK@2018-07-19 | ALLK | 0.00187 | -89.9% | -0.1679% | -0.9% | yes |
| 2012-01-09 | INHX@2004-06-04 | INHX | 0.00118 | 140.1% | 0.1647% | 0.9% |  |
| 2018-10-30 | ESIO@2004-01-02 | ESIO | 0.00158 | 91.1% | 0.1437% | 0.8% |  |
| 2019-11-07 | PRTY@2015-04-16 | PRTY | 0.00196 | -67.2% | -0.1317% | -0.7% |  |
| 2020-01-28 | DLPH@2017-12-05 | DLPH | 0.00207 | 59.8% | 0.1239% | 0.7% |  |
| 2021-04-29 | AAVL@2014-07-31 | ADVM | 0.00198 | -62.3% | -0.1235% | -0.7% |  |
| 2019-08-09 | VRAY@2016-03-31 | VRAY | 0.00217 | -54.0% | -0.1172% | -0.7% |  |
| 2012-06-22 | HNR@2004-01-02 | HNR | 0.00132 | 86.9% | 0.1145% | 0.6% |  |
| 2021-01-27 | GME@2004-01-02 | GME | 0.00085 | 134.8% | 0.1142% | 0.6% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.17 | 0.24 | 0.30 |

## Trials

Trials in this window, every evaluation counted: **41,778**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
