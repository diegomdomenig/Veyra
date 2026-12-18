# r2_ps55_rev_gate_illiq_shock__1530_iprev_spread

15:30 Z_3 times the close-panel spread part 2 R(sh) alone.

Family PS, catalogue idea PS55; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=2)** | **0.98** |
| Sharpe, gross, unsmoothed | 0.97 |
| Sharpe, gross, after momentum and reversal (h=2 / h0) | 0.96 / 0.99 |
| Sharpe, gross, returns clipped at ±30% (h=2 / h0) | 1.03 / 1.02 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 60% / 13% / 27% |
| rank IC (1 session ahead), mean | 0.0021 |
| IC information ratio, annualised | 1.39 |
| IC t-stat (Newey-West, 10 lags) | 4.33 |
| years with positive IC | 80% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0021 / 4.32 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 3.04 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.43 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.84 |
| Sharpe, net of 5 bps/side, best-gross half-life | -4.96 |
| Sharpe, net, traded one session later | -0.83 |
| Sharpe, net of the cost model ($100M) | -2.74 |
| annual return, net of 5 bps | -1.20% |
| daily turnover | 12.4% |
| cost-model cost a year | 4.32% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -0.08% / 0.71% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 98% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.96.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.98 | 1.04 |
| best-gross half-life | 2 | 0 |
| Sharpe, gross, unsmoothed | 0.97 | 1.04 |
| residual Sharpe after momentum and reversal | 0.96 | 1.05 |
| Sharpe, gross, returns clipped at ±30% | 1.03 | 1.07 |
| rank IC x 100 | 0.21 | 0.23 |
| IC t-stat | 4.33 | 4.36 |
| P&L t-stat, gross, unsmoothed | 3.04 | 3.19 |
| Sharpe, gross, best-net half-life | 0.43 | 0.48 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.84 | -0.72 |
| best-net half-life | 60 | 60 |
| style R² | 0.06 | 0.09 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=2) | 0.98 | **0.96** | 0.00 | 0.01 | 0.00 |
| unsmoothed (h0) | 0.97 | 0.99 | -0.00 | -0.01 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.03 | -0.02 | -0.05 | 0.01 | 0.04 | -0.00 | 0.14 | 0.10 | 0.06 | 0.12 | -0.05 | -0.03 | 0.03 | -0.02 | 0.03 | 0.06 | -0.95 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -9.41 | 0.97 | -10.48% | 11.31% | 89.8% |
| 2 | -4.96 | 0.98 | -5.81% | 6.71% | 53.3% |
| 5 | -3.26 | 0.86 | -3.84% | 4.60% | 36.5% |
| 10 | -2.24 | 0.78 | -2.68% | 3.37% | 26.7% |
| 20 | -1.54 | 0.66 | -1.90% | 2.46% | 19.5% |
| 40 | -1.04 | 0.52 | -1.39% | 1.83% | 14.5% |
| 60 | -0.84 | 0.43 | -1.20% | 1.57% | 12.4% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.21 | 0.05 | 0.12 | 0.10 | 0.02 | 0.05 | 0.04 | 0.06 | -0.04 | -0.09 | -0.02 | -0.00 | -0.01 | 0.01 | 0.07 | 0.10 | 0.10 | 0.10 | 0.10 | 0.06 |

## By year

Sharpe gross / net at the best-gross half-life (h=2), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.25 | 1.11 | -5.46 | 1.15 | -11.39 | 0.06 | -0.94 |
| 2013 | 0.34 | 1.10 | -6.13 | 1.33 | -12.87 | 0.65 | -1.14 |
| 2014 | 0.49 | 2.18 | -5.20 | 3.11 | -9.81 | 0.43 | -0.71 |
| 2015 | -0.09 | 0.11 | -6.39 | 0.18 | -10.91 | -0.42 | -1.87 |
| 2016 | 0.37 | 1.51 | -4.77 | 2.83 | -7.53 | 0.38 | -1.35 |
| 2017 | -0.01 | 1.55 | -6.20 | 0.34 | -12.46 | 1.81 | 0.18 |
| 2018 | 0.29 | 2.29 | -3.91 | 2.17 | -9.23 | 0.08 | -1.24 |
| 2019 | 0.22 | 1.01 | -5.72 | 0.67 | -10.69 | -0.17 | -1.80 |
| 2020 | 0.12 | 0.86 | -3.04 | 0.11 | -6.80 | 1.15 | 0.20 |
| 2021 | 0.09 | -0.82 | -5.69 | -0.57 | -8.75 | 0.40 | -0.70 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=2), gross Sharpe 0.98

- Top 1% of name-days: 60% of the gross P&L (13% of the absolute contributions); top 10 names: 27%.
- Returns clipped at ±30%: gross Sharpe 1.03 (return a year 1.15% against 1.15%).
- Against the market: long side 0.55% a year (Sharpe 0.76), short side 0.60% (Sharpe 0.81; positive = its names lagged the market); long share 48%. Raw: long 8.42%, short -7.27%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 37% | 0.42% | 0.54 | 0.32 |
| mid | 22% | 0.25% | 0.34 | 0.34 |
| high | 41% | 0.47% | 0.67 | 0.34 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ICPT@2012-10-11 | ICPT | 0.042% | 3.7% | 2014 |
| BCRX@2004-01-02 | BCRX | 0.034% | 3.0% | 987 |
| SNTA@2007-02-06 | MDGL | 0.034% | 3.0% | 1319 |
| PCG@2004-01-02 | PCG | 0.031% | 2.7% | 2517 |
| AVII@2004-01-02 | SRPT | 0.030% | 2.6% | 2328 |
| KPTI@2013-11-06 | KPTI | 0.030% | 2.6% | 1678 |
| ZONA@2004-01-02 | RPRX | 0.029% | 2.6% | 674 |
| ARIA@2004-01-02 |  | 0.029% | 2.5% | 1253 |
| X@2004-01-02 | X | 0.027% | 2.4% | 2517 |
| CVEw@2009-11-17 | CVE | 0.027% | 2.4% | 2307 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2012-10-11 | ICPT | 0.00088 | 281.1% | 0.2484% | 2.2% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00112 | 199.7% | 0.2239% | 2.0% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00137 | 145.0% | 0.1986% | 1.7% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00064 | 295.4% | -0.1887% | -1.6% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | 0.00140 | 119.6% | 0.1677% | 1.5% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | -0.00111 | 146.0% | -0.1621% | -1.4% |  |
| 2020-12-14 | ARVN@2018-09-27 | ARVN | -0.00159 | 95.1% | -0.1512% | -1.3% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | -0.00151 | 95.2% | -0.1441% | -1.3% |  |
| 2013-07-15 | LEAP@2005-06-29 | LEAP | -0.00122 | 112.4% | -0.1374% | -1.2% |  |
| 2021-01-27 | GME@2004-01-02 | GME | -0.00090 | 134.8% | -0.1208% | -1.1% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.97

- Top 1% of name-days: 35% of the gross P&L (12% of the absolute contributions); top 10 names: 8%.
- Returns clipped at ±30%: gross Sharpe 1.02 (return a year 1.08% against 1.08%).
- Against the market: long side 0.37% a year (Sharpe 0.54), short side 0.71% (Sharpe 1.05; positive = its names lagged the market); long share 34%. Raw: long 8.26%, short -7.17%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 34% | 0.37% | 0.51 | 0.32 |
| mid | 45% | 0.49% | 0.71 | 0.34 |
| high | 21% | 0.23% | 0.36 | 0.34 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ICPT@2012-10-11 | ICPT | 0.051% | 4.7% | 2009 |
| ARIA@2004-01-02 |  | 0.033% | 3.1% | 1249 |
| UNT@2004-01-02 | UNT | -0.033% | -3.0% | 1929 |
| BCRX@2004-01-02 | BCRX | 0.032% | 3.0% | 987 |
| SNTA@2007-02-06 | MDGL | 0.029% | 2.7% | 1319 |
| RRC@2004-01-02 | RRC | -0.028% | -2.6% | 2330 |
| PLAY@2014-10-10 | PLAY | -0.028% | -2.6% | 1574 |
| KPTI@2013-11-06 | KPTI | 0.028% | 2.5% | 1678 |
| UCO@2004-01-02 | AROC | 0.026% | 2.4% | 2011 |
| AVM@2004-01-02 |  | -0.025% | -2.3% | 2229 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2012-10-11 | ICPT | 0.00079 | 281.1% | 0.2213% | 2.0% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | -0.00122 | 146.0% | -0.1785% | -1.6% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00097 | 145.0% | 0.1411% | 1.3% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00070 | 193.5% | -0.1364% | -1.3% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | 0.00099 | 130.0% | 0.1285% | 1.2% |  |
| 2020-03-19 | GES@2004-01-02 | GES | 0.00098 | 124.5% | 0.1222% | 1.1% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00041 | 295.4% | -0.1197% | -1.1% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | 0.00097 | 119.6% | 0.1155% | 1.1% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | 0.00073 | 151.2% | 0.1105% | 1.0% |  |
| 2020-04-06 | IMMU@2004-01-02 | IMMU | -0.00104 | 99.8% | -0.1038% | -1.0% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.28 | 0.27 | 0.07 |

## Trials

Trials in this window, every evaluation counted: **60,104**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
