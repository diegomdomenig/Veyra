# r2_sh14_rally_shorted_divergence__xa

SH14: a month-long rise with shorting rising into it reverses, one with shorting falling stands; raw = -up * T, up = max(RR_s / (sigma_63 sqrt s), 0) with RR_s the industry-relative (leave-one-out SIC2) log return over s sessions, T = SH4's trend of the daily FINRA logit short ratio q* (mean over the s sessions against the mean of the l sessions before, in units of their sd / sqrt s, clipped to +-5); 0 where RR_s <= 0; (s, l) = (21, 126) unless stated; FINRA files and bars through t-1; the pure interaction: raw residual (cross-sectional OLS among members, inputs winsorised) on T, up, RR_21 / sigma and RR_5 / sigma.

Family SH, catalogue idea SH14; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **-0.46** |
| Sharpe, gross, unsmoothed | -0.46 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | -0.45 / -0.45 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | -0.57 / -0.57 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -11% / 11% / -22% |
| rank IC (1 session ahead), mean | -0.0005 |
| IC information ratio, annualised | -0.37 |
| IC t-stat (Newey-West, 10 lags) | -1.15 |
| years with positive IC | 20% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | -0.0005 / -1.15 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -1.46 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | -0.76 |
| Sharpe, net of 5 bps/side, best-net half-life | -1.51 |
| Sharpe, net of 5 bps/side, best-gross half-life | -4.99 |
| Sharpe, net, traded one session later | -1.48 |
| Sharpe, net of the cost model ($100M) | -2.33 |
| annual return, net of 5 bps | -1.79% |
| daily turnover | 5.1% |
| cost-model cost a year | 1.63% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -0.41% / -0.46% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 98% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.87.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | -0.46 | -0.33 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | -0.46 | -0.33 |
| residual Sharpe after momentum and reversal | -0.45 | -0.35 |
| Sharpe, gross, returns clipped at ±30% | -0.57 | -0.44 |
| rank IC x 100 | -0.05 | -0.06 |
| IC t-stat | -1.15 | -1.29 |
| P&L t-stat, gross, unsmoothed | -1.46 | -1.06 |
| Sharpe, gross, best-net half-life | -0.76 | -0.60 |
| Sharpe, net of 5 bps/side, best-net half-life | -1.51 | -1.24 |
| best-net half-life | 60 | 60 |
| style R² | 0.04 | 0.25 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | -0.46 | **-0.45** | 0.00 | -0.00 | 0.00 |
| unsmoothed (h0) | -0.46 | -0.45 | 0.00 | -0.00 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.02 | 0.09 | 0.03 | 0.04 | -0.06 | 0.10 | -0.05 | -0.00 | -0.07 | -0.04 | 0.07 | 0.05 | 0.06 | 0.09 | 0.00 | 0.04 | -1.48 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -4.99 | -0.46 | -4.75% | 4.07% | 32.3% |
| 2 | -2.90 | -0.48 | -2.88% | 2.15% | 17.0% |
| 5 | -2.27 | -0.49 | -2.33% | 1.58% | 12.5% |
| 10 | -1.91 | -0.51 | -2.02% | 1.23% | 9.8% |
| 20 | -1.65 | -0.56 | -1.81% | 0.94% | 7.5% |
| 40 | -1.54 | -0.68 | -1.77% | 0.73% | 5.8% |
| 60 | -1.51 | -0.76 | -1.79% | 0.64% | 5.1% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.05 | -0.04 | -0.02 | -0.03 | -0.09 | -0.09 | -0.09 | -0.09 | -0.09 | -0.08 | -0.10 | -0.09 | -0.08 | -0.10 | -0.07 | -0.07 | -0.06 | -0.09 | -0.08 | -0.08 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.04 | -2.03 | -7.58 | -2.03 | -7.58 | -1.18 | -2.02 |
| 2013 | -0.14 | 0.01 | -5.52 | 0.01 | -5.52 | -0.39 | -1.22 |
| 2014 | -0.32 | -2.58 | -7.37 | -2.58 | -7.37 | -1.53 | -2.44 |
| 2015 | 0.02 | 1.13 | -3.89 | 1.13 | -3.89 | -0.01 | -0.76 |
| 2016 | -0.02 | -1.37 | -5.95 | -1.37 | -5.95 | -1.18 | -2.01 |
| 2017 | -0.02 | -0.05 | -5.26 | -0.05 | -5.26 | -0.07 | -0.88 |
| 2018 | 0.27 | 2.39 | -2.59 | 2.39 | -2.59 | 1.58 | 0.77 |
| 2019 | -0.11 | -0.41 | -4.80 | -0.41 | -4.80 | -1.15 | -1.94 |
| 2020 | -0.10 | -1.43 | -4.58 | -1.43 | -4.58 | -1.94 | -2.50 |
| 2021 | -0.04 | 0.32 | -3.83 | 0.32 | -3.83 | -1.10 | -1.77 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe -0.46

- Top 1% of name-days: -11% of the gross P&L (11% of the absolute contributions); top 10 names: -22%.
- Returns clipped at ±30%: gross Sharpe -0.57 (return a year -0.52% against -0.44%).
- Against the market: long side -0.13% a year (Sharpe -0.21), short side -0.30% (Sharpe -0.52; positive = its names lagged the market); long share 30%. Raw: long 7.75%, short -8.19%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 26% | -0.12% | -0.18 | 0.33 |
| mid | 54% | -0.23% | -0.38 | 0.34 |
| high | 20% | -0.09% | -0.15 | 0.34 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| SAVE@2011-05-26 | SAVE | 0.032% | -7.2% | 2398 |
| CONN@2004-01-02 | CONN | -0.028% | 6.5% | 1956 |
| CDE@2004-01-02 | CDE | -0.027% | 6.2% | 1870 |
| ECYT@2011-02-04 |  | 0.025% | -5.7% | 953 |
| RMTI@2004-01-02 | RMTI | 0.024% | -5.6% | 1116 |
| AIMT@2015-08-06 |  | 0.024% | -5.6% | 914 |
| OMER@2009-10-08 | OMER | -0.024% | 5.4% | 1728 |
| PANL@2004-01-02 | OLED | 0.024% | -5.4% | 2517 |
| ZGNX@2010-11-23 | ZGNX | 0.023% | -5.4% | 1560 |
| SPWRA@2008-09-30 | SPWR | 0.023% | -5.2% | 2303 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00113 | 193.5% | -0.2193% | 5.0% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | -0.00091 | 170.8% | -0.1556% | 3.6% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00086 | 171.6% | 0.1481% | -3.4% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | 0.00095 | 146.0% | 0.1384% | -3.2% |  |
| 2019-02-25 | ONCE@2015-01-30 | ONCE | -0.00094 | 120.1% | -0.1124% | 2.6% |  |
| 2021-11-29 | KRYS@2017-09-20 | KRYS | 0.00091 | 121.7% | 0.1104% | -2.5% |  |
| 2013-07-15 | LEAP@2005-06-29 | LEAP | 0.00091 | 112.4% | 0.1021% | -2.3% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.00077 | 130.4% | 0.1000% | -2.3% |  |
| 2021-01-27 | GME@2004-01-02 | GME | 0.00073 | 134.8% | 0.0988% | -2.3% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | -0.00074 | 130.0% | -0.0965% | 2.2% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.03 | -0.08 | -0.11 |

## Trials

Trials in this window, every evaluation counted: **52,642**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
