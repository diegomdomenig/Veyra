# r2_pa20_midspectrum_pc_flow__n21

PA20 on 21-session factor returns of PCs 16-60 (theme momentum at a month).

Family PX-A, catalogue idea PA20; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.22** |
| Sharpe, gross, unsmoothed | -0.67 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.13 / -0.45 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.26 / -0.62 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -173% / 15% / 75% |
| rank IC (1 session ahead), mean | 0.0001 |
| IC information ratio, annualised | 0.04 |
| IC t-stat (Newey-West, 10 lags) | 0.11 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0001 / 0.11 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -1.96 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.22 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.20 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.20 |
| Sharpe, net, traded one session later | -0.18 |
| Sharpe, net of the cost model ($100M) | -0.77 |
| annual return, net of 5 bps | -0.41% |
| daily turnover | 5.0% |
| cost-model cost a year | 1.81% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.27% / 0.22% |
| beta to the equal-weighted market | -0.02 |
| universe coverage | 99% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.94.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.22 | 0.13 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | -0.67 | -0.60 |
| residual Sharpe after momentum and reversal | 0.13 | 0.15 |
| Sharpe, gross, returns clipped at ±30% | 0.26 | 0.15 |
| rank IC x 100 | 0.01 | 0.02 |
| IC t-stat | 0.11 | 0.22 |
| P&L t-stat, gross, unsmoothed | -1.96 | -1.79 |
| Sharpe, gross, best-net half-life | 0.22 | 0.13 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.20 | -0.22 |
| best-net half-life | 60 | 60 |
| style R² | 0.41 | 0.52 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.22 | **0.13** | 0.27 | -0.08 | 0.38 |
| unsmoothed (h0) | -0.67 | -0.45 | 0.02 | -0.15 | 0.13 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.15 | -0.23 | 0.05 | 0.05 | -0.04 | -0.07 | 0.55 | 0.12 | 0.15 | 0.28 | -0.21 | -0.28 | -0.16 | -0.18 | 0.16 | 0.41 | -0.29 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -3.41 | -0.67 | -5.45% | 4.13% | 32.8% |
| 2 | -2.05 | -0.63 | -3.28% | 2.01% | 16.0% |
| 5 | -1.54 | -0.52 | -2.55% | 1.44% | 11.5% |
| 10 | -1.16 | -0.37 | -2.03% | 1.13% | 9.0% |
| 20 | -0.74 | -0.13 | -1.37% | 0.89% | 7.0% |
| 40 | -0.40 | 0.08 | -0.80% | 0.70% | 5.6% |
| 60 | -0.20 | 0.22 | -0.41% | 0.62% | 5.0% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.01 | 0.04 | 0.01 | 0.09 | 0.08 | 0.10 | 0.09 | 0.08 | 0.06 | 0.08 | 0.10 | 0.08 | 0.07 | 0.08 | 0.05 | 0.07 | 0.09 | 0.05 | 0.08 | 0.08 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.00 | -1.19 | -1.79 | -1.46 | -5.19 | -1.19 | -1.79 |
| 2013 | -0.03 | 1.00 | 0.43 | 0.12 | -3.41 | 1.00 | 0.43 |
| 2014 | 0.03 | 0.22 | -0.34 | 0.45 | -2.98 | 0.22 | -0.34 |
| 2015 | 0.52 | 1.38 | 0.94 | 1.28 | -1.93 | 1.38 | 0.94 |
| 2016 | -0.29 | -1.20 | -1.73 | -2.45 | -5.73 | -1.20 | -1.73 |
| 2017 | 0.09 | 0.54 | -0.00 | 0.07 | -3.04 | 0.54 | -0.00 |
| 2018 | 0.13 | 2.81 | 2.36 | 0.29 | -2.91 | 2.81 | 2.36 |
| 2019 | 0.01 | 0.17 | -0.25 | -0.18 | -3.18 | 0.17 | -0.25 |
| 2020 | -0.26 | -0.73 | -0.99 | -2.19 | -3.86 | -0.73 | -0.99 |
| 2021 | -0.12 | 0.10 | -0.28 | -1.17 | -3.49 | 0.10 | -0.28 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.22

- Top 1% of name-days: -173% of the gross P&L (15% of the absolute contributions); top 10 names: 75%.
- Returns clipped at ±30%: gross Sharpe 0.26 (return a year 0.51% against 0.46%).
- Against the market: long side 0.27% a year (Sharpe 0.18), short side 0.22% (Sharpe 0.15; positive = its names lagged the market); long share 55%. Raw: long 8.12%, short -7.66%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 9% | 0.04% | 0.04 | 0.36 |
| mid | 39% | 0.18% | 0.18 | 0.34 |
| high | 53% | 0.24% | 0.23 | 0.30 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | 0.113% | 24.4% | 2283 |
| MRTX@2013-07-15 | MRTX | 0.052% | 11.3% | 1107 |
| PBYI@2012-10-19 | PBYI | 0.051% | 11.1% | 1950 |
| ACAD@2004-05-27 | ACAD | 0.048% | 10.3% | 2244 |
| ITCI@2014-01-31 | ITCI | 0.046% | 9.8% | 1593 |
| TGTX@2013-05-30 | TGTX | -0.042% | -9.0% | 1577 |
| ANGI@2011-11-17 | ANGI | 0.040% | 8.5% | 2032 |
| PDC@2004-01-05 | PES | 0.038% | 8.3% | 815 |
| MNTA@2004-06-22 |  | 0.038% | 8.2% | 2224 |
| KNDI@2008-03-18 | KNDI | -0.037% | -8.0% | 1003 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-01-27 | GME@2004-01-02 | GME | 0.00238 | 134.8% | 0.3204% | 6.9% |  |
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00111 | 281.1% | -0.3113% | -6.7% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00105 | 295.4% | 0.3098% | 6.7% |  |
| 2015-09-16 | ITCI@2014-01-31 | ITCI | 0.00337 | 86.9% | 0.2931% | 6.3% |  |
| 2021-06-02 | KOSS@2004-01-02 | KOSS | 0.00379 | 68.6% | 0.2603% | 5.6% |  |
| 2013-11-12 | VNDA@2006-04-12 | VNDA | -0.00263 | 95.9% | -0.2523% | -5.4% |  |
| 2021-01-26 | GME@2004-01-02 | GME | 0.00242 | 92.7% | 0.2241% | 4.8% |  |
| 2015-05-06 | GEVA@2011-11-04 | GEVA | -0.00194 | 112.2% | -0.2180% | -4.7% |  |
| 2020-03-02 | FTSV@2018-06-28 | FTSV | -0.00322 | 61.9% | -0.1993% | -4.3% |  |
| 2021-02-24 | GME@2004-01-02 | GME | 0.00188 | 103.9% | 0.1952% | 4.2% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.67

- Top 1% of name-days: 86% of the gross P&L (12% of the absolute contributions); top 10 names: 19%.
- Returns clipped at ±30%: gross Sharpe -0.62 (return a year -0.95% against -1.07%).
- Against the market: long side -0.57% a year (Sharpe -0.53), short side -0.50% (Sharpe -0.40; positive = its names lagged the market); long share 53%. Raw: long 7.31%, short -8.38%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 30% | -0.32% | -0.36 | 0.35 |
| mid | 38% | -0.41% | -0.46 | 0.34 |
| high | 31% | -0.33% | -0.42 | 0.31 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| MGNX@2013-10-10 | MGNX | -0.056% | 5.2% | 1501 |
| PBYI@2012-10-19 | PBYI | -0.031% | 2.9% | 1950 |
| ARCT@2017-11-16 | ARCT | -0.031% | 2.9% | 354 |
| ESPR@2013-06-26 | ESPR | 0.029% | -2.8% | 1736 |
| SRNE@2013-10-25 | SRNE | -0.029% | 2.8% | 875 |
| TGI@2004-01-02 | TGI | -0.029% | 2.7% | 2517 |
| BWS@2004-01-02 | CAL | -0.029% | 2.7% | 2517 |
| WATT@2014-03-28 | WATT | -0.028% | 2.6% | 668 |
| CARA@2014-01-31 | CARA | -0.027% | 2.6% | 1379 |
| SFIX@2017-11-17 | SFIX | 0.027% | -2.6% | 795 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00084 | 295.4% | -0.2494% | 2.3% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | 0.00106 | 193.5% | 0.2045% | -1.9% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00105 | 171.6% | -0.1796% | 1.7% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | -0.00100 | 170.8% | -0.1710% | 1.6% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | 0.00112 | 146.0% | 0.1634% | -1.5% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | 0.00094 | 172.2% | 0.1623% | -1.5% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | -0.00090 | 168.1% | -0.1520% | 1.4% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00062 | 230.9% | -0.1437% | 1.4% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | -0.00112 | 119.6% | -0.1339% | 1.3% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | -0.00089 | 145.0% | -0.1287% | 1.2% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.12 | 0.03 | -0.12 |

## Trials

Trials in this window, every evaluation counted: **38,110**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
