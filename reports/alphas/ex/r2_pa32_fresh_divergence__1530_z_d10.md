# r2_pa32_fresh_divergence__1530_z_d10

__1530_z with the age decay at 10 sessions.

Family PX-A, catalogue idea PA32; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.79** |
| Sharpe, gross, unsmoothed | 0.79 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.77 / 0.77 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.83 / 0.83 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 65% / 14% / -7% |
| rank IC (1 session ahead), mean | 0.0004 |
| IC information ratio, annualised | 0.11 |
| IC t-stat (Newey-West, 10 lags) | 0.28 |
| years with positive IC | 60% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0004 / 0.28 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.18 |
| best-net smoothing half-life (sessions) | 5 |
| Sharpe, gross, best-net half-life | 0.42 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.09 |
| Sharpe, net of 5 bps/side, best-gross half-life | -1.01 |
| Sharpe, net, traded one session later | -0.20 |
| Sharpe, net of the cost model ($100M) | -0.68 |
| annual return, net of 5 bps | -0.29% |
| daily turnover | 11.0% |
| cost-model cost a year | 3.26% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.07% / 0.28% |
| beta to the equal-weighted market | 0.05 |
| universe coverage | 89% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.95.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.79 | 0.66 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.79 | 0.66 |
| residual Sharpe after momentum and reversal | 0.77 | 0.50 |
| Sharpe, gross, returns clipped at ±30% | 0.83 | 0.69 |
| rank IC x 100 | 0.04 | 0.01 |
| IC t-stat | 0.28 | 0.06 |
| P&L t-stat, gross, unsmoothed | 2.18 | 1.86 |
| Sharpe, gross, best-net half-life | 0.42 | 0.30 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.09 | 0.03 |
| best-net half-life | 5 | 10 |
| style R² | 0.70 | 0.72 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.79 | **0.77** | -0.32 | 0.54 | 0.64 |
| unsmoothed (h0) | 0.79 | 0.77 | -0.32 | 0.54 | 0.64 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.34 | 0.35 | -0.05 | -0.11 | 0.09 | 0.20 | -0.57 | -0.46 | -0.15 | -0.35 | 0.26 | 0.34 | 0.25 | 0.25 | -0.13 | 0.70 | -1.05 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.01 | 0.79 | -3.12% | 5.32% | 42.3% |
| 2 | -0.24 | 0.56 | -0.75% | 2.29% | 18.2% |
| 5 | -0.09 | 0.42 | -0.29% | 1.39% | 11.0% |
| 10 | -0.10 | 0.26 | -0.33% | 0.94% | 7.4% |
| 20 | -0.19 | 0.07 | -0.65% | 0.66% | 5.2% |
| 40 | -0.29 | -0.09 | -1.06% | 0.50% | 3.9% |
| 60 | -0.33 | -0.15 | -1.28% | 0.44% | 3.5% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.04 | -0.20 | -0.20 | -0.20 | -0.21 | -0.20 | -0.18 | -0.19 | -0.22 | -0.20 | -0.20 | -0.17 | -0.20 | -0.23 | -0.24 | -0.23 | -0.25 | -0.29 | -0.28 | -0.34 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=5).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.44 | 2.33 | -0.46 | 2.33 | -0.46 | 1.86 | 1.13 |
| 2013 | -0.03 | 0.14 | -3.46 | 0.14 | -3.46 | -0.26 | -1.22 |
| 2014 | 0.17 | 0.73 | -1.97 | 0.73 | -1.97 | 0.26 | -0.50 |
| 2015 | -0.58 | -1.04 | -3.40 | -1.04 | -3.40 | -1.50 | -2.15 |
| 2016 | 0.36 | 1.36 | -1.07 | 1.36 | -1.07 | 1.55 | 0.81 |
| 2017 | 0.00 | 0.24 | -2.64 | 0.24 | -2.64 | -0.07 | -0.83 |
| 2018 | -0.45 | 0.40 | -2.24 | 0.40 | -2.24 | -0.49 | -1.17 |
| 2019 | 0.38 | 1.15 | -1.23 | 1.15 | -1.23 | 1.04 | 0.44 |
| 2020 | 0.28 | 1.48 | 0.62 | 1.48 | 0.62 | 0.77 | 0.53 |
| 2021 | -0.19 | 0.95 | -0.77 | 0.95 | -0.77 | 0.87 | 0.33 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.79

- Top 1% of name-days: 65% of the gross P&L (14% of the absolute contributions); top 10 names: -7%.
- Returns clipped at ±30%: gross Sharpe 0.83 (return a year 2.52% against 2.45%).
- Against the market: long side 1.50% a year (Sharpe 0.90), short side 0.95% (Sharpe 0.57; positive = its names lagged the market); long share 61%. Raw: long 9.39%, short -6.93%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 54% | 1.32% | 1.06 | 0.32 |
| mid | 26% | 0.63% | 0.51 | 0.33 |
| high | 21% | 0.51% | 0.39 | 0.34 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | -0.067% | -2.7% | 2272 |
| AMC@2013-12-18 | AMC | -0.045% | -1.8% | 1461 |
| MGNX@2013-10-10 | MGNX | 0.040% | 1.6% | 1482 |
| TDSC@2004-01-02 | DDD | -0.039% | -1.6% | 2404 |
| ESPR@2013-06-26 | ESPR | -0.034% | -1.4% | 1723 |
| SGMS@2004-01-02 | SGMS | -0.033% | -1.3% | 2473 |
| HDI@2004-01-02 | HOG | 0.032% | 1.3% | 2517 |
| SGMO@2004-01-02 | SGMO | 0.031% | 1.3% | 1807 |
| ICPT@2012-10-11 | ICPT | -0.031% | -1.3% | 1964 |
| RH@2012-11-02 | RH | -0.031% | -1.2% | 2034 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.00184 | 130.4% | 0.2398% | 1.0% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | 0.00193 | 119.6% | 0.2310% | 0.9% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | 0.00127 | 170.8% | 0.2177% | 0.9% |  |
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00073 | 281.1% | -0.2055% | -0.8% |  |
| 2016-06-29 | TSRO@2012-06-28 | TSRO | 0.00183 | 108.0% | 0.1979% | 0.8% |  |
| 2021-01-27 | GME@2004-01-02 | GME | -0.00147 | 134.8% | -0.1977% | -0.8% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | -0.00191 | 95.2% | -0.1822% | -0.7% |  |
| 2012-12-05 | MMR@2004-01-02 | MMR | 0.00184 | 87.0% | 0.1603% | 0.7% |  |
| 2015-12-28 | CMRX@2013-04-11 | CMRX | 0.00194 | -81.4% | -0.1575% | -0.6% | yes |
| 2014-09-15 | AVN@2004-01-02 | AVNR | -0.00174 | 85.3% | -0.1483% | -0.6% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.14 | -0.02 | -0.04 |

## Trials

Trials in this window, every evaluation counted: **74,265**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
