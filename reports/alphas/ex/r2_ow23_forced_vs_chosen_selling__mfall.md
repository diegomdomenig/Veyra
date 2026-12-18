# r2_ow23_forced_vs_chosen_selling__mfall

13F implied flows of active filers (10-500 positions): forced sellers (outflow <= -15%, cut >= 60% of positions) vs chosen sales (flow >= -5%, cut <= 40%); mutual-fund advisers of any size (from 10 positions).

Family OW, catalogue idea OW23; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=20)** | **-0.15** |
| Sharpe, gross, unsmoothed | -0.38 |
| Sharpe, gross, after momentum and reversal (h=20 / h0) | -0.19 / -0.45 |
| Sharpe, gross, returns clipped at ±30% (h=20 / h0) | -0.14 / -0.39 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 464% / 17% / -40% |
| rank IC (1 session ahead), mean | -0.0003 |
| IC information ratio, annualised | -0.17 |
| IC t-stat (Newey-West, 10 lags) | -0.57 |
| years with positive IC | 40% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | -0.0003 / -0.58 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -1.25 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | -0.18 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.61 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.62 |
| Sharpe, net, traded one session later | -0.62 |
| Sharpe, net of the cost model ($100M) | -1.06 |
| annual return, net of 5 bps | -0.82% |
| daily turnover | 2.7% |
| cost-model cost a year | 0.94% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -0.08% / -0.15% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.90.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | -0.15 | 0.02 |
| best-gross half-life | 20 | 60 |
| Sharpe, gross, unsmoothed | -0.38 | -0.25 |
| residual Sharpe after momentum and reversal | -0.19 | 0.11 |
| Sharpe, gross, returns clipped at ±30% | -0.14 | 0.08 |
| rank IC x 100 | -0.03 | 0.05 |
| IC t-stat | -0.57 | 0.78 |
| P&L t-stat, gross, unsmoothed | -1.25 | -0.85 |
| Sharpe, gross, best-net half-life | -0.18 | 0.02 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.61 | -0.35 |
| best-net half-life | 60 | 60 |
| style R² | 0.08 | 0.11 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=20) | -0.15 | **-0.19** | 0.04 | -0.00 | 0.01 |
| unsmoothed (h0) | -0.38 | -0.45 | 0.04 | 0.01 | 0.02 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.00 | -0.04 | -0.07 | -0.08 | 0.09 | -0.20 | 0.10 | 0.04 | 0.03 | 0.04 | 0.01 | -0.07 | -0.02 | -0.09 | 0.03 | 0.08 | -0.58 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.11 | -0.38 | -1.68% | 0.86% | 6.9% |
| 2 | -0.91 | -0.33 | -1.37% | 0.63% | 5.0% |
| 5 | -0.77 | -0.24 | -1.15% | 0.54% | 4.3% |
| 10 | -0.66 | -0.16 | -0.97% | 0.48% | 3.8% |
| 20 | -0.62 | -0.15 | -0.88% | 0.42% | 3.3% |
| 40 | -0.63 | -0.18 | -0.86% | 0.37% | 2.9% |
| 60 | -0.61 | -0.18 | -0.82% | 0.34% | 2.7% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.03 | -0.04 | -0.03 | -0.04 | -0.01 | -0.02 | -0.04 | -0.03 | -0.02 | -0.02 | -0.01 | -0.00 | -0.01 | 0.01 | 0.03 | 0.04 | 0.03 | 0.01 | 0.01 | -0.02 |

## By year

Sharpe gross / net at the best-gross half-life (h=20), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.17 | -1.16 | -1.69 | -1.31 | -2.20 | -0.56 | -1.05 |
| 2013 | -0.02 | 0.36 | -0.16 | -0.43 | -1.27 | -0.16 | -0.62 |
| 2014 | 0.27 | 0.23 | -0.33 | -0.30 | -1.21 | 0.34 | -0.17 |
| 2015 | -0.11 | 0.40 | -0.07 | -0.08 | -0.87 | 0.49 | 0.04 |
| 2016 | 0.02 | -0.76 | -1.23 | -0.92 | -1.75 | -0.53 | -0.96 |
| 2017 | 0.06 | 1.06 | 0.57 | 1.17 | 0.42 | 0.30 | -0.19 |
| 2018 | 0.17 | -0.45 | -0.93 | -0.01 | -0.80 | -0.29 | -0.72 |
| 2019 | -0.15 | 0.06 | -0.37 | 0.41 | -0.22 | -0.45 | -0.86 |
| 2020 | -0.19 | -1.69 | -2.12 | -2.54 | -3.13 | -1.39 | -1.79 |
| 2021 | -0.23 | 0.79 | 0.37 | 0.46 | -0.16 | 0.89 | 0.48 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=20), gross Sharpe -0.15

- Top 1% of name-days: 464% of the gross P&L (17% of the absolute contributions); top 10 names: -40%.
- Returns clipped at ±30%: gross Sharpe -0.14 (return a year -0.19% against -0.21%).
- Against the market: long side -0.01% a year (Sharpe -0.02), short side -0.20% (Sharpe -0.17; positive = its names lagged the market); long share 7%. Raw: long 7.85%, short -8.06%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -369% | 0.76% | 0.62 | 0.34 |
| mid | 135% | -0.28% | -0.24 | 0.35 |
| high | 333% | -0.69% | -0.80 | 0.31 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ADPT@2014-06-25 | ADPT | 0.053% | -25.6% | 442 |
| EAT@2004-01-02 | EAT | -0.049% | 23.7% | 2517 |
| CTB@2004-01-02 |  | 0.045% | -21.8% | 2390 |
| RH@2012-11-02 | RH | -0.044% | 21.2% | 2055 |
| MELI@2007-08-10 | MELI | -0.044% | 21.2% | 2517 |
| SN@2011-12-14 | SN | -0.043% | 20.8% | 1116 |
| UCO@2004-01-02 | AROC | 0.043% | -20.8% | 2011 |
| GPAC@2015-10-29 | PRPL | 0.041% | -20.0% | 442 |
| BBG@2004-12-10 | HPR | 0.040% | -19.5% | 1364 |
| OIS@2004-01-02 | OIS | 0.040% | -19.4% | 2075 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-12-23 | ITCI@2014-01-31 | ITCI | 0.00237 | 193.5% | 0.4593% | -22.2% |  |
| 2013-11-12 | VNDA@2006-04-12 | VNDA | -0.00258 | 95.9% | -0.2473% | 11.9% |  |
| 2018-02-14 | FOSL@2004-01-02 | FOSL | -0.00258 | 87.7% | -0.2264% | 10.9% |  |
| 2021-10-08 | CCXI@2012-02-08 | CCXI | -0.00230 | 96.0% | -0.2204% | 10.6% |  |
| 2018-04-23 | PRTA@2012-12-21 | PRTA | 0.00301 | -68.8% | -0.2070% | 10.0% |  |
| 2021-09-22 | MRIN@2013-03-22 | MRIN | -0.00334 | 61.9% | -0.2069% | 10.0% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00086 | 230.9% | 0.1975% | -9.5% |  |
| 2019-11-07 | PRTY@2015-04-16 | PRTY | -0.00274 | -67.2% | 0.1842% | -8.9% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00127 | 145.0% | 0.1841% | -8.9% |  |
| 2021-08-03 | ARCT@2017-11-16 | ARCT | -0.00263 | 68.1% | -0.1792% | 8.7% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.38

- Top 1% of name-days: 205% of the gross P&L (18% of the absolute contributions); top 10 names: 13%.
- Returns clipped at ±30%: gross Sharpe -0.39 (return a year -0.56% against -0.57%).
- Against the market: long side -0.15% a year (Sharpe -0.14), short side -0.44% (Sharpe -0.36; positive = its names lagged the market); long share 25%. Raw: long 7.72%, short -8.29%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -72% | 0.41% | 0.34 | 0.34 |
| mid | 29% | -0.17% | -0.15 | 0.35 |
| high | 142% | -0.81% | -0.87 | 0.31 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| BCEI@2011-12-15 |  | 0.064% | -11.1% | 1590 |
| ADPT@2014-06-25 | ADPT | 0.055% | -9.7% | 442 |
| CLVS@2011-11-16 | CLVS | -0.052% | 9.1% | 1913 |
| MSTR@2004-01-02 | MSTR | -0.051% | 9.0% | 2517 |
| DXPE@2004-01-02 | DXPE | -0.048% | 8.5% | 2161 |
| MELI@2007-08-10 | MELI | -0.047% | 8.2% | 2517 |
| ITCI@2014-01-31 | ITCI | 0.046% | -8.1% | 1595 |
| UCO@2004-01-02 | AROC | 0.046% | -8.1% | 2011 |
| AIMT@2015-08-06 |  | -0.044% | 7.8% | 945 |
| CCXI@2012-02-08 | CCXI | -0.043% | 7.5% | 483 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-12-23 | ITCI@2014-01-31 | ITCI | 0.00254 | 193.5% | 0.4914% | -8.6% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00279 | 171.6% | -0.4781% | 8.4% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00250 | 145.0% | 0.3629% | -6.4% |  |
| 2021-10-08 | CCXI@2012-02-08 | CCXI | -0.00267 | 96.0% | -0.2567% | 4.5% |  |
| 2015-11-16 | CLVS@2011-11-16 | CLVS | 0.00352 | -69.6% | -0.2447% | 4.3% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00094 | 230.9% | 0.2173% | -3.8% |  |
| 2019-06-06 | LJPC@2004-01-02 | LJPC | 0.00228 | 92.5% | 0.2109% | -3.7% |  |
| 2020-12-09 | ITEK@2015-02-18 | RCKT | -0.00244 | 83.4% | -0.2039% | 3.6% |  |
| 2018-04-23 | PRTA@2012-12-21 | PRTA | 0.00291 | -68.8% | -0.2005% | 3.5% |  |
| 2019-09-16 | ALDR@2014-05-08 | ALDR | -0.00237 | 83.9% | -0.1985% | 3.5% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.01 | 0.06 | -0.05 |

## Trials

Trials in this window, every evaluation counted: **25,454**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
