# r2_fl49_shelf_runup_hazard__shelf252

FL49 shelf filer: -1 for a firm with a non-automatic shelf (S-3, F-3, known by 15:30) known in the last 252 sessions, whether or not it has sold from it since; others 0, sessions with none NaN.

Family FL, catalogue idea FL49; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=2)** | **0.81** |
| Sharpe, gross, unsmoothed | 0.80 |
| Sharpe, gross, after momentum and reversal (h=2 / h0) | 0.89 / 0.86 |
| Sharpe, gross, returns clipped at ±30% (h=2 / h0) | 1.06 / 1.05 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -82% / 32% / -38% |
| rank IC (1 session ahead), mean | -0.0061 |
| IC information ratio, annualised | -0.78 |
| IC t-stat (Newey-West, 10 lags) | -2.51 |
| years with positive IC | 10% |
| share of names scored exactly 0 (sparse above 50%) | 96% |
| event IC (scored names only), mean / t-stat | -0.0199 / -4.73 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.58 |
| best-net smoothing half-life (sessions) | 2 |
| Sharpe, gross, best-net half-life | 0.81 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.62 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.62 |
| Sharpe, net, traded one session later | 0.58 |
| Sharpe, net of the cost model ($100M) | 0.15 |
| annual return, net of 5 bps | 2.16% |
| daily turnover | 3.4% |
| cost-model cost a year | 2.05% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.40% / 2.43% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 91% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.84.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.81 | 0.59 |
| best-gross half-life | 2 | 2 |
| Sharpe, gross, unsmoothed | 0.80 | 0.58 |
| residual Sharpe after momentum and reversal | 0.89 | 0.71 |
| Sharpe, gross, returns clipped at ±30% | 1.06 | 0.80 |
| rank IC x 100 | -0.61 | 0.00 |
| IC t-stat | -2.51 | 0.01 |
| P&L t-stat, gross, unsmoothed | 2.58 | 1.81 |
| Sharpe, gross, best-net half-life | 0.81 | 0.59 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.62 | 0.47 |
| best-net half-life | 2 | 2 |
| style R² | 0.23 | 0.53 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=2) | 0.81 | **0.89** | -0.18 | 0.04 | 0.06 |
| unsmoothed (h0) | 0.80 | 0.86 | -0.17 | 0.06 | 0.05 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.01 | -0.05 | -0.30 | 0.09 | 0.03 | -0.19 | -0.25 | -0.05 | -0.08 | 0.10 | 0.09 | 0.17 | 0.36 | 0.22 | -0.11 | 0.23 | 0.47 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.59 | 0.80 | 2.07% | 0.50% | 3.9% |
| 2 | 0.62 | 0.81 | 2.16% | 0.42% | 3.4% |
| 5 | 0.62 | 0.80 | 2.15% | 0.40% | 3.2% |
| 10 | 0.60 | 0.79 | 2.09% | 0.39% | 3.1% |
| 20 | 0.58 | 0.76 | 1.97% | 0.38% | 3.0% |
| 40 | 0.53 | 0.72 | 1.75% | 0.37% | 2.9% |
| 60 | 0.50 | 0.69 | 1.60% | 0.36% | 2.9% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.61 | -0.60 | -0.61 | -0.61 | -0.61 | -0.60 | -0.58 | -0.58 | -0.56 | -0.57 | -0.58 | -0.57 | -0.59 | -0.58 | -0.57 | -0.57 | -0.56 | -0.58 | -0.59 | -0.59 |

## By year

Sharpe gross / net at the best-gross half-life (h=2), unsmoothed (h0) and at the best-net half-life (h=2).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -1.06 | 0.97 | 0.71 | 1.00 | 0.71 | 0.97 | 0.71 |
| 2013 | -0.12 | 0.88 | 0.63 | 0.89 | 0.62 | 0.88 | 0.63 |
| 2014 | -1.11 | -0.85 | -1.02 | -0.70 | -0.89 | -0.85 | -1.02 |
| 2015 | -0.84 | 1.80 | 1.60 | 1.76 | 1.55 | 1.80 | 1.60 |
| 2016 | 0.13 | 1.91 | 1.68 | 1.70 | 1.46 | 1.91 | 1.68 |
| 2017 | -0.73 | 0.64 | 0.43 | 0.66 | 0.43 | 0.64 | 0.43 |
| 2018 | -0.25 | 1.03 | 0.84 | 1.06 | 0.85 | 1.03 | 0.84 |
| 2019 | -0.29 | 0.69 | 0.51 | 0.67 | 0.47 | 0.69 | 0.51 |
| 2020 | -0.33 | 0.06 | -0.11 | 0.05 | -0.14 | 0.06 | -0.11 |
| 2021 | -1.47 | 1.60 | 1.42 | 1.55 | 1.35 | 1.60 | 1.42 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=2), gross Sharpe 0.81

- Top 1% of name-days: -82% of the gross P&L (32% of the absolute contributions); top 10 names: -38%.
- Returns clipped at ±30%: gross Sharpe 1.06 (return a year 3.33% against 2.84%).
- Against the market: long side 0.40% a year (Sharpe 0.17), short side 2.43% (Sharpe 0.55; positive = its names lagged the market); long share 14%. Raw: long 8.27%, short -5.43%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 69% | 1.96% | 0.64 | 0.50 |
| mid | 41% | 1.17% | 0.49 | 0.29 |
| high | -10% | -0.30% | -0.23 | 0.21 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| MGNX@2013-10-10 | MGNX | -0.160% | -5.7% | 1700 |
| PBYI@2012-10-19 | PBYI | -0.159% | -5.6% | 1909 |
| NVAX@2004-01-02 | NVAX | -0.137% | -4.8% | 985 |
| TMSTw@2014-06-19 | TMST | -0.135% | -4.7% | 1132 |
| STRP@2013-08-01 |  | -0.132% | -4.6% | 523 |
| ITMN@2004-01-02 |  | -0.127% | -4.5% | 691 |
| RCPT@2013-05-09 |  | -0.120% | -4.2% | 295 |
| ESPR@2013-06-26 | ESPR | 0.120% | 4.2% | 1720 |
| REGI@2012-01-19 | REGI | -0.116% | -4.1% | 2056 |
| ENPH@2012-03-30 | ENPH | -0.113% | -4.0% | 947 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00712 | 295.4% | -2.1046% | -7.4% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00664 | 230.9% | -1.5337% | -5.4% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00708 | 193.5% | -1.3693% | -4.8% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | -0.00697 | 145.0% | -1.0110% | -3.6% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | -0.00538 | 170.8% | -0.9181% | -3.2% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | -0.00595 | 151.2% | -0.8991% | -3.2% |  |
| 2019-03-18 | DERM@2014-10-03 | DERM | -0.00765 | 84.4% | -0.6452% | -2.3% |  |
| 2019-08-13 | DCPH@2017-09-28 | DCPH | -0.00711 | 79.9% | -0.5681% | -2.0% |  |
| 2019-06-06 | LJPC@2004-01-02 | LJPC | -0.00613 | 92.5% | -0.5665% | -2.0% |  |
| 2016-01-29 | TMSTw@2014-06-19 | TMST | -0.00731 | 75.0% | -0.5481% | -1.9% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.80

- Top 1% of name-days: -82% of the gross P&L (32% of the absolute contributions); top 10 names: -30%.
- Returns clipped at ±30%: gross Sharpe 1.05 (return a year 3.29% against 2.82%).
- Against the market: long side 0.41% a year (Sharpe 0.17), short side 2.40% (Sharpe 0.54; positive = its names lagged the market); long share 15%. Raw: long 8.28%, short -5.46%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 70% | 1.97% | 0.64 | 0.50 |
| mid | 41% | 1.16% | 0.48 | 0.29 |
| high | -11% | -0.30% | -0.24 | 0.21 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| PBYI@2012-10-19 | PBYI | -0.159% | -5.7% | 1909 |
| MGNX@2013-10-10 | MGNX | -0.158% | -5.6% | 1700 |
| TMSTw@2014-06-19 | TMST | -0.144% | -5.1% | 1132 |
| NVAX@2004-01-02 | NVAX | -0.135% | -4.8% | 985 |
| STRP@2013-08-01 |  | -0.130% | -4.6% | 523 |
| ITMN@2004-01-02 |  | -0.127% | -4.5% | 691 |
| RCPT@2013-05-09 |  | -0.123% | -4.4% | 295 |
| ESPR@2013-06-26 | ESPR | 0.122% | 4.3% | 1720 |
| REGI@2012-01-19 | REGI | -0.115% | -4.1% | 2056 |
| RCAP@2013-06-05 | RCAP | 0.113% | 4.0% | 210 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00716 | 295.4% | -2.1143% | -7.5% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00667 | 230.9% | -1.5404% | -5.5% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00714 | 193.5% | -1.3817% | -4.9% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | -0.00718 | 145.0% | -1.0415% | -3.7% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | -0.00538 | 170.8% | -0.9189% | -3.3% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | -0.00591 | 151.2% | -0.8944% | -3.2% |  |
| 2019-03-18 | DERM@2014-10-03 | DERM | -0.00763 | 84.4% | -0.6434% | -2.3% |  |
| 2019-08-13 | DCPH@2017-09-28 | DCPH | -0.00723 | 79.9% | -0.5779% | -2.1% |  |
| 2019-06-06 | LJPC@2004-01-02 | LJPC | -0.00610 | 92.5% | -0.5639% | -2.0% |  |
| 2016-01-29 | TMSTw@2014-06-19 | TMST | -0.00740 | 75.0% | -0.5550% | -2.0% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.29 | -0.50 | -0.72 |

## Trials

Trials in this window, every evaluation counted: **50,500**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
