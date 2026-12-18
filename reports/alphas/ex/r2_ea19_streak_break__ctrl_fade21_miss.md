# r2_ea19_streak_break__ctrl_fade21_miss

EA19 control for __fade21_miss: misses after fewer than 4 beats (no beat streak) scored +min(|SZ|, 3); held 21 sessions, against 0 for the rest of the universe.

Family EA, catalogue idea EA19; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=2)** | **0.60** |
| Sharpe, gross, unsmoothed | 0.47 |
| Sharpe, gross, after momentum and reversal (h=2 / h0) | 0.70 / 0.52 |
| Sharpe, gross, returns clipped at ±30% (h=2 / h0) | 0.54 / 0.40 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 274% / 25% / 16% |
| rank IC (1 session ahead), mean | 0.0015 |
| IC information ratio, annualised | 0.34 |
| IC t-stat (Newey-West, 10 lags) | 1.01 |
| years with positive IC | 60% |
| share of names scored exactly 0 (sparse above 50%) | 92% |
| event IC (scored names only), mean / t-stat | 0.0040 / 1.18 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.29 |
| best-net smoothing half-life (sessions) | 2 |
| Sharpe, gross, best-net half-life | 0.60 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.23 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.23 |
| Sharpe, net, traded one session later | -0.25 |
| Sharpe, net of the cost model ($100M) | -2.12 |
| annual return, net of 5 bps | -0.48% |
| daily turnover | 12.1% |
| cost-model cost a year | 5.73% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.09% / 0.17% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 82% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.87.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.60 | 0.55 |
| best-gross half-life | 2 | 2 |
| Sharpe, gross, unsmoothed | 0.47 | 0.43 |
| residual Sharpe after momentum and reversal | 0.70 | 0.47 |
| Sharpe, gross, returns clipped at ±30% | 0.54 | 0.46 |
| rank IC x 100 | 0.15 | -0.04 |
| IC t-stat | 1.01 | -0.29 |
| P&L t-stat, gross, unsmoothed | 1.29 | 1.21 |
| Sharpe, gross, best-net half-life | 0.60 | 0.55 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.23 | -0.06 |
| best-net half-life | 2 | 2 |
| style R² | 0.09 | 0.22 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=2) | 0.60 | **0.70** | -0.13 | 0.02 | 0.08 |
| unsmoothed (h0) | 0.47 | 0.52 | -0.10 | 0.03 | 0.04 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.02 | 0.05 | 0.04 | -0.03 | 0.02 | 0.03 | -0.25 | -0.03 | -0.04 | -0.05 | 0.14 | 0.09 | -0.01 | 0.00 | -0.07 | 0.09 | -0.12 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.61 | 0.47 | -1.40% | 2.27% | 18.0% |
| 2 | -0.23 | 0.60 | -0.48% | 1.52% | 12.1% |
| 5 | -0.49 | 0.21 | -0.89% | 1.05% | 8.3% |
| 10 | -0.45 | 0.14 | -0.72% | 0.71% | 5.6% |
| 20 | -0.35 | 0.11 | -0.55% | 0.50% | 3.9% |
| 40 | -0.44 | -0.03 | -0.70% | 0.41% | 3.2% |
| 60 | -0.49 | -0.11 | -0.79% | 0.37% | 3.0% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.15 | 0.25 | 0.20 | 0.18 | 0.10 | 0.05 | 0.05 | 0.12 | 0.20 | 0.20 | 0.24 | 0.31 | 0.34 | 0.36 | 0.34 | 0.37 | 0.30 | 0.34 | 0.39 | 0.36 |

## By year

Sharpe gross / net at the best-gross half-life (h=2), unsmoothed (h0) and at the best-net half-life (h=2).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.15 | 2.48 | 1.67 | 1.76 | 0.68 | 2.48 | 1.67 |
| 2013 | 0.02 | -0.21 | -1.37 | -1.14 | -3.01 | -0.21 | -1.37 |
| 2014 | 0.41 | 1.14 | -0.05 | 0.17 | -1.52 | 1.14 | -0.05 |
| 2015 | 0.22 | 1.16 | 0.05 | -0.27 | -1.71 | 1.16 | 0.05 |
| 2016 | -0.29 | 1.91 | 1.05 | 2.40 | 1.36 | 1.91 | 1.05 |
| 2017 | -0.15 | -0.55 | -1.39 | -1.40 | -2.46 | -0.55 | -1.39 |
| 2018 | -0.23 | 1.12 | 0.22 | 2.24 | 0.98 | 1.12 | 0.22 |
| 2019 | 0.78 | 3.49 | 2.49 | 2.69 | 1.42 | 3.49 | 2.49 |
| 2020 | 0.26 | -0.31 | -0.89 | 0.25 | -0.48 | -0.31 | -0.89 |
| 2021 | 0.63 | -1.80 | -2.37 | -1.15 | -1.90 | -1.80 | -2.37 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=2), gross Sharpe 0.60

- Top 1% of name-days: 274% of the gross P&L (25% of the absolute contributions); top 10 names: 16%.
- Returns clipped at ±30%: gross Sharpe 0.54 (return a year 1.07% against 1.26%).
- Against the market: long side 1.09% a year (Sharpe 0.41), short side 0.17% (Sharpe 0.12; positive = its names lagged the market); long share 86%. Raw: long 6.59%, short -5.33%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 99% | 1.25% | 0.91 | 0.33 |
| mid | 9% | 0.12% | 0.09 | 0.29 |
| high | -8% | -0.11% | -0.10 | 0.25 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| STRP@2013-08-01 |  | 0.175% | 13.9% | 535 |
| FRAN@2011-07-22 | FRAN | -0.133% | -10.5% | 1375 |
| NAV@2004-01-02 |  | -0.111% | -8.8% | 2105 |
| LNN@2004-01-02 | LNN | 0.097% | 7.7% | 2193 |
| LE@2014-04-07 | LE | -0.094% | -7.4% | 1520 |
| MW@2004-01-02 | TLRD | 0.093% | 7.4% | 1736 |
| CWEI@2004-01-02 |  | 0.087% | 6.9% | 1178 |
| SGH@2017-05-24 | SGH | 0.084% | 6.6% | 758 |
| NVTL@2004-01-02 | INSG | 0.071% | 5.7% | 392 |
| RRGB@2004-01-02 | RRGB | -0.068% | -5.4% | 2193 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2017-04-10 | STRP@2013-08-01 | STRP | 0.00925 | 151.2% | 1.3991% | 11.1% |  |
| 2016-12-20 | FRED@2004-01-02 | FRED | 0.00995 | 81.1% | 0.8065% | 6.4% |  |
| 2017-01-12 | STRP@2013-08-01 | STRP | 0.01920 | 30.9% | 0.5941% | 4.7% |  |
| 2013-10-09 | MW@2004-01-02 | MW | 0.01833 | 27.8% | 0.5093% | 4.0% |  |
| 2013-04-11 | ACAD@2004-05-27 | ACAD | 0.00748 | 64.4% | 0.4817% | 3.8% |  |
| 2019-12-27 | MIK@2014-06-27 | MIK | 0.01440 | 32.9% | 0.4736% | 3.8% |  |
| 2019-07-10 | SGH@2017-05-24 | SGH | 0.01794 | 24.8% | 0.4452% | 3.5% |  |
| 2018-01-05 | FRAN@2011-07-22 | FRAN | 0.02133 | -20.7% | -0.4408% | -3.5% |  |
| 2012-07-19 | OCZ@2010-04-23 | OCZ | 0.01799 | 23.0% | 0.4142% | 3.3% |  |
| 2016-07-06 | VRX@2004-01-02 | VRX | 0.02294 | 15.6% | 0.3577% | 2.8% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.47

- Top 1% of name-days: 305% of the gross P&L (28% of the absolute contributions); top 10 names: 41%.
- Returns clipped at ±30%: gross Sharpe 0.40 (return a year 0.85% against 1.08%).
- Against the market: long side 0.85% a year (Sharpe 0.30), short side 0.24% (Sharpe 0.16; positive = its names lagged the market); long share 78%. Raw: long 6.17%, short -5.09%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 110% | 1.19% | 0.75 | 0.31 |
| mid | -1% | -0.01% | -0.01 | 0.28 |
| high | -9% | -0.10% | -0.10 | 0.24 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| STRP@2013-08-01 |  | 0.198% | 18.3% | 503 |
| LE@2014-04-07 | LE | -0.113% | -10.5% | 1428 |
| REVG@2017-01-27 | REVG | 0.102% | 9.4% | 462 |
| NG@2004-01-02 | NG | 0.099% | 9.2% | 682 |
| CWEI@2004-01-02 |  | 0.097% | 9.0% | 1124 |
| NAV@2004-01-02 |  | -0.092% | -8.5% | 1991 |
| NVAX@2004-01-02 | NVAX | 0.080% | 7.4% | 834 |
| ANF@2004-01-02 | ANF | -0.079% | -7.4% | 2071 |
| LNN@2004-01-02 | LNN | 0.079% | 7.3% | 2071 |
| NVTL@2004-01-02 | INSG | 0.076% | 7.1% | 368 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2017-04-10 | STRP@2013-08-01 | STRP | 0.01263 | 151.2% | 1.9091% | 17.7% |  |
| 2016-12-20 | FRED@2004-01-02 | FRED | 0.01416 | 81.1% | 1.1480% | 10.7% |  |
| 2020-09-09 | ITCI@2014-01-31 | ITCI | 0.00784 | 72.9% | 0.5716% | 5.3% |  |
| 2013-04-11 | ACAD@2004-05-27 | ACAD | 0.00878 | 64.4% | 0.5649% | 5.2% |  |
| 2019-12-27 | MIK@2014-06-27 | MIK | 0.01620 | 32.9% | 0.5327% | 4.9% |  |
| 2020-04-20 | RAD@2004-01-02 | RAD | 0.02224 | 19.2% | 0.4261% | 4.0% |  |
| 2019-06-13 | RRGB@2004-01-02 | RRGB | 0.01330 | 31.5% | 0.4190% | 3.9% |  |
| 2012-07-19 | OCZ@2010-04-23 | OCZ | 0.01799 | 23.0% | 0.4142% | 3.8% |  |
| 2020-04-14 | BE@2018-07-25 | BE | 0.01768 | 22.9% | 0.4048% | 3.8% |  |
| 2016-07-06 | VRX@2004-01-02 | VRX | 0.02574 | 15.6% | 0.4013% | 3.7% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.12 | -0.01 | 0.12 |

## Trials

Trials in this window, every evaluation counted: **51,158**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
