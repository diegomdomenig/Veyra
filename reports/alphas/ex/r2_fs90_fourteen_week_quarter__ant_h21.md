# r2_fs90_fourteen_week_quarter__ant_h21

Anticipation leg alone, held 21 more sessions from the release.

Family FU-S, catalogue idea FS90; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.48** |
| Sharpe, gross, unsmoothed | 0.48 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.55 / 0.55 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.50 / 0.50 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 157% / 60% / 68% |
| rank IC (1 session ahead), mean | -0.0049 |
| IC information ratio, annualised | -0.59 |
| IC t-stat (Newey-West, 10 lags) | -1.63 |
| years with positive IC | 40% |
| share of names scored exactly 0 (sparse above 50%) | 100% |
| event IC (scored names only), mean / t-stat | -0.0076 / -0.29 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.47 |
| best-net smoothing half-life (sessions) | 5 |
| Sharpe, gross, best-net half-life | 0.45 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.32 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.32 |
| Sharpe, net, traded one session later | 0.34 |
| Sharpe, net of the cost model ($100M) | -0.33 |
| annual return, net of 5 bps | 2.59% |
| daily turnover | 6.3% |
| cost-model cost a year | 6.10% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 4.38% / -0.77% |
| beta to the equal-weighted market | -0.03 |
| universe coverage | 65% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.96.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.48 | 0.42 |
| best-gross half-life | 0 | 5 |
| Sharpe, gross, unsmoothed | 0.48 | 0.39 |
| residual Sharpe after momentum and reversal | 0.55 | 0.51 |
| Sharpe, gross, returns clipped at ±30% | 0.50 | 0.45 |
| rank IC x 100 | -0.49 | -0.04 |
| IC t-stat | -1.63 | -0.25 |
| P&L t-stat, gross, unsmoothed | 1.47 | 1.29 |
| Sharpe, gross, best-net half-life | 0.45 | 0.42 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.32 | 0.34 |
| best-net half-life | 5 | 5 |
| style R² | 0.02 | 0.04 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.48 | **0.55** | -0.07 | -0.16 | 0.01 |
| unsmoothed (h0) | 0.48 | 0.55 | -0.07 | -0.16 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.08 | -0.03 | -0.02 | 0.01 | -0.01 | 0.01 | -0.04 | 0.10 | 0.00 | -0.01 | 0.03 | -0.03 | -0.00 | -0.04 | -0.04 | 0.02 | 0.50 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.32 | 0.48 | 2.71% | 1.13% | 9.0% |
| 2 | 0.32 | 0.45 | 2.66% | 0.92% | 7.3% |
| 5 | 0.32 | 0.45 | 2.59% | 0.79% | 6.3% |
| 10 | 0.13 | 0.26 | 0.94% | 0.67% | 5.3% |
| 20 | -0.13 | -0.01 | -0.86% | 0.59% | 4.7% |
| 40 | -0.42 | -0.30 | -2.47% | 0.48% | 3.8% |
| 60 | -0.50 | -0.35 | -2.21% | 0.42% | 3.3% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.49 | -0.49 | -0.52 | -0.63 | -0.64 | -0.59 | -0.64 | -0.60 | -0.64 | -0.67 | -0.69 | -0.75 | -0.75 | -0.72 | -0.59 | -0.42 | -0.35 | -0.27 | -0.32 | -0.21 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=5).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -1.47 | 2.07 | 1.76 | 2.07 | 1.76 | 1.50 | 1.29 |
| 2013 | -0.10 | -0.70 | -0.97 | -0.70 | -0.97 | -0.51 | -0.74 |
| 2014 | 0.20 | 0.31 | 0.17 | 0.31 | 0.17 | -0.27 | -0.39 |
| 2015 | -0.41 | -0.05 | -0.25 | -0.05 | -0.25 | -0.28 | -0.43 |
| 2016 | 0.93 | 0.44 | 0.25 | 0.44 | 0.25 | 0.82 | 0.65 |
| 2017 | -1.07 | 1.94 | 1.72 | 1.94 | 1.72 | 2.08 | 1.92 |
| 2018 | 0.18 | 0.12 | 0.01 | 0.12 | 0.01 | 0.50 | 0.42 |
| 2019 | -0.99 | -0.61 | -0.70 | -0.61 | -0.70 | -0.52 | -0.59 |
| 2020 | 0.77 | 1.30 | 1.15 | 1.30 | 1.15 | 1.13 | 1.01 |
| 2021 | -3.34 | 0.76 | 0.65 | 0.76 | 0.65 | 0.78 | 0.69 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.48

- Top 1% of name-days: 157% of the gross P&L (60% of the absolute contributions); top 10 names: 68%.
- Returns clipped at ±30%: gross Sharpe 0.50 (return a year 4.17% against 4.00%).
- Against the market: long side 3.79% a year (Sharpe 0.44), short side 0.29% (Sharpe 0.08; positive = its names lagged the market); long share 93%. Raw: long 11.02%, short -7.03%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 76% | 3.05% | 0.48 | 0.22 |
| mid | -13% | -0.52% | -0.10 | 0.20 |
| high | 37% | 1.47% | 0.41 | 0.23 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| SKY@2004-01-02 | SKY | 1.190% | 29.8% | 481 |
| SVU@2004-01-02 |  | -0.857% | -21.4% | 777 |
| SONO@2018-08-02 | SONO | 0.855% | 21.4% | 416 |
| DLTH@2015-11-20 | DLTH | -0.736% | -18.4% | 425 |
| DIS@2004-01-02 | DIS | 0.634% | 15.9% | 1634 |
| DBRN@2004-01-02 | ASNA | -0.633% | -15.8% | 923 |
| SYNA@2004-01-02 | SYNA | 0.606% | 15.2% | 1634 |
| RECN@2004-01-02 | RGP | 0.601% | 15.0% | 1530 |
| KORS@2011-12-15 | CPRI | 0.582% | 14.6% | 1426 |
| DENN@2005-05-10 | DENN | 0.484% | 12.1% | 1059 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-05-26 | SKY@2004-01-02 | SKY | 0.42966 | 18.9% | 8.1065% | 20.3% |  |
| 2019-04-05 | DLTH@2015-11-20 | DLTH | 0.29883 | -25.2% | -7.5405% | -18.9% |  |
| 2018-10-05 | SGH@2017-05-24 | SGH | 0.26553 | 25.7% | 6.8214% | 17.1% |  |
| 2014-05-28 | DAKT@2004-01-02 | DAKT | 0.30189 | -18.5% | -5.5704% | -13.9% |  |
| 2020-11-19 | SONO@2018-08-02 | SONO | 0.16880 | 29.8% | 5.0373% | 12.6% |  |
| 2016-08-11 | EAT@2004-01-02 | EAT | 0.40518 | 12.2% | 4.9601% | 12.4% |  |
| 2020-04-06 | SCS@2004-01-02 | SCS | 0.39216 | 11.1% | 4.3415% | 10.9% |  |
| 2020-04-17 | SCS@2004-01-02 | SCS | 0.40968 | 9.4% | 3.8640% | 9.7% |  |
| 2012-08-03 | SYNA@2004-01-02 | SYNA | 0.36655 | 10.2% | 3.7318% | 9.3% |  |
| 2016-09-20 | DBRN@2004-01-02 | ASNA | 0.12264 | -29.9% | -3.6701% | -9.2% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.30 | -0.64 | -0.72 |

## Trials

Trials in this window, every evaluation counted: **62,666**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
