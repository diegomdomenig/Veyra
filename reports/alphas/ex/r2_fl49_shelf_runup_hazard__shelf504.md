# r2_fl49_shelf_runup_hazard__shelf504

FL49 shelf filer: -1 for a firm with a non-automatic shelf (S-3, F-3, known by 15:30) known in the last 504 sessions, whether or not it has sold from it since; others 0, sessions with none NaN (the long-hold reading).

Family FL, catalogue idea FL49; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=2)** | **0.50** |
| Sharpe, gross, unsmoothed | 0.49 |
| Sharpe, gross, after momentum and reversal (h=2 / h0) | 0.67 / 0.65 |
| Sharpe, gross, returns clipped at ±30% (h=2 / h0) | 0.64 / 0.63 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -220% / 22% / -64% |
| rank IC (1 session ahead), mean | -0.0051 |
| IC information ratio, annualised | -0.77 |
| IC t-stat (Newey-West, 10 lags) | -2.48 |
| years with positive IC | 10% |
| share of names scored exactly 0 (sparse above 50%) | 93% |
| event IC (scored names only), mean / t-stat | -0.0166 / -4.16 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.54 |
| best-net smoothing half-life (sessions) | 2 |
| Sharpe, gross, best-net half-life | 0.50 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.28 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.28 |
| Sharpe, net, traded one session later | 0.26 |
| Sharpe, net of the cost model ($100M) | -0.12 |
| annual return, net of 5 bps | 0.77% |
| daily turnover | 2.8% |
| cost-model cost a year | 1.46% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.24% / 1.13% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 91% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.76.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.50 | 0.34 |
| best-gross half-life | 2 | 2 |
| Sharpe, gross, unsmoothed | 0.49 | 0.32 |
| residual Sharpe after momentum and reversal | 0.67 | 0.50 |
| Sharpe, gross, returns clipped at ±30% | 0.64 | 0.48 |
| rank IC x 100 | -0.51 | 0.07 |
| IC t-stat | -2.48 | 0.62 |
| P&L t-stat, gross, unsmoothed | 1.54 | 0.95 |
| Sharpe, gross, best-net half-life | 0.50 | 0.34 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.28 | 0.21 |
| best-net half-life | 2 | 2 |
| style R² | 0.33 | 0.66 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=2) | 0.50 | **0.67** | -0.22 | 0.01 | 0.14 |
| unsmoothed (h0) | 0.49 | 0.65 | -0.22 | 0.03 | 0.14 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.02 | 0.01 | -0.36 | 0.09 | 0.00 | -0.20 | -0.37 | -0.00 | -0.21 | 0.09 | 0.19 | 0.24 | 0.42 | 0.28 | -0.23 | 0.33 | 0.20 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.25 | 0.49 | 0.70% | 0.40% | 3.2% |
| 2 | 0.28 | 0.50 | 0.77% | 0.35% | 2.8% |
| 5 | 0.28 | 0.49 | 0.76% | 0.34% | 2.7% |
| 10 | 0.25 | 0.46 | 0.69% | 0.33% | 2.6% |
| 20 | 0.22 | 0.44 | 0.60% | 0.33% | 2.6% |
| 40 | 0.20 | 0.42 | 0.54% | 0.32% | 2.6% |
| 60 | 0.19 | 0.40 | 0.49% | 0.32% | 2.5% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.51 | -0.51 | -0.51 | -0.50 | -0.50 | -0.49 | -0.48 | -0.47 | -0.47 | -0.47 | -0.47 | -0.47 | -0.49 | -0.48 | -0.48 | -0.49 | -0.49 | -0.50 | -0.50 | -0.51 |

## By year

Sharpe gross / net at the best-gross half-life (h=2), unsmoothed (h0) and at the best-net half-life (h=2).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.95 | 0.57 | 0.24 | 0.58 | 0.23 | 0.57 | 0.24 |
| 2013 | -0.35 | 0.19 | -0.12 | 0.27 | -0.07 | 0.19 | -0.12 |
| 2014 | -1.13 | -1.25 | -1.53 | -1.19 | -1.49 | -1.25 | -1.53 |
| 2015 | -0.48 | 1.19 | 0.98 | 1.19 | 0.97 | 1.19 | 0.98 |
| 2016 | 0.50 | 2.23 | 2.01 | 2.12 | 1.89 | 2.23 | 2.01 |
| 2017 | -0.52 | 0.16 | -0.09 | 0.14 | -0.12 | 0.16 | -0.09 |
| 2018 | -0.28 | 0.82 | 0.59 | 0.84 | 0.59 | 0.82 | 0.59 |
| 2019 | -0.26 | 0.62 | 0.42 | 0.58 | 0.37 | 0.62 | 0.42 |
| 2020 | -0.40 | -0.40 | -0.58 | -0.38 | -0.57 | -0.40 | -0.58 |
| 2021 | -1.26 | 0.89 | 0.69 | 0.81 | 0.60 | 0.89 | 0.69 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=2), gross Sharpe 0.50

- Top 1% of name-days: -220% of the gross P&L (22% of the absolute contributions); top 10 names: -64%.
- Returns clipped at ±30%: gross Sharpe 0.64 (return a year 1.65% against 1.37%).
- Against the market: long side 0.24% a year (Sharpe 0.12), short side 1.13% (Sharpe 0.33; positive = its names lagged the market); long share 17%. Raw: long 8.10%, short -6.73%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 51% | 0.70% | 0.28 | 0.50 |
| mid | 72% | 0.99% | 0.46 | 0.30 |
| high | -23% | -0.32% | -0.31 | 0.20 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| NVAX@2004-01-02 | NVAX | -0.116% | -8.4% | 985 |
| ENPH@2012-03-30 | ENPH | -0.104% | -7.6% | 947 |
| ITCI@2014-01-31 | ITCI | -0.099% | -7.2% | 1553 |
| NTLA@2016-05-06 | NTLA | -0.093% | -6.8% | 1006 |
| MGNX@2013-10-10 | MGNX | -0.083% | -6.0% | 1700 |
| CONN@2004-01-02 | CONN | -0.082% | -6.0% | 1970 |
| TMSTw@2014-06-19 | TMST | -0.079% | -5.8% | 1132 |
| CINF@2004-01-02 | CINF | -0.079% | -5.7% | 2517 |
| PRTA@2012-12-21 | PRTA | -0.076% | -5.5% | 1869 |
| ANAC@2010-11-24 |  | -0.074% | -5.4% | 526 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00366 | 230.9% | -0.8451% | -6.2% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00242 | 295.4% | -0.7160% | -5.2% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00356 | 193.5% | -0.6892% | -5.0% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | -0.00323 | 151.2% | -0.4883% | -3.6% |  |
| 2019-10-10 | RARX@2016-10-26 | RARX | -0.00416 | 101.1% | -0.4203% | -3.1% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | -0.00278 | 145.0% | -0.4024% | -2.9% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | -0.00233 | 172.2% | -0.4017% | -2.9% |  |
| 2019-12-09 | ARQL@2004-01-02 | ARQL | -0.00352 | 103.9% | -0.3660% | -2.7% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | -0.00210 | 170.8% | -0.3581% | -2.6% |  |
| 2013-07-15 | LEAP@2005-06-29 | LEAP | -0.00286 | 112.4% | -0.3218% | -2.3% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.49

- Top 1% of name-days: -222% of the gross P&L (22% of the absolute contributions); top 10 names: -65%.
- Returns clipped at ±30%: gross Sharpe 0.63 (return a year 1.63% against 1.34%).
- Against the market: long side 0.24% a year (Sharpe 0.12), short side 1.10% (Sharpe 0.32; positive = its names lagged the market); long share 18%. Raw: long 8.11%, short -6.76%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 48% | 0.65% | 0.26 | 0.50 |
| mid | 75% | 1.00% | 0.47 | 0.30 |
| high | -23% | -0.31% | -0.30 | 0.20 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| NVAX@2004-01-02 | NVAX | -0.115% | -8.5% | 985 |
| ENPH@2012-03-30 | ENPH | -0.105% | -7.8% | 947 |
| ITCI@2014-01-31 | ITCI | -0.101% | -7.5% | 1553 |
| NTLA@2016-05-06 | NTLA | -0.091% | -6.8% | 1006 |
| MGNX@2013-10-10 | MGNX | -0.082% | -6.1% | 1700 |
| TMSTw@2014-06-19 | TMST | -0.081% | -6.1% | 1132 |
| CINF@2004-01-02 | CINF | -0.078% | -5.8% | 2517 |
| CONN@2004-01-02 | CONN | -0.077% | -5.7% | 1970 |
| PRTA@2012-12-21 | PRTA | -0.075% | -5.6% | 1869 |
| ANAC@2010-11-24 |  | -0.074% | -5.5% | 526 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00367 | 230.9% | -0.8467% | -6.3% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00242 | 295.4% | -0.7155% | -5.3% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00357 | 193.5% | -0.6911% | -5.1% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | -0.00322 | 151.2% | -0.4875% | -3.6% |  |
| 2019-10-10 | RARX@2016-10-26 | RARX | -0.00417 | 101.1% | -0.4215% | -3.1% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | -0.00277 | 145.0% | -0.4008% | -3.0% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | -0.00232 | 172.2% | -0.3999% | -3.0% |  |
| 2019-12-09 | ARQL@2004-01-02 | ARQL | -0.00354 | 103.9% | -0.3682% | -2.7% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | -0.00212 | 170.8% | -0.3616% | -2.7% |  |
| 2013-07-15 | LEAP@2005-06-29 | LEAP | -0.00286 | 112.4% | -0.3217% | -2.4% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.00 | -0.64 | -0.67 |

## Trials

Trials in this window, every evaluation counted: **50,654**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
