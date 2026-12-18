# r2_ow23_forced_vs_chosen_selling__h21_dlate

13F implied flows of active filers (10-500 positions): forced sellers (outflow <= -15%, cut >= 60% of positions) vs chosen sales (flow >= -5%, cut <= 40%); ACT, live 21 sessions, reports known more than 35 days after the quarter end.

Family OW, catalogue idea OW23; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.52** |
| Sharpe, gross, unsmoothed | 0.52 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.48 / 0.48 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.52 / 0.52 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 37% / 24% / 25% |
| rank IC (1 session ahead), mean | 0.0013 |
| IC information ratio, annualised | 0.31 |
| IC t-stat (Newey-West, 10 lags) | 0.87 |
| years with positive IC | 60% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0013 / 0.89 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.63 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | -0.11 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.55 |
| Sharpe, net of 5 bps/side, best-gross half-life | -1.50 |
| Sharpe, net, traded one session later | -0.61 |
| Sharpe, net of the cost model ($100M) | -1.03 |
| annual return, net of 5 bps | -0.85% |
| daily turnover | 3.4% |
| cost-model cost a year | 1.17% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -0.07% / -0.11% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 83% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.72.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.52 | 0.32 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.52 | 0.32 |
| residual Sharpe after momentum and reversal | 0.48 | 0.28 |
| Sharpe, gross, returns clipped at ±30% | 0.52 | 0.29 |
| rank IC x 100 | 0.13 | -0.15 |
| IC t-stat | 0.87 | -1.31 |
| P&L t-stat, gross, unsmoothed | 1.63 | 1.05 |
| Sharpe, gross, best-net half-life | -0.11 | 0.08 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.55 | -0.24 |
| best-net half-life | 60 | 60 |
| style R² | 0.14 | 0.44 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.52 | **0.48** | 0.07 | -0.01 | 0.03 |
| unsmoothed (h0) | 0.52 | 0.48 | 0.07 | -0.01 | 0.03 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.05 | 0.02 | -0.01 | 0.07 | -0.10 | 0.21 | 0.19 | -0.02 | 0.04 | 0.07 | -0.07 | 0.00 | 0.05 | 0.13 | 0.02 | 0.14 | -0.96 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.50 | 0.52 | -2.54% | 3.19% | 25.3% |
| 2 | -0.92 | 0.42 | -1.51% | 1.98% | 15.7% |
| 5 | -0.72 | 0.32 | -1.16% | 1.44% | 11.5% |
| 10 | -0.65 | 0.11 | -1.01% | 0.93% | 7.4% |
| 20 | -0.59 | -0.02 | -0.89% | 0.61% | 4.9% |
| 40 | -0.56 | -0.08 | -0.85% | 0.48% | 3.8% |
| 60 | -0.55 | -0.11 | -0.85% | 0.43% | 3.4% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.13 | 0.16 | 0.13 | -0.02 | 0.00 | -0.03 | 0.12 | 0.17 | 0.19 | 0.20 | 0.25 | 0.28 | 0.35 | 0.23 | 0.17 | 0.21 | 0.21 | 0.17 | 0.11 | 0.08 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.25 | 0.58 | -2.30 | 0.58 | -2.30 | -1.03 | -1.55 |
| 2013 | 0.10 | 0.35 | -1.78 | 0.35 | -1.78 | 0.29 | -0.28 |
| 2014 | -0.93 | -0.90 | -3.04 | -0.90 | -3.04 | -1.43 | -1.95 |
| 2015 | 0.58 | -0.00 | -2.13 | -0.00 | -2.13 | 0.15 | -0.35 |
| 2016 | 0.47 | 1.32 | -0.67 | 1.32 | -0.67 | -1.19 | -1.64 |
| 2017 | 0.63 | 0.46 | -1.99 | 0.46 | -1.99 | 0.92 | 0.43 |
| 2018 | 0.60 | 1.41 | -0.56 | 1.41 | -0.56 | -0.00 | -0.52 |
| 2019 | 0.58 | 1.28 | -0.87 | 1.28 | -0.87 | 0.44 | -0.02 |
| 2020 | -0.02 | -0.24 | -1.62 | -0.24 | -1.62 | 0.60 | 0.29 |
| 2021 | -0.41 | 1.38 | -0.71 | 1.38 | -0.71 | -0.37 | -0.75 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.52

- Top 1% of name-days: 37% of the gross P&L (24% of the absolute contributions); top 10 names: 25%.
- Returns clipped at ±30%: gross Sharpe 0.52 (return a year 0.85% against 0.86%).
- Against the market: long side 0.34% a year (Sharpe 0.23), short side 0.52% (Sharpe 0.32; positive = its names lagged the market); long share 40%. Raw: long 4.26%, short -3.40%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -19% | -0.16% | -0.15 | 0.21 |
| mid | 75% | 0.65% | 0.56 | 0.26 |
| high | 44% | 0.38% | 0.30 | 0.35 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| PRTA@2012-12-21 | PRTA | 0.063% | 7.3% | 1612 |
| MTZ@2004-01-02 | MTZ | 0.056% | 6.6% | 2078 |
| AVII@2004-01-02 | SRPT | -0.052% | -6.1% | 1939 |
| URI@2004-01-02 | URI | 0.051% | 6.0% | 2078 |
| EDIT@2016-02-03 | EDIT | 0.049% | 5.8% | 1055 |
| RIG@2004-01-02 | RIG | 0.048% | 5.5% | 1595 |
| ANF@2004-01-02 | ANF | 0.047% | 5.5% | 2078 |
| BAC@2004-01-02 | BAC | -0.047% | -5.4% | 2078 |
| ABX@2004-01-02 | GOLD | 0.045% | 5.2% | 2078 |
| TSRO@2012-06-28 | TSRO | -0.045% | -5.2% | 1197 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-16 | AVII@2004-01-02 | SRPT | -0.01714 | 40.1% | -0.6879% | -8.0% |  |
| 2018-04-23 | PRTA@2012-12-21 | PRTA | -0.00766 | -68.8% | 0.5267% | 6.1% |  |
| 2013-11-05 | YELL@2004-01-02 | YRCW | 0.01739 | 28.0% | 0.4867% | 5.7% |  |
| 2016-05-05 | LXU@2004-01-02 | LXU | 0.01101 | -32.4% | -0.3563% | -4.1% |  |
| 2016-05-06 | LXU@2004-01-02 | LXU | 0.01100 | 28.6% | 0.3149% | 3.7% |  |
| 2019-07-25 | AIMC@2006-12-15 | AIMC | -0.01192 | -20.5% | 0.2450% | 2.9% |  |
| 2020-04-01 | CNK@2007-04-24 | CNK | -0.01107 | -21.2% | 0.2346% | 2.7% |  |
| 2013-10-29 | YELL@2004-01-02 | YRCW | 0.01602 | -14.6% | -0.2340% | -2.7% |  |
| 2019-12-03 | BOLD@2016-07-20 | BOLD | 0.00219 | 106.0% | 0.2325% | 2.7% |  |
| 2013-10-30 | QSC@2004-01-02 | QCOR | 0.01657 | -13.9% | -0.2309% | -2.7% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.15 | 0.09 | 0.04 |

## Trials

Trials in this window, every evaluation counted: **28,436**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
