# r2_sh4_svr_trend__lvl42_ctrl

SH4: a stock acquiring short sellers underperforms; raw = -T, T = the mean of the daily FINRA logit short ratio q* (minus its daily median over members) over the last s sessions against the mean of the l sessions before them, in units of their sd / sqrt s (sd floored at its 20th percentile across members), clipped to +-5; (s, l) = (21, 126) unless stated; FINRA files and bars through t-1; Control: -(M_42(q*) ⟂ K), SH1's structural level over 42 sessions (the short window's level, not its change).

Family SH, catalogue idea SH4; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.89** |
| Sharpe, gross, unsmoothed | 0.89 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.71 / 0.71 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.97 / 0.97 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -16% / 11% / -7% |
| rank IC (1 session ahead), mean | 0.0012 |
| IC information ratio, annualised | 0.59 |
| IC t-stat (Newey-West, 10 lags) | 1.65 |
| years with positive IC | 80% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0012 / 1.65 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.62 |
| best-net smoothing half-life (sessions) | 40 |
| Sharpe, gross, best-net half-life | 0.85 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.53 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.21 |
| Sharpe, net, traded one session later | 0.50 |
| Sharpe, net of the cost model ($100M) | 0.25 |
| annual return, net of 5 bps | 0.90% |
| daily turnover | 2.4% |
| cost-model cost a year | 0.77% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.78% / 0.69% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 99% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.96.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.89 | 0.96 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.89 | 0.96 |
| residual Sharpe after momentum and reversal | 0.71 | 0.85 |
| Sharpe, gross, returns clipped at ±30% | 0.97 | 1.05 |
| rank IC x 100 | 0.12 | 0.17 |
| IC t-stat | 1.65 | 2.20 |
| P&L t-stat, gross, unsmoothed | 2.62 | 2.85 |
| Sharpe, gross, best-net half-life | 0.85 | 0.91 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.53 | 0.61 |
| best-net half-life | 40 | 40 |
| style R² | 0.26 | 0.28 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.89 | **0.71** | 0.08 | 0.07 | 0.07 |
| unsmoothed (h0) | 0.89 | 0.71 | 0.08 | 0.07 | 0.07 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.02 | -0.02 | -0.07 | -0.00 | 0.08 | -0.10 | 0.24 | -0.35 | 0.18 | 0.09 | -0.16 | 0.01 | 0.04 | 0.01 | 0.11 | 0.26 | 0.06 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.21 | 0.89 | 0.33% | 0.84% | 6.7% |
| 2 | 0.38 | 0.88 | 0.62% | 0.55% | 4.4% |
| 5 | 0.43 | 0.86 | 0.70% | 0.46% | 3.7% |
| 10 | 0.46 | 0.85 | 0.75% | 0.40% | 3.2% |
| 20 | 0.51 | 0.86 | 0.85% | 0.34% | 2.7% |
| 40 | 0.53 | 0.85 | 0.90% | 0.30% | 2.4% |
| 60 | 0.51 | 0.82 | 0.87% | 0.28% | 2.2% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.12 | 0.12 | 0.12 | 0.12 | 0.13 | 0.13 | 0.13 | 0.13 | 0.13 | 0.12 | 0.12 | 0.11 | 0.11 | 0.11 | 0.10 | 0.10 | 0.10 | 0.10 | 0.09 | 0.09 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=40).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.12 | 1.89 | 0.78 | 1.89 | 0.78 | 2.29 | 1.80 |
| 2013 | 0.14 | 1.02 | -0.28 | 1.02 | -0.28 | 0.02 | -0.54 |
| 2014 | 0.47 | 3.06 | 2.05 | 3.06 | 2.05 | 2.30 | 1.85 |
| 2015 | 0.06 | 1.08 | 0.13 | 1.08 | 0.13 | 1.21 | 0.74 |
| 2016 | 0.35 | 1.51 | 0.79 | 1.51 | 0.79 | 1.31 | 0.95 |
| 2017 | 0.10 | 2.16 | 1.31 | 2.16 | 1.31 | 2.08 | 1.67 |
| 2018 | -0.38 | 0.00 | -0.71 | 0.00 | -0.71 | -0.08 | -0.45 |
| 2019 | 0.17 | 1.67 | 0.86 | 1.67 | 0.86 | 2.18 | 1.75 |
| 2020 | -0.21 | -0.99 | -1.37 | -0.99 | -1.37 | -0.79 | -1.00 |
| 2021 | 0.42 | 1.39 | 0.85 | 1.39 | 0.85 | 1.50 | 1.25 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.89

- Top 1% of name-days: -16% of the gross P&L (11% of the absolute contributions); top 10 names: -7%.
- Returns clipped at ±30%: gross Sharpe 0.97 (return a year 1.54% against 1.42%).
- Against the market: long side 0.89% a year (Sharpe 1.06), short side 0.53% (Sharpe 0.62; positive = its names lagged the market); long share 63%. Raw: long 8.78%, short -7.35%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 58% | 0.82% | 0.67 | 0.34 |
| mid | 9% | 0.12% | 0.11 | 0.34 |
| high | 34% | 0.48% | 0.68 | 0.32 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| CD@2004-01-02 | CAR | -0.046% | -3.3% | 2517 |
| CLR@2007-05-15 | CLR | -0.037% | -2.6% | 2517 |
| AMD@2004-01-02 | AMD | -0.034% | -2.4% | 1531 |
| HEES@2006-01-31 | HEES | 0.030% | 2.1% | 2411 |
| SGMS@2004-01-02 | SGMS | -0.030% | -2.1% | 2517 |
| W@2014-10-02 | W | -0.030% | -2.1% | 1573 |
| TWP@2004-01-02 | TREX | -0.028% | -2.0% | 2517 |
| WAL@2005-06-30 | WAL | 0.027% | 1.9% | 2517 |
| NXPI@2010-08-06 | NXPI | 0.026% | 1.9% | 2517 |
| KAR@2009-12-11 | KAR | 0.026% | 1.8% | 2225 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00088 | 230.9% | 0.2021% | 1.4% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00086 | 193.5% | -0.1655% | -1.2% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00090 | 171.6% | -0.1550% | -1.1% |  |
| 2021-11-29 | KRYS@2017-09-20 | KRYS | -0.00114 | 121.7% | -0.1384% | -1.0% |  |
| 2019-02-25 | ONCE@2015-01-30 | ONCE | -0.00104 | 120.1% | -0.1254% | -0.9% |  |
| 2019-08-05 | ALLK@2018-07-19 | ALLK | -0.00107 | 110.5% | -0.1182% | -0.8% |  |
| 2015-05-06 | GEVA@2011-11-04 | GEVA | -0.00104 | 112.2% | -0.1170% | -0.8% |  |
| 2019-12-03 | BOLD@2016-07-20 | BOLD | 0.00097 | 106.0% | 0.1028% | 0.7% |  |
| 2014-03-21 | ECYT@2011-02-04 | ECYT | -0.00107 | 92.4% | -0.0993% | -0.7% |  |
| 2019-09-16 | ALDR@2014-05-08 | ALDR | -0.00106 | 83.9% | -0.0890% | -0.6% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.06 | 0.14 | 0.40 |

## Trials

Trials in this window, every evaluation counted: **61,392**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
