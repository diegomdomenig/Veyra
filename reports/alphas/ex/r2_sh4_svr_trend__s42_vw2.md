# r2_sh4_svr_trend__s42_vw2

SH4: a stock acquiring short sellers underperforms; raw = -T, T = the mean of the daily FINRA logit short ratio q* (minus its daily median over members) over the last s sessions against the mean of the l sessions before them, in units of their sd / sqrt s (sd floored at its 20th percentile across members), clipped to +-5; (s, l) = (21, 126) unless stated; FINRA files and bars through t-1; (42, 168), both windows volume-weighted (Q_42 against the Q of the 168 sessions before it; sd of the daily q*).

Family SH, catalogue idea SH4; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **1.00** |
| Sharpe, gross, unsmoothed | 1.00 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.90 / 0.90 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 1.17 / 1.17 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 3% / 11% / -6% |
| rank IC (1 session ahead), mean | 0.0015 |
| IC information ratio, annualised | 0.87 |
| IC t-stat (Newey-West, 10 lags) | 2.58 |
| years with positive IC | 70% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0015 / 2.58 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 3.18 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.66 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.16 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.27 |
| Sharpe, net, traded one session later | 0.15 |
| Sharpe, net of the cost model ($100M) | -0.32 |
| annual return, net of 5 bps | 0.20% |
| daily turnover | 3.2% |
| cost-model cost a year | 1.01% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.50% / 0.38% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 99% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.88.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.00 | 0.81 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 1.00 | 0.81 |
| residual Sharpe after momentum and reversal | 0.90 | 0.73 |
| Sharpe, gross, returns clipped at ±30% | 1.17 | 0.96 |
| rank IC x 100 | 0.15 | 0.15 |
| IC t-stat | 2.58 | 2.22 |
| P&L t-stat, gross, unsmoothed | 3.18 | 2.55 |
| Sharpe, gross, best-net half-life | 0.66 | 0.45 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.16 | 0.04 |
| best-net half-life | 60 | 60 |
| style R² | 0.10 | 0.20 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 1.00 | **0.90** | 0.02 | 0.03 | 0.01 |
| unsmoothed (h0) | 1.00 | 0.90 | 0.02 | 0.03 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.12 | -0.10 | 0.03 | -0.01 | 0.00 | 0.11 | 0.09 | -0.16 | -0.06 | 0.09 | -0.05 | 0.01 | -0.04 | -0.00 | 0.05 | 0.10 | 0.03 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.27 | 1.00 | -0.30% | 1.18% | 9.4% |
| 2 | -0.05 | 0.85 | -0.05% | 0.76% | 6.0% |
| 5 | -0.07 | 0.70 | -0.08% | 0.63% | 5.0% |
| 10 | -0.09 | 0.61 | -0.10% | 0.54% | 4.3% |
| 20 | -0.02 | 0.60 | -0.02% | 0.47% | 3.7% |
| 40 | 0.11 | 0.66 | 0.14% | 0.42% | 3.3% |
| 60 | 0.16 | 0.66 | 0.20% | 0.40% | 3.2% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.15 | 0.14 | 0.12 | 0.12 | 0.11 | 0.11 | 0.10 | 0.09 | 0.08 | 0.07 | 0.07 | 0.06 | 0.06 | 0.05 | 0.06 | 0.05 | 0.05 | 0.05 | 0.04 | 0.04 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.08 | 1.50 | -0.18 | 1.50 | -0.18 | 1.52 | 0.91 |
| 2013 | 0.51 | 2.18 | 0.43 | 2.18 | 0.43 | -0.69 | -1.31 |
| 2014 | 0.64 | 2.44 | 0.84 | 2.44 | 0.84 | 0.51 | -0.10 |
| 2015 | 0.02 | 0.13 | -1.32 | 0.13 | -1.32 | -0.57 | -1.21 |
| 2016 | 0.19 | 1.12 | -0.13 | 1.12 | -0.13 | 2.21 | 1.69 |
| 2017 | -0.07 | 1.26 | -0.21 | 1.26 | -0.21 | 1.06 | 0.47 |
| 2018 | 0.12 | 0.75 | -0.61 | 0.75 | -0.61 | 0.56 | -0.05 |
| 2019 | 0.04 | -0.04 | -1.23 | -0.04 | -1.23 | 0.94 | 0.37 |
| 2020 | -0.03 | 0.46 | -0.33 | 0.46 | -0.33 | -0.23 | -0.57 |
| 2021 | -0.02 | 1.28 | 0.19 | 1.28 | 0.19 | 1.66 | 1.24 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 1.00

- Top 1% of name-days: 3% of the gross P&L (11% of the absolute contributions); top 10 names: -6%.
- Returns clipped at ±30%: gross Sharpe 1.17 (return a year 1.29% against 1.13%).
- Against the market: long side 0.76% a year (Sharpe 1.18), short side 0.38% (Sharpe 0.61; positive = its names lagged the market); long share 67%. Raw: long 8.62%, short -7.49%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -4% | -0.05% | -0.07 | 0.33 |
| mid | 47% | 0.53% | 0.75 | 0.34 |
| high | 58% | 0.65% | 1.07 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| CLR@2007-05-15 | CLR | -0.048% | -4.3% | 2517 |
| ZGNX@2010-11-23 | ZGNX | -0.032% | -2.9% | 1574 |
| X@2004-01-02 | X | 0.031% | 2.7% | 2517 |
| CMTL@2004-01-02 | CMTL | 0.029% | 2.6% | 2517 |
| IMMU@2004-01-02 |  | 0.025% | 2.2% | 926 |
| IRBT@2005-11-09 | IRBT | -0.024% | -2.1% | 2517 |
| FOSL@2004-01-02 | FOSL | -0.023% | -2.1% | 2053 |
| WNC@2004-01-02 | WNC | 0.023% | 2.0% | 2517 |
| IPOA@2017-09-29 | SPCE | -0.023% | -2.0% | 529 |
| EAT@2004-01-02 | EAT | -0.022% | -2.0% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00102 | 193.5% | -0.1972% | -1.7% |  |
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00052 | 281.1% | -0.1461% | -1.3% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00083 | 171.6% | -0.1418% | -1.3% |  |
| 2021-11-29 | KRYS@2017-09-20 | KRYS | -0.00105 | 121.7% | -0.1272% | -1.1% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | 0.00068 | 170.8% | 0.1169% | 1.0% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | -0.00067 | 172.2% | -0.1153% | -1.0% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | 0.00084 | 130.0% | 0.1088% | 1.0% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | -0.00081 | 130.4% | -0.1058% | -0.9% |  |
| 2016-08-08 | MFRM@2011-11-18 | MFRM | 0.00087 | 114.4% | 0.0990% | 0.9% |  |
| 2014-03-21 | ECYT@2011-02-04 | ECYT | -0.00105 | 92.4% | -0.0974% | -0.9% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.02 | 0.17 | 0.30 |

## Trials

Trials in this window, every evaluation counted: **61,798**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
