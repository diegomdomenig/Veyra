# r2_pr20_semibeta_spread__mc_n

βN ⟂ β, exact window centring, monthly formation.

Family PX-R, catalogue idea PR20; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.07** |
| Sharpe, gross, unsmoothed | -0.06 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | -0.26 / -0.44 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.07 / -0.10 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -6% / 13% / 118% |
| rank IC (1 session ahead), mean | -0.0007 |
| IC information ratio, annualised | -0.17 |
| IC t-stat (Newey-West, 10 lags) | -0.54 |
| years with positive IC | 30% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | -0.0007 / -0.54 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.18 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.07 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.14 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.14 |
| Sharpe, net, traded one session later | -0.13 |
| Sharpe, net of the cost model ($100M) | -0.35 |
| annual return, net of 5 bps | -0.38% |
| daily turnover | 2.6% |
| cost-model cost a year | 0.89% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.20% / 0.03% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.74.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.07 | 0.03 |
| best-gross half-life | 60 | 10 |
| Sharpe, gross, unsmoothed | -0.06 | -0.00 |
| residual Sharpe after momentum and reversal | -0.26 | -0.18 |
| Sharpe, gross, returns clipped at ±30% | 0.07 | -0.07 |
| rank IC x 100 | -0.07 | -0.50 |
| IC t-stat | -0.54 | -2.76 |
| P&L t-stat, gross, unsmoothed | -0.18 | -0.01 |
| Sharpe, gross, best-net half-life | 0.07 | 0.02 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.14 | -0.10 |
| best-net half-life | 60 | 20 |
| style R² | 0.65 | 0.84 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.07 | **-0.26** | 0.30 | 0.09 | 0.27 |
| unsmoothed (h0) | -0.06 | -0.44 | 0.31 | 0.14 | 0.26 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.00 | 0.04 | 0.47 | 0.04 | -0.08 | 0.34 | 0.49 | -0.15 | 0.44 | -0.17 | -0.37 | -0.33 | -0.45 | -0.33 | 0.44 | 0.65 | -0.37 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.37 | -0.06 | -1.08% | 0.67% | 5.3% |
| 2 | -0.30 | -0.05 | -0.87% | 0.48% | 3.8% |
| 5 | -0.25 | -0.02 | -0.72% | 0.42% | 3.3% |
| 10 | -0.22 | -0.00 | -0.62% | 0.37% | 3.0% |
| 20 | -0.20 | 0.02 | -0.53% | 0.34% | 2.7% |
| 40 | -0.16 | 0.05 | -0.44% | 0.33% | 2.6% |
| 60 | -0.14 | 0.07 | -0.38% | 0.33% | 2.6% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.07 | -0.10 | -0.10 | -0.09 | -0.10 | -0.10 | -0.11 | -0.11 | -0.11 | -0.11 | -0.13 | -0.13 | -0.13 | -0.13 | -0.14 | -0.14 | -0.13 | -0.14 | -0.13 | -0.13 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.48 | -0.67 | -0.99 | -0.78 | -1.23 | -0.67 | -0.99 |
| 2013 | -0.09 | 1.64 | 1.26 | 1.25 | 0.61 | 1.64 | 1.26 |
| 2014 | -0.25 | 0.16 | -0.16 | 0.10 | -0.38 | 0.16 | -0.16 |
| 2015 | -0.10 | -0.44 | -0.69 | -0.64 | -1.01 | -0.44 | -0.69 |
| 2016 | -0.50 | -2.30 | -2.50 | -1.85 | -2.15 | -2.30 | -2.50 |
| 2017 | 0.44 | 1.24 | 1.01 | 0.66 | 0.27 | 1.24 | 1.01 |
| 2018 | -0.26 | -0.13 | -0.43 | -0.76 | -1.27 | -0.13 | -0.43 |
| 2019 | 0.10 | 0.25 | 0.01 | 0.13 | -0.23 | 0.25 | 0.01 |
| 2020 | 0.81 | 1.68 | 1.52 | 1.42 | 1.21 | 1.68 | 1.52 |
| 2021 | -0.42 | -0.58 | -0.72 | -0.42 | -0.63 | -0.58 | -0.72 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.07

- Top 1% of name-days: -6% of the gross P&L (13% of the absolute contributions); top 10 names: 118%.
- Returns clipped at ±30%: gross Sharpe 0.07 (return a year 0.19% against 0.20%).
- Against the market: long side 0.20% a year (Sharpe 0.13), short side 0.03% (Sharpe 0.02; positive = its names lagged the market); long share 88%. Raw: long 8.04%, short -7.85%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -484% | -0.96% | -0.76 | 0.36 |
| mid | 239% | 0.47% | 0.39 | 0.33 |
| high | 345% | 0.68% | 0.66 | 0.31 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | -0.052% | -26.3% | 2285 |
| AMD@2004-01-02 | AMD | 0.050% | 25.2% | 1532 |
| TSLA@2010-06-29 | TSLA | 0.047% | 23.8% | 2517 |
| SHOP@2015-05-21 | SHOP | 0.042% | 21.3% | 1407 |
| RUN@2015-08-05 | RUN | 0.040% | 20.4% | 1300 |
| TGH@2007-10-10 | TGH | -0.038% | -19.5% | 2517 |
| BOOT@2014-10-30 | BOOT | 0.037% | 18.7% | 1471 |
| VNCE@2013-11-22 | VNCE | 0.037% | 18.6% | 188 |
| ENPH@2012-03-30 | ENPH | 0.036% | 18.3% | 989 |
| ETSY@2015-04-16 | ETSY | 0.035% | 17.8% | 1449 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00081 | 230.9% | 0.1872% | 9.5% |  |
| 2021-01-27 | GME@2004-01-02 | GME | -0.00119 | 134.8% | -0.1601% | -8.1% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00052 | 295.4% | 0.1539% | 7.8% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | -0.00069 | 199.7% | -0.1372% | -7.0% |  |
| 2020-09-14 | IMMU@2004-01-02 | IMMU | -0.00140 | 98.0% | -0.1367% | -6.9% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00079 | 171.6% | 0.1359% | 6.9% |  |
| 2021-06-02 | KOSS@2004-01-02 | KOSS | -0.00181 | 68.6% | -0.1239% | -6.3% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | 0.00072 | 170.8% | 0.1225% | 6.2% |  |
| 2019-02-25 | ONCE@2015-01-30 | ONCE | -0.00101 | 120.1% | -0.1215% | -6.2% |  |
| 2021-02-24 | GME@2004-01-02 | GME | -0.00117 | 103.9% | -0.1213% | -6.2% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.06

- Top 1% of name-days: 21% of the gross P&L (12% of the absolute contributions); top 10 names: -159%.
- Returns clipped at ±30%: gross Sharpe -0.10 (return a year -0.28% against -0.16%).
- Against the market: long side 0.01% a year (Sharpe 0.01), short side -0.13% (Sharpe -0.09; positive = its names lagged the market); long share -8%. Raw: long 7.84%, short -8.00%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 658% | -1.06% | -0.81 | 0.36 |
| mid | -185% | 0.30% | 0.24 | 0.33 |
| high | -373% | 0.60% | 0.50 | 0.31 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| TSLA@2010-06-29 | TSLA | 0.058% | -36.4% | 2517 |
| CDIS@2004-01-02 | HLX | 0.043% | -26.7% | 1968 |
| ITCI@2014-01-31 | ITCI | 0.040% | -25.0% | 1595 |
| AMD@2004-01-02 | AMD | 0.040% | -24.8% | 1532 |
| SHOP@2015-05-21 | SHOP | 0.038% | -23.5% | 1407 |
| ENPH@2012-03-30 | ENPH | 0.037% | -22.9% | 989 |
| AMHC@2004-01-02 | TVTY | 0.036% | -22.1% | 2517 |
| BWS@2004-01-02 | CAL | -0.035% | 22.0% | 2517 |
| IMMU@2004-01-02 |  | -0.032% | 19.8% | 926 |
| RUN@2015-08-05 | RUN | 0.031% | -19.1% | 1300 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00065 | 295.4% | 0.1932% | -12.0% |  |
| 2020-09-14 | IMMU@2004-01-02 | IMMU | -0.00177 | 98.0% | -0.1732% | 10.8% |  |
| 2020-03-13 | EXTN@2015-11-04 | EXTN | -0.00257 | 55.7% | -0.1429% | 8.9% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | 0.00081 | 170.8% | 0.1377% | -8.6% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00077 | 171.6% | 0.1316% | -8.2% |  |
| 2014-09-15 | AVN@2004-01-02 | AVNR | 0.00143 | 85.3% | 0.1217% | -7.6% |  |
| 2014-01-09 | ICPT@2012-10-11 | ICPT | 0.00043 | 281.1% | 0.1208% | -7.5% |  |
| 2021-01-27 | GME@2004-01-02 | GME | -0.00087 | 134.8% | -0.1172% | 7.3% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | 0.00058 | 193.5% | 0.1125% | -7.0% |  |
| 2016-01-29 | GGC@2004-01-02 | AXLL | -0.00132 | 83.0% | -0.1092% | 6.8% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.55 | 0.00 | 0.27 |

## Trials

Trials in this window, every evaluation counted: **10,026**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
