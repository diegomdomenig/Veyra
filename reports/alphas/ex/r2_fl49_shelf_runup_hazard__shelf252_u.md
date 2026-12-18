# r2_fl49_shelf_runup_hazard__shelf252_u

FL49 shelf filer: -(1 + max(U, 0)) for a firm with a non-automatic shelf (S-3, F-3, known by 15:30) known in the last 252 sessions, whether or not it has sold from it since; others 0, sessions with none NaN; U as in the main (z of the 63-session industry-adjusted return to t-1): the run-up orders the shelf filers.

Family FL, catalogue idea FL49; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=2)** | **0.81** |
| Sharpe, gross, unsmoothed | 0.80 |
| Sharpe, gross, after momentum and reversal (h=2 / h0) | 0.89 / 0.86 |
| Sharpe, gross, returns clipped at ±30% (h=2 / h0) | 1.06 / 1.04 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -81% / 32% / -38% |
| rank IC (1 session ahead), mean | -0.0061 |
| IC information ratio, annualised | -0.78 |
| IC t-stat (Newey-West, 10 lags) | -2.51 |
| years with positive IC | 10% |
| share of names scored exactly 0 (sparse above 50%) | 96% |
| event IC (scored names only), mean / t-stat | -0.0211 / -5.20 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.59 |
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
| Sharpe, gross, returns clipped at ±30% | 1.06 | 0.79 |
| rank IC x 100 | -0.61 | 0.01 |
| IC t-stat | -2.51 | 0.05 |
| P&L t-stat, gross, unsmoothed | 2.59 | 1.81 |
| Sharpe, gross, best-net half-life | 0.81 | 0.59 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.62 | 0.47 |
| best-net half-life | 2 | 2 |
| style R² | 0.23 | 0.53 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=2) | 0.81 | **0.89** | -0.18 | 0.05 | 0.06 |
| unsmoothed (h0) | 0.80 | 0.86 | -0.18 | 0.06 | 0.06 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.01 | -0.05 | -0.30 | 0.09 | 0.03 | -0.18 | -0.26 | -0.05 | -0.08 | 0.09 | 0.09 | 0.17 | 0.36 | 0.22 | -0.11 | 0.23 | 0.47 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.59 | 0.80 | 2.07% | 0.50% | 4.0% |
| 2 | 0.62 | 0.81 | 2.16% | 0.42% | 3.4% |
| 5 | 0.62 | 0.80 | 2.14% | 0.40% | 3.2% |
| 10 | 0.60 | 0.78 | 2.07% | 0.39% | 3.1% |
| 20 | 0.57 | 0.75 | 1.94% | 0.38% | 3.0% |
| 40 | 0.52 | 0.71 | 1.71% | 0.37% | 2.9% |
| 60 | 0.48 | 0.67 | 1.56% | 0.36% | 2.9% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.61 | -0.60 | -0.60 | -0.60 | -0.61 | -0.60 | -0.58 | -0.58 | -0.56 | -0.57 | -0.58 | -0.58 | -0.58 | -0.58 | -0.57 | -0.57 | -0.56 | -0.58 | -0.59 | -0.59 |

## By year

Sharpe gross / net at the best-gross half-life (h=2), unsmoothed (h0) and at the best-net half-life (h=2).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -1.06 | 0.94 | 0.68 | 0.97 | 0.68 | 0.94 | 0.68 |
| 2013 | -0.13 | 0.85 | 0.60 | 0.86 | 0.58 | 0.85 | 0.60 |
| 2014 | -1.11 | -0.84 | -1.01 | -0.69 | -0.88 | -0.84 | -1.01 |
| 2015 | -0.84 | 1.80 | 1.60 | 1.77 | 1.55 | 1.80 | 1.60 |
| 2016 | 0.13 | 1.91 | 1.68 | 1.70 | 1.46 | 1.91 | 1.68 |
| 2017 | -0.72 | 0.67 | 0.45 | 0.66 | 0.43 | 0.67 | 0.45 |
| 2018 | -0.25 | 1.02 | 0.83 | 1.06 | 0.84 | 1.02 | 0.83 |
| 2019 | -0.29 | 0.68 | 0.50 | 0.65 | 0.46 | 0.68 | 0.50 |
| 2020 | -0.32 | 0.08 | -0.09 | 0.09 | -0.10 | 0.08 | -0.09 |
| 2021 | -1.47 | 1.59 | 1.42 | 1.54 | 1.35 | 1.59 | 1.42 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=2), gross Sharpe 0.81

- Top 1% of name-days: -81% of the gross P&L (32% of the absolute contributions); top 10 names: -38%.
- Returns clipped at ±30%: gross Sharpe 1.06 (return a year 3.32% against 2.84%).
- Against the market: long side 0.40% a year (Sharpe 0.17), short side 2.43% (Sharpe 0.55; positive = its names lagged the market); long share 14%. Raw: long 8.27%, short -5.43%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 70% | 1.97% | 0.64 | 0.50 |
| mid | 41% | 1.16% | 0.49 | 0.29 |
| high | -11% | -0.30% | -0.23 | 0.21 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| MGNX@2013-10-10 | MGNX | -0.156% | -5.5% | 1700 |
| PBYI@2012-10-19 | PBYI | -0.156% | -5.5% | 1909 |
| NVAX@2004-01-02 | NVAX | -0.144% | -5.1% | 985 |
| TMSTw@2014-06-19 | TMST | -0.134% | -4.7% | 1132 |
| STRP@2013-08-01 |  | -0.131% | -4.6% | 523 |
| ITMN@2004-01-02 |  | -0.125% | -4.4% | 691 |
| RCPT@2013-05-09 |  | -0.123% | -4.3% | 295 |
| ESPR@2013-06-26 | ESPR | 0.119% | 4.2% | 1720 |
| REGI@2012-01-19 | REGI | -0.117% | -4.1% | 2056 |
| ENPH@2012-03-30 | ENPH | -0.114% | -4.0% | 947 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00699 | 295.4% | -2.0651% | -7.3% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00648 | 230.9% | -1.4969% | -5.3% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00725 | 193.5% | -1.4025% | -4.9% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | -0.00685 | 145.0% | -0.9937% | -3.5% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | -0.00522 | 170.8% | -0.8921% | -3.1% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | -0.00582 | 151.2% | -0.8807% | -3.1% |  |
| 2019-03-18 | DERM@2014-10-03 | DERM | -0.00756 | 84.4% | -0.6378% | -2.3% |  |
| 2019-08-13 | DCPH@2017-09-28 | DCPH | -0.00718 | 79.9% | -0.5738% | -2.0% |  |
| 2019-06-06 | LJPC@2004-01-02 | LJPC | -0.00613 | 92.5% | -0.5671% | -2.0% |  |
| 2016-01-29 | TMSTw@2014-06-19 | TMST | -0.00722 | 75.0% | -0.5415% | -1.9% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.80

- Top 1% of name-days: -80% of the gross P&L (32% of the absolute contributions); top 10 names: -31%.
- Returns clipped at ±30%: gross Sharpe 1.04 (return a year 3.29% against 2.82%).
- Against the market: long side 0.41% a year (Sharpe 0.17), short side 2.41% (Sharpe 0.54; positive = its names lagged the market); long share 15%. Raw: long 8.28%, short -5.46%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 70% | 1.98% | 0.65 | 0.50 |
| mid | 41% | 1.15% | 0.48 | 0.29 |
| high | -11% | -0.31% | -0.24 | 0.21 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| PBYI@2012-10-19 | PBYI | -0.157% | -5.5% | 1909 |
| MGNX@2013-10-10 | MGNX | -0.154% | -5.5% | 1700 |
| TMSTw@2014-06-19 | TMST | -0.144% | -5.1% | 1132 |
| NVAX@2004-01-02 | NVAX | -0.142% | -5.0% | 985 |
| STRP@2013-08-01 |  | -0.130% | -4.6% | 523 |
| RCPT@2013-05-09 |  | -0.125% | -4.4% | 295 |
| ITMN@2004-01-02 |  | -0.125% | -4.4% | 691 |
| ESPR@2013-06-26 | ESPR | 0.120% | 4.3% | 1720 |
| REGI@2012-01-19 | REGI | -0.116% | -4.1% | 2056 |
| RCAP@2013-06-05 | RCAP | 0.111% | 3.9% | 210 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00703 | 295.4% | -2.0763% | -7.4% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00650 | 230.9% | -1.5015% | -5.3% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00734 | 193.5% | -1.4198% | -5.0% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | -0.00706 | 145.0% | -1.0235% | -3.6% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | -0.00522 | 170.8% | -0.8908% | -3.2% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | -0.00579 | 151.2% | -0.8760% | -3.1% |  |
| 2019-03-18 | DERM@2014-10-03 | DERM | -0.00755 | 84.4% | -0.6372% | -2.3% |  |
| 2019-08-13 | DCPH@2017-09-28 | DCPH | -0.00733 | 79.9% | -0.5859% | -2.1% |  |
| 2019-06-06 | LJPC@2004-01-02 | LJPC | -0.00600 | 92.5% | -0.5553% | -2.0% |  |
| 2016-01-29 | TMSTw@2014-06-19 | TMST | -0.00732 | 75.0% | -0.5487% | -1.9% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.29 | -0.50 | -0.72 |

## Trials

Trials in this window, every evaluation counted: **51,354**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
