# r2_nw4_overnight_news_gap_drift__vol

As main with scale = vol (risk-equalised: the event study in sigma units continues on both signs).

Family NW, catalogue idea NW4; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=20)** | **0.73** |
| Sharpe, gross, unsmoothed | -0.18 |
| Sharpe, gross, after momentum and reversal (h=20 / h0) | 0.73 / -0.19 |
| Sharpe, gross, returns clipped at ±30% (h=20 / h0) | 0.76 / -0.17 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 79% / 23% / 16% |
| rank IC (1 session ahead), mean | -0.0009 |
| IC information ratio, annualised | -0.65 |
| IC t-stat (Newey-West, 10 lags) | -0.99 |
| years with positive IC | 40% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | -0.0060 / -0.93 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.61 |
| best-net smoothing half-life (sessions) | 20 |
| Sharpe, gross, best-net half-life | 0.73 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.40 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.40 |
| Sharpe, net, traded one session later | 0.43 |
| Sharpe, net of the cost model ($100M) | -0.40 |
| annual return, net of 5 bps | 1.22% |
| daily turnover | 5.8% |
| cost-model cost a year | 3.22% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 2.18% / 0.02% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 24% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.84.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.73 | 0.66 |
| best-gross half-life | 20 | 20 |
| Sharpe, gross, unsmoothed | -0.18 | 0.13 |
| residual Sharpe after momentum and reversal | 0.73 | 0.76 |
| Sharpe, gross, returns clipped at ±30% | 0.76 | 0.68 |
| rank IC x 100 | -0.09 | 0.09 |
| IC t-stat | -0.99 | 1.00 |
| P&L t-stat, gross, unsmoothed | -0.61 | 0.41 |
| Sharpe, gross, best-net half-life | 0.73 | 0.66 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.40 | 0.39 |
| best-net half-life | 20 | 20 |
| style R² | 0.01 | 0.02 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=20) | 0.73 | **0.73** | 0.00 | -0.00 | 0.00 |
| unsmoothed (h0) | -0.18 | -0.19 | -0.01 | 0.03 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.01 | -0.00 | 0.04 | -0.02 | 0.01 | 0.04 | -0.00 | -0.00 | 0.03 | 0.02 | -0.01 | -0.03 | 0.01 | -0.05 | -0.02 | 0.01 | 0.35 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.99 | -0.18 | -4.97% | 4.02% | 31.9% |
| 2 | -0.76 | -0.21 | -3.59% | 2.50% | 19.8% |
| 5 | -0.61 | -0.19 | -2.77% | 1.73% | 13.7% |
| 10 | -0.46 | -0.11 | -1.81% | 1.16% | 9.2% |
| 20 | 0.40 | 0.73 | 1.22% | 0.74% | 5.8% |
| 40 | 0.19 | 0.53 | 0.43% | 0.49% | 3.9% |
| 60 | -0.20 | 0.15 | -0.40% | 0.44% | 3.5% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.09 | -0.00 | 0.00 | -0.19 | 0.07 | 0.14 | -0.12 | -0.12 | -0.10 | -0.01 | 0.01 | 0.00 | 0.21 | 0.09 | 0.01 | -0.12 | -0.03 | 0.01 | 0.00 | 0.02 |

## By year

Sharpe gross / net at the best-gross half-life (h=20), unsmoothed (h0) and at the best-net half-life (h=20).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.15 | -0.32 | -0.71 | 0.34 | -0.56 | -0.32 | -0.71 |
| 2013 | 0.01 | 2.77 | 2.31 | 2.36 | 1.45 | 2.77 | 2.31 |
| 2014 | -0.26 | -0.51 | -0.97 | -1.12 | -2.45 | -0.51 | -0.97 |
| 2015 | -0.07 | -0.45 | -0.85 | -0.25 | -1.23 | -0.45 | -0.85 |
| 2016 | -0.49 | 0.58 | 0.24 | -1.80 | -2.47 | 0.58 | 0.24 |
| 2017 | -0.37 | 1.61 | 1.29 | -1.12 | -1.74 | 1.61 | 1.29 |
| 2018 | -0.09 | 0.56 | 0.22 | -1.26 | -2.19 | 0.56 | 0.22 |
| 2019 | -0.50 | 1.07 | 0.82 | 0.18 | -0.38 | 1.07 | 0.82 |
| 2020 | 0.15 | 0.90 | 0.66 | 0.68 | 0.17 | 0.90 | 0.66 |
| 2021 | 0.15 | 0.44 | 0.07 | 0.29 | -0.53 | 0.44 | 0.07 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=20), gross Sharpe 0.73

- Top 1% of name-days: 79% of the gross P&L (23% of the absolute contributions); top 10 names: 16%.
- Returns clipped at ±30%: gross Sharpe 0.76 (return a year 2.18% against 2.19%).
- Against the market: long side 2.18% a year (Sharpe 0.76), short side 0.02% (Sharpe 0.01; positive = its names lagged the market); long share 99%. Raw: long 9.92%, short -7.73%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 37% | 0.81% | 0.47 | 0.20 |
| mid | 23% | 0.50% | 0.25 | 0.30 |
| high | 40% | 0.88% | 0.46 | 0.43 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| QRVO@2015-01-02 | QRVO | 0.458% | 20.9% | 791 |
| MCHP@2004-01-02 | MCHP | -0.362% | -16.5% | 1914 |
| PRTA@2012-12-21 | PRTA | 0.331% | 15.1% | 1341 |
| ARRY@2004-01-02 |  | 0.240% | 10.9% | 397 |
| ALNY@2004-05-28 | ALNY | -0.175% | -8.0% | 1656 |
| AVII@2004-01-02 | SRPT | 0.160% | 7.3% | 1417 |
| BOOT@2014-10-30 | BOOT | 0.157% | 7.2% | 429 |
| ANF@2004-01-02 | ANF | -0.153% | -7.0% | 1097 |
| GRWG@2019-12-02 | GRWG | -0.152% | -7.0% | 181 |
| NTRA@2015-07-02 | NTRA | -0.146% | -6.7% | 327 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2017-09-20 | ALNY@2004-05-28 | ALNY | -0.03166 | 51.7% | -1.6372% | -7.5% |  |
| 2019-06-17 | ARRY@2004-01-02 | ARRY | 0.02480 | 56.9% | 1.4125% | 6.5% |  |
| 2020-11-05 | QRVO@2015-01-02 | QRVO | 0.12725 | 9.7% | 1.2322% | 5.6% |  |
| 2017-07-21 | COF@2004-01-02 | COF | -0.13719 | 8.6% | -1.1736% | -5.4% |  |
| 2020-11-06 | PDX@2004-01-02 | MD | 0.05860 | 17.5% | 1.0267% | 4.7% |  |
| 2014-01-10 | ICPT@2012-10-11 | ICPT | 0.01657 | 61.6% | 1.0210% | 4.7% |  |
| 2021-02-12 | PRTA@2012-12-21 | PRTA | 0.01943 | 45.5% | 0.8849% | 4.0% |  |
| 2020-12-10 | EGHT@2004-01-02 | EGHT | -0.02412 | 34.7% | -0.8368% | -3.8% |  |
| 2018-02-07 | ANAB@2017-01-26 | ANAB | -0.08852 | 9.4% | -0.8286% | -3.8% |  |
| 2020-12-21 | AGIO@2013-07-24 | AGIO | -0.02677 | 28.3% | -0.7584% | -3.5% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.18

- Top 1% of name-days: 30% of the gross P&L (12% of the absolute contributions); top 10 names: 124%.
- Returns clipped at ±30%: gross Sharpe -0.17 (return a year -0.84% against -0.89%).
- Against the market: long side -1.05% a year (Sharpe -0.28), short side 0.12% (Sharpe 0.03; positive = its names lagged the market); long share 113%. Raw: long 1.09%, short -1.98%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -136% | 1.21% | 0.39 | 0.06 |
| mid | 137% | -1.22% | -0.35 | 0.08 |
| high | 98% | -0.88% | -0.28 | 0.11 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ONXX@2004-01-02 | ONXX | -0.340% | 38.2% | 10 |
| DXC@2017-04-03 | DXC | -0.329% | 36.9% | 6 |
| CHEF@2011-07-28 | CHEF | 0.282% | -31.7% | 6 |
| RVNC@2014-02-06 | RVNC | -0.271% | 30.4% | 20 |
| CUB@2004-01-02 | CUB | 0.261% | -29.2% | 20 |
| LBIO@2015-02-26 | IOVA | -0.258% | 28.9% | 7 |
| PTCT@2013-06-20 | PTCT | -0.242% | 27.2% | 27 |
| EBIX@2004-01-02 | EBIX | 0.232% | -26.0% | 12 |
| CELG@2004-01-02 | CELG | -0.219% | 24.5% | 42 |
| ESPR@2013-06-26 | ESPR | -0.218% | 24.4% | 11 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-06-21 | ONXX@2004-01-02 | ONXX | -0.08193 | 43.1% | -3.5286% | 39.7% |  |
| 2021-02-23 | EBIX@2004-01-02 | EBIX | -0.10112 | -23.9% | 2.4203% | -27.2% |  |
| 2020-03-16 | DXC@2017-04-03 | DXC | 0.08450 | -28.3% | -2.3945% | 26.9% |  |
| 2021-05-20 | LBIO@2015-02-26 | IOVA | -0.14323 | 14.8% | -2.1226% | 23.9% |  |
| 2020-04-06 | PRTA@2012-12-21 | PRTA | -0.12967 | 14.7% | -1.9043% | 21.4% |  |
| 2014-01-10 | ICPT@2012-10-11 | ICPT | 0.03060 | 61.6% | 1.8854% | -21.2% |  |
| 2021-10-18 | RVNC@2014-02-06 | RVNC | 0.04414 | -39.2% | -1.7298% | 19.4% |  |
| 2017-12-06 | TROX@2012-06-18 | TROX | 0.06119 | -27.0% | -1.6538% | 18.6% |  |
| 2020-03-09 | JPM@2004-01-02 | JPM | -0.12022 | -13.5% | 1.6285% | -18.3% |  |
| 2020-03-24 | CHEF@2011-07-28 | CHEF | 0.02731 | 55.2% | 1.5079% | -16.9% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.04 | -0.10 | -0.14 |

## Trials

Trials in this window, every evaluation counted: **42,996**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
