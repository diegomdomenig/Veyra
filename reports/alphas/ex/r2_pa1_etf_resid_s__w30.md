# r2_pa1_etf_resid_s__w30

PA1 with a 30-session fit and OU window (plateau check).

Family PX-A, catalogue idea PA1; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=20)** | **0.83** |
| Sharpe, gross, unsmoothed | 0.61 |
| Sharpe, gross, after momentum and reversal (h=20 / h0) | 0.47 / -0.13 |
| Sharpe, gross, returns clipped at ±30% (h=20 / h0) | 0.89 / 0.66 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 54% / 13% / -5% |
| rank IC (1 session ahead), mean | 0.0011 |
| IC information ratio, annualised | 0.40 |
| IC t-stat (Newey-West, 10 lags) | 1.06 |
| years with positive IC | 80% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0011 / 1.06 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.40 |
| best-net smoothing half-life (sessions) | 20 |
| Sharpe, gross, best-net half-life | 0.83 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.03 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.03 |
| Sharpe, net, traded one session later | -0.10 |
| Sharpe, net of the cost model ($100M) | -1.09 |
| annual return, net of 5 bps | -0.06% |
| daily turnover | 12.3% |
| cost-model cost a year | 3.77% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.06% / 0.69% |
| beta to the equal-weighted market | 0.03 |
| universe coverage | 99% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.92.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.83 | 0.66 |
| best-gross half-life | 20 | 20 |
| Sharpe, gross, unsmoothed | 0.61 | 0.52 |
| residual Sharpe after momentum and reversal | 0.47 | 0.37 |
| Sharpe, gross, returns clipped at ±30% | 0.89 | 0.72 |
| rank IC x 100 | 0.11 | 0.12 |
| IC t-stat | 1.06 | 1.03 |
| P&L t-stat, gross, unsmoothed | 1.40 | 1.29 |
| Sharpe, gross, best-net half-life | 0.83 | 0.58 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.03 | 0.01 |
| best-net half-life | 20 | 40 |
| style R² | 0.36 | 0.38 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=20) | 0.83 | **0.47** | 0.01 | 0.31 | 0.31 |
| unsmoothed (h0) | 0.61 | -0.13 | 0.08 | 0.52 | 0.66 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.32 | 0.28 | 0.05 | -0.08 | 0.05 | 0.22 | 0.05 | -0.52 | 0.10 | -0.18 | 0.00 | 0.15 | 0.07 | 0.11 | 0.07 | 0.36 | -0.99 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.74 | 0.61 | -4.23% | 5.46% | 43.3% |
| 2 | -0.69 | 0.66 | -1.52% | 2.73% | 21.7% |
| 5 | -0.41 | 0.71 | -0.86% | 2.10% | 16.7% |
| 10 | -0.18 | 0.81 | -0.37% | 1.80% | 14.3% |
| 20 | -0.03 | 0.83 | -0.06% | 1.55% | 12.3% |
| 40 | -0.04 | 0.69 | -0.09% | 1.33% | 10.6% |
| 60 | -0.10 | 0.55 | -0.22% | 1.22% | 9.7% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.11 | 0.12 | 0.12 | 0.07 | 0.11 | 0.14 | 0.10 | 0.09 | 0.09 | 0.11 | 0.10 | 0.06 | 0.07 | 0.05 | 0.09 | 0.08 | 0.04 | 0.02 | 0.03 | -0.00 |

## By year

Sharpe gross / net at the best-gross half-life (h=20), unsmoothed (h0) and at the best-net half-life (h=20).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.01 | 1.15 | -0.11 | 0.48 | -4.39 | 1.15 | -0.11 |
| 2013 | 0.15 | -1.46 | -3.03 | 0.44 | -5.04 | -1.46 | -3.03 |
| 2014 | 0.05 | 0.10 | -0.94 | 0.50 | -3.37 | 0.10 | -0.94 |
| 2015 | 0.07 | 1.29 | 0.09 | 1.01 | -3.13 | 1.29 | 0.09 |
| 2016 | 0.10 | 2.17 | 1.03 | 0.61 | -3.45 | 2.17 | 1.03 |
| 2017 | 0.20 | 0.91 | -0.57 | 0.06 | -5.01 | 0.91 | -0.57 |
| 2018 | 0.08 | -0.04 | -1.30 | 0.98 | -3.24 | -0.04 | -1.30 |
| 2019 | -0.16 | 2.58 | 1.49 | -0.28 | -3.71 | 2.58 | 1.49 |
| 2020 | 0.38 | 1.13 | 0.70 | 1.43 | 0.45 | 1.13 | 0.70 |
| 2021 | 0.25 | 0.62 | -0.04 | 0.42 | -1.66 | 0.62 | -0.04 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=20), gross Sharpe 0.83

- Top 1% of name-days: 54% of the gross P&L (13% of the absolute contributions); top 10 names: -5%.
- Returns clipped at ±30%: gross Sharpe 0.89 (return a year 1.80% against 1.74%).
- Against the market: long side 1.06% a year (Sharpe 0.90), short side 0.69% (Sharpe 0.60; positive = its names lagged the market); long share 61%. Raw: long 8.93%, short -7.18%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 16% | 0.29% | 0.30 | 0.34 |
| mid | 43% | 0.74% | 0.76 | 0.34 |
| high | 41% | 0.72% | 0.68 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ICPT@2012-10-11 | ICPT | -0.051% | -2.9% | 2014 |
| INHX@2004-06-04 |  | 0.045% | 2.6% | 40 |
| SM@2004-01-02 | SM | -0.036% | -2.1% | 2307 |
| STRP@2013-08-01 |  | -0.035% | -2.0% | 565 |
| OPK@2007-06-13 | OPK | -0.030% | -1.7% | 1321 |
| SGMS@2004-01-02 | SGMS | 0.029% | 1.6% | 2517 |
| SDRL@2010-04-15 | SDRL | -0.028% | -1.6% | 1151 |
| PBYI@2012-10-19 | PBYI | 0.028% | 1.6% | 1951 |
| NVAX@2004-01-02 | NVAX | 0.027% | 1.6% | 985 |
| MARA@2014-07-28 | MARA | -0.027% | -1.6% | 251 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00162 | 281.1% | -0.4560% | -2.6% |  |
| 2012-01-09 | INHX@2004-06-04 | INHX | 0.00319 | 140.1% | 0.4463% | 2.6% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | -0.00112 | 168.1% | -0.1880% | -1.1% |  |
| 2013-11-12 | VNDA@2006-04-12 | VNDA | 0.00187 | 95.9% | 0.1795% | 1.0% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | -0.00111 | 151.2% | -0.1683% | -1.0% |  |
| 2015-09-16 | ITCI@2014-01-31 | ITCI | 0.00193 | 86.9% | 0.1676% | 1.0% |  |
| 2012-11-05 | NTE@2004-01-02 | NTE | -0.00400 | 41.2% | -0.1647% | -0.9% |  |
| 2021-07-26 | DNJR@2018-03-20 | BTBT | 0.00148 | 109.7% | 0.1619% | 0.9% |  |
| 2019-08-05 | ALLK@2018-07-19 | ALLK | -0.00146 | 110.5% | -0.1610% | -0.9% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.00111 | 130.4% | 0.1452% | 0.8% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.61

- Top 1% of name-days: 49% of the gross P&L (11% of the absolute contributions); top 10 names: 10%.
- Returns clipped at ±30%: gross Sharpe 0.66 (return a year 1.56% against 1.48%).
- Against the market: long side 0.67% a year (Sharpe 0.56), short side 0.81% (Sharpe 0.61; positive = its names lagged the market); long share 45%. Raw: long 8.55%, short -7.07%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 12% | 0.18% | 0.18 | 0.33 |
| mid | 55% | 0.81% | 0.79 | 0.33 |
| high | 33% | 0.48% | 0.45 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| DSW@2005-06-29 | DBI | 0.028% | 1.9% | 2067 |
| VECO@2004-01-02 | VECO | 0.026% | 1.8% | 2503 |
| Z@2011-07-20 | Z | 0.026% | 1.8% | 2339 |
| PBYI@2012-10-19 | PBYI | 0.024% | 1.6% | 1920 |
| ATRA@2014-10-16 | ATRA | -0.023% | -1.5% | 1558 |
| NKTR@2004-01-02 | NKTR | -0.023% | -1.5% | 2486 |
| BZH@2004-01-02 | BZH | 0.023% | 1.5% | 2303 |
| MAXR@2017-10-10 | MAXR | 0.023% | 1.5% | 751 |
| KOP@2006-02-01 | KOP | 0.022% | 1.5% | 2515 |
| LSCC@2004-01-02 | LSCC | 0.022% | 1.5% | 1929 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00104 | 145.0% | 0.1507% | 1.0% |  |
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00045 | 281.1% | -0.1255% | -0.8% |  |
| 2021-11-29 | KRYS@2017-09-20 | KRYS | 0.00098 | 121.7% | 0.1192% | 0.8% |  |
| 2016-06-29 | TSRO@2012-06-28 | TSRO | -0.00110 | 108.0% | -0.1187% | -0.8% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | -0.00085 | 130.0% | -0.1108% | -0.7% |  |
| 2012-01-09 | INHX@2004-06-04 | INHX | 0.00078 | 140.1% | 0.1093% | 0.7% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | -0.00061 | 168.1% | -0.1021% | -0.7% |  |
| 2014-09-15 | AVN@2004-01-02 | AVNR | -0.00119 | 85.3% | -0.1019% | -0.7% |  |
| 2019-02-25 | ONCE@2015-01-30 | ONCE | -0.00083 | 120.1% | -0.0995% | -0.7% |  |
| 2020-04-06 | IMMU@2004-01-02 | IMMU | 0.00097 | 99.8% | 0.0968% | 0.7% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.06 | 0.12 | 0.28 |

## Trials

Trials in this window, every evaluation counted: **8,374**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
