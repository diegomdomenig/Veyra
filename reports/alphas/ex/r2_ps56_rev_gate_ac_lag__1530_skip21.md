# r2_ps56_rev_gate_ac_lag__1530_skip21

__1530 with rho_1 from pairs ending 21 sessions earlier (the trait).

Family PS, catalogue idea PS56; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.86** |
| Sharpe, gross, unsmoothed | 0.86 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.86 / 0.86 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.83 / 0.83 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 17% / 12% / 28% |
| rank IC (1 session ahead), mean | 0.0017 |
| IC information ratio, annualised | 1.19 |
| IC t-stat (Newey-West, 10 lags) | 3.73 |
| years with positive IC | 100% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0017 / 3.73 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.72 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.31 |
| Sharpe, net of 5 bps/side, best-net half-life | -1.31 |
| Sharpe, net of 5 bps/side, best-gross half-life | -14.84 |
| Sharpe, net, traded one session later | -1.58 |
| Sharpe, net of the cost model ($100M) | -4.11 |
| annual return, net of 5 bps | -2.07% |
| daily turnover | 18.3% |
| cost-model cost a year | 6.89% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.55% / -0.06% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 98% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.96.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.86 | 0.99 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.86 | 0.99 |
| residual Sharpe after momentum and reversal | 0.86 | 0.99 |
| Sharpe, gross, returns clipped at ±30% | 0.83 | 0.97 |
| rank IC x 100 | 0.17 | 0.21 |
| IC t-stat | 3.73 | 4.12 |
| P&L t-stat, gross, unsmoothed | 2.72 | 3.18 |
| Sharpe, gross, best-net half-life | 0.31 | 0.18 |
| Sharpe, net of 5 bps/side, best-net half-life | -1.31 | -1.32 |
| best-net half-life | 60 | 60 |
| style R² | 0.01 | 0.04 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.86 | **0.86** | 0.01 | -0.00 | 0.00 |
| unsmoothed (h0) | 0.86 | 0.86 | 0.01 | -0.00 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.09 | -0.05 | -0.05 | 0.04 | -0.01 | -0.05 | -0.01 | 0.04 | 0.01 | 0.03 | -0.02 | 0.00 | 0.01 | -0.02 | 0.00 | 0.01 | -1.23 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -14.84 | 0.86 | -15.15% | 15.77% | 125.2% |
| 2 | -8.64 | 0.20 | -10.28% | 10.27% | 81.5% |
| 5 | -5.89 | 0.07 | -7.23% | 7.07% | 56.1% |
| 10 | -4.09 | 0.21 | -5.13% | 5.14% | 40.8% |
| 20 | -2.62 | 0.35 | -3.49% | 3.71% | 29.5% |
| 40 | -1.68 | 0.34 | -2.46% | 2.71% | 21.5% |
| 60 | -1.31 | 0.31 | -2.07% | 2.30% | 18.3% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.17 | -0.08 | -0.09 | 0.00 | -0.05 | -0.07 | 0.04 | -0.00 | 0.10 | -0.07 | -0.03 | -0.06 | 0.06 | -0.01 | 0.00 | 0.04 | -0.02 | -0.02 | 0.02 | 0.02 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.38 | 2.15 | -16.22 | 2.15 | -16.22 | 1.94 | 0.09 |
| 2013 | 0.37 | 1.75 | -17.94 | 1.75 | -17.94 | -0.49 | -2.83 |
| 2014 | 0.04 | 1.86 | -16.07 | 1.86 | -16.07 | 1.47 | 0.04 |
| 2015 | 0.21 | 2.26 | -15.94 | 2.26 | -15.94 | 0.03 | -1.99 |
| 2016 | 0.09 | -0.38 | -14.62 | -0.38 | -14.62 | 0.03 | -1.80 |
| 2017 | 0.01 | -0.42 | -18.51 | -0.42 | -18.51 | 1.08 | -1.00 |
| 2018 | 0.22 | 1.08 | -15.18 | 1.08 | -15.18 | 1.22 | -0.79 |
| 2019 | 0.11 | 0.14 | -17.00 | 0.14 | -17.00 | -0.35 | -1.74 |
| 2020 | 0.14 | 0.52 | -10.59 | 0.52 | -10.59 | -0.06 | -1.30 |
| 2021 | 0.15 | 0.61 | -12.77 | 0.61 | -12.77 | -1.00 | -2.27 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.86

- Top 1% of name-days: 17% of the gross P&L (12% of the absolute contributions); top 10 names: 28%.
- Returns clipped at ±30%: gross Sharpe 0.83 (return a year 0.82% against 0.88%).
- Against the market: long side 0.22% a year (Sharpe 0.36), short side 0.66% (Sharpe 1.07; positive = its names lagged the market); long share 25%. Raw: long 8.10%, short -7.23%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 74% | 0.64% | 0.92 | 0.33 |
| mid | 37% | 0.32% | 0.48 | 0.33 |
| high | -11% | -0.09% | -0.16 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| NLNK@2011-11-11 | NLNK | 0.039% | 4.5% | 1049 |
| PETD@2004-01-02 | PDCE | 0.034% | 3.9% | 2517 |
| AVII@2004-01-02 | SRPT | 0.032% | 3.6% | 2327 |
| BAS@2005-12-09 | BAS | 0.031% | 3.6% | 1383 |
| BBG@2004-12-10 | HPR | 0.030% | 3.4% | 1364 |
| SWIR@2004-01-02 | SWIR | -0.029% | -3.3% | 1870 |
| PENN@2004-01-02 | PENN | 0.029% | 3.3% | 2517 |
| MGNX@2013-10-10 | MGNX | 0.027% | 3.1% | 1742 |
| OMER@2009-10-08 | OMER | 0.027% | 3.1% | 1742 |
| PAAS@2004-01-02 | PAAS | 0.026% | 3.0% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2012-10-11 | ICPT | 0.00075 | 281.1% | 0.2107% | 2.4% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00108 | 171.6% | -0.1850% | -2.1% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | 0.00094 | 168.1% | 0.1579% | 1.8% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00073 | 199.7% | 0.1463% | 1.7% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00063 | 230.9% | 0.1451% | 1.7% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.00095 | 130.4% | 0.1241% | 1.4% |  |
| 2016-06-29 | TSRO@2012-06-28 | TSRO | 0.00101 | 108.0% | 0.1088% | 1.2% |  |
| 2020-04-06 | IMMU@2004-01-02 | IMMU | -0.00105 | 99.8% | -0.1047% | -1.2% |  |
| 2021-07-26 | DNJR@2018-03-20 | BTBT | -0.00095 | 109.7% | -0.1044% | -1.2% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | -0.00069 | 146.0% | -0.1011% | -1.2% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.34 | 0.20 | -0.06 |

## Trials

Trials in this window, every evaluation counted: **66,887**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
