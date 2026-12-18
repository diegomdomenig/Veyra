# r2_sh4_svr_trend__sto

SH4: a stock acquiring short sellers underperforms; raw = -T, T = the mean of the daily FINRA logit short ratio q* (minus its daily median over members) over the last s sessions against the mean of the l sessions before them, in units of their sd / sqrt s (sd floored at its 20th percentile across members), clipped to +-5; (s, l) = (21, 126) unless stated; FINRA files and bars through t-1; T of ln(sto) = ln(SV / sh), short volume over shares outstanding, minus its daily median (catalogue variant).

Family SH, catalogue idea SH4; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=5)** | **0.07** |
| Sharpe, gross, unsmoothed | 0.04 |
| Sharpe, gross, after momentum and reversal (h=5 / h0) | 0.01 / -0.00 |
| Sharpe, gross, returns clipped at ±30% (h=5 / h0) | 0.13 / 0.13 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 36% / 12% / -116% |
| rank IC (1 session ahead), mean | 0.0007 |
| IC information ratio, annualised | 0.31 |
| IC t-stat (Newey-West, 10 lags) | 0.96 |
| years with positive IC | 70% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0007 / 0.96 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.13 |
| best-net smoothing half-life (sessions) | 10 |
| Sharpe, gross, best-net half-life | -0.01 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.61 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.65 |
| Sharpe, net, traded one session later | -0.63 |
| Sharpe, net of the cost model ($100M) | -1.21 |
| annual return, net of 5 bps | -0.96% |
| daily turnover | 5.6% |
| cost-model cost a year | 1.64% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.24% / -0.25% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 93% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.87.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.07 | 0.06 |
| best-gross half-life | 5 | 0 |
| Sharpe, gross, unsmoothed | 0.04 | 0.06 |
| residual Sharpe after momentum and reversal | 0.01 | 0.01 |
| Sharpe, gross, returns clipped at ±30% | 0.13 | 0.17 |
| rank IC x 100 | 0.07 | 0.15 |
| IC t-stat | 0.96 | 1.95 |
| P&L t-stat, gross, unsmoothed | 0.13 | 0.20 |
| Sharpe, gross, best-net half-life | -0.01 | -0.03 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.61 | -0.57 |
| best-net half-life | 10 | 10 |
| style R² | 0.34 | 0.24 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=5) | 0.07 | **0.01** | 0.06 | -0.00 | 0.03 |
| unsmoothed (h0) | 0.04 | -0.00 | 0.06 | -0.01 | 0.03 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.00 | -0.04 | 0.30 | -0.04 | 0.04 | 0.06 | 0.25 | -0.01 | 0.18 | -0.42 | -0.19 | -0.21 | -0.31 | -0.24 | 0.16 | 0.34 | -0.33 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.19 | 0.04 | -1.78% | 1.59% | 12.6% |
| 2 | -0.81 | 0.05 | -1.21% | 1.04% | 8.3% |
| 5 | -0.65 | 0.07 | -0.99% | 0.85% | 6.7% |
| 10 | -0.61 | -0.01 | -0.96% | 0.70% | 5.6% |
| 20 | -0.64 | -0.14 | -1.05% | 0.57% | 4.6% |
| 40 | -0.71 | -0.29 | -1.23% | 0.49% | 3.9% |
| 60 | -0.78 | -0.39 | -1.42% | 0.45% | 3.6% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.07 | 0.05 | 0.03 | 0.02 | 0.02 | 0.02 | 0.02 | 0.00 | 0.00 | 0.00 | 0.01 | -0.00 | -0.01 | -0.01 | -0.02 | -0.03 | -0.04 | -0.05 | -0.06 | -0.08 |

## By year

Sharpe gross / net at the best-gross half-life (h=5), unsmoothed (h0) and at the best-net half-life (h=10).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.07 | 0.38 | -0.57 | 0.32 | -1.26 | 0.23 | -0.60 |
| 2013 | 0.16 | 1.39 | 0.12 | 1.05 | -1.02 | 1.14 | 0.04 |
| 2014 | 0.32 | 1.19 | 0.38 | 1.01 | -0.38 | 1.09 | 0.40 |
| 2015 | -0.18 | -1.07 | -2.05 | -1.05 | -2.69 | -1.12 | -1.93 |
| 2016 | 0.26 | -0.80 | -1.72 | -0.13 | -1.70 | -1.21 | -1.98 |
| 2017 | 0.24 | 0.19 | -0.81 | 0.89 | -0.80 | -0.18 | -1.05 |
| 2018 | 0.09 | 0.51 | -0.36 | 0.09 | -1.40 | 0.71 | -0.03 |
| 2019 | 0.07 | -0.11 | -1.03 | -0.35 | -1.92 | -0.11 | -0.90 |
| 2020 | 0.42 | 0.72 | 0.33 | 0.74 | 0.07 | 0.59 | 0.25 |
| 2021 | -0.66 | -1.30 | -1.82 | -1.64 | -2.48 | -1.02 | -1.44 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=5), gross Sharpe 0.07

- Top 1% of name-days: 36% of the gross P&L (12% of the absolute contributions); top 10 names: -116%.
- Returns clipped at ±30%: gross Sharpe 0.13 (return a year 0.19% against 0.11%).
- Against the market: long side 0.37% a year (Sharpe 0.38), short side -0.27% (Sharpe -0.34; positive = its names lagged the market); long share 379%. Raw: long 8.24%, short -8.13%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 179% | 0.19% | 0.18 | 0.33 |
| mid | -151% | -0.16% | -0.17 | 0.33 |
| high | 72% | 0.08% | 0.09 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| APA@2004-01-02 | APA | -0.044% | -40.7% | 2496 |
| STMP@2004-01-02 |  | 0.038% | 35.5% | 2474 |
| AMHC@2004-01-02 | TVTY | 0.037% | 34.1% | 2517 |
| CD@2004-01-02 | CAR | -0.036% | -33.2% | 2517 |
| MGNX@2013-10-10 | MGNX | -0.035% | -31.9% | 1742 |
| OMI@2004-01-02 | OMI | 0.034% | 31.0% | 2367 |
| ICPT@2012-10-11 | ICPT | -0.033% | -30.5% | 2014 |
| CWEI@2004-01-02 |  | -0.031% | -28.3% | 1332 |
| ZGNX@2010-11-23 | ZGNX | -0.030% | -27.4% | 1574 |
| CWH@2016-10-07 | CWH | -0.027% | -24.8% | 1070 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00113 | 281.1% | -0.3166% | -29.3% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00078 | 295.4% | -0.2306% | -21.3% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | -0.00098 | 199.7% | -0.1961% | -18.2% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | -0.00104 | 172.2% | -0.1790% | -16.6% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | -0.00137 | 130.4% | -0.1781% | -16.5% |  |
| 2016-08-08 | MFRM@2011-11-18 | MFRM | 0.00149 | 114.4% | 0.1704% | 15.8% |  |
| 2021-11-29 | KRYS@2017-09-20 | KRYS | -0.00132 | 121.7% | -0.1610% | -14.9% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | -0.00132 | 119.6% | -0.1584% | -14.7% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00077 | 193.5% | -0.1497% | -13.9% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | -0.00102 | 146.0% | -0.1491% | -13.8% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.04

- Top 1% of name-days: -453% of the gross P&L (12% of the absolute contributions); top 10 names: -120%.
- Returns clipped at ±30%: gross Sharpe 0.13 (return a year 0.19% against 0.06%).
- Against the market: long side 0.34% a year (Sharpe 0.37), short side -0.29% (Sharpe -0.37; positive = its names lagged the market); long share 652%. Raw: long 8.21%, short -8.16%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 25% | 0.01% | 0.01 | 0.33 |
| mid | -179% | -0.10% | -0.11 | 0.34 |
| high | 255% | 0.15% | 0.18 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| MGNX@2013-10-10 | MGNX | -0.044% | -76.7% | 1742 |
| APA@2004-01-02 | APA | -0.043% | -74.7% | 2496 |
| STMP@2004-01-02 |  | 0.040% | 70.2% | 2464 |
| NVAX@2004-01-02 | NVAX | 0.036% | 63.2% | 985 |
| OMI@2004-01-02 | OMI | 0.034% | 59.3% | 2367 |
| ICPT@2012-10-11 | ICPT | -0.033% | -58.2% | 2014 |
| TLRY@2018-07-19 | TLRY | -0.031% | -53.7% | 588 |
| AMHC@2004-01-02 | TVTY | 0.030% | 52.3% | 2517 |
| ZGNX@2010-11-23 | ZGNX | -0.030% | -52.1% | 1574 |
| CWEI@2004-01-02 |  | -0.028% | -49.5% | 1309 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00105 | 281.1% | -0.2963% | -52.0% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00094 | 295.4% | -0.2787% | -48.9% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | -0.00092 | 199.7% | -0.1842% | -32.3% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00095 | 193.5% | -0.1838% | -32.2% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | -0.00131 | 130.4% | -0.1710% | -30.0% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | -0.00099 | 172.2% | -0.1699% | -29.8% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | -0.00099 | 170.8% | -0.1696% | -29.7% |  |
| 2016-08-08 | MFRM@2011-11-18 | MFRM | 0.00146 | 114.4% | 0.1673% | 29.3% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | -0.00095 | 146.0% | -0.1386% | -24.3% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | -0.00110 | 119.6% | -0.1310% | -23.0% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.24 | 0.18 | 0.29 |

## Trials

Trials in this window, every evaluation counted: **60,804**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
