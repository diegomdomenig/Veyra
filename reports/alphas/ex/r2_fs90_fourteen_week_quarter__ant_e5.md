# r2_fs90_fourteen_week_quarter__ant_e5

Anticipation leg alone, entry 5 sessions before the expected release.

Family FU-S, catalogue idea FS90; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.76** |
| Sharpe, gross, unsmoothed | 0.76 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.72 / 0.72 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.76 / 0.76 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 108% / 63% / 79% |
| rank IC (1 session ahead), mean | -0.0019 |
| IC information ratio, annualised | -0.24 |
| IC t-stat (Newey-West, 10 lags) | -0.41 |
| years with positive IC | 30% |
| share of names scored exactly 0 (sparse above 50%) | 100% |
| event IC (scored names only), mean / t-stat | n/a / n/a |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.27 |
| best-net smoothing half-life (sessions) | 0 |
| Sharpe, gross, best-net half-life | 0.76 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.64 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.64 |
| Sharpe, net, traded one session later | 0.62 |
| Sharpe, net of the cost model ($100M) | -0.50 |
| annual return, net of 5 bps | 5.87% |
| daily turnover | 8.0% |
| cost-model cost a year | 11.73% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 7.38% / -0.45% |
| beta to the equal-weighted market | -0.02 |
| universe coverage | 23% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.83.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.76 | 0.67 |
| best-gross half-life | 0 | 2 |
| Sharpe, gross, unsmoothed | 0.76 | 0.64 |
| residual Sharpe after momentum and reversal | 0.72 | 0.78 |
| Sharpe, gross, returns clipped at ±30% | 0.76 | 0.68 |
| rank IC x 100 | -0.19 | 0.05 |
| IC t-stat | -0.41 | 0.23 |
| P&L t-stat, gross, unsmoothed | 2.27 | 1.97 |
| Sharpe, gross, best-net half-life | 0.76 | 0.67 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.64 | 0.61 |
| best-net half-life | 0 | 2 |
| style R² | 0.02 | 0.05 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.76 | **0.72** | -0.00 | 0.14 | 0.00 |
| unsmoothed (h0) | 0.76 | 0.72 | -0.00 | 0.14 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.04 | 0.00 | -0.01 | -0.04 | 0.03 | 0.04 | 0.00 | -0.06 | 0.01 | -0.04 | 0.02 | -0.01 | 0.02 | -0.03 | 0.01 | 0.02 | 0.64 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.64 | 0.76 | 5.87% | 1.01% | 8.0% |
| 2 | 0.58 | 0.68 | 5.41% | 0.90% | 7.1% |
| 5 | 0.47 | 0.57 | 4.18% | 0.81% | 6.4% |
| 10 | 0.55 | 0.66 | 4.64% | 0.72% | 5.7% |
| 20 | 0.46 | 0.56 | 3.84% | 0.66% | 5.2% |
| 40 | -0.20 | -0.09 | -1.46% | 0.56% | 4.4% |
| 60 | -0.44 | -0.33 | -2.84% | 0.45% | 3.6% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.19 | -0.19 | -0.43 | -0.90 | -0.63 | -1.03 | -1.66 | -1.65 | -1.76 | -1.44 | -1.36 | -1.16 | -0.95 | -1.06 | -1.00 | -0.60 | -0.71 | -0.84 | -0.79 | -1.13 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=0).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.59 | 0.52 | 0.31 | 0.52 | 0.31 | 0.52 | 0.31 |
| 2013 | -1.06 | 0.43 | 0.23 | 0.43 | 0.23 | 0.43 | 0.23 |
| 2014 | -0.09 | 1.47 | 1.32 | 1.47 | 1.32 | 1.47 | 1.32 |
| 2015 | -0.67 | 0.75 | 0.60 | 0.75 | 0.60 | 0.75 | 0.60 |
| 2016 | 1.07 | 1.15 | 1.06 | 1.15 | 1.06 | 1.15 | 1.06 |
| 2017 | -0.53 | 0.81 | 0.54 | 0.81 | 0.54 | 0.81 | 0.54 |
| 2018 | 0.32 | 0.28 | 0.18 | 0.28 | 0.18 | 0.28 | 0.18 |
| 2019 | -3.32 | -0.93 | -0.99 | -0.93 | -0.99 | -0.93 | -0.99 |
| 2020 | 2.23 | 2.33 | 2.24 | 2.33 | 2.24 | 2.33 | 2.24 |
| 2021 | -0.31 | 1.04 | 0.92 | 1.04 | 0.92 | 1.04 | 0.92 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.76

- Top 1% of name-days: 108% of the gross P&L (63% of the absolute contributions); top 10 names: 79%.
- Returns clipped at ±30%: gross Sharpe 0.76 (return a year 6.99% against 6.94%).
- Against the market: long side 7.38% a year (Sharpe 0.78), short side -0.45% (Sharpe -0.20; positive = its names lagged the market); long share 106%. Raw: long 9.96%, short -3.02%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 59% | 4.10% | 0.65 | 0.07 |
| mid | 28% | 1.98% | 0.32 | 0.07 |
| high | 12% | 0.86% | 0.23 | 0.08 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| SCS@2004-01-02 | SCS | 2.021% | 29.1% | 571 |
| SKY@2004-01-02 | SKY | 1.038% | 15.0% | 148 |
| DBRN@2004-01-02 | ASNA | -0.924% | -13.3% | 335 |
| TFM@2010-11-05 | TFM | 0.892% | 12.9% | 290 |
| GMCR@2004-01-02 |  | 0.710% | 10.2% | 290 |
| PPO@2007-06-28 | PPO | 0.643% | 9.3% | 246 |
| CAG@2004-01-02 | CAG | 0.605% | 8.7% | 571 |
| DLTH@2015-11-20 | DLTH | -0.596% | -8.6% | 152 |
| SGH@2017-05-24 | SGH | 0.541% | 7.8% | 153 |
| UNFI@2004-01-02 | UNFI | 0.540% | 7.8% | 571 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2016-09-20 | DBRN@2004-01-02 | ASNA | 0.35087 | -29.9% | -10.5002% | -15.2% |  |
| 2016-03-14 | TFM@2010-11-05 | TFM | 0.35417 | 23.5% | 8.3380% | 12.0% |  |
| 2021-05-26 | SKY@2004-01-02 | SKY | 0.42966 | 18.9% | 8.1065% | 11.7% |  |
| 2020-03-19 | SCS@2004-01-02 | SCS | 0.41352 | 19.5% | 8.0673% | 11.6% |  |
| 2019-04-05 | DLTH@2015-11-20 | DLTH | 0.29883 | -25.2% | -7.5405% | -10.9% |  |
| 2018-10-05 | SGH@2017-05-24 | SGH | 0.26553 | 25.7% | 6.8214% | 9.8% |  |
| 2020-03-25 | SCS@2004-01-02 | SCS | 0.40680 | 15.2% | 6.1648% | 8.9% |  |
| 2013-09-13 | UNFI@2004-01-02 | UNFI | 0.39236 | 12.9% | 5.0770% | 7.3% |  |
| 2016-08-11 | EAT@2004-01-02 | EAT | 0.40518 | 12.2% | 4.9601% | 7.2% |  |
| 2014-07-18 | RECN@2004-01-02 | RECN | 0.29535 | 15.3% | 4.5229% | 6.5% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.30 | -0.38 | -0.12 |

## Trials

Trials in this window, every evaluation counted: **62,498**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
