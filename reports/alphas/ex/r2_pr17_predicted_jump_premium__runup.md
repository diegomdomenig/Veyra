# r2_pr17_predicted_jump_premium__runup

As the main one, window -9..-1: the run-up only, out before the day.

Family PX-R, catalogue idea PR17; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.45** |
| Sharpe, gross, unsmoothed | 0.45 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.45 / 0.45 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.47 / 0.47 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 378% / 36% / 67% |
| rank IC (1 session ahead), mean | 0.0022 |
| IC information ratio, annualised | 0.41 |
| IC t-stat (Newey-West, 10 lags) | 1.30 |
| years with positive IC | 70% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0022 / 1.30 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.43 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | -0.00 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.64 |
| Sharpe, net of 5 bps/side, best-gross half-life | -1.87 |
| Sharpe, net, traded one session later | -0.62 |
| Sharpe, net of the cost model ($100M) | -1.39 |
| annual return, net of 5 bps | -0.79% |
| daily turnover | 4.3% |
| cost-model cost a year | 1.48% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.38% / -0.38% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 87% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.76.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.45 | 0.27 |
| best-gross half-life | 0 | 2 |
| Sharpe, gross, unsmoothed | 0.45 | 0.26 |
| residual Sharpe after momentum and reversal | 0.45 | 0.20 |
| Sharpe, gross, returns clipped at ±30% | 0.47 | 0.23 |
| rank IC x 100 | 0.22 | -0.02 |
| IC t-stat | 1.30 | -0.13 |
| P&L t-stat, gross, unsmoothed | 1.43 | 0.82 |
| Sharpe, gross, best-net half-life | -0.00 | -0.03 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.64 | -0.55 |
| best-net half-life | 60 | 60 |
| style R² | 0.09 | 0.20 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.45 | **0.45** | -0.02 | 0.01 | 0.00 |
| unsmoothed (h0) | 0.45 | 0.45 | -0.02 | 0.01 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.10 | -0.14 | -0.17 | 0.12 | -0.06 | 0.02 | -0.04 | 0.02 | -0.10 | 0.12 | 0.02 | 0.02 | 0.19 | 0.09 | -0.08 | 0.09 | -0.82 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.87 | 0.45 | -5.54% | 6.61% | 52.4% |
| 2 | -0.94 | 0.42 | -2.48% | 3.34% | 26.5% |
| 5 | -0.84 | 0.26 | -1.78% | 2.09% | 16.6% |
| 10 | -0.94 | 0.07 | -1.53% | 1.39% | 11.0% |
| 20 | -0.91 | -0.01 | -1.19% | 0.93% | 7.4% |
| 40 | -0.72 | 0.01 | -0.88% | 0.65% | 5.1% |
| 60 | -0.64 | -0.00 | -0.79% | 0.54% | 4.3% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.22 | 0.25 | 0.11 | 0.10 | 0.13 | 0.11 | 0.07 | -0.13 | -0.17 | -0.17 | -0.12 | -0.11 | -0.20 | -0.20 | -0.25 | -0.04 | -0.06 | 0.14 | 0.20 | 0.06 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.42 | 2.08 | -1.00 | 2.08 | -1.00 | -0.59 | -1.22 |
| 2013 | 0.21 | 0.30 | -2.61 | 0.30 | -2.61 | 0.04 | -0.69 |
| 2014 | 0.72 | 0.72 | -2.22 | 0.72 | -2.22 | 0.13 | -0.56 |
| 2015 | 0.92 | 0.89 | -1.91 | 0.89 | -1.91 | 1.12 | 0.53 |
| 2016 | 0.28 | 0.84 | -1.51 | 0.84 | -1.51 | 1.70 | 1.05 |
| 2017 | 0.06 | 0.14 | -2.68 | 0.14 | -2.68 | -0.62 | -1.33 |
| 2018 | -0.40 | -0.87 | -3.13 | -0.87 | -3.13 | -0.86 | -1.58 |
| 2019 | -0.18 | -0.21 | -2.55 | -0.21 | -2.55 | -1.11 | -1.86 |
| 2020 | -0.22 | 2.95 | 1.22 | 2.95 | 1.22 | -0.40 | -0.96 |
| 2021 | 0.40 | -1.75 | -3.47 | -1.75 | -3.47 | 0.24 | -0.25 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.45

- Top 1% of name-days: 378% of the gross P&L (36% of the absolute contributions); top 10 names: 67%.
- Returns clipped at ±30%: gross Sharpe 0.47 (return a year 1.34% against 1.32%).
- Against the market: long side 1.00% a year (Sharpe 0.30), short side 0.32% (Sharpe 0.20; positive = its names lagged the market); long share 76%. Raw: long 8.87%, short -7.55%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -13% | -0.17% | -0.08 | 0.30 |
| mid | 79% | 1.04% | 0.52 | 0.33 |
| high | 34% | 0.45% | 0.25 | 0.37 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| AYI@2004-01-02 | AYI | 0.198% | 15.0% | 2517 |
| STZ@2004-01-02 | STZ | 0.181% | 13.7% | 2517 |
| GME@2004-01-02 | GME | -0.169% | -12.8% | 2285 |
| LUK@2004-01-02 | JEF | 0.158% | 12.0% | 2517 |
| DRI@2004-01-02 | DRI | -0.156% | -11.9% | 2517 |
| PLUG@2004-01-02 | PLUG | 0.147% | 11.1% | 379 |
| AIR@2004-01-02 | AIR | 0.142% | 10.7% | 2517 |
| BBBY@2004-01-02 | BBBY | 0.135% | 10.2% | 2496 |
| FSLR@2006-11-17 | FSLR | 0.127% | 9.6% | 2517 |
| SGH@2017-05-24 | SGH | 0.116% | 8.8% | 720 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-03-13 | PBF@2012-12-13 | PBF | 0.02566 | 48.3% | 1.2388% | 9.4% |  |
| 2019-03-18 | DERM@2014-10-03 | DERM | 0.01319 | 84.4% | 1.1126% | 8.4% |  |
| 2016-06-14 | DPII@2004-01-02 | INFI | 0.01582 | -69.2% | -1.0940% | -8.3% |  |
| 2021-10-11 | FLXN@2014-02-12 | FLXN | 0.01748 | 58.7% | 1.0255% | 7.8% |  |
| 2016-09-06 | NAV@2004-01-02 | NAV | 0.02255 | 40.7% | 0.9167% | 7.0% |  |
| 2013-09-30 | ACHN@2006-10-26 | ACHN | 0.01524 | -58.3% | -0.8883% | -6.7% |  |
| 2020-03-26 | RECN@2004-01-02 | RECN | 0.07451 | 11.7% | 0.8716% | 6.6% |  |
| 2018-06-22 | RHAT@2004-01-02 | RHT | 0.06060 | -14.2% | -0.8625% | -6.5% |  |
| 2020-10-01 | BBBY@2004-01-02 | BBBY | 0.03387 | 25.1% | 0.8512% | 6.5% |  |
| 2020-03-25 | DALw@2007-04-26 | DAL | 0.05405 | 15.7% | 0.8462% | 6.4% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.51 | 0.30 | 0.03 |

## Trials

Trials in this window, every evaluation counted: **7,562**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
