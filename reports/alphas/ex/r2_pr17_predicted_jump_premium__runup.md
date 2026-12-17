# r2_pr17_predicted_jump_premium__runup

As the main one, window -9..-1: the run-up only, out before the day.

Family PX-R, catalogue idea PR17; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.47** |
| Sharpe, gross, unsmoothed | 0.47 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.47 / 0.47 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.50 / 0.50 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 363% / 36% / 66% |
| rank IC (1 session ahead), mean | 0.0021 |
| IC information ratio, annualised | 0.38 |
| IC t-stat (Newey-West, 10 lags) | 1.21 |
| years with positive IC | 70% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0021 / 1.21 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.51 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.06 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.56 |
| Sharpe, net of 5 bps/side, best-gross half-life | -1.82 |
| Sharpe, net, traded one session later | -0.54 |
| Sharpe, net of the cost model ($100M) | -1.29 |
| annual return, net of 5 bps | -0.71% |
| daily turnover | 4.3% |
| cost-model cost a year | 1.47% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.48% / -0.40% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 86% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.76.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.47 | 0.29 |
| best-gross half-life | 0 | 2 |
| Sharpe, gross, unsmoothed | 0.47 | 0.28 |
| residual Sharpe after momentum and reversal | 0.47 | 0.22 |
| Sharpe, gross, returns clipped at ±30% | 0.50 | 0.25 |
| rank IC x 100 | 0.21 | -0.01 |
| IC t-stat | 1.21 | -0.05 |
| P&L t-stat, gross, unsmoothed | 1.51 | 0.91 |
| Sharpe, gross, best-net half-life | 0.06 | 0.03 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.56 | -0.48 |
| best-net half-life | 60 | 60 |
| style R² | 0.09 | 0.20 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.47 | **0.47** | -0.01 | 0.01 | 0.00 |
| unsmoothed (h0) | 0.47 | 0.47 | -0.01 | 0.01 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.10 | -0.15 | -0.17 | 0.12 | -0.06 | 0.01 | -0.04 | 0.02 | -0.09 | 0.11 | 0.01 | -0.01 | 0.20 | 0.06 | -0.07 | 0.09 | -0.69 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.82 | 0.47 | -5.46% | 6.61% | 52.5% |
| 2 | -0.90 | 0.44 | -2.41% | 3.35% | 26.6% |
| 5 | -0.82 | 0.28 | -1.75% | 2.09% | 16.6% |
| 10 | -0.92 | 0.08 | -1.52% | 1.39% | 11.1% |
| 20 | -0.88 | 0.01 | -1.17% | 0.93% | 7.4% |
| 40 | -0.66 | 0.05 | -0.83% | 0.65% | 5.1% |
| 60 | -0.56 | 0.06 | -0.71% | 0.54% | 4.3% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.21 | 0.22 | 0.06 | 0.08 | 0.11 | 0.13 | 0.11 | -0.06 | -0.13 | -0.17 | -0.11 | -0.13 | -0.27 | -0.24 | -0.30 | -0.09 | -0.07 | 0.15 | 0.21 | 0.06 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.38 | 1.98 | -0.91 | 1.98 | -0.91 | -0.75 | -1.35 |
| 2013 | 0.18 | 0.61 | -2.41 | 0.61 | -2.41 | -0.27 | -0.99 |
| 2014 | 0.76 | 0.62 | -2.31 | 0.62 | -2.31 | 0.25 | -0.40 |
| 2015 | 0.98 | 0.95 | -1.74 | 0.95 | -1.74 | 1.13 | 0.56 |
| 2016 | 0.32 | 0.86 | -1.49 | 0.86 | -1.49 | 1.54 | 0.90 |
| 2017 | 0.14 | 0.30 | -2.51 | 0.30 | -2.51 | -0.08 | -0.80 |
| 2018 | -0.39 | -1.39 | -3.58 | -1.39 | -3.58 | -0.82 | -1.50 |
| 2019 | -0.28 | 0.02 | -2.29 | 0.02 | -2.29 | -0.91 | -1.63 |
| 2020 | -0.19 | 2.96 | 1.29 | 2.96 | 1.29 | -0.30 | -0.86 |
| 2021 | 0.19 | -1.73 | -3.47 | -1.73 | -3.47 | 0.50 | 0.01 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.47

- Top 1% of name-days: 363% of the gross P&L (36% of the absolute contributions); top 10 names: 66%.
- Returns clipped at ±30%: gross Sharpe 0.50 (return a year 1.42% against 1.41%).
- Against the market: long side 1.23% a year (Sharpe 0.37), short side 0.18% (Sharpe 0.11; positive = its names lagged the market); long share 87%. Raw: long 9.07%, short -7.66%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 3% | 0.04% | 0.02 | 0.30 |
| mid | 50% | 0.71% | 0.35 | 0.33 |
| high | 47% | 0.65% | 0.35 | 0.38 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| AYI@2004-01-02 | AYI | 0.203% | 14.4% | 2517 |
| STZ@2004-01-02 | STZ | 0.188% | 13.4% | 2517 |
| GME@2004-01-02 | GME | -0.167% | -11.9% | 2285 |
| JEF@2004-01-02 | JEF | 0.161% | 11.5% | 917 |
| DRI@2004-01-02 | DRI | -0.157% | -11.1% | 2517 |
| BBBY@2004-01-02 | BBBY | 0.148% | 10.6% | 2496 |
| AIR@2004-01-02 | AIR | 0.147% | 10.4% | 2517 |
| PLUG@2004-01-02 | PLUG | 0.143% | 10.2% | 442 |
| FSLR@2006-11-17 | FSLR | 0.141% | 10.0% | 2517 |
| DERM@2014-10-03 |  | 0.122% | 8.7% | 674 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-03-13 | PBF@2012-12-13 | PBF | 0.02568 | 48.3% | 1.2399% | 8.8% |  |
| 2019-03-18 | DERM@2014-10-03 | DERM | 0.01392 | 84.4% | 1.1740% | 8.4% |  |
| 2016-06-14 | DPII@2004-01-02 | INFI | 0.01579 | -69.2% | -1.0923% | -7.8% |  |
| 2021-10-11 | FLXN@2014-02-12 | FLXN | 0.01751 | 58.7% | 1.0269% | 7.3% |  |
| 2018-06-22 | RHAT@2004-01-02 | RHT | 0.06563 | -14.2% | -0.9341% | -6.7% |  |
| 2020-03-26 | RECN@2004-01-02 | RECN | 0.07444 | 11.7% | 0.8708% | 6.2% |  |
| 2016-09-06 | NAV@2004-01-02 | NAV | 0.02141 | 40.7% | 0.8706% | 6.2% |  |
| 2020-10-01 | BBBY@2004-01-02 | BBBY | 0.03380 | 25.1% | 0.8495% | 6.0% |  |
| 2020-03-26 | JEF@2004-01-02 | JEF | 0.07320 | 11.2% | 0.8187% | 5.8% |  |
| 2020-03-25 | DALw@2007-04-26 | DAL | 0.05002 | 15.7% | 0.7831% | 5.6% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.54 | 0.26 | -0.02 |

## Trials

Trials in this window, every evaluation counted: **3,530**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
