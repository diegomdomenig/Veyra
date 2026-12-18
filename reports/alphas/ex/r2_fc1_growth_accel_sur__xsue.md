# r2_fc1_growth_accel_sur__xsue

The main score minus its cross-sectional fit on the revenue SUE (both held 60 sessions): acceleration beyond the seasonal surprise.

Family FU-C, catalogue idea FC1; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.25** |
| Sharpe, gross, unsmoothed | 0.25 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.31 / 0.31 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.23 / 0.23 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -5% / 11% / -20% |
| rank IC (1 session ahead), mean | 0.0010 |
| IC information ratio, annualised | 0.44 |
| IC t-stat (Newey-West, 10 lags) | 1.29 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0010 / 1.29 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.74 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.05 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.32 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.71 |
| Sharpe, net, traded one session later | -0.31 |
| Sharpe, net of the cost model ($100M) | -0.67 |
| annual return, net of 5 bps | -0.53% |
| daily turnover | 2.9% |
| cost-model cost a year | 0.95% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.67% / -0.60% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 72% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.88.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.25 | 0.10 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.25 | 0.10 |
| residual Sharpe after momentum and reversal | 0.31 | 0.17 |
| Sharpe, gross, returns clipped at ±30% | 0.23 | 0.11 |
| rank IC x 100 | 0.10 | 0.12 |
| IC t-stat | 1.29 | 1.34 |
| P&L t-stat, gross, unsmoothed | 0.74 | 0.30 |
| Sharpe, gross, best-net half-life | 0.05 | -0.09 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.32 | -0.37 |
| best-net half-life | 60 | 60 |
| style R² | 0.30 | 0.41 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.25 | **0.31** | 0.01 | -0.03 | 0.01 |
| unsmoothed (h0) | 0.25 | 0.31 | 0.01 | -0.03 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.08 | -0.00 | -0.13 | -0.07 | 0.06 | -0.15 | 0.12 | -0.00 | -0.33 | 0.14 | 0.17 | 0.14 | 0.14 | 0.21 | -0.27 | 0.30 | -0.41 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.71 | 0.25 | -0.92% | 0.99% | 7.9% |
| 2 | -0.75 | -0.04 | -1.00% | 0.69% | 5.5% |
| 5 | -0.72 | -0.13 | -0.99% | 0.57% | 4.5% |
| 10 | -0.61 | -0.10 | -0.88% | 0.48% | 3.8% |
| 20 | -0.45 | 0.01 | -0.67% | 0.43% | 3.4% |
| 40 | -0.33 | 0.07 | -0.53% | 0.39% | 3.1% |
| 60 | -0.32 | 0.05 | -0.53% | 0.37% | 2.9% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.10 | 0.06 | 0.05 | 0.04 | 0.03 | 0.05 | 0.03 | 0.03 | 0.03 | 0.02 | 0.03 | 0.02 | 0.03 | 0.02 | 0.02 | 0.02 | -0.01 | 0.01 | 0.03 | 0.03 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.03 | 0.63 | -0.43 | 0.63 | -0.43 | 2.19 | 1.76 |
| 2013 | 0.42 | 1.60 | 0.31 | 1.60 | 0.31 | 0.73 | 0.22 |
| 2014 | -0.01 | -0.27 | -1.59 | -0.27 | -1.59 | -0.01 | -0.48 |
| 2015 | 0.16 | 0.94 | -0.23 | 0.94 | -0.23 | -0.71 | -1.21 |
| 2016 | 0.43 | 0.71 | -0.46 | 0.71 | -0.46 | 0.23 | -0.21 |
| 2017 | -0.18 | 0.12 | -0.93 | 0.12 | -0.93 | 0.10 | -0.29 |
| 2018 | 0.11 | 0.24 | -0.73 | 0.24 | -0.73 | -1.78 | -2.13 |
| 2019 | -0.09 | 0.53 | -0.60 | 0.53 | -0.60 | 0.05 | -0.38 |
| 2020 | -0.30 | -1.60 | -2.27 | -1.60 | -2.27 | -2.03 | -2.32 |
| 2021 | 0.47 | 1.03 | 0.28 | 1.03 | 0.28 | 2.37 | 2.09 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.25

- Top 1% of name-days: -5% of the gross P&L (11% of the absolute contributions); top 10 names: -20%.
- Returns clipped at ±30%: gross Sharpe 0.23 (return a year 0.29% against 0.32%).
- Against the market: long side 0.74% a year (Sharpe 0.81), short side -0.41% (Sharpe -0.41; positive = its names lagged the market); long share 222%. Raw: long 8.60%, short -8.28%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 107% | 0.34% | 0.48 | 0.30 |
| mid | 22% | 0.07% | 0.10 | 0.33 |
| high | -29% | -0.09% | -0.13 | 0.36 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| W@2014-10-02 | W | -0.038% | -11.7% | 1353 |
| STRP@2013-08-01 |  | 0.036% | 11.2% | 508 |
| YELL@2004-01-02 | YRCW | -0.034% | -10.7% | 1300 |
| CWEI@2004-01-02 |  | 0.033% | 10.4% | 988 |
| SIG@2004-11-16 | SIG | 0.033% | 10.3% | 2267 |
| BLNK@2018-02-14 | BLNK | -0.033% | -10.1% | 295 |
| EDMC@2009-10-02 | EDMC | 0.032% | 10.1% | 120 |
| BBBY@2004-01-02 | BBBY | -0.032% | -10.0% | 2324 |
| EXAS@2004-01-02 | EXAS | -0.031% | -9.6% | 1707 |
| JCP@2004-01-02 | JCP | -0.030% | -9.5% | 1287 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2017-04-10 | STRP@2013-08-01 | STRP | 0.00162 | 151.2% | 0.2446% | 7.6% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | -0.00100 | 168.1% | -0.1677% | -5.2% |  |
| 2016-08-08 | MFRM@2011-11-18 | MFRM | 0.00131 | 114.4% | 0.1497% | 4.7% |  |
| 2012-07-30 | SGR@2004-01-02 | SHAW | 0.00224 | 55.5% | 0.1239% | 3.9% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00053 | 230.9% | 0.1215% | 3.8% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.00092 | 130.4% | 0.1202% | 3.8% |  |
| 2020-09-14 | IMMU@2004-01-02 | IMMU | -0.00120 | 98.0% | -0.1175% | -3.7% |  |
| 2016-01-29 | GGC@2004-01-02 | AXLL | -0.00140 | 83.0% | -0.1164% | -3.6% |  |
| 2020-12-14 | ARVN@2018-09-27 | ARVN | -0.00119 | 95.1% | -0.1131% | -3.5% |  |
| 2020-03-19 | DSW@2005-06-29 | DBI | -0.00120 | 85.2% | -0.1024% | -3.2% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.07 | 0.10 | 0.14 |

## Trials

Trials in this window, every evaluation counted: **11,300**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
