# r2_ps42_extreme_day_info_split__1530_ts_z_c20

__1530_ts_z with the low-info cut at 0.20.

Family PS, catalogue idea PS42; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.93** |
| Sharpe, gross, unsmoothed | 0.93 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.89 / 0.89 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.91 / 0.91 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 69% / 18% / 26% |
| rank IC (1 session ahead), mean | 0.0012 |
| IC information ratio, annualised | 0.66 |
| IC t-stat (Newey-West, 10 lags) | 1.47 |
| years with positive IC | 60% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0077 / 2.14 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.69 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.44 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.01 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.68 |
| Sharpe, net, traded one session later | -0.32 |
| Sharpe, net of the cost model ($100M) | -0.63 |
| annual return, net of 5 bps | 0.02% |
| daily turnover | 4.3% |
| cost-model cost a year | 1.72% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.72% / 0.10% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 71% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.81.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.93 | 1.02 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.93 | 1.02 |
| residual Sharpe after momentum and reversal | 0.89 | 0.94 |
| Sharpe, gross, returns clipped at ±30% | 0.91 | 1.02 |
| rank IC x 100 | 0.12 | 0.20 |
| IC t-stat | 1.47 | 1.99 |
| P&L t-stat, gross, unsmoothed | 2.69 | 3.09 |
| Sharpe, gross, best-net half-life | 0.44 | 0.76 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.01 | 0.49 |
| best-net half-life | 60 | 60 |
| style R² | 0.07 | 0.25 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.93 | **0.89** | -0.01 | 0.13 | 0.00 |
| unsmoothed (h0) | 0.93 | 0.89 | -0.01 | 0.13 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.13 | 0.11 | -0.02 | -0.03 | -0.03 | 0.09 | 0.12 | -0.06 | 0.09 | 0.00 | -0.07 | 0.01 | 0.05 | 0.05 | 0.01 | 0.07 | -0.32 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.68 | 0.93 | -6.10% | 14.28% | 113.3% |
| 2 | -0.27 | 0.81 | -1.44% | 5.53% | 43.9% |
| 5 | -0.15 | 0.63 | -0.57% | 2.78% | 22.0% |
| 10 | -0.52 | 0.17 | -1.34% | 1.53% | 12.2% |
| 20 | -0.29 | 0.29 | -0.59% | 0.93% | 7.4% |
| 40 | -0.04 | 0.43 | -0.08% | 0.62% | 4.9% |
| 60 | 0.01 | 0.44 | 0.02% | 0.54% | 4.3% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.12 | 0.13 | 0.04 | 0.06 | 0.02 | 0.09 | 0.08 | 0.06 | 0.01 | -0.00 | 0.05 | -0.01 | 0.01 | -0.04 | 0.06 | 0.10 | 0.09 | 0.06 | 0.01 | -0.10 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.31 | 0.74 | -1.10 | 0.74 | -1.10 | 1.67 | 1.08 |
| 2013 | 0.22 | 2.00 | -0.58 | 2.00 | -0.58 | 0.35 | -0.34 |
| 2014 | -0.36 | -0.01 | -2.28 | -0.01 | -2.28 | 0.14 | -0.25 |
| 2015 | 0.09 | 2.39 | 0.80 | 2.39 | 0.80 | 0.85 | 0.29 |
| 2016 | 0.29 | 0.49 | -0.84 | 0.49 | -0.84 | -0.25 | -0.83 |
| 2017 | -0.02 | 0.59 | -1.29 | 0.59 | -1.29 | 1.02 | 0.55 |
| 2018 | -0.09 | -1.88 | -3.89 | -1.88 | -3.89 | -0.08 | -0.62 |
| 2019 | -0.05 | 0.88 | -0.56 | 0.88 | -0.56 | -0.34 | -0.79 |
| 2020 | 0.89 | 1.80 | 0.65 | 1.80 | 0.65 | 1.04 | 0.76 |
| 2021 | 0.25 | 1.79 | 0.76 | 1.79 | 0.76 | 0.08 | -0.27 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.93

- Top 1% of name-days: 69% of the gross P&L (18% of the absolute contributions); top 10 names: 26%.
- Returns clipped at ±30%: gross Sharpe 0.91 (return a year 7.70% against 8.36%).
- Against the market: long side 0.90% a year (Sharpe 0.14), short side 7.44% (Sharpe 1.11; positive = its names lagged the market); long share 11%. Raw: long 5.39%, short 2.97%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 40% | 3.34% | 0.59 | 0.26 |
| mid | 53% | 4.44% | 0.83 | 0.24 |
| high | 7% | 0.59% | 0.14 | 0.21 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | 0.523% | 6.3% | 15 |
| IPOC@2020-06-12 | CLOV | 0.373% | 4.5% | 3 |
| OVAS@2013-04-30 | OVAS | 0.353% | 4.2% | 16 |
| I@2013-04-18 | I | 0.329% | 3.9% | 8 |
| ITCI@2014-01-31 | ITCI | 0.328% | 3.9% | 37 |
| CWEI@2004-01-02 | CWEI | -0.299% | -3.6% | 59 |
| REGI@2012-01-19 | REGI | 0.272% | 3.3% | 69 |
| DCPH@2017-09-28 | DCPH | -0.269% | -3.2% | 26 |
| AERI@2013-10-25 | AERI | 0.261% | 3.1% | 45 |
| QEPw@2010-06-16 | QEP | 0.261% | 3.1% | 70 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-06-08 | IPOC@2020-06-12 | CLOV | 0.05610 | 85.8% | 4.8145% | 5.8% |  |
| 2021-01-27 | GME@2004-01-02 | GME | 0.03097 | 134.8% | 4.1765% | 5.0% |  |
| 2019-12-17 | REGI@2012-01-19 | REGI | 0.11316 | 26.9% | 3.0467% | 3.6% |  |
| 2019-08-13 | DCPH@2017-09-28 | DCPH | -0.03674 | 79.9% | -2.9376% | -3.5% |  |
| 2019-07-23 | LCI@2004-01-02 | LCI | 0.14062 | -19.5% | -2.7389% | -3.3% |  |
| 2015-08-18 | OMER@2009-10-08 | OMER | 0.03255 | 72.0% | 2.3448% | 2.8% |  |
| 2015-09-09 | THRX@2004-10-05 | THRX | -0.11055 | -21.1% | 2.3286% | 2.8% |  |
| 2015-09-17 | ITCI@2014-01-31 | ITCI | 0.11157 | 20.1% | 2.2478% | 2.7% |  |
| 2020-08-11 | OMER@2009-10-08 | OMER | 0.08701 | -25.5% | -2.2160% | -2.7% |  |
| 2015-03-30 | OVAS@2013-04-30 | OVAS | -0.17832 | -12.2% | 2.1701% | 2.6% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.14 | 0.17 | 0.04 |

## Trials

Trials in this window, every evaluation counted: **38,852**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
