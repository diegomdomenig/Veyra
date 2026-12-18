# r2_pa7_resid_on_id_split__on

The overnight leg alone: follow the 5-session sum of the overnight PCA residual over its sd.

Family PX-A, catalogue idea PA7; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=5)** | **0.03** |
| Sharpe, gross, unsmoothed | -0.11 |
| Sharpe, gross, after momentum and reversal (h=5 / h0) | 0.14 / 0.17 |
| Sharpe, gross, returns clipped at ±30% (h=5 / h0) | -0.08 / -0.16 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -1227% / 12% / 548% |
| rank IC (1 session ahead), mean | -0.0001 |
| IC information ratio, annualised | -0.03 |
| IC t-stat (Newey-West, 10 lags) | -0.10 |
| years with positive IC | 60% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | -0.0001 / -0.10 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.35 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | -0.15 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.80 |
| Sharpe, net of 5 bps/side, best-gross half-life | -2.22 |
| Sharpe, net, traded one session later | -0.79 |
| Sharpe, net of the cost model ($100M) | -1.59 |
| annual return, net of 5 bps | -1.38% |
| daily turnover | 6.9% |
| cost-model cost a year | 2.25% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -0.10% / -0.16% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 98% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.89.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.03 | -0.00 |
| best-gross half-life | 5 | 10 |
| Sharpe, gross, unsmoothed | -0.11 | -0.24 |
| residual Sharpe after momentum and reversal | 0.14 | 0.17 |
| Sharpe, gross, returns clipped at ±30% | -0.08 | -0.06 |
| rank IC x 100 | -0.01 | 0.00 |
| IC t-stat | -0.10 | 0.03 |
| P&L t-stat, gross, unsmoothed | -0.35 | -0.72 |
| Sharpe, gross, best-net half-life | -0.15 | -0.15 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.80 | -0.66 |
| best-net half-life | 60 | 60 |
| style R² | 0.38 | 0.55 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=5) | 0.03 | **0.14** | 0.09 | -0.09 | 0.16 |
| unsmoothed (h0) | -0.11 | 0.17 | 0.02 | -0.12 | 0.14 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.10 | -0.15 | 0.09 | -0.03 | 0.00 | -0.05 | 0.56 | 0.05 | 0.20 | 0.26 | -0.18 | -0.22 | -0.10 | -0.16 | 0.16 | 0.38 | -1.20 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -5.58 | -0.11 | -7.03% | 6.64% | 52.7% |
| 2 | -3.28 | -0.01 | -4.14% | 3.87% | 30.7% |
| 5 | -2.22 | 0.03 | -2.95% | 2.74% | 21.8% |
| 10 | -1.57 | 0.00 | -2.26% | 2.01% | 15.9% |
| 20 | -1.12 | -0.04 | -1.76% | 1.44% | 11.4% |
| 40 | -0.85 | -0.09 | -1.43% | 1.03% | 8.2% |
| 60 | -0.80 | -0.15 | -1.38% | 0.87% | 6.9% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.01 | 0.04 | 0.05 | 0.09 | 0.07 | 0.06 | 0.04 | 0.03 | 0.01 | 0.11 | 0.10 | 0.14 | 0.15 | 0.21 | 0.13 | 0.10 | 0.07 | 0.09 | 0.05 | 0.07 |

## By year

Sharpe gross / net at the best-gross half-life (h=5), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.37 | -0.99 | -3.88 | -2.18 | -9.71 | -0.81 | -1.69 |
| 2013 | -0.08 | 1.91 | -1.08 | 0.68 | -6.84 | 0.87 | 0.01 |
| 2014 | 0.04 | -1.27 | -4.36 | 0.20 | -6.91 | -2.06 | -2.80 |
| 2015 | 0.07 | 0.12 | -2.33 | -0.19 | -6.16 | -0.35 | -1.18 |
| 2016 | 0.14 | -1.06 | -3.55 | 0.46 | -5.45 | -1.64 | -2.38 |
| 2017 | 0.28 | 1.71 | -1.01 | 2.91 | -4.36 | 0.72 | -0.06 |
| 2018 | -0.31 | -2.48 | -5.12 | -2.32 | -8.84 | -2.13 | -2.97 |
| 2019 | 0.01 | 0.08 | -2.40 | -0.84 | -7.34 | -1.76 | -2.52 |
| 2020 | -0.07 | 0.07 | -1.23 | -0.27 | -3.27 | 0.72 | 0.32 |
| 2021 | 0.22 | 1.76 | -0.31 | 0.54 | -4.72 | 2.53 | 1.99 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=5), gross Sharpe 0.03

- Top 1% of name-days: -1227% of the gross P&L (12% of the absolute contributions); top 10 names: 548%.
- Returns clipped at ±30%: gross Sharpe -0.08 (return a year -0.11% against 0.04%).
- Against the market: long side 0.12% a year (Sharpe 0.15), short side -0.08% (Sharpe -0.11; positive = its names lagged the market); long share 343%. Raw: long 8.00%, short -7.96%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 1159% | 0.42% | 0.51 | 0.35 |
| mid | -458% | -0.17% | -0.20 | 0.33 |
| high | -602% | -0.22% | -0.27 | 0.32 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | 0.044% | 123.1% | 2199 |
| ITCI@2014-01-31 | ITCI | 0.043% | 119.5% | 1553 |
| ZGNX@2010-11-23 | ZGNX | 0.032% | 88.4% | 1532 |
| YELL@2004-01-02 | YRCW | -0.028% | -76.4% | 1343 |
| WATT@2014-03-28 | WATT | 0.027% | 74.7% | 628 |
| REGI@2012-01-19 | REGI | 0.027% | 74.5% | 2057 |
| TDSC@2004-01-02 | DDD | 0.027% | 73.9% | 2390 |
| LXU@2004-01-02 | LXU | -0.027% | -73.7% | 1592 |
| ANGI@2011-11-17 | ANGI | 0.026% | 73.1% | 1952 |
| SZI@2004-05-12 | XPO | 0.026% | 71.0% | 2309 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-12-23 | ITCI@2014-01-31 | ITCI | 0.00169 | 193.5% | 0.3264% | 90.6% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | 0.00134 | 172.2% | 0.2300% | 63.8% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | 0.00148 | 146.0% | 0.2154% | 59.8% |  |
| 2019-02-25 | ONCE@2015-01-30 | ONCE | -0.00124 | 120.1% | -0.1484% | -41.2% |  |
| 2021-01-27 | GME@2004-01-02 | GME | 0.00109 | 134.8% | 0.1463% | 40.6% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | 0.00085 | 170.8% | 0.1446% | 40.1% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | 0.00108 | 130.0% | 0.1400% | 38.9% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00058 | 230.9% | 0.1337% | 37.1% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | 0.00075 | 168.1% | 0.1269% | 35.2% |  |
| 2016-09-16 | NVAX@2004-01-02 | NVAX | 0.00147 | -84.5% | -0.1244% | -34.5% | yes |

### Book at the unsmoothed (h=0), gross Sharpe -0.11

- Top 1% of name-days: -1% of the gross P&L (11% of the absolute contributions); top 10 names: -187%.
- Returns clipped at ±30%: gross Sharpe -0.16 (return a year -0.20% against -0.14%).
- Against the market: long side -0.15% a year (Sharpe -0.21), short side 0.01% (Sharpe 0.02; positive = its names lagged the market); long share 109%. Raw: long 7.73%, short -7.87%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -266% | 0.36% | 0.46 | 0.34 |
| mid | 51% | -0.07% | -0.08 | 0.33 |
| high | 315% | -0.43% | -0.56 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| SGMS@2004-01-02 | SGMS | 0.035% | -25.8% | 2517 |
| BCEI@2011-12-15 |  | 0.027% | -19.8% | 1464 |
| ITCI@2014-01-31 | ITCI | 0.026% | -18.9% | 1553 |
| GME@2004-01-02 | GME | 0.025% | -18.7% | 2199 |
| PRTA@2012-12-21 | PRTA | 0.024% | -17.5% | 1868 |
| REGI@2012-01-19 | REGI | 0.024% | -17.5% | 2057 |
| BLUE@2013-06-19 | BLUE | 0.024% | -17.4% | 1826 |
| CONN@2004-01-02 | CONN | 0.024% | -17.3% | 1898 |
| VNDA@2006-04-12 | VNDA | 0.023% | -17.2% | 2052 |
| OLG@2004-01-02 | BRS | 0.023% | -17.1% | 1742 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00083 | 230.9% | 0.1922% | -14.2% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | 0.00089 | 193.5% | 0.1716% | -12.7% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00082 | 171.6% | -0.1416% | 10.4% |  |
| 2019-02-25 | ONCE@2015-01-30 | ONCE | -0.00107 | 120.1% | -0.1281% | 9.4% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | -0.00082 | 130.4% | -0.1064% | 7.8% |  |
| 2020-04-06 | IMMU@2004-01-02 | IMMU | -0.00103 | 99.8% | -0.1026% | 7.6% |  |
| 2019-08-01 | TCB@2004-01-02 | TCF | 0.00110 | 92.6% | 0.1018% | -7.5% |  |
| 2019-12-09 | ARQL@2004-01-02 | ARQL | 0.00097 | 103.9% | 0.1005% | -7.4% |  |
| 2016-09-16 | NVAX@2004-01-02 | NVAX | 0.00113 | -84.5% | -0.0952% | 7.0% | yes |
| 2012-12-05 | MMR@2004-01-02 | MMR | -0.00108 | 87.0% | -0.0937% | 6.9% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.01 | 0.08 | -0.06 |

## Trials

Trials in this window, every evaluation counted: **19,588**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
