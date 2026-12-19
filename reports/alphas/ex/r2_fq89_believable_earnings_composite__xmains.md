# r2_fq89_believable_earnings_composite__xmains

Doubt test: the composite at equal FQ2, FQ86 and FQ88 mains ((CFO + R&D) / A_lag, F-score level quantities, QMJ profitability leg), rank residual.

Family FU-Q, catalogue idea FQ89; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **-0.24** |
| Sharpe, gross, unsmoothed | -0.29 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | -0.08 / -0.16 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | -0.22 / -0.23 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -32% / 11% / -48% |
| rank IC (1 session ahead), mean | 0.0004 |
| IC information ratio, annualised | 0.16 |
| IC t-stat (Newey-West, 10 lags) | 0.48 |
| years with positive IC | 70% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0004 / 0.48 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.90 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | -0.24 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.56 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.56 |
| Sharpe, net, traded one session later | -0.56 |
| Sharpe, net of the cost model ($100M) | -0.83 |
| annual return, net of 5 bps | -0.91% |
| daily turnover | 2.1% |
| cost-model cost a year | 0.71% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.16% / -0.57% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 76% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.70.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | -0.24 | -0.16 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | -0.29 | -0.23 |
| residual Sharpe after momentum and reversal | -0.08 | 0.02 |
| Sharpe, gross, returns clipped at ±30% | -0.22 | -0.07 |
| rank IC x 100 | 0.04 | 0.30 |
| IC t-stat | 0.48 | 2.20 |
| P&L t-stat, gross, unsmoothed | -0.90 | -0.69 |
| Sharpe, gross, best-net half-life | -0.24 | -0.16 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.56 | -0.33 |
| best-net half-life | 60 | 60 |
| style R² | 0.42 | 0.73 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | -0.24 | **-0.08** | -0.13 | -0.02 | 0.14 |
| unsmoothed (h0) | -0.29 | -0.16 | -0.14 | -0.00 | 0.13 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.09 | 0.04 | -0.37 | -0.08 | 0.07 | -0.23 | -0.32 | 0.06 | -0.27 | 0.04 | 0.37 | 0.24 | 0.41 | 0.30 | -0.34 | 0.42 | -0.80 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.69 | -0.29 | -1.17% | 0.42% | 3.4% |
| 2 | -0.65 | -0.31 | -1.10% | 0.33% | 2.6% |
| 5 | -0.65 | -0.32 | -1.09% | 0.30% | 2.4% |
| 10 | -0.65 | -0.33 | -1.09% | 0.29% | 2.3% |
| 20 | -0.64 | -0.32 | -1.06% | 0.27% | 2.2% |
| 40 | -0.59 | -0.28 | -0.96% | 0.26% | 2.1% |
| 60 | -0.56 | -0.24 | -0.91% | 0.26% | 2.1% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.04 | 0.04 | 0.04 | 0.04 | 0.04 | 0.05 | 0.05 | 0.05 | 0.05 | 0.04 | 0.04 | 0.04 | 0.04 | 0.03 | 0.04 | 0.04 | 0.04 | 0.04 | 0.04 | 0.03 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.13 | 0.30 | -0.13 | -0.04 | -0.62 | 0.30 | -0.13 |
| 2013 | 0.22 | 0.08 | -0.40 | -0.20 | -0.81 | 0.08 | -0.40 |
| 2014 | 0.16 | -1.09 | -1.55 | -0.84 | -1.44 | -1.09 | -1.55 |
| 2015 | 0.16 | 0.55 | 0.15 | 0.23 | -0.24 | 0.55 | 0.15 |
| 2016 | 0.22 | 0.77 | 0.45 | 0.80 | 0.40 | 0.77 | 0.45 |
| 2017 | -0.13 | -1.27 | -1.60 | -1.27 | -1.69 | -1.27 | -1.60 |
| 2018 | -0.04 | -0.39 | -0.72 | -0.30 | -0.74 | -0.39 | -0.72 |
| 2019 | 0.09 | 0.44 | 0.08 | 0.56 | 0.08 | 0.44 | 0.08 |
| 2020 | -0.80 | -1.90 | -2.11 | -1.93 | -2.20 | -1.90 | -2.11 |
| 2021 | 0.41 | 1.14 | 0.87 | 0.96 | 0.63 | 1.14 | 0.87 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe -0.24

- Top 1% of name-days: -32% of the gross P&L (11% of the absolute contributions); top 10 names: -48%.
- Returns clipped at ±30%: gross Sharpe -0.22 (return a year -0.36% against -0.40%).
- Against the market: long side 0.16% a year (Sharpe 0.16), short side -0.57% (Sharpe -0.47; positive = its names lagged the market); long share -39%. Raw: long 8.03%, short -8.43%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -87% | 0.35% | 0.40 | 0.32 |
| mid | 76% | -0.30% | -0.38 | 0.33 |
| high | 112% | -0.44% | -0.55 | 0.35 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| STRP@2013-08-01 |  | 0.057% | -14.2% | 565 |
| CD@2004-01-02 | CAR | 0.053% | -13.2% | 2517 |
| DDS@2004-01-02 | DDS | 0.049% | -12.3% | 2517 |
| CDN@2004-01-02 | CDNS | -0.048% | 12.1% | 2517 |
| TSLA@2010-06-29 | TSLA | -0.045% | 11.4% | 2478 |
| NFLX@2004-01-02 | NFLX | 0.042% | -10.6% | 2517 |
| ROKU@2017-09-28 | ROKU | 0.041% | -10.4% | 789 |
| AXSM@2015-11-19 | AXSM | 0.041% | -10.4% | 695 |
| BE@2018-07-25 | BE | 0.040% | -10.0% | 537 |
| CPRT@2004-01-02 | CPRT | -0.039% | 9.9% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2017-04-10 | STRP@2013-08-01 | STRP | 0.00153 | 151.2% | 0.2314% | -5.8% |  |
| 2021-11-02 | CD@2004-01-02 | CAR | 0.00162 | 108.3% | 0.1760% | -4.4% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00091 | 171.6% | -0.1565% | 3.9% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00072 | 199.7% | 0.1445% | -3.6% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.00105 | 130.4% | 0.1367% | -3.4% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | -0.00078 | 172.2% | -0.1342% | 3.4% |  |
| 2021-11-29 | KRYS@2017-09-20 | KRYS | -0.00104 | 121.7% | -0.1263% | 3.2% |  |
| 2020-04-06 | IMMU@2004-01-02 | IMMU | 0.00123 | 99.8% | 0.1232% | -3.1% |  |
| 2019-12-16 | AXSM@2015-11-19 | AXSM | 0.00169 | 70.5% | 0.1194% | -3.0% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00040 | 295.4% | 0.1177% | -3.0% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.29

- Top 1% of name-days: 29% of the gross P&L (11% of the absolute contributions); top 10 names: 11%.
- Returns clipped at ±30%: gross Sharpe -0.23 (return a year -0.39% against -0.49%).
- Against the market: long side -0.01% a year (Sharpe -0.01), short side -0.50% (Sharpe -0.40; positive = its names lagged the market); long share 2%. Raw: long 7.86%, short -8.36%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -100% | 0.49% | 0.55 | 0.31 |
| mid | 64% | -0.31% | -0.40 | 0.33 |
| high | 136% | -0.67% | -0.81 | 0.36 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| STRP@2013-08-01 |  | 0.057% | -11.5% | 565 |
| CD@2004-01-02 | CAR | 0.055% | -11.1% | 2517 |
| CDN@2004-01-02 | CDNS | -0.046% | 9.3% | 2517 |
| TSLA@2010-06-29 | TSLA | -0.042% | 8.6% | 2420 |
| EDMC@2009-10-02 | EDMC | -0.041% | 8.3% | 147 |
| DDS@2004-01-02 | DDS | 0.041% | -8.3% | 2517 |
| ENPH@2012-03-30 | ENPH | -0.039% | 7.8% | 989 |
| CPRT@2004-01-02 | CPRT | -0.038% | 7.8% | 2517 |
| BE@2018-07-25 | BE | 0.037% | -7.5% | 537 |
| AMZN@2004-01-02 | AMZN | -0.036% | 7.4% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2017-04-10 | STRP@2013-08-01 | STRP | 0.00138 | 151.2% | 0.2081% | -4.2% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00100 | 171.6% | -0.1718% | 3.5% |  |
| 2021-11-02 | CD@2004-01-02 | CAR | 0.00148 | 108.3% | 0.1608% | -3.3% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.00117 | 130.4% | 0.1524% | -3.1% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | -0.00071 | 172.2% | -0.1225% | 2.5% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00061 | 199.7% | 0.1212% | -2.5% |  |
| 2019-12-16 | AXSM@2015-11-19 | AXSM | 0.00165 | 70.5% | 0.1162% | -2.4% |  |
| 2016-06-14 | DPII@2004-01-02 | INFI | 0.00162 | -69.2% | -0.1122% | 2.3% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00057 | 193.5% | -0.1098% | 2.2% |  |
| 2019-10-10 | RARX@2016-10-26 | RARX | -0.00108 | 101.1% | -0.1087% | 2.2% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.25 | 0.09 | -0.21 |

## Trials

Trials in this window, every evaluation counted: **89,427**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
