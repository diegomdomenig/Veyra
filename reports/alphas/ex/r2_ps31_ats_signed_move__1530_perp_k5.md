# r2_ps31_ats_signed_move__1530_perp_k5

__1530_perp with k = 5.

Family PS, catalogue idea PS31; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **1.38** |
| Sharpe, gross, unsmoothed | 1.38 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 1.17 / 1.17 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 1.35 / 1.35 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 33% / 12% / 10% |
| rank IC (1 session ahead), mean | 0.0030 |
| IC information ratio, annualised | 1.86 |
| IC t-stat (Newey-West, 10 lags) | 5.40 |
| years with positive IC | 90% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0030 / 5.40 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 3.95 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.21 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.77 |
| Sharpe, net of 5 bps/side, best-gross half-life | -7.13 |
| Sharpe, net, traded one session later | -0.81 |
| Sharpe, net of the cost model ($100M) | -2.23 |
| annual return, net of 5 bps | -1.24% |
| daily turnover | 10.6% |
| cost-model cost a year | 3.74% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.39% / -0.05% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 97% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.85.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.38 | 1.18 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 1.38 | 1.18 |
| residual Sharpe after momentum and reversal | 1.17 | 1.03 |
| Sharpe, gross, returns clipped at ±30% | 1.35 | 1.15 |
| rank IC x 100 | 0.30 | 0.27 |
| IC t-stat | 5.40 | 4.52 |
| P&L t-stat, gross, unsmoothed | 3.95 | 3.58 |
| Sharpe, gross, best-net half-life | 0.21 | 0.13 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.77 | -0.52 |
| best-net half-life | 60 | 60 |
| style R² | 0.24 | 0.53 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 1.38 | **1.17** | 0.02 | 0.10 | 0.10 |
| unsmoothed (h0) | 1.38 | 1.17 | 0.02 | 0.10 | 0.10 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.12 | 0.16 | 0.25 | 0.02 | -0.08 | 0.29 | 0.04 | -0.32 | 0.16 | -0.06 | -0.09 | 0.01 | -0.08 | -0.04 | 0.19 | 0.24 | -1.33 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -7.13 | 1.38 | -8.65% | 10.08% | 80.0% |
| 2 | -3.46 | 1.01 | -4.45% | 5.50% | 43.6% |
| 5 | -2.20 | 0.82 | -2.96% | 3.82% | 30.3% |
| 10 | -1.50 | 0.71 | -2.08% | 2.83% | 22.4% |
| 20 | -1.08 | 0.51 | -1.58% | 2.08% | 16.5% |
| 40 | -0.86 | 0.30 | -1.34% | 1.55% | 12.3% |
| 60 | -0.77 | 0.21 | -1.24% | 1.33% | 10.6% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.30 | 0.06 | 0.02 | 0.09 | 0.03 | 0.07 | 0.04 | 0.01 | 0.03 | 0.01 | -0.01 | 0.02 | 0.07 | 0.00 | 0.00 | -0.02 | 0.04 | 0.11 | 0.13 | 0.09 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.36 | 1.15 | -10.48 | 1.15 | -10.48 | -0.81 | -2.14 |
| 2013 | 0.41 | 0.90 | -9.67 | 0.90 | -9.67 | 0.22 | -1.22 |
| 2014 | 0.41 | 0.81 | -7.76 | 0.81 | -7.76 | -1.27 | -2.11 |
| 2015 | -0.00 | 0.07 | -8.49 | 0.07 | -8.49 | -0.84 | -1.67 |
| 2016 | 0.02 | 1.38 | -7.30 | 1.38 | -7.30 | 1.13 | -0.10 |
| 2017 | 0.51 | 3.17 | -8.07 | 3.17 | -8.07 | 0.50 | -0.89 |
| 2018 | 0.83 | 5.58 | -4.37 | 5.58 | -4.37 | 0.24 | -1.04 |
| 2019 | 0.05 | -0.37 | -11.20 | -0.37 | -11.20 | 0.51 | -0.84 |
| 2020 | 0.21 | 0.75 | -4.74 | 0.75 | -4.74 | 1.57 | 0.87 |
| 2021 | 0.20 | 1.64 | -5.45 | 1.64 | -5.45 | 0.63 | -0.05 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 1.38

- Top 1% of name-days: 33% of the gross P&L (12% of the absolute contributions); top 10 names: 10%.
- Returns clipped at ±30%: gross Sharpe 1.35 (return a year 1.53% against 1.67%).
- Against the market: long side 0.67% a year (Sharpe 0.83), short side 1.00% (Sharpe 1.43; positive = its names lagged the market); long share 40%. Raw: long 8.56%, short -6.88%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 68% | 1.14% | 1.51 | 0.35 |
| mid | 37% | 0.62% | 0.85 | 0.34 |
| high | -5% | -0.09% | -0.13 | 0.31 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| HIBB@2004-01-02 | HIBB | 0.032% | 1.9% | 2517 |
| UIS@2004-01-02 | UIS | 0.032% | 1.9% | 2517 |
| UNT@2004-01-02 | UNT | -0.031% | -1.9% | 1929 |
| RGNX@2015-09-17 | RGNX | 0.031% | 1.8% | 1010 |
| NAV@2004-01-02 |  | 0.028% | 1.7% | 2390 |
| AVII@2004-01-02 | SRPT | 0.028% | 1.7% | 2289 |
| DK@2006-05-04 | DK | -0.027% | -1.6% | 2517 |
| GHL@2004-05-06 | GHL | 0.026% | 1.6% | 2229 |
| XENT@2014-07-24 | XENT | 0.026% | 1.6% | 1578 |
| INSM@2004-01-02 | INSM | 0.025% | 1.5% | 2016 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00059 | 295.4% | 0.1744% | 1.0% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00096 | 171.6% | -0.1648% | -1.0% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00083 | 193.5% | -0.1603% | -1.0% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | 0.00109 | 146.0% | 0.1597% | 1.0% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | 0.00098 | 151.2% | 0.1475% | 0.9% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.00092 | 130.4% | 0.1200% | 0.7% |  |
| 2021-07-26 | DNJR@2018-03-20 | BTBT | 0.00105 | 109.7% | 0.1150% | 0.7% |  |
| 2021-11-29 | KRYS@2017-09-20 | KRYS | 0.00094 | 121.7% | 0.1149% | 0.7% |  |
| 2020-04-06 | IMMU@2004-01-02 | IMMU | 0.00115 | 99.8% | 0.1148% | 0.7% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00077 | 145.0% | 0.1110% | 0.7% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.61 | 0.25 | 0.04 |

## Trials

Trials in this window, every evaluation counted: **30,396**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
