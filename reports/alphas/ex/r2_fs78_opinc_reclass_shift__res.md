# r2_fs78_opinc_reclass_shift__res

The main score residualised among event names on operating margin, its 252-session change and (op_income - pretax_income) / revenue.

Family FU-S, catalogue idea FS78; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.31** |
| Sharpe, gross, unsmoothed | 0.31 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.29 / 0.29 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.31 / 0.31 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -66% / 47% / -83% |
| rank IC (1 session ahead), mean | 0.0029 |
| IC information ratio, annualised | 0.50 |
| IC t-stat (Newey-West, 10 lags) | 1.63 |
| years with positive IC | 70% |
| share of names scored exactly 0 (sparse above 50%) | 98% |
| event IC (scored names only), mean / t-stat | 0.0030 / 0.83 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.92 |
| best-net smoothing half-life (sessions) | 40 |
| Sharpe, gross, best-net half-life | 0.28 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.10 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.05 |
| Sharpe, net, traded one session later | 0.10 |
| Sharpe, net of the cost model ($100M) | -0.15 |
| annual return, net of 5 bps | 0.31% |
| daily turnover | 2.8% |
| cost-model cost a year | 1.14% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.78% / 0.13% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 76% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.97.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.31 | 0.28 |
| best-gross half-life | 0 | 60 |
| Sharpe, gross, unsmoothed | 0.31 | 0.23 |
| residual Sharpe after momentum and reversal | 0.29 | 0.25 |
| Sharpe, gross, returns clipped at ±30% | 0.31 | 0.29 |
| rank IC x 100 | 0.29 | 0.17 |
| IC t-stat | 1.63 | 1.02 |
| P&L t-stat, gross, unsmoothed | 0.92 | 0.71 |
| Sharpe, gross, best-net half-life | 0.28 | 0.28 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.10 | 0.12 |
| best-net half-life | 40 | 60 |
| style R² | 0.05 | 0.06 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.31 | **0.29** | 0.11 | -0.04 | 0.02 |
| unsmoothed (h0) | 0.31 | 0.29 | 0.11 | -0.04 | 0.02 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.01 | -0.05 | 0.06 | -0.05 | -0.02 | 0.02 | 0.13 | -0.03 | 0.09 | 0.06 | -0.06 | -0.08 | -0.06 | -0.01 | 0.15 | 0.05 | -0.05 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.05 | 0.31 | 0.18% | 0.66% | 5.2% |
| 2 | 0.02 | 0.24 | 0.07% | 0.52% | 4.1% |
| 5 | 0.03 | 0.23 | 0.09% | 0.46% | 3.6% |
| 10 | 0.03 | 0.23 | 0.11% | 0.42% | 3.3% |
| 20 | 0.04 | 0.23 | 0.15% | 0.38% | 3.0% |
| 40 | 0.10 | 0.28 | 0.31% | 0.35% | 2.8% |
| 60 | 0.10 | 0.28 | 0.30% | 0.34% | 2.7% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.29 | 0.30 | 0.28 | 0.34 | 0.33 | 0.25 | 0.32 | 0.24 | 0.25 | 0.27 | 0.23 | 0.26 | 0.22 | 0.23 | 0.21 | 0.18 | 0.20 | 0.19 | 0.17 | 0.17 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=40).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.29 | -0.72 | -0.97 | -0.72 | -0.97 | -0.49 | -0.71 |
| 2013 | 0.50 | 1.26 | 0.87 | 1.26 | 0.87 | 0.44 | 0.19 |
| 2014 | 0.82 | 0.72 | 0.37 | 0.72 | 0.37 | 0.79 | 0.58 |
| 2015 | 0.37 | 0.36 | 0.09 | 0.36 | 0.09 | 0.69 | 0.48 |
| 2016 | -0.45 | 1.41 | 1.16 | 1.41 | 1.16 | 1.23 | 1.05 |
| 2017 | -0.04 | 2.31 | 2.03 | 2.31 | 2.03 | 2.30 | 2.11 |
| 2018 | -0.60 | -1.03 | -1.35 | -1.03 | -1.35 | -0.03 | -0.25 |
| 2019 | 0.43 | 0.19 | -0.11 | 0.19 | -0.11 | -0.40 | -0.58 |
| 2020 | 0.85 | -0.76 | -0.94 | -0.76 | -0.94 | -1.05 | -1.20 |
| 2021 | 0.72 | 0.10 | -0.09 | 0.10 | -0.09 | 0.33 | 0.18 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.31

- Top 1% of name-days: -66% of the gross P&L (47% of the absolute contributions); top 10 names: -83%.
- Returns clipped at ±30%: gross Sharpe 0.31 (return a year 1.07% against 1.09%).
- Against the market: long side 0.67% a year (Sharpe 0.27), short side 0.42% (Sharpe 0.13; positive = its names lagged the market); long share 61%. Raw: long 8.53%, short -7.44%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -21% | -0.23% | -0.10 | 0.32 |
| mid | -14% | -0.16% | -0.07 | 0.34 |
| high | 136% | 1.48% | 0.71 | 0.34 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| TLRY@2018-07-19 | TLRY | 0.323% | 29.6% | 588 |
| DAR@2004-01-02 | DAR | -0.296% | -27.2% | 2517 |
| EB@2018-09-20 | EB | -0.284% | -26.0% | 568 |
| NBR@2004-01-02 | NBR | 0.263% | 24.1% | 2037 |
| REGI@2012-01-19 | REGI | -0.243% | -22.3% | 2098 |
| AVLR@2018-06-15 | AVLR | -0.233% | -21.4% | 652 |
| COH@2004-01-02 | TPR | -0.223% | -20.5% | 2517 |
| WPXw@2011-12-12 |  | -0.217% | -19.9% | 1909 |
| SGMS@2004-01-02 | SGMS | 0.196% | 18.0% | 2517 |
| GEVO@2011-02-09 | GEVO | -0.191% | -17.5% | 232 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2017-09-07 | NLNK@2011-11-11 | NLNK | -0.01393 | 74.6% | -1.0386% | -9.5% |  |
| 2019-08-08 | ICUI@2004-01-02 | ICUI | -0.02978 | -33.3% | 0.9904% | 9.1% |  |
| 2019-07-30 | MDR@2004-01-02 | MDR | -0.02796 | -35.3% | 0.9874% | 9.1% |  |
| 2012-12-11 | TNS@2004-03-16 | TNS | -0.02203 | 42.6% | -0.9379% | -8.6% |  |
| 2012-09-04 | MRX@2004-01-02 | MRX | -0.02335 | 38.3% | -0.8944% | -8.2% |  |
| 2020-03-09 | WPXw@2011-12-12 | WPX | 0.01839 | -45.8% | -0.8433% | -7.8% |  |
| 2021-04-08 | PTC@2004-01-02 | PAR | 0.03216 | 25.5% | 0.8199% | 7.5% |  |
| 2021-11-08 | CRON@2018-02-27 | CRON | -0.03125 | 25.7% | -0.8018% | -7.4% |  |
| 2020-03-13 | REGI@2012-01-19 | REGI | -0.01687 | 46.8% | -0.7901% | -7.3% |  |
| 2021-09-09 | GEVO@2011-02-09 | GEVO | -0.02110 | 37.1% | -0.7834% | -7.2% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.29 | 0.20 | 0.42 |

## Trials

Trials in this window, every evaluation counted: **39,580**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
