# r2_fl78_lockup_predrift__fo120_post

FL78 follow-on lock-up, after the date (adapted to members; post hoc): -1 on X' and the 9 sessions after it, X' = the offering's known date + 120 calendar days, for equity offerings (424B7 resale, 424B4, 424B5; a 424B5 only with dollar volume on its known session or the next >= 2 x its median of the 58 sessions ending 6 before), first per security in 5 sessions; others 0, sessions with no live name NaN.

Family FL, catalogue idea FL78; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **-0.09** |
| Sharpe, gross, unsmoothed | -0.45 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.13 / -0.36 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | -0.08 / -0.41 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 977% / 28% / 267% |
| rank IC (1 session ahead), mean | -0.0053 |
| IC information ratio, annualised | -0.78 |
| IC t-stat (Newey-West, 10 lags) | -2.49 |
| years with positive IC | 20% |
| share of names scored exactly 0 (sparse above 50%) | 99% |
| event IC (scored names only), mean / t-stat | -0.0078 / -1.11 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -1.43 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | -0.09 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.32 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.32 |
| Sharpe, net, traded one session later | -0.28 |
| Sharpe, net of the cost model ($100M) | -0.72 |
| annual return, net of 5 bps | -1.07% |
| daily turnover | 4.0% |
| cost-model cost a year | 1.85% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -0.09% / -0.21% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 99% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.88.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | -0.09 | -0.08 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | -0.45 | -0.40 |
| residual Sharpe after momentum and reversal | 0.13 | 0.09 |
| Sharpe, gross, returns clipped at ±30% | -0.08 | -0.02 |
| rank IC x 100 | -0.53 | -0.35 |
| IC t-stat | -2.49 | -2.04 |
| P&L t-stat, gross, unsmoothed | -1.43 | -1.23 |
| Sharpe, gross, best-net half-life | -0.09 | -0.08 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.32 | -0.23 |
| best-net half-life | 60 | 60 |
| style R² | 0.33 | 0.55 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | -0.09 | **0.13** | -0.30 | -0.07 | 0.17 |
| unsmoothed (h0) | -0.45 | -0.36 | -0.23 | -0.09 | 0.02 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.04 | -0.06 | -0.31 | 0.06 | -0.01 | -0.24 | -0.42 | 0.08 | -0.30 | 0.09 | 0.21 | 0.22 | 0.33 | 0.26 | -0.23 | 0.33 | -0.24 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.03 | -0.45 | -7.13% | 3.80% | 30.1% |
| 2 | -0.96 | -0.55 | -5.84% | 2.25% | 17.8% |
| 5 | -0.86 | -0.51 | -4.44% | 1.55% | 12.3% |
| 10 | -0.74 | -0.44 | -3.23% | 1.09% | 8.6% |
| 20 | -0.56 | -0.29 | -2.10% | 0.75% | 6.0% |
| 40 | -0.37 | -0.14 | -1.28% | 0.56% | 4.5% |
| 60 | -0.32 | -0.09 | -1.07% | 0.50% | 4.0% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.53 | -0.60 | -0.65 | -0.60 | -0.64 | -0.68 | -0.66 | -0.53 | -0.51 | -0.45 | -0.54 | -0.34 | -0.30 | -0.38 | -0.34 | -0.43 | -0.54 | -0.48 | -0.50 | -0.66 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.62 | -0.19 | -0.44 | -0.99 | -1.71 | -0.19 | -0.44 |
| 2013 | -0.29 | 0.43 | 0.13 | 0.33 | -0.29 | 0.43 | 0.13 |
| 2014 | -0.80 | -0.79 | -1.10 | -1.69 | -2.31 | -0.79 | -1.10 |
| 2015 | -0.35 | -1.64 | -1.86 | 0.28 | -0.36 | -1.64 | -1.86 |
| 2016 | -0.86 | 1.82 | 1.55 | -0.04 | -0.75 | 1.82 | 1.55 |
| 2017 | -1.19 | 0.32 | 0.03 | 1.15 | 0.43 | 0.32 | 0.03 |
| 2018 | -0.50 | 0.26 | 0.03 | 0.53 | -0.08 | 0.26 | 0.03 |
| 2019 | -0.49 | -1.00 | -1.24 | 0.12 | -0.52 | -1.00 | -1.24 |
| 2020 | 0.65 | -0.58 | -0.76 | -2.27 | -2.66 | -0.58 | -0.76 |
| 2021 | -2.09 | 0.69 | 0.52 | -0.75 | -1.20 | 0.69 | 0.52 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe -0.09

- Top 1% of name-days: 977% of the gross P&L (28% of the absolute contributions); top 10 names: 267%.
- Returns clipped at ±30%: gross Sharpe -0.08 (return a year -0.25% against -0.31%).
- Against the market: long side -0.09% a year (Sharpe -0.05), short side -0.21% (Sharpe -0.05; positive = its names lagged the market); long share 31%. Raw: long 7.77%, short -8.08%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -140% | 0.44% | 0.26 | 0.30 |
| mid | 132% | -0.41% | -0.17 | 0.37 |
| high | 109% | -0.34% | -0.22 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| BLUE@2013-06-19 | BLUE | -0.174% | 55.3% | 1868 |
| RCPT@2013-05-09 |  | -0.153% | 48.6% | 337 |
| TSLA@2010-06-29 | TSLA | -0.136% | 43.1% | 2517 |
| TNDM@2013-11-14 | TNDM | -0.129% | 40.9% | 903 |
| AMC@2013-12-18 | AMC | -0.127% | 40.5% | 1491 |
| SWAV@2019-03-07 | SWAV | -0.126% | 40.1% | 464 |
| DNR@2004-01-02 | DNR | 0.118% | -37.7% | 943 |
| NXST@2004-01-02 | NXST | -0.114% | 36.3% | 2162 |
| ADPT@2014-06-25 | ADPT | 0.109% | -34.6% | 442 |
| SNTA@2007-02-06 | MDGL | -0.108% | 34.4% | 1319 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-08-23 | ROSG@2007-02-27 | ROSG | -0.03248 | 34.5% | -1.1192% | 35.7% |  |
| 2019-09-16 | ALDR@2014-05-08 | ALDR | -0.01133 | 83.9% | -0.9509% | 30.3% |  |
| 2014-12-09 | BLUE@2013-06-19 | BLUE | -0.01250 | 72.4% | -0.9051% | 28.8% |  |
| 2016-06-03 | TLN@2015-06-02 | TLN | -0.04761 | 17.2% | -0.8174% | 26.0% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | -0.00790 | 95.2% | -0.7523% | 24.0% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | -0.00511 | 145.0% | -0.7405% | 23.6% |  |
| 2018-10-29 | DNR@2004-01-02 | DNR | -0.03023 | -23.7% | 0.7157% | -22.8% |  |
| 2021-10-11 | ANY@2014-07-08 | ANY | -0.02891 | 23.8% | -0.6872% | 21.9% |  |
| 2020-08-11 | ARCT@2017-11-16 | ARCT | -0.04037 | -16.4% | 0.6620% | -21.1% |  |
| 2016-08-08 | MFRM@2011-11-18 | MFRM | -0.00566 | 114.4% | -0.6476% | 20.6% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.45

- Top 1% of name-days: 220% of the gross P&L (54% of the absolute contributions); top 10 names: 40%.
- Returns clipped at ±30%: gross Sharpe -0.41 (return a year -2.58% against -3.09%).
- Against the market: long side -0.52% a year (Sharpe -0.18), short side -2.57% (Sharpe -0.34; positive = its names lagged the market); long share 17%. Raw: long 7.72%, short -10.81%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -26% | 0.80% | 0.19 | 0.29 |
| mid | 97% | -2.99% | -0.60 | 0.36 |
| high | 29% | -0.90% | -0.27 | 0.34 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| AAVL@2014-07-31 | ADVM | 0.520% | -16.8% | 645 |
| CLVS@2011-11-16 | CLVS | 0.504% | -16.3% | 1903 |
| MYOK@2015-10-29 |  | -0.448% | 14.5% | 792 |
| ALDR@2014-05-08 |  | -0.388% | 12.6% | 1083 |
| BLUE@2013-06-19 | BLUE | -0.374% | 12.1% | 1858 |
| TGTX@2013-05-30 | TGTX | -0.371% | 12.0% | 1569 |
| AMC@2013-12-18 | AMC | -0.344% | 11.1% | 1481 |
| SCTY@2012-12-13 |  | -0.324% | 10.5% | 751 |
| PODD@2007-05-15 | PODD | -0.314% | 10.2% | 2500 |
| EVH@2015-06-05 | EVH | 0.306% | -9.9% | 1295 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-04-29 | AAVL@2014-07-31 | ADVM | -0.08673 | -62.3% | 5.4037% | -17.5% |  |
| 2019-09-16 | ALDR@2014-05-08 | ALDR | -0.04489 | 83.9% | -3.7663% | 12.2% |  |
| 2020-04-06 | IMMU@2004-01-02 | IMMU | -0.03343 | 99.8% | -3.3361% | 10.8% |  |
| 2014-12-09 | BLUE@2013-06-19 | BLUE | -0.04433 | 72.4% | -3.2086% | 10.4% |  |
| 2020-05-11 | MYOK@2015-10-29 | MYOK | -0.05412 | 58.6% | -3.1725% | 10.3% |  |
| 2020-05-05 | TGTX@2013-05-30 | TGTX | -0.09222 | 33.9% | -3.1309% | 10.2% |  |
| 2014-09-15 | AVN@2004-01-02 | AVNR | -0.03276 | 85.3% | -2.7949% | 9.1% |  |
| 2013-05-07 | PODD@2007-05-15 | PODD | -0.18765 | 14.9% | -2.7918% | 9.1% |  |
| 2012-08-23 | ROSG@2007-02-27 | ROSG | -0.07053 | 34.5% | -2.4306% | 7.9% |  |
| 2013-01-02 | ACHN@2006-10-26 | ACHN | -0.30550 | 7.9% | -2.4028% | 7.8% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.63 | -0.64 | -0.62 |

## Trials

Trials in this window, every evaluation counted: **69,512**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
