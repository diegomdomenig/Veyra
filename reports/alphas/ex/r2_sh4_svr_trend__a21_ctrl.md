# r2_sh4_svr_trend__a21_ctrl

SH4: a stock acquiring short sellers underperforms; raw = -T, T = the mean of the daily FINRA logit short ratio q* (minus its daily median over members) over the last s sessions against the mean of the l sessions before them, in units of their sd / sqrt s (sd floored at its 20th percentile across members), clipped to +-5; (s, l) = (21, 126) unless stated; FINRA files and bars through t-1; Control: -M_21(a), the level of SH12's abnormal short ratio (a = Z_63 of q*) over 21 sessions.

Family SH, catalogue idea SH4; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.62** |
| Sharpe, gross, unsmoothed | 0.62 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.51 / 0.51 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.82 / 0.82 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 65% / 11% / 8% |
| rank IC (1 session ahead), mean | -0.0001 |
| IC information ratio, annualised | -0.04 |
| IC t-stat (Newey-West, 10 lags) | -0.13 |
| years with positive IC | 30% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | -0.0001 / -0.13 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.84 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.61 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.03 |
| Sharpe, net of 5 bps/side, best-gross half-life | -1.41 |
| Sharpe, net, traded one session later | -0.04 |
| Sharpe, net of the cost model ($100M) | -0.75 |
| annual return, net of 5 bps | -0.04% |
| daily turnover | 5.3% |
| cost-model cost a year | 1.69% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.66% / 0.22% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 99% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.91.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.62 | 0.48 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.62 | 0.48 |
| residual Sharpe after momentum and reversal | 0.51 | 0.37 |
| Sharpe, gross, returns clipped at ±30% | 0.82 | 0.63 |
| rank IC x 100 | -0.01 | -0.02 |
| IC t-stat | -0.13 | -0.33 |
| P&L t-stat, gross, unsmoothed | 1.84 | 1.48 |
| Sharpe, gross, best-net half-life | 0.61 | 0.46 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.03 | -0.07 |
| best-net half-life | 60 | 60 |
| style R² | 0.10 | 0.17 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.62 | **0.51** | 0.01 | 0.03 | 0.02 |
| unsmoothed (h0) | 0.62 | 0.51 | 0.01 | 0.03 | 0.02 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.19 | -0.21 | -0.04 | 0.00 | 0.00 | 0.01 | 0.03 | -0.09 | -0.08 | 0.19 | -0.02 | -0.03 | -0.03 | -0.03 | -0.01 | 0.10 | -0.10 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.41 | 0.62 | -1.51% | 1.92% | 15.2% |
| 2 | -0.87 | 0.50 | -0.94% | 1.23% | 9.7% |
| 5 | -0.62 | 0.53 | -0.69% | 1.02% | 8.1% |
| 10 | -0.48 | 0.52 | -0.55% | 0.89% | 7.1% |
| 20 | -0.36 | 0.50 | -0.43% | 0.78% | 6.2% |
| 40 | -0.18 | 0.55 | -0.23% | 0.70% | 5.5% |
| 60 | -0.03 | 0.61 | -0.04% | 0.66% | 5.3% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.01 | -0.02 | -0.03 | -0.02 | -0.01 | 0.02 | 0.03 | 0.03 | 0.04 | 0.05 | 0.06 | 0.07 | 0.08 | 0.08 | 0.09 | 0.09 | 0.10 | 0.10 | 0.11 | 0.11 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.08 | 2.00 | -0.42 | 2.00 | -0.42 | 0.77 | -0.01 |
| 2013 | 0.44 | 2.06 | -0.75 | 2.06 | -0.75 | 0.65 | -0.21 |
| 2014 | 0.62 | 3.52 | 1.20 | 3.52 | 1.20 | 0.67 | 0.11 |
| 2015 | 0.07 | 0.73 | -1.57 | 0.73 | -1.57 | -0.92 | -1.62 |
| 2016 | -0.23 | -0.65 | -2.83 | -0.65 | -2.83 | 1.86 | 1.12 |
| 2017 | -0.04 | 1.61 | -0.84 | 1.61 | -0.84 | 0.37 | -0.40 |
| 2018 | -0.30 | -0.39 | -2.50 | -0.39 | -2.50 | 1.37 | 0.62 |
| 2019 | -0.19 | -0.95 | -2.88 | -0.95 | -2.88 | 0.35 | -0.33 |
| 2020 | -0.16 | 0.17 | -1.23 | 0.17 | -1.23 | -0.10 | -0.56 |
| 2021 | -0.21 | -0.53 | -2.08 | -0.53 | -2.08 | 1.49 | 0.97 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.62

- Top 1% of name-days: 65% of the gross P&L (11% of the absolute contributions); top 10 names: 8%.
- Returns clipped at ±30%: gross Sharpe 0.82 (return a year 0.85% against 0.66%).
- Against the market: long side 0.52% a year (Sharpe 0.89), short side 0.14% (Sharpe 0.23; positive = its names lagged the market); long share 79%. Raw: long 8.39%, short -7.73%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -12% | -0.08% | -0.12 | 0.33 |
| mid | 70% | 0.46% | 0.68 | 0.34 |
| high | 43% | 0.28% | 0.49 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| AGIO@2013-07-24 | AGIO | 0.029% | 4.4% | 1868 |
| ZGNX@2010-11-23 | ZGNX | -0.029% | -4.4% | 1574 |
| HP@2004-01-02 | HP | 0.027% | 4.0% | 2517 |
| AERI@2013-10-25 | AERI | 0.026% | 3.9% | 1723 |
| AMC@2013-12-18 | AMC | -0.025% | -3.7% | 1491 |
| RRGB@2004-01-02 | RRGB | 0.024% | 3.6% | 2517 |
| ZONA@2004-01-02 | RPRX | 0.023% | 3.4% | 674 |
| ECYT@2011-02-04 |  | -0.022% | -3.4% | 985 |
| IIVI@2004-01-02 | IIVI | 0.022% | 3.3% | 2517 |
| CLR@2007-05-15 | CLR | -0.022% | -3.2% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00094 | 281.1% | -0.2654% | -4.0% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00104 | 193.5% | -0.2008% | -3.0% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00078 | 230.9% | -0.1796% | -2.7% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | -0.00116 | 146.0% | -0.1696% | -2.6% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00077 | 171.6% | -0.1318% | -2.0% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | 0.00073 | 170.8% | 0.1250% | 1.9% |  |
| 2019-02-25 | ONCE@2015-01-30 | ONCE | -0.00100 | 120.1% | -0.1197% | -1.8% |  |
| 2016-08-08 | MFRM@2011-11-18 | MFRM | 0.00097 | 114.4% | 0.1111% | 1.7% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | -0.00107 | 95.2% | -0.1015% | -1.5% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00033 | 295.4% | -0.0983% | -1.5% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.22 | 0.10 | 0.11 |

## Trials

Trials in this window, every evaluation counted: **61,336**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
