# r2_an34_pt_against_price__ug_h21

As ug, DECAY over 21 sessions.

Family AN, catalogue idea AN34; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=5)** | **0.48** |
| Sharpe, gross, unsmoothed | 0.37 |
| Sharpe, gross, after momentum and reversal (h=5 / h0) | 0.40 / 0.29 |
| Sharpe, gross, returns clipped at ±30% (h=5 / h0) | 0.47 / 0.37 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 78% / 44% / 12% |
| rank IC (1 session ahead), mean | -0.0037 |
| IC information ratio, annualised | -0.59 |
| IC t-stat (Newey-West, 10 lags) | -1.37 |
| years with positive IC | 40% |
| share of names scored exactly 0 (sparse above 50%) | 98% |
| event IC (scored names only), mean / t-stat | 0.0073 / 1.41 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.28 |
| best-net smoothing half-life (sessions) | 5 |
| Sharpe, gross, best-net half-life | 0.48 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.18 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.18 |
| Sharpe, net, traded one session later | 0.14 |
| Sharpe, net of the cost model ($100M) | -0.43 |
| annual return, net of 5 bps | 0.44% |
| daily turnover | 4.9% |
| cost-model cost a year | 2.11% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.65% / 0.51% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 42% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.94.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.48 | 0.35 |
| best-gross half-life | 5 | 5 |
| Sharpe, gross, unsmoothed | 0.37 | 0.31 |
| residual Sharpe after momentum and reversal | 0.40 | 0.30 |
| Sharpe, gross, returns clipped at ±30% | 0.47 | 0.33 |
| rank IC x 100 | -0.37 | -0.16 |
| IC t-stat | -1.37 | -0.69 |
| P&L t-stat, gross, unsmoothed | 1.28 | 1.10 |
| Sharpe, gross, best-net half-life | 0.48 | 0.35 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.18 | 0.09 |
| best-net half-life | 5 | 5 |
| style R² | 0.05 | 0.08 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=5) | 0.48 | **0.40** | 0.09 | 0.02 | 0.03 |
| unsmoothed (h0) | 0.37 | 0.29 | 0.08 | 0.03 | 0.02 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.03 | -0.08 | 0.11 | -0.06 | 0.04 | -0.04 | 0.14 | -0.06 | 0.08 | -0.01 | -0.09 | -0.11 | -0.03 | -0.12 | 0.09 | 0.05 | 0.17 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.04 | 0.37 | -0.12% | 1.01% | 8.0% |
| 2 | 0.07 | 0.39 | 0.18% | 0.74% | 5.9% |
| 5 | 0.18 | 0.48 | 0.44% | 0.61% | 4.9% |
| 10 | 0.13 | 0.40 | 0.30% | 0.49% | 3.9% |
| 20 | 0.05 | 0.30 | 0.11% | 0.39% | 3.1% |
| 40 | -0.15 | 0.08 | -0.32% | 0.33% | 2.6% |
| 60 | -0.10 | 0.12 | -0.22% | 0.30% | 2.4% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.37 | -0.30 | -0.34 | -0.32 | -0.29 | -0.20 | -0.12 | -0.15 | -0.16 | -0.07 | -0.18 | -0.11 | -0.13 | -0.19 | -0.07 | 0.07 | 0.15 | 0.08 | -0.07 | -0.09 |

## By year

Sharpe gross / net at the best-gross half-life (h=5), unsmoothed (h0) and at the best-net half-life (h=5).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.40 | -0.34 | -0.60 | -1.51 | -1.88 | -0.34 | -0.60 |
| 2013 | -0.79 | 0.06 | -0.43 | 0.23 | -0.53 | 0.06 | -0.43 |
| 2014 | 0.29 | 1.51 | 1.14 | 0.73 | 0.20 | 1.51 | 1.14 |
| 2015 | -0.43 | 0.01 | -0.24 | 0.56 | 0.26 | 0.01 | -0.24 |
| 2016 | nan | n/a | n/a | n/a | n/a | n/a | n/a |
| 2017 | nan | n/a | n/a | n/a | n/a | n/a | n/a |
| 2018 | 0.13 | 1.25 | 1.07 | 1.24 | 0.92 | 1.25 | 1.07 |
| 2019 | 0.07 | -0.45 | -0.80 | 0.11 | -0.43 | -0.45 | -0.80 |
| 2020 | -0.50 | 0.83 | 0.45 | 0.85 | 0.33 | 0.83 | 0.45 |
| 2021 | -0.56 | 1.50 | 1.08 | 0.70 | 0.22 | 1.50 | 1.08 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=5), gross Sharpe 0.48

- Top 1% of name-days: 78% of the gross P&L (44% of the absolute contributions); top 10 names: 12%.
- Returns clipped at ±30%: gross Sharpe 0.47 (return a year 1.10% against 1.17%).
- Against the market: long side 0.65% a year (Sharpe 0.28), short side 0.51% (Sharpe 0.24; positive = its names lagged the market); long share 56%. Raw: long 6.64%, short -5.47%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 21% | 0.24% | 0.19 | 0.10 |
| mid | 76% | 0.88% | 0.54 | 0.15 |
| high | 4% | 0.04% | 0.02 | 0.23 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| FANG@2012-10-12 | FANG | 0.144% | 12.3% | 949 |
| WAGE@2012-05-10 |  | 0.137% | 11.7% | 381 |
| AMHC@2004-01-02 | TVTY | 0.130% | 11.1% | 1194 |
| EXPE@2005-08-09 | EXPE | -0.110% | -9.4% | 1194 |
| SNTA@2007-02-06 | MDGL | 0.109% | 9.3% | 985 |
| CNCE@2014-02-13 | CNCE | -0.098% | -8.4% | 397 |
| CLF@2004-01-02 | CLF | -0.098% | -8.4% | 1153 |
| HP@2004-01-02 | HP | 0.087% | 7.4% | 1194 |
| ARCT@2017-11-16 | ARCT | -0.083% | -7.1% | 357 |
| RIMM@2004-01-02 | BB | -0.082% | -7.0% | 984 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-01-08 | AVII@2004-01-02 | SRPT | -0.01819 | -51.3% | 0.9328% | 8.0% |  |
| 2013-04-19 | VRTX@2004-01-02 | VRTX | 0.01452 | 61.9% | 0.8987% | 7.7% |  |
| 2019-03-14 | WAGE@2012-05-10 | WAGE | 0.02871 | 30.5% | 0.8767% | 7.5% |  |
| 2021-01-26 | VIR@2019-10-11 | VIR | 0.01127 | 74.3% | 0.8374% | 7.2% |  |
| 2019-03-21 | BIIB@2004-01-02 | BIIB | -0.02618 | -29.2% | 0.7651% | 6.6% |  |
| 2020-03-19 | NCMI@2007-02-08 | NCMI | 0.01212 | 62.4% | 0.7560% | 6.5% |  |
| 2019-08-07 | WTW@2004-01-02 | WW | 0.01687 | 42.6% | 0.7196% | 6.2% |  |
| 2019-09-27 | CNCE@2014-02-13 | CNCE | 0.01861 | -36.7% | -0.6827% | -5.8% |  |
| 2013-06-03 | SNTA@2007-02-06 | SNTA | -0.02003 | -34.0% | 0.6814% | 5.8% |  |
| 2020-03-19 | TLRY@2018-07-19 | TLRY | -0.01148 | 55.9% | -0.6414% | -5.5% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.37

- Top 1% of name-days: 97% of the gross P&L (49% of the absolute contributions); top 10 names: 49%.
- Returns clipped at ±30%: gross Sharpe 0.37 (return a year 0.95% against 1.00%).
- Against the market: long side 0.16% a year (Sharpe 0.06), short side 0.83% (Sharpe 0.38; positive = its names lagged the market); long share 16%. Raw: long 5.24%, short -4.25%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -1% | -0.01% | -0.01 | 0.09 |
| mid | 101% | 1.01% | 0.58 | 0.13 |
| high | -0% | -0.00% | -0.00 | 0.20 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| AMHC@2004-01-02 | TVTY | 0.159% | 16.0% | 1057 |
| FANG@2012-10-12 | FANG | 0.148% | 14.8% | 845 |
| CHGO@2004-01-02 | BJRI | 0.128% | 12.8% | 1057 |
| CNCE@2014-02-13 | CNCE | -0.121% | -12.1% | 356 |
| ARCT@2017-11-16 | ARCT | -0.120% | -12.1% | 356 |
| EXPE@2005-08-09 | EXPE | -0.112% | -11.2% | 1057 |
| SHAK@2015-01-30 | SHAK | 0.110% | 11.0% | 712 |
| FTNT@2009-11-18 | FTNT | 0.100% | 10.0% | 1057 |
| VIR@2019-10-11 | VIR | 0.099% | 10.0% | 314 |
| RHAT@2004-01-02 |  | 0.096% | 9.7% | 448 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-01-26 | VIR@2019-10-11 | VIR | 0.02448 | 74.3% | 1.8197% | 18.3% |  |
| 2021-01-08 | AVII@2004-01-02 | SRPT | -0.02150 | -51.3% | 1.1027% | 11.1% |  |
| 2013-06-03 | SNTA@2007-02-06 | SNTA | -0.02829 | -34.0% | 0.9621% | 9.7% |  |
| 2019-03-14 | WAGE@2012-05-10 | WAGE | 0.02874 | 30.5% | 0.8774% | 8.8% |  |
| 2021-12-22 | ALLK@2018-07-19 | ALLK | 0.00965 | -89.9% | -0.8669% | -8.7% | yes |
| 2019-08-07 | WTW@2004-01-02 | WW | 0.01996 | 42.6% | 0.8510% | 8.6% |  |
| 2020-03-19 | NCMI@2007-02-08 | NCMI | 0.01230 | 62.4% | 0.7671% | 7.7% |  |
| 2021-01-07 | ARCT@2017-11-16 | ARCT | -0.02131 | 35.6% | -0.7597% | -7.6% |  |
| 2020-01-16 | SIG@2004-11-16 | SIG | -0.01804 | 40.2% | -0.7255% | -7.3% |  |
| 2020-08-19 | MNTA@2004-06-22 | MNTA | 0.00984 | 69.2% | 0.6805% | 6.8% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.58 | -0.07 | -0.15 |

## Trials

Trials in this window, every evaluation counted: **92,311**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
