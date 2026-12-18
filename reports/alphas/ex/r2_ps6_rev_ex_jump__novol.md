# r2_ps6_rev_ex_jump__novol

PS6 main without the volume condition (jumps = |z| > 3 alone).

Family PS, catalogue idea PS6; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=5)** | **0.71** |
| Sharpe, gross, unsmoothed | 0.62 |
| Sharpe, gross, after momentum and reversal (h=5 / h0) | 0.53 / 0.32 |
| Sharpe, gross, returns clipped at ±30% (h=5 / h0) | 0.74 / 0.64 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 77% / 12% / 8% |
| rank IC (1 session ahead), mean | -0.0007 |
| IC information ratio, annualised | -0.20 |
| IC t-stat (Newey-West, 10 lags) | -0.63 |
| years with positive IC | 40% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | -0.0007 / -0.63 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.83 |
| best-net smoothing half-life (sessions) | 20 |
| Sharpe, gross, best-net half-life | 0.49 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.23 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.62 |
| Sharpe, net, traded one session later | -0.28 |
| Sharpe, net of the cost model ($100M) | -1.13 |
| annual return, net of 5 bps | -0.61% |
| daily turnover | 13.1% |
| cost-model cost a year | 4.00% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.83% / 0.46% |
| beta to the equal-weighted market | 0.02 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.86.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.71 | 0.50 |
| best-gross half-life | 5 | 0 |
| Sharpe, gross, unsmoothed | 0.62 | 0.50 |
| residual Sharpe after momentum and reversal | 0.53 | 0.21 |
| Sharpe, gross, returns clipped at ±30% | 0.74 | 0.52 |
| rank IC x 100 | -0.07 | 0.03 |
| IC t-stat | -0.63 | 0.20 |
| P&L t-stat, gross, unsmoothed | 1.83 | 1.57 |
| Sharpe, gross, best-net half-life | 0.49 | 0.32 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.23 | -0.23 |
| best-net half-life | 20 | 20 |
| style R² | 0.43 | 0.32 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=5) | 0.71 | **0.53** | -0.11 | 0.26 | 0.21 |
| unsmoothed (h0) | 0.62 | 0.32 | -0.02 | 0.29 | 0.19 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.16 | 0.25 | -0.00 | -0.07 | 0.05 | 0.14 | -0.50 | -0.24 | -0.22 | -0.32 | 0.24 | 0.27 | 0.16 | 0.18 | -0.17 | 0.43 | -0.32 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -2.40 | 0.62 | -6.02% | 7.32% | 58.1% |
| 2 | -1.11 | 0.67 | -2.73% | 4.13% | 32.8% |
| 5 | -0.62 | 0.71 | -1.50% | 2.96% | 23.5% |
| 10 | -0.33 | 0.68 | -0.80% | 2.22% | 17.6% |
| 20 | -0.23 | 0.49 | -0.61% | 1.65% | 13.1% |
| 40 | -0.25 | 0.25 | -0.73% | 1.23% | 9.7% |
| 60 | -0.29 | 0.12 | -0.92% | 1.05% | 8.3% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.07 | 0.00 | -0.01 | -0.08 | -0.11 | -0.10 | -0.09 | -0.06 | -0.01 | 0.08 | 0.05 | 0.04 | 0.03 | -0.03 | -0.06 | -0.08 | -0.14 | -0.18 | -0.18 | -0.12 |

## By year

Sharpe gross / net at the best-gross half-life (h=5), unsmoothed (h0) and at the best-net half-life (h=20).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.05 | 1.09 | -0.97 | 2.14 | -3.27 | 1.89 | 0.91 |
| 2013 | 0.41 | 1.88 | -0.60 | 3.57 | -2.53 | 0.79 | -0.43 |
| 2014 | -0.12 | -0.09 | -1.77 | 0.02 | -4.66 | -0.69 | -1.58 |
| 2015 | -0.21 | 0.11 | -1.29 | 0.63 | -3.19 | -0.84 | -1.50 |
| 2016 | -0.62 | 0.51 | -1.14 | -0.93 | -5.10 | 1.34 | 0.39 |
| 2017 | 0.32 | 2.61 | 0.70 | 1.99 | -2.82 | 1.66 | 0.63 |
| 2018 | -0.10 | 0.38 | -1.50 | 0.44 | -3.87 | -0.02 | -0.92 |
| 2019 | -0.51 | 1.98 | 0.29 | -0.27 | -4.34 | 2.20 | 1.31 |
| 2020 | -0.04 | 0.00 | -0.70 | 0.55 | -0.86 | -0.12 | -0.51 |
| 2021 | 0.10 | 0.93 | -0.05 | 0.62 | -1.72 | 0.60 | 0.01 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=5), gross Sharpe 0.71

- Top 1% of name-days: 77% of the gross P&L (12% of the absolute contributions); top 10 names: 8%.
- Returns clipped at ±30%: gross Sharpe 0.74 (return a year 1.76% against 1.71%).
- Against the market: long side 1.08% a year (Sharpe 0.84), short side 0.64% (Sharpe 0.51; positive = its names lagged the market); long share 63%. Raw: long 8.95%, short -7.24%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 4% | 0.07% | 0.07 | 0.34 |
| mid | 52% | 0.88% | 0.81 | 0.34 |
| high | 44% | 0.76% | 0.70 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| MGNX@2013-10-10 | MGNX | 0.058% | 3.4% | 1742 |
| ICPT@2012-10-11 | ICPT | -0.046% | -2.7% | 2014 |
| GME@2004-01-02 | GME | 0.038% | 2.2% | 2285 |
| CRBP@2015-04-16 | CRBP | 0.031% | 1.8% | 859 |
| OMI@2004-01-02 | OMI | 0.027% | 1.6% | 2367 |
| LRN@2007-12-13 | LRN | -0.027% | -1.6% | 2517 |
| SNTA@2007-02-06 | MDGL | 0.027% | 1.6% | 1319 |
| RAD@2004-01-02 | RAD | 0.026% | 1.5% | 1488 |
| UAUA@2006-02-02 | UAL | 0.025% | 1.5% | 2517 |
| IPOC@2020-06-12 | CLOV | -0.025% | -1.5% | 128 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00145 | 281.1% | -0.4085% | -2.4% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00125 | 230.9% | 0.2890% | 1.7% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00125 | 171.6% | 0.2147% | 1.3% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | -0.00106 | 199.7% | -0.2111% | -1.2% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | 0.00113 | 172.2% | 0.1952% | 1.1% |  |
| 2021-01-27 | GME@2004-01-02 | GME | 0.00137 | 134.8% | 0.1848% | 1.1% |  |
| 2013-07-15 | LEAP@2005-06-29 | LEAP | -0.00156 | 112.4% | -0.1748% | -1.0% |  |
| 2012-01-09 | INHX@2004-06-04 | INHX | 0.00119 | 140.1% | 0.1673% | 1.0% |  |
| 2021-10-08 | CCXI@2012-02-08 | CCXI | -0.00167 | 96.0% | -0.1598% | -0.9% |  |
| 2020-09-08 | CRBP@2015-04-16 | CRBP | -0.00201 | -75.9% | 0.1527% | 0.9% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.62

- Top 1% of name-days: 69% of the gross P&L (12% of the absolute contributions); top 10 names: 5%.
- Returns clipped at ±30%: gross Sharpe 0.64 (return a year 1.56% against 1.54%).
- Against the market: long side 0.84% a year (Sharpe 0.64), short side 0.70% (Sharpe 0.54; positive = its names lagged the market); long share 54%. Raw: long 8.72%, short -7.18%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 9% | 0.14% | 0.13 | 0.34 |
| mid | 40% | 0.62% | 0.55 | 0.34 |
| high | 51% | 0.79% | 0.75 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| MGNX@2013-10-10 | MGNX | 0.036% | 2.3% | 1742 |
| OSTK@2004-01-02 | OSTK | 0.033% | 2.1% | 2180 |
| CHRS@2014-11-06 | CHRS | 0.032% | 2.1% | 1491 |
| CD@2004-01-02 | CAR | -0.031% | -2.0% | 2517 |
| HOLI@2008-08-01 | HOLI | 0.030% | 2.0% | 2390 |
| WVE@2015-11-11 | WVE | 0.029% | 1.9% | 632 |
| ICPT@2012-10-11 | ICPT | -0.029% | -1.9% | 2013 |
| KRA@2009-12-17 | KRA | -0.027% | -1.7% | 2517 |
| HA@2004-01-02 | HA | -0.027% | -1.7% | 2370 |
| TRIP@2011-12-21 | TRIP | 0.026% | 1.7% | 2266 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00074 | 281.1% | -0.2092% | -1.4% |  |
| 2021-11-29 | KRYS@2017-09-20 | KRYS | -0.00139 | 121.7% | -0.1686% | -1.1% |  |
| 2020-04-06 | IMMU@2004-01-02 | IMMU | -0.00156 | 99.8% | -0.1559% | -1.0% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00090 | 171.6% | 0.1541% | 1.0% |  |
| 2012-01-09 | INHX@2004-06-04 | INHX | 0.00093 | 140.1% | 0.1308% | 0.8% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | 0.00085 | 146.0% | 0.1247% | 0.8% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | -0.00060 | 199.7% | -0.1201% | -0.8% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | -0.00126 | 95.2% | -0.1200% | -0.8% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00080 | 145.0% | 0.1165% | 0.8% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00046 | 230.9% | 0.1051% | 0.7% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.41 | -0.03 | 0.24 |

## Trials

Trials in this window, every evaluation counted: **9,424**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
