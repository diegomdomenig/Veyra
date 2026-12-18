# r2_ps55_rev_gate_illiq_shock__1530_gate_spread

The spread gate term alone at 15:30: -Z_3 * 2 R(sh).

Family PS, catalogue idea PS55; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=2)** | **0.99** |
| Sharpe, gross, unsmoothed | 0.84 |
| Sharpe, gross, after momentum and reversal (h=2 / h0) | 1.05 / 0.90 |
| Sharpe, gross, returns clipped at ±30% (h=2 / h0) | 1.06 / 0.88 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 29% / 13% / 17% |
| rank IC (1 session ahead), mean | 0.0022 |
| IC information ratio, annualised | 1.42 |
| IC t-stat (Newey-West, 10 lags) | 4.39 |
| years with positive IC | 90% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0021 / 4.38 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.56 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.56 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.65 |
| Sharpe, net of 5 bps/side, best-gross half-life | -4.76 |
| Sharpe, net, traded one session later | -0.62 |
| Sharpe, net of the cost model ($100M) | -2.45 |
| annual return, net of 5 bps | -0.96% |
| daily turnover | 12.3% |
| cost-model cost a year | 4.28% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.13% / 0.71% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 98% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.95.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.99 | 0.98 |
| best-gross half-life | 2 | 10 |
| Sharpe, gross, unsmoothed | 0.84 | 0.79 |
| residual Sharpe after momentum and reversal | 1.05 | 1.08 |
| Sharpe, gross, returns clipped at ±30% | 1.06 | 1.04 |
| rank IC x 100 | 0.22 | 0.23 |
| IC t-stat | 4.39 | 4.27 |
| P&L t-stat, gross, unsmoothed | 2.56 | 2.48 |
| Sharpe, gross, best-net half-life | 0.56 | 0.62 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.65 | -0.49 |
| best-net half-life | 60 | 60 |
| style R² | 0.08 | 0.13 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=2) | 0.99 | **1.05** | -0.00 | -0.02 | 0.00 |
| unsmoothed (h0) | 0.84 | 0.90 | -0.00 | -0.02 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.01 | -0.03 | -0.09 | 0.03 | 0.04 | -0.05 | 0.15 | 0.12 | 0.09 | 0.14 | -0.06 | -0.04 | 0.05 | -0.02 | 0.03 | 0.08 | -0.81 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -9.38 | 0.84 | -10.55% | 11.25% | 89.3% |
| 2 | -4.76 | 0.99 | -5.73% | 6.68% | 53.0% |
| 5 | -3.03 | 0.98 | -3.64% | 4.58% | 36.3% |
| 10 | -1.98 | 0.97 | -2.41% | 3.35% | 26.6% |
| 20 | -1.24 | 0.88 | -1.58% | 2.44% | 19.4% |
| 40 | -0.80 | 0.68 | -1.11% | 1.81% | 14.4% |
| 60 | -0.65 | 0.56 | -0.96% | 1.55% | 12.3% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.22 | 0.12 | 0.12 | 0.17 | 0.09 | 0.04 | 0.04 | 0.09 | -0.01 | -0.02 | 0.01 | 0.01 | -0.01 | 0.01 | 0.04 | 0.09 | 0.13 | 0.13 | 0.11 | 0.12 |

## By year

Sharpe gross / net at the best-gross half-life (h=2), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.20 | 0.71 | -5.74 | 0.05 | -11.81 | 0.28 | -0.79 |
| 2013 | 0.17 | 0.68 | -6.48 | 0.41 | -13.47 | 0.11 | -1.63 |
| 2014 | 0.45 | 1.15 | -5.59 | 1.81 | -9.40 | 0.51 | -0.44 |
| 2015 | -0.06 | -0.11 | -6.38 | 0.11 | -10.42 | -0.24 | -1.62 |
| 2016 | 0.36 | 2.22 | -4.16 | 2.64 | -7.79 | 0.60 | -1.05 |
| 2017 | 0.06 | 1.52 | -5.76 | 0.64 | -11.35 | 1.68 | 0.01 |
| 2018 | 0.48 | 2.83 | -3.38 | 1.96 | -9.01 | 0.55 | -0.71 |
| 2019 | 0.25 | 0.92 | -5.48 | -0.04 | -11.49 | -0.07 | -1.66 |
| 2020 | 0.12 | 1.10 | -2.55 | 1.16 | -5.61 | 1.62 | 0.73 |
| 2021 | 0.10 | -0.47 | -5.47 | -0.35 | -9.63 | 0.34 | -0.65 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=2), gross Sharpe 0.99

- Top 1% of name-days: 29% of the gross P&L (13% of the absolute contributions); top 10 names: 17%.
- Returns clipped at ±30%: gross Sharpe 1.06 (return a year 1.20% against 1.19%).
- Against the market: long side 0.68% a year (Sharpe 0.95), short side 0.52% (Sharpe 0.67; positive = its names lagged the market); long share 57%. Raw: long 8.56%, short -7.36%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 50% | 0.60% | 0.73 | 0.32 |
| mid | 25% | 0.30% | 0.42 | 0.34 |
| high | 25% | 0.29% | 0.42 | 0.34 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ICPT@2012-10-11 | ICPT | 0.035% | 3.0% | 2013 |
| TGTX@2013-05-30 | TGTX | 0.035% | 2.9% | 1563 |
| BCRX@2004-01-02 | BCRX | 0.035% | 2.9% | 987 |
| ZONA@2004-01-02 | RPRX | 0.033% | 2.7% | 674 |
| ARIA@2004-01-02 |  | 0.033% | 2.7% | 1253 |
| CVEw@2009-11-17 | CVE | 0.031% | 2.6% | 2307 |
| AVII@2004-01-02 | SRPT | 0.030% | 2.5% | 2327 |
| CPS@2013-10-17 | CPS | -0.029% | -2.4% | 1428 |
| MAXR@2017-10-10 | MAXR | 0.027% | 2.2% | 756 |
| CODX@2017-07-12 | CODX | -0.026% | -2.2% | 442 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2012-10-11 | ICPT | 0.00115 | 281.1% | 0.3228% | 2.7% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | -0.00155 | 146.0% | -0.2260% | -1.9% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00076 | 295.4% | -0.2259% | -1.9% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00103 | 199.7% | 0.2049% | 1.7% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | 0.00146 | 119.6% | 0.1745% | 1.5% |  |
| 2021-11-29 | KRYS@2017-09-20 | KRYS | 0.00142 | 121.7% | 0.1728% | 1.4% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00088 | 171.6% | 0.1516% | 1.3% |  |
| 2020-12-14 | ARVN@2018-09-27 | ARVN | -0.00159 | 95.1% | -0.1512% | -1.3% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | -0.00148 | 95.2% | -0.1407% | -1.2% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | 0.00106 | 130.0% | 0.1378% | 1.2% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.84

- Top 1% of name-days: 34% of the gross P&L (12% of the absolute contributions); top 10 names: 11%.
- Returns clipped at ±30%: gross Sharpe 0.88 (return a year 0.94% against 0.94%).
- Against the market: long side 0.25% a year (Sharpe 0.37), short side 0.69% (Sharpe 0.98; positive = its names lagged the market); long share 27%. Raw: long 8.14%, short -7.19%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 53% | 0.50% | 0.69 | 0.32 |
| mid | 47% | 0.44% | 0.65 | 0.34 |
| high | 0% | 0.00% | 0.00 | 0.34 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ARIA@2004-01-02 |  | 0.034% | 3.6% | 1249 |
| PRTA@2012-12-21 | PRTA | -0.031% | -3.2% | 1911 |
| ICPT@2012-10-11 | ICPT | 0.027% | 2.8% | 2009 |
| SRNE@2013-10-25 | SRNE | -0.026% | -2.8% | 885 |
| BCRX@2004-01-02 | BCRX | 0.026% | 2.8% | 987 |
| UAUA@2006-02-02 | UAL | -0.026% | -2.7% | 2517 |
| MBI@2004-01-02 | MBI | 0.026% | 2.7% | 2517 |
| UCO@2004-01-02 | AROC | 0.026% | 2.7% | 2011 |
| GDP@2004-01-02 | GDP | 0.025% | 2.6% | 755 |
| KSS@2004-01-02 | KSS | 0.025% | 2.6% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2012-10-11 | ICPT | 0.00082 | 281.1% | 0.2316% | 2.5% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | -0.00112 | 146.0% | -0.1634% | -1.7% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | 0.00103 | 130.0% | 0.1344% | 1.4% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00043 | 295.4% | -0.1277% | -1.4% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | 0.00101 | 119.6% | 0.1211% | 1.3% |  |
| 2020-04-06 | IMMU@2004-01-02 | IMMU | 0.00106 | 99.8% | 0.1059% | 1.1% |  |
| 2012-06-22 | HNR@2004-01-02 | HNR | -0.00113 | 86.9% | -0.0983% | -1.0% |  |
| 2021-06-08 | IPOC@2020-06-12 | CLOV | -0.00112 | 85.8% | -0.0959% | -1.0% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | 0.00063 | 151.2% | 0.0949% | 1.0% |  |
| 2021-01-27 | GME@2004-01-02 | GME | -0.00070 | 134.8% | -0.0943% | -1.0% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.31 | 0.32 | 0.03 |

## Trials

Trials in this window, every evaluation counted: **59,320**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
