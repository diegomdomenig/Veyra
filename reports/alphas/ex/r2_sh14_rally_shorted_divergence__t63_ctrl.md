# r2_sh14_rally_shorted_divergence__t63_ctrl

SH14: a month-long rise with shorting rising into it reverses, one with shorting falling stands; raw = -up * T, up = max(RR_s / (sigma_63 sqrt s), 0) with RR_s the industry-relative (leave-one-out SIC2) log return over s sessions, T = SH4's trend of the daily FINRA logit short ratio q* (mean over the s sessions against the mean of the l sessions before, in units of their sd / sqrt s, clipped to +-5); 0 where RR_s <= 0; (s, l) = (21, 126) unless stated; FINRA files and bars through t-1; Control: -T alone at (s, l) = (63, 252) (SH4's variant, no price condition).

Family SH, catalogue idea SH14; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=40)** | **1.00** |
| Sharpe, gross, unsmoothed | 0.92 |
| Sharpe, gross, after momentum and reversal (h=40 / h0) | 0.87 / 0.81 |
| Sharpe, gross, returns clipped at ±30% (h=40 / h0) | 1.06 / 1.05 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 37% / 12% / 10% |
| rank IC (1 session ahead), mean | 0.0008 |
| IC information ratio, annualised | 0.43 |
| IC t-stat (Newey-West, 10 lags) | 1.30 |
| years with positive IC | 80% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0008 / 1.30 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 3.02 |
| best-net smoothing half-life (sessions) | 40 |
| Sharpe, gross, best-net half-life | 1.00 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.50 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.50 |
| Sharpe, net, traded one session later | 0.49 |
| Sharpe, net of the cost model ($100M) | 0.06 |
| annual return, net of 5 bps | 0.60% |
| daily turnover | 2.7% |
| cost-model cost a year | 0.87% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.43% / 0.78% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 99% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.84.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.00 | 0.75 |
| best-gross half-life | 40 | 0 |
| Sharpe, gross, unsmoothed | 0.92 | 0.75 |
| residual Sharpe after momentum and reversal | 0.87 | 0.71 |
| Sharpe, gross, returns clipped at ±30% | 1.06 | 0.86 |
| rank IC x 100 | 0.08 | 0.12 |
| IC t-stat | 1.30 | 1.54 |
| P&L t-stat, gross, unsmoothed | 3.02 | 2.41 |
| Sharpe, gross, best-net half-life | 1.00 | 0.71 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.50 | 0.32 |
| best-net half-life | 40 | 40 |
| style R² | 0.10 | 0.18 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=40) | 1.00 | **0.87** | 0.04 | 0.04 | 0.03 |
| unsmoothed (h0) | 0.92 | 0.81 | 0.03 | 0.03 | 0.02 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.07 | -0.05 | 0.07 | -0.03 | 0.02 | 0.13 | 0.09 | -0.14 | -0.08 | 0.10 | -0.07 | 0.00 | -0.06 | 0.01 | 0.07 | 0.10 | 0.39 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.01 | 0.92 | 0.01% | 0.83% | 6.6% |
| 2 | 0.16 | 0.85 | 0.19% | 0.56% | 4.4% |
| 5 | 0.22 | 0.83 | 0.25% | 0.47% | 3.7% |
| 10 | 0.29 | 0.86 | 0.34% | 0.42% | 3.3% |
| 20 | 0.40 | 0.94 | 0.48% | 0.38% | 3.0% |
| 40 | 0.50 | 1.00 | 0.60% | 0.34% | 2.7% |
| 60 | 0.49 | 0.97 | 0.59% | 0.33% | 2.6% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.08 | 0.07 | 0.07 | 0.06 | 0.06 | 0.06 | 0.06 | 0.06 | 0.06 | 0.06 | 0.06 | 0.06 | 0.06 | 0.06 | 0.06 | 0.05 | 0.05 | 0.05 | 0.05 | 0.05 |

## By year

Sharpe gross / net at the best-gross half-life (h=40), unsmoothed (h0) and at the best-net half-life (h=40).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.12 | 2.34 | 1.76 | 1.49 | 0.27 | 2.34 | 1.76 |
| 2013 | 0.15 | -0.83 | -1.43 | 0.24 | -1.05 | -0.83 | -1.43 |
| 2014 | 0.36 | 0.33 | -0.26 | 1.47 | 0.25 | 0.33 | -0.26 |
| 2015 | -0.21 | -0.85 | -1.48 | -1.05 | -2.10 | -0.85 | -1.48 |
| 2016 | 0.14 | 1.90 | 1.41 | 1.92 | 0.98 | 1.90 | 1.41 |
| 2017 | -0.16 | 2.16 | 1.62 | 0.92 | -0.12 | 2.16 | 1.62 |
| 2018 | 0.10 | 0.66 | 0.10 | 1.29 | 0.24 | 0.66 | 0.10 |
| 2019 | 0.00 | 1.27 | 0.71 | 0.47 | -0.50 | 1.27 | 0.71 |
| 2020 | 0.17 | 0.59 | 0.25 | 0.69 | 0.15 | 0.59 | 0.25 |
| 2021 | 0.07 | 2.34 | 1.88 | 2.06 | 1.28 | 2.34 | 1.88 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=40), gross Sharpe 1.00

- Top 1% of name-days: 37% of the gross P&L (12% of the absolute contributions); top 10 names: 10%.
- Returns clipped at ±30%: gross Sharpe 1.06 (return a year 1.23% against 1.19%).
- Against the market: long side 0.43% a year (Sharpe 0.59), short side 0.78% (Sharpe 1.20; positive = its names lagged the market); long share 35%. Raw: long 8.28%, short -7.09%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -5% | -0.06% | -0.08 | 0.32 |
| mid | 61% | 0.73% | 0.93 | 0.34 |
| high | 44% | 0.53% | 0.83 | 0.34 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| CWEI@2004-01-02 |  | 0.045% | 3.7% | 1340 |
| IMMU@2004-01-02 |  | 0.030% | 2.6% | 926 |
| MGNX@2013-10-10 | MGNX | 0.030% | 2.5% | 1742 |
| CDIS@2004-01-02 | HLX | -0.030% | -2.5% | 1968 |
| ACAD@2004-05-27 | ACAD | -0.027% | -2.3% | 2245 |
| RDFN@2017-07-28 | RDFN | 0.026% | 2.2% | 861 |
| CROX@2006-02-08 | CROX | 0.025% | 2.1% | 2517 |
| YELL@2004-01-02 | YRCW | 0.025% | 2.1% | 1386 |
| SSTK@2012-10-11 | SSTK | 0.024% | 2.0% | 2055 |
| CLR@2007-05-15 | CLR | -0.024% | -2.0% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00094 | 230.9% | 0.2159% | 1.8% |  |
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00061 | 281.1% | -0.1714% | -1.4% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00058 | 295.4% | -0.1701% | -1.4% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | -0.00112 | 145.0% | -0.1626% | -1.4% |  |
| 2019-08-05 | ALLK@2018-07-19 | ALLK | -0.00132 | 110.5% | -0.1456% | -1.2% |  |
| 2014-10-06 | SOLR@2008-07-24 | GTAT | 0.00133 | -92.8% | -0.1235% | -1.0% | yes |
| 2015-09-16 | ITCI@2014-01-31 | ITCI | 0.00137 | 86.9% | 0.1188% | 1.0% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | 0.00067 | 170.8% | 0.1141% | 1.0% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00057 | 199.7% | 0.1135% | 1.0% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | 0.00076 | 146.0% | 0.1113% | 0.9% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.92

- Top 1% of name-days: 0% of the gross P&L (11% of the absolute contributions); top 10 names: 4%.
- Returns clipped at ±30%: gross Sharpe 1.05 (return a year 1.20% against 1.09%).
- Against the market: long side 0.51% a year (Sharpe 0.78), short side 0.60% (Sharpe 0.93; positive = its names lagged the market); long share 46%. Raw: long 8.36%, short -7.27%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -12% | -0.13% | -0.18 | 0.32 |
| mid | 51% | 0.56% | 0.77 | 0.34 |
| high | 61% | 0.67% | 1.05 | 0.34 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| CLR@2007-05-15 | CLR | -0.036% | -3.3% | 2517 |
| IMMU@2004-01-02 |  | 0.031% | 2.9% | 926 |
| X@2004-01-02 | X | 0.029% | 2.7% | 2517 |
| IRBT@2005-11-09 | IRBT | -0.027% | -2.4% | 2517 |
| SGMS@2004-01-02 | SGMS | -0.025% | -2.3% | 2517 |
| ESPR@2013-06-26 | ESPR | -0.023% | -2.1% | 1762 |
| YELL@2004-01-02 | YRCW | 0.023% | 2.1% | 1386 |
| DDS@2004-01-02 | DDS | 0.022% | 2.0% | 2517 |
| CCw@2015-06-19 | CC | 0.022% | 2.0% | 1385 |
| MGNX@2013-10-10 | MGNX | 0.022% | 2.0% | 1742 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00058 | 295.4% | -0.1700% | -1.6% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00085 | 193.5% | -0.1638% | -1.5% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00063 | 230.9% | 0.1456% | 1.3% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00079 | 171.6% | -0.1359% | -1.2% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | 0.00077 | 170.8% | 0.1313% | 1.2% |  |
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00044 | 281.1% | -0.1227% | -1.1% |  |
| 2021-11-29 | KRYS@2017-09-20 | KRYS | -0.00094 | 121.7% | -0.1144% | -1.0% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | -0.00076 | 145.0% | -0.1105% | -1.0% |  |
| 2019-08-05 | ALLK@2018-07-19 | ALLK | -0.00099 | 110.5% | -0.1093% | -1.0% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | 0.00082 | 130.0% | 0.1065% | 1.0% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.10 | 0.10 | 0.19 |

## Trials

Trials in this window, every evaluation counted: **53,356**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
