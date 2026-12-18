# r2_ps55_rev_gate_illiq_shock__1530_iprev_k1

__1530_gate_iprev with k = 1 (day t to 15:30 alone).

Family PS, catalogue idea PS55; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=2)** | **2.33** |
| Sharpe, gross, unsmoothed | 2.27 |
| Sharpe, gross, after momentum and reversal (h=2 / h0) | 2.29 / 2.26 |
| Sharpe, gross, returns clipped at ±30% (h=2 / h0) | 2.39 / 2.38 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 38% / 13% / 5% |
| rank IC (1 session ahead), mean | 0.0044 |
| IC information ratio, annualised | 3.02 |
| IC t-stat (Newey-West, 10 lags) | 8.74 |
| years with positive IC | 100% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0044 / 8.74 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 7.02 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.92 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.79 |
| Sharpe, net of 5 bps/side, best-gross half-life | -6.42 |
| Sharpe, net, traded one session later | -0.93 |
| Sharpe, net of the cost model ($100M) | -3.80 |
| annual return, net of 5 bps | -1.18% |
| daily turnover | 18.3% |
| cost-model cost a year | 6.88% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.72% / 0.66% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 98% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.97.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 2.33 | 2.20 |
| best-gross half-life | 2 | 0 |
| Sharpe, gross, unsmoothed | 2.27 | 2.20 |
| residual Sharpe after momentum and reversal | 2.29 | 2.18 |
| Sharpe, gross, returns clipped at ±30% | 2.39 | 2.29 |
| rank IC x 100 | 0.44 | 0.46 |
| IC t-stat | 8.74 | 8.41 |
| P&L t-stat, gross, unsmoothed | 7.02 | 6.61 |
| Sharpe, gross, best-net half-life | 0.92 | 0.78 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.79 | -0.86 |
| best-net half-life | 60 | 60 |
| style R² | 0.05 | 0.06 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=2) | 2.33 | **2.29** | -0.02 | 0.04 | 0.02 |
| unsmoothed (h0) | 2.27 | 2.26 | -0.02 | 0.02 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.02 | 0.02 | 0.07 | -0.07 | 0.00 | 0.07 | -0.13 | 0.01 | -0.08 | -0.01 | 0.10 | 0.11 | 0.04 | 0.09 | -0.03 | 0.05 | -0.74 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -13.24 | 2.27 | -14.03% | 16.18% | 128.4% |
| 2 | -6.42 | 2.33 | -7.61% | 10.13% | 80.4% |
| 5 | -4.05 | 1.91 | -4.85% | 6.90% | 54.7% |
| 10 | -2.76 | 1.51 | -3.40% | 5.01% | 39.8% |
| 20 | -1.80 | 1.20 | -2.33% | 3.64% | 28.9% |
| 40 | -1.11 | 1.00 | -1.55% | 2.70% | 21.4% |
| 60 | -0.79 | 0.92 | -1.18% | 2.31% | 18.3% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.44 | 0.20 | 0.09 | 0.02 | 0.06 | -0.03 | 0.01 | 0.02 | -0.01 | -0.08 | 0.02 | 0.01 | -0.04 | -0.04 | 0.00 | -0.01 | -0.01 | 0.01 | -0.05 | -0.05 |

## By year

Sharpe gross / net at the best-gross half-life (h=2), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.64 | 4.14 | -6.42 | 3.33 | -14.60 | 0.35 | -1.64 |
| 2013 | 0.40 | 3.74 | -7.18 | 2.43 | -17.40 | 0.47 | -1.91 |
| 2014 | 0.52 | 4.39 | -6.38 | 4.21 | -13.81 | 2.29 | 0.79 |
| 2015 | 0.55 | 1.32 | -7.78 | 2.48 | -13.74 | -0.60 | -2.49 |
| 2016 | 0.19 | 1.76 | -6.07 | 1.06 | -14.27 | 3.07 | 1.21 |
| 2017 | 0.60 | 3.18 | -8.29 | 3.57 | -16.35 | 1.57 | -0.65 |
| 2018 | 0.31 | 2.28 | -7.45 | 1.84 | -15.89 | 0.90 | -1.18 |
| 2019 | 0.33 | 1.48 | -9.12 | 0.68 | -16.36 | -0.22 | -1.89 |
| 2020 | 0.59 | 2.32 | -3.34 | 2.66 | -7.74 | 0.48 | -0.91 |
| 2021 | 0.30 | 0.68 | -6.96 | 1.53 | -11.09 | 0.98 | -0.29 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=2), gross Sharpe 2.33

- Top 1% of name-days: 38% of the gross P&L (13% of the absolute contributions); top 10 names: 5%.
- Returns clipped at ±30%: gross Sharpe 2.39 (return a year 2.70% against 2.77%).
- Against the market: long side 1.37% a year (Sharpe 1.71), short side 1.40% (Sharpe 2.04; positive = its names lagged the market); long share 49%. Raw: long 9.24%, short -6.48%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 57% | 1.57% | 1.95 | 0.33 |
| mid | 26% | 0.73% | 0.98 | 0.34 |
| high | 17% | 0.47% | 0.73 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ICPT@2012-10-11 | ICPT | 0.045% | 1.6% | 2014 |
| IMMU@2004-01-02 |  | -0.038% | -1.4% | 924 |
| SIG@2004-11-16 | SIG | -0.038% | -1.4% | 2517 |
| OSTK@2004-01-02 | OSTK | 0.037% | 1.4% | 2181 |
| ISIS@2004-01-02 | IONS | -0.036% | -1.3% | 2517 |
| SNTA@2007-02-06 | MDGL | 0.035% | 1.3% | 1319 |
| SGMS@2004-01-02 | SGMS | 0.033% | 1.2% | 2517 |
| WPXw@2011-12-12 |  | 0.033% | 1.2% | 1957 |
| ZONA@2004-01-02 | RPRX | 0.033% | 1.2% | 674 |
| VVI@2004-01-02 | VVI | 0.029% | 1.0% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2012-10-11 | ICPT | 0.00122 | 281.1% | 0.3431% | 1.2% |  |
| 2020-03-19 | GES@2004-01-02 | GES | 0.00184 | 124.5% | 0.2296% | 0.8% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | 0.00148 | 146.0% | 0.2155% | 0.8% |  |
| 2021-06-08 | IPOC@2020-06-12 | CLOV | 0.00211 | 85.8% | 0.1807% | 0.7% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00110 | 145.0% | 0.1600% | 0.6% |  |
| 2020-09-14 | IMMU@2004-01-02 | IMMU | -0.00149 | 98.0% | -0.1462% | -0.5% |  |
| 2015-10-29 | ZONA@2004-01-02 | RPRX | -0.00261 | -55.6% | 0.1451% | 0.5% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | 0.00121 | 119.6% | 0.1443% | 0.5% |  |
| 2020-04-06 | IMMU@2004-01-02 | IMMU | -0.00132 | 99.8% | -0.1321% | -0.5% |  |
| 2020-03-19 | GIII@2004-01-02 | GIII | 0.00188 | 69.1% | 0.1302% | 0.5% |  |

### Book at the unsmoothed (h=0), gross Sharpe 2.27

- Top 1% of name-days: 33% of the gross P&L (11% of the absolute contributions); top 10 names: 5%.
- Returns clipped at ±30%: gross Sharpe 2.38 (return a year 2.42% against 2.40%).
- Against the market: long side 1.00% a year (Sharpe 1.51), short side 1.41% (Sharpe 2.27; positive = its names lagged the market); long share 41%. Raw: long 8.88%, short -6.48%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 67% | 1.62% | 2.24 | 0.33 |
| mid | 14% | 0.34% | 0.50 | 0.34 |
| high | 19% | 0.45% | 0.76 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| WPXw@2011-12-12 |  | 0.043% | 1.8% | 1953 |
| ICPT@2012-10-11 | ICPT | 0.037% | 1.5% | 2009 |
| IMMU@2004-01-02 |  | -0.035% | -1.5% | 920 |
| UNT@2004-01-02 | UNT | -0.030% | -1.2% | 1929 |
| ARIA@2004-01-02 |  | 0.025% | 1.1% | 1249 |
| ECYT@2011-02-04 |  | 0.025% | 1.0% | 979 |
| NTLA@2016-05-06 | NTLA | 0.024% | 1.0% | 1048 |
| SCHN@2004-01-02 | SCHN | 0.024% | 1.0% | 2517 |
| OIS@2004-01-02 | OIS | -0.024% | -1.0% | 2075 |
| CARA@2014-01-31 | CARA | 0.024% | 1.0% | 1382 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2012-10-11 | ICPT | 0.00083 | 281.1% | 0.2330% | 1.0% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | -0.00087 | 199.7% | -0.1744% | -0.7% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00099 | 171.6% | -0.1697% | -0.7% |  |
| 2020-03-19 | GES@2004-01-02 | GES | 0.00131 | 124.5% | 0.1625% | 0.7% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | -0.00090 | 168.1% | -0.1518% | -0.6% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00045 | 230.9% | 0.1050% | 0.4% |  |
| 2020-04-06 | IMMU@2004-01-02 | IMMU | -0.00102 | 99.8% | -0.1016% | -0.4% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | -0.00078 | 130.4% | -0.1012% | -0.4% |  |
| 2021-06-08 | IPOC@2020-06-12 | CLOV | 0.00113 | 85.8% | 0.0966% | 0.4% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | 0.00064 | 151.2% | 0.0961% | 0.4% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.77 | 0.35 | 0.26 |

## Trials

Trials in this window, every evaluation counted: **59,992**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
