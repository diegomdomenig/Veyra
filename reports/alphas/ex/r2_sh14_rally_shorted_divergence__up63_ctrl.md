# r2_sh14_rally_shorted_divergence__up63_ctrl

SH14: a month-long rise with shorting rising into it reverses, one with shorting falling stands; raw = -up * T, up = max(RR_s / (sigma_63 sqrt s), 0) with RR_s the industry-relative (leave-one-out SIC2) log return over s sessions, T = SH4's trend of the daily FINRA logit short ratio q* (mean over the s sessions against the mean of the l sessions before, in units of their sd / sqrt s, clipped to +-5); 0 where RR_s <= 0; (s, l) = (21, 126) unless stated; FINRA files and bars through t-1; Control: -up alone over 63 sessions ((63, 252) names, 0 where RR_63 <= 0).

Family SH, catalogue idea SH14; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.30** |
| Sharpe, gross, unsmoothed | 0.30 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.16 / 0.16 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.31 / 0.31 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 123% / 11% / -16% |
| rank IC (1 session ahead), mean | -0.0024 |
| IC information ratio, annualised | -0.49 |
| IC t-stat (Newey-West, 10 lags) | -1.43 |
| years with positive IC | 30% |
| share of names scored exactly 0 (sparse above 50%) | 48% |
| event IC (scored names only), mean / t-stat | -0.0006 / -0.42 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.87 |
| best-net smoothing half-life (sessions) | 2 |
| Sharpe, gross, best-net half-life | 0.21 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.17 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.40 |
| Sharpe, net, traded one session later | -0.22 |
| Sharpe, net of the cost model ($100M) | -0.57 |
| annual return, net of 5 bps | -0.56% |
| daily turnover | 7.9% |
| cost-model cost a year | 2.33% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.46% / 0.23% |
| beta to the equal-weighted market | 0.05 |
| universe coverage | 98% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.89.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.30 | 0.32 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.30 | 0.32 |
| residual Sharpe after momentum and reversal | 0.16 | 0.05 |
| Sharpe, gross, returns clipped at ±30% | 0.31 | 0.31 |
| rank IC x 100 | -0.24 | -0.27 |
| IC t-stat | -1.43 | -1.24 |
| P&L t-stat, gross, unsmoothed | 0.87 | 1.04 |
| Sharpe, gross, best-net half-life | 0.21 | 0.26 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.17 | 0.02 |
| best-net half-life | 2 | 2 |
| style R² | 0.60 | 0.59 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.30 | **0.16** | -0.41 | 0.47 | 0.58 |
| unsmoothed (h0) | 0.30 | 0.16 | -0.41 | 0.47 | 0.58 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.32 | 0.34 | -0.02 | -0.12 | 0.07 | 0.20 | -0.54 | -0.37 | -0.14 | -0.36 | 0.24 | 0.32 | 0.26 | 0.23 | -0.12 | 0.60 | -0.86 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.40 | 0.30 | -1.35% | 2.10% | 16.7% |
| 2 | -0.17 | 0.21 | -0.56% | 1.00% | 7.9% |
| 5 | -0.18 | 0.10 | -0.62% | 0.71% | 5.7% |
| 10 | -0.23 | 0.01 | -0.80% | 0.58% | 4.6% |
| 20 | -0.31 | -0.11 | -1.15% | 0.50% | 3.9% |
| 40 | -0.40 | -0.23 | -1.63% | 0.43% | 3.4% |
| 60 | -0.46 | -0.31 | -1.97% | 0.40% | 3.2% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.24 | -0.23 | -0.23 | -0.26 | -0.28 | -0.30 | -0.30 | -0.32 | -0.33 | -0.34 | -0.37 | -0.40 | -0.41 | -0.43 | -0.42 | -0.41 | -0.40 | -0.44 | -0.48 | -0.50 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=2).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.12 | 1.39 | 0.35 | 1.39 | 0.35 | 1.24 | 0.71 |
| 2013 | -0.30 | -0.78 | -2.11 | -0.78 | -2.11 | -0.80 | -1.47 |
| 2014 | -0.29 | -0.76 | -1.76 | -0.76 | -1.76 | -0.61 | -1.13 |
| 2015 | -1.11 | -1.05 | -1.83 | -1.05 | -1.83 | -1.11 | -1.51 |
| 2016 | 0.11 | 0.81 | -0.14 | 0.81 | -0.14 | 1.16 | 0.67 |
| 2017 | -0.08 | -0.11 | -1.15 | -0.11 | -1.15 | -0.00 | -0.53 |
| 2018 | -0.57 | -0.64 | -1.64 | -0.64 | -1.64 | -0.80 | -1.31 |
| 2019 | 0.37 | 1.13 | 0.24 | 1.13 | 0.24 | 1.23 | 0.78 |
| 2020 | -0.17 | 1.10 | 0.74 | 1.10 | 0.74 | 0.65 | 0.44 |
| 2021 | -0.46 | 0.39 | -0.36 | 0.39 | -0.36 | 0.27 | -0.12 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.30

- Top 1% of name-days: 123% of the gross P&L (11% of the absolute contributions); top 10 names: -16%.
- Returns clipped at ±30%: gross Sharpe 0.31 (return a year 1.04% against 1.01%).
- Against the market: long side 0.47% a year (Sharpe 0.34), short side 0.54% (Sharpe 0.26; positive = its names lagged the market); long share 47%. Raw: long 8.33%, short -7.33%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 30% | 0.31% | 0.29 | 0.32 |
| mid | 32% | 0.33% | 0.25 | 0.34 |
| high | 37% | 0.37% | 0.24 | 0.34 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | -0.062% | -6.1% | 2201 |
| AMC@2013-12-18 | AMC | -0.039% | -3.8% | 1407 |
| SGMS@2004-01-02 | SGMS | -0.033% | -3.3% | 2517 |
| ABFS@2004-01-02 | ARCB | -0.031% | -3.0% | 2517 |
| DXPE@2004-01-02 | DXPE | 0.029% | 2.9% | 2112 |
| ZGNX@2010-11-23 | ZGNX | 0.026% | 2.6% | 1532 |
| ASPS@2009-08-10 | ASPS | 0.025% | 2.5% | 2181 |
| PCYC@2004-01-02 |  | -0.025% | -2.4% | 857 |
| WTW@2004-01-02 | WW | -0.025% | -2.4% | 2369 |
| BLUE@2013-06-19 | BLUE | -0.024% | -2.4% | 1826 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-06-02 | AMC@2013-12-18 | AMC | -0.00220 | 95.2% | -0.2099% | -2.1% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00100 | 193.5% | -0.1935% | -1.9% |  |
| 2021-01-27 | GME@2004-01-02 | GME | -0.00120 | 134.8% | -0.1618% | -1.6% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00046 | 295.4% | 0.1356% | 1.3% |  |
| 2021-01-26 | GME@2004-01-02 | GME | -0.00123 | 92.7% | -0.1139% | -1.1% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | 0.00065 | 170.8% | 0.1107% | 1.1% |  |
| 2017-03-20 | ESPR@2013-06-26 | ESPR | -0.00132 | 74.1% | -0.0978% | -1.0% |  |
| 2019-02-25 | ONCE@2015-01-30 | ONCE | -0.00080 | 120.1% | -0.0964% | -1.0% |  |
| 2017-08-30 | OTIC@2014-08-13 | OTIC | -0.00110 | -82.8% | 0.0907% | 0.9% | yes |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00053 | 171.6% | 0.0905% | 0.9% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.18 | -0.31 | -0.32 |

## Trials

Trials in this window, every evaluation counted: **53,286**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
