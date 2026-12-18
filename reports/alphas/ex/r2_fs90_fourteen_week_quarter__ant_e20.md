# r2_fs90_fourteen_week_quarter__ant_e20

Anticipation leg alone, entry 20 sessions before the expected release.

Family FU-S, catalogue idea FS90; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.50** |
| Sharpe, gross, unsmoothed | 0.50 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.44 / 0.44 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.50 / 0.50 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 120% / 60% / 33% |
| rank IC (1 session ahead), mean | 0.0013 |
| IC information ratio, annualised | 0.16 |
| IC t-stat (Newey-West, 10 lags) | 0.40 |
| years with positive IC | 60% |
| share of names scored exactly 0 (sparse above 50%) | 100% |
| event IC (scored names only), mean / t-stat | 0.0782 / 1.96 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.57 |
| best-net smoothing half-life (sessions) | 2 |
| Sharpe, gross, best-net half-life | 0.50 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.38 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.37 |
| Sharpe, net, traded one session later | 0.39 |
| Sharpe, net of the cost model ($100M) | -0.37 |
| annual return, net of 5 bps | 3.62% |
| daily turnover | 7.6% |
| cost-model cost a year | 8.24% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 3.42% / 1.35% |
| beta to the equal-weighted market | -0.02 |
| universe coverage | 52% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.97.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.50 | 0.42 |
| best-gross half-life | 0 | 2 |
| Sharpe, gross, unsmoothed | 0.50 | 0.41 |
| residual Sharpe after momentum and reversal | 0.44 | 0.44 |
| Sharpe, gross, returns clipped at ±30% | 0.50 | 0.42 |
| rank IC x 100 | 0.13 | 0.09 |
| IC t-stat | 0.40 | 0.58 |
| P&L t-stat, gross, unsmoothed | 1.57 | 1.32 |
| Sharpe, gross, best-net half-life | 0.50 | 0.42 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.38 | 0.35 |
| best-net half-life | 2 | 2 |
| style R² | 0.02 | 0.02 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.50 | **0.44** | 0.05 | 0.18 | 0.01 |
| unsmoothed (h0) | 0.50 | 0.44 | 0.05 | 0.18 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.04 | -0.01 | 0.01 | -0.05 | 0.04 | 0.06 | 0.01 | 0.00 | 0.00 | -0.04 | 0.03 | -0.03 | 0.02 | -0.03 | -0.01 | 0.02 | 0.41 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.37 | 0.50 | 3.55% | 1.09% | 8.7% |
| 2 | 0.38 | 0.50 | 3.62% | 0.96% | 7.6% |
| 5 | 0.34 | 0.46 | 3.01% | 0.86% | 6.8% |
| 10 | 0.31 | 0.42 | 2.57% | 0.76% | 6.0% |
| 20 | 0.22 | 0.34 | 1.56% | 0.63% | 5.0% |
| 40 | -0.12 | -0.00 | -0.75% | 0.49% | 3.9% |
| 60 | -0.28 | -0.13 | -1.21% | 0.40% | 3.2% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.13 | 0.16 | 0.04 | -0.03 | -0.09 | -0.10 | -0.32 | -0.48 | -0.54 | -0.48 | -0.56 | -0.59 | -0.54 | -0.55 | -0.65 | -0.48 | -0.51 | -0.66 | -0.80 | -1.01 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=2).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.56 | 1.42 | 1.21 | 1.42 | 1.21 | 1.30 | 1.13 |
| 2013 | -0.58 | -0.15 | -0.43 | -0.15 | -0.43 | -0.11 | -0.34 |
| 2014 | -0.83 | 0.90 | 0.77 | 0.90 | 0.77 | 0.89 | 0.77 |
| 2015 | 0.35 | 0.76 | 0.57 | 0.76 | 0.57 | 0.33 | 0.17 |
| 2016 | 0.79 | -0.23 | -0.36 | -0.23 | -0.36 | -0.05 | -0.18 |
| 2017 | 0.39 | 1.48 | 1.27 | 1.48 | 1.27 | 2.21 | 2.01 |
| 2018 | 0.56 | -0.22 | -0.31 | -0.22 | -0.31 | -0.17 | -0.24 |
| 2019 | 0.25 | -0.83 | -0.90 | -0.83 | -0.90 | -0.89 | -0.96 |
| 2020 | 1.49 | 1.77 | 1.68 | 1.77 | 1.68 | 1.54 | 1.45 |
| 2021 | -0.35 | 0.48 | 0.37 | 0.48 | 0.37 | 0.70 | 0.60 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.50

- Top 1% of name-days: 120% of the gross P&L (60% of the absolute contributions); top 10 names: 33%.
- Returns clipped at ±30%: gross Sharpe 0.50 (return a year 4.82% against 4.77%).
- Against the market: long side 3.18% a year (Sharpe 0.31), short side 1.61% (Sharpe 0.47; positive = its names lagged the market); long share 66%. Raw: long 8.15%, short -3.38%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 60% | 2.86% | 0.38 | 0.17 |
| mid | 36% | 1.73% | 0.27 | 0.16 |
| high | 4% | 0.18% | 0.04 | 0.19 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| SONO@2018-08-02 | SONO | 1.256% | 26.3% | 320 |
| DLTH@2015-11-20 | DLTH | -1.061% | -22.2% | 331 |
| DBRN@2004-01-02 | ASNA | -0.890% | -18.6% | 773 |
| TFM@2010-11-05 | TFM | 0.846% | 17.7% | 631 |
| GMCR@2004-01-02 |  | 0.825% | 17.3% | 631 |
| SKY@2004-01-02 | SKY | 0.676% | 14.2% | 353 |
| WGO@2004-01-02 | WGO | 0.594% | 12.4% | 990 |
| SVU@2004-01-02 |  | -0.584% | -12.2% | 662 |
| KORS@2011-12-15 | CPRI | -0.560% | -11.7% | 1146 |
| RECN@2004-01-02 | RGP | 0.482% | 10.1% | 1242 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-11-19 | SONO@2018-08-02 | SONO | 0.33915 | 29.8% | 10.1210% | 21.2% |  |
| 2020-03-18 | SCS@2004-01-02 | SCS | 0.42959 | -23.2% | -9.9517% | -20.9% |  |
| 2016-03-14 | TFM@2010-11-05 | TFM | 0.35417 | 23.5% | 8.3380% | 17.5% |  |
| 2021-05-26 | SKY@2004-01-02 | SKY | 0.42966 | 18.9% | 8.1065% | 17.0% |  |
| 2020-03-19 | SCS@2004-01-02 | SCS | 0.41352 | 19.5% | 8.0673% | 16.9% |  |
| 2019-04-05 | DLTH@2015-11-20 | DLTH | 0.29883 | -25.2% | -7.5405% | -15.8% |  |
| 2018-10-05 | SGH@2017-05-24 | SGH | 0.26553 | 25.7% | 6.8214% | 14.3% |  |
| 2020-03-16 | SCS@2004-01-02 | SCS | 0.39986 | -16.0% | -6.4159% | -13.5% |  |
| 2020-03-25 | SCS@2004-01-02 | SCS | 0.40680 | 15.2% | 6.1648% | 12.9% |  |
| 2016-09-20 | DBRN@2004-01-02 | ASNA | 0.19381 | -29.9% | -5.7999% | -12.2% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.06 | -0.04 | -0.06 |

## Trials

Trials in this window, every evaluation counted: **62,568**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
