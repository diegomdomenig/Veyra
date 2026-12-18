# r2_ps56_rev_gate_ac_lag__1530_w252

__1530 with a 252-session window for rho_1.

Family PS, catalogue idea PS56; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **1.11** |
| Sharpe, gross, unsmoothed | 1.11 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 1.25 / 1.25 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 1.19 / 1.19 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 12% / 12% / 23% |
| rank IC (1 session ahead), mean | 0.0028 |
| IC information ratio, annualised | 1.91 |
| IC t-stat (Newey-West, 10 lags) | 6.30 |
| years with positive IC | 100% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0028 / 6.30 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 4.34 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.35 |
| Sharpe, net of 5 bps/side, best-net half-life | -1.31 |
| Sharpe, net of 5 bps/side, best-gross half-life | -12.13 |
| Sharpe, net, traded one session later | -1.63 |
| Sharpe, net of the cost model ($100M) | -4.17 |
| annual return, net of 5 bps | -2.00% |
| daily turnover | 18.1% |
| cost-model cost a year | 6.82% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.48% / 0.05% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 98% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.97.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.11 | 1.09 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 1.11 | 1.09 |
| residual Sharpe after momentum and reversal | 1.25 | 1.18 |
| Sharpe, gross, returns clipped at ±30% | 1.19 | 1.18 |
| rank IC x 100 | 0.28 | 0.31 |
| IC t-stat | 6.30 | 6.54 |
| P&L t-stat, gross, unsmoothed | 4.34 | 4.57 |
| Sharpe, gross, best-net half-life | 0.35 | 0.32 |
| Sharpe, net of 5 bps/side, best-net half-life | -1.31 | -1.25 |
| best-net half-life | 60 | 60 |
| style R² | 0.02 | 0.03 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 1.11 | **1.25** | 0.00 | -0.05 | 0.02 |
| unsmoothed (h0) | 1.11 | 1.25 | 0.00 | -0.05 | 0.02 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.10 | -0.06 | -0.08 | 0.04 | 0.00 | -0.04 | 0.04 | 0.08 | -0.01 | 0.08 | -0.02 | -0.02 | 0.00 | -0.01 | 0.00 | 0.02 | -1.24 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -12.13 | 1.11 | -14.66% | 15.75% | 125.0% |
| 2 | -7.66 | 0.31 | -10.11% | 10.27% | 81.5% |
| 5 | -5.89 | -0.08 | -7.43% | 7.07% | 56.1% |
| 10 | -4.35 | -0.10 | -5.52% | 5.15% | 40.9% |
| 20 | -2.86 | 0.11 | -3.82% | 3.71% | 29.5% |
| 40 | -1.73 | 0.32 | -2.49% | 2.70% | 21.4% |
| 60 | -1.31 | 0.35 | -2.00% | 2.28% | 18.1% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.28 | -0.05 | -0.04 | -0.06 | -0.09 | -0.09 | 0.01 | 0.01 | 0.06 | -0.01 | 0.01 | -0.05 | 0.03 | -0.05 | -0.04 | 0.05 | -0.02 | 0.03 | -0.02 | 0.02 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.40 | 1.53 | -17.16 | 1.53 | -17.16 | 2.01 | 0.28 |
| 2013 | 0.50 | 2.44 | -15.99 | 2.44 | -15.99 | 0.00 | -2.25 |
| 2014 | 0.12 | 1.24 | -17.28 | 1.24 | -17.28 | 0.19 | -1.34 |
| 2015 | 0.48 | 2.73 | -12.99 | 2.73 | -12.99 | 0.44 | -1.52 |
| 2016 | 0.28 | 1.02 | -14.40 | 1.02 | -14.40 | -0.46 | -2.25 |
| 2017 | 0.14 | -0.01 | -18.17 | -0.01 | -18.17 | 0.66 | -1.50 |
| 2018 | 0.30 | 1.77 | -15.17 | 1.77 | -15.17 | 2.73 | 0.54 |
| 2019 | 0.23 | 1.08 | -14.85 | 1.08 | -14.85 | -0.31 | -1.83 |
| 2020 | 0.21 | 0.67 | -5.75 | 0.67 | -5.75 | -0.64 | -1.84 |
| 2021 | 0.15 | 0.59 | -13.00 | 0.59 | -13.00 | 0.14 | -1.25 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 1.11

- Top 1% of name-days: 12% of the gross P&L (12% of the absolute contributions); top 10 names: 23%.
- Returns clipped at ±30%: gross Sharpe 1.19 (return a year 1.31% against 1.34%).
- Against the market: long side 0.44% a year (Sharpe 0.64), short side 0.90% (Sharpe 1.26; positive = its names lagged the market); long share 33%. Raw: long 8.33%, short -6.98%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 75% | 1.01% | 1.40 | 0.33 |
| mid | 31% | 0.42% | 0.60 | 0.33 |
| high | -7% | -0.09% | -0.15 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| PENN@2004-01-02 | PENN | 0.036% | 2.7% | 2517 |
| ESPR@2013-06-26 | ESPR | 0.035% | 2.6% | 1762 |
| BAS@2005-12-09 | BAS | 0.032% | 2.4% | 1383 |
| NLNK@2011-11-11 | NLNK | 0.032% | 2.4% | 1049 |
| MGNX@2013-10-10 | MGNX | 0.032% | 2.4% | 1742 |
| OMER@2009-10-08 | OMER | 0.032% | 2.4% | 1742 |
| TK@2004-01-02 | TK | 0.029% | 2.2% | 1742 |
| MBI@2004-01-02 | MBI | 0.029% | 2.1% | 2517 |
| OVAS@2013-04-30 | OVAS | 0.028% | 2.1% | 463 |
| AVII@2004-01-02 | SRPT | 0.028% | 2.1% | 2327 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2017-12-27 | WATT@2014-03-28 | WATT | 0.00100 | 168.1% | 0.1674% | 1.2% |  |
| 2014-01-09 | ICPT@2012-10-11 | ICPT | 0.00058 | 281.1% | 0.1637% | 1.2% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00089 | 171.6% | -0.1519% | -1.1% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00064 | 230.9% | 0.1481% | 1.1% |  |
| 2021-01-27 | GME@2004-01-02 | GME | 0.00102 | 134.8% | 0.1374% | 1.0% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00067 | 199.7% | 0.1331% | 1.0% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | -0.00081 | 146.0% | -0.1179% | -0.9% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | 0.00076 | 151.2% | 0.1153% | 0.9% |  |
| 2021-07-26 | DNJR@2018-03-20 | BTBT | -0.00098 | 109.7% | -0.1073% | -0.8% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.00081 | 130.4% | 0.1052% | 0.8% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.51 | 0.30 | -0.01 |

## Trials

Trials in this window, every evaluation counted: **66,999**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
