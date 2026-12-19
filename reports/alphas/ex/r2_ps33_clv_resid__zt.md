# r2_ps33_clv_resid__zt

Main with the z transform (sized by the value of u, not its rank).

Family PS, catalogue idea PS33; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **1.18** |
| Sharpe, gross, unsmoothed | 1.18 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 1.08 / 1.08 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 1.20 / 1.20 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 89% / 13% / 7% |
| rank IC (1 session ahead), mean | -0.0014 |
| IC information ratio, annualised | -0.75 |
| IC t-stat (Newey-West, 10 lags) | -2.25 |
| years with positive IC | 30% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | -0.0014 / -2.25 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 3.35 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.27 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.33 |
| Sharpe, net of 5 bps/side, best-gross half-life | -7.25 |
| Sharpe, net, traded one session later | -0.39 |
| Sharpe, net of the cost model ($100M) | -1.29 |
| annual return, net of 5 bps | -0.76% |
| daily turnover | 8.9% |
| cost-model cost a year | 3.31% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.31% / 0.31% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.84.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.18 | 0.81 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 1.18 | 0.81 |
| residual Sharpe after momentum and reversal | 1.08 | 0.70 |
| Sharpe, gross, returns clipped at ±30% | 1.20 | 0.79 |
| rank IC x 100 | -0.14 | -0.25 |
| IC t-stat | -2.25 | -3.18 |
| P&L t-stat, gross, unsmoothed | 3.35 | 2.37 |
| Sharpe, gross, best-net half-life | 0.27 | 0.15 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.33 | -0.30 |
| best-net half-life | 60 | 60 |
| style R² | 0.52 | 0.67 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 1.18 | **1.08** | -0.05 | 0.11 | 0.13 |
| unsmoothed (h0) | 1.18 | 1.08 | -0.05 | 0.11 | 0.13 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.02 | 0.10 | -0.02 | -0.06 | -0.01 | 0.17 | -0.63 | -0.05 | -0.37 | -0.19 | 0.30 | 0.28 | 0.15 | 0.23 | -0.23 | 0.52 | -0.10 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -7.25 | 1.18 | -9.49% | 10.80% | 85.7% |
| 2 | -3.37 | 0.85 | -4.58% | 5.49% | 43.6% |
| 5 | -1.89 | 0.75 | -2.75% | 3.60% | 28.5% |
| 10 | -1.10 | 0.65 | -1.77% | 2.56% | 20.3% |
| 20 | -0.67 | 0.47 | -1.22% | 1.82% | 14.5% |
| 40 | -0.41 | 0.34 | -0.87% | 1.33% | 10.5% |
| 60 | -0.33 | 0.27 | -0.76% | 1.12% | 8.9% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.14 | -0.15 | -0.21 | -0.26 | -0.19 | -0.11 | -0.11 | -0.18 | -0.15 | -0.10 | -0.10 | -0.13 | -0.12 | -0.05 | -0.03 | -0.08 | -0.11 | -0.14 | -0.14 | -0.17 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.14 | 3.37 | -5.65 | 3.37 | -5.65 | 1.25 | 0.64 |
| 2013 | -0.25 | 2.13 | -9.55 | 2.13 | -9.55 | 2.08 | 1.21 |
| 2014 | 0.11 | 2.62 | -8.18 | 2.62 | -8.18 | 0.53 | -0.40 |
| 2015 | -0.14 | 0.10 | -8.16 | 0.10 | -8.16 | -1.10 | -1.67 |
| 2016 | -0.54 | 0.16 | -9.25 | 0.16 | -9.25 | 0.85 | 0.11 |
| 2017 | -0.19 | 0.41 | -10.50 | 0.41 | -10.50 | -0.12 | -0.93 |
| 2018 | -0.03 | 0.39 | -9.35 | 0.39 | -9.35 | -1.16 | -1.85 |
| 2019 | 0.08 | 1.31 | -8.24 | 1.31 | -8.24 | 0.88 | 0.22 |
| 2020 | -0.18 | 0.87 | -4.49 | 0.87 | -4.49 | -0.39 | -0.79 |
| 2021 | -0.39 | 1.42 | -5.57 | 1.42 | -5.57 | 0.83 | 0.37 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 1.18

- Top 1% of name-days: 89% of the gross P&L (13% of the absolute contributions); top 10 names: 7%.
- Returns clipped at ±30%: gross Sharpe 1.20 (return a year 1.50% against 1.55%).
- Against the market: long side 0.58% a year (Sharpe 0.73), short side 0.98% (Sharpe 1.17; positive = its names lagged the market); long share 37%. Raw: long 8.46%, short -6.91%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 27% | 0.42% | 0.51 | 0.35 |
| mid | 23% | 0.36% | 0.44 | 0.33 |
| high | 50% | 0.78% | 1.11 | 0.32 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | 0.057% | 3.7% | 2283 |
| ICPT@2012-10-11 | ICPT | 0.052% | 3.3% | 2012 |
| AVII@2004-01-02 | SRPT | -0.038% | -2.5% | 2326 |
| RETA@2016-05-26 | RETA | 0.032% | 2.1% | 836 |
| ERI@2014-09-22 | CZR | 0.030% | 1.9% | 1176 |
| CSTM@2013-05-23 | CSTM | 0.029% | 1.9% | 1699 |
| FTK@2005-07-27 | FTK | -0.029% | -1.9% | 1447 |
| REGI@2012-01-19 | REGI | -0.029% | -1.9% | 2097 |
| STRP@2013-08-01 |  | -0.027% | -1.7% | 564 |
| CENX@2004-01-02 | CENX | 0.026% | 1.7% | 1971 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2012-10-11 | ICPT | 0.00125 | 281.1% | 0.3521% | 2.3% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | -0.00125 | 199.7% | -0.2496% | -1.6% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.00167 | 130.4% | 0.2177% | 1.4% |  |
| 2021-01-26 | GME@2004-01-02 | GME | 0.00221 | 92.7% | 0.2044% | 1.3% |  |
| 2019-03-18 | DERM@2014-10-03 | DERM | -0.00200 | 84.4% | -0.1690% | -1.1% |  |
| 2012-02-23 | VVUS@2004-01-02 | VVUS | -0.00217 | 77.5% | -0.1682% | -1.1% |  |
| 2015-01-20 | FXCM@2010-12-02 | FXCM | -0.00188 | -87.3% | 0.1639% | 1.1% | yes |
| 2017-04-10 | STRP@2013-08-01 | STRP | -0.00101 | 151.2% | -0.1532% | -1.0% |  |
| 2014-09-15 | AVN@2004-01-02 | AVNR | 0.00162 | 85.3% | 0.1386% | 0.9% |  |
| 2021-11-29 | KRYS@2017-09-20 | KRYS | -0.00107 | 121.7% | -0.1305% | -0.8% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.14 | -0.22 | -0.06 |

## Trials

Trials in this window, every evaluation counted: **80,292**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
