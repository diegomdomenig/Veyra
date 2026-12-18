# r2_ps56_rev_gate_ac_lag__1530_bot

__1530 within the less liquid half.

Family PS, catalogue idea PS56; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **1.63** |
| Sharpe, gross, unsmoothed | 1.63 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 1.76 / 1.76 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 1.66 / 1.66 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 10% / 12% / 13% |
| rank IC (1 session ahead), mean | 0.0032 |
| IC information ratio, annualised | 2.19 |
| IC t-stat (Newey-West, 10 lags) | 6.84 |
| years with positive IC | 100% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0049 / 7.27 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 5.59 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.24 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.99 |
| Sharpe, net of 5 bps/side, best-gross half-life | -7.91 |
| Sharpe, net, traded one session later | -1.17 |
| Sharpe, net of the cost model ($100M) | -4.63 |
| annual return, net of 5 bps | -1.98% |
| daily turnover | 17.5% |
| cost-model cost a year | 9.53% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.54% / -0.07% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.97.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.63 | 1.62 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 1.63 | 1.62 |
| residual Sharpe after momentum and reversal | 1.76 | 1.72 |
| Sharpe, gross, returns clipped at ±30% | 1.66 | 1.67 |
| rank IC x 100 | 0.32 | 0.33 |
| IC t-stat | 6.84 | 6.99 |
| P&L t-stat, gross, unsmoothed | 5.59 | 5.62 |
| Sharpe, gross, best-net half-life | 0.24 | 0.26 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.99 | -0.91 |
| best-net half-life | 60 | 60 |
| style R² | 0.01 | 0.03 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 1.63 | **1.76** | 0.00 | -0.07 | 0.02 |
| unsmoothed (h0) | 1.63 | 1.76 | 0.00 | -0.07 | 0.02 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.06 | -0.03 | 0.02 | 0.03 | -0.01 | 0.02 | -0.02 | 0.03 | 0.03 | -0.02 | -0.04 | -0.03 | -0.01 | -0.05 | 0.05 | 0.01 | -0.93 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -7.91 | 1.63 | -13.42% | 15.94% | 126.5% |
| 2 | -4.94 | 0.91 | -8.80% | 10.17% | 80.7% |
| 5 | -3.76 | 0.32 | -6.63% | 6.94% | 55.1% |
| 10 | -2.88 | 0.09 | -5.10% | 5.01% | 39.8% |
| 20 | -2.02 | 0.09 | -3.68% | 3.59% | 28.5% |
| 40 | -1.30 | 0.20 | -2.48% | 2.61% | 20.7% |
| 60 | -0.99 | 0.24 | -1.98% | 2.21% | 17.5% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.32 | 0.00 | -0.06 | -0.04 | -0.03 | -0.09 | 0.09 | -0.05 | -0.01 | -0.09 | -0.05 | -0.09 | 0.03 | -0.02 | -0.08 | -0.02 | -0.05 | 0.03 | -0.01 | -0.04 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.36 | 1.42 | -10.98 | 1.42 | -10.98 | 2.13 | 0.69 |
| 2013 | 0.52 | 2.58 | -11.14 | 2.58 | -11.14 | 0.03 | -1.47 |
| 2014 | 0.17 | 1.73 | -10.09 | 1.73 | -10.09 | 1.36 | 0.43 |
| 2015 | 0.18 | 1.56 | -10.20 | 1.56 | -10.20 | 0.13 | -1.21 |
| 2016 | 0.41 | 2.95 | -8.05 | 2.95 | -8.05 | 1.01 | -0.42 |
| 2017 | 0.24 | 1.15 | -10.74 | 1.15 | -10.74 | -0.99 | -2.39 |
| 2018 | 0.25 | 1.45 | -8.78 | 1.45 | -8.78 | 0.98 | -0.50 |
| 2019 | 0.50 | 3.55 | -6.66 | 3.55 | -6.66 | -0.72 | -1.94 |
| 2020 | 0.48 | 1.09 | -3.98 | 1.09 | -3.98 | 0.04 | -0.91 |
| 2021 | 0.06 | 0.60 | -9.60 | 0.60 | -9.60 | -1.56 | -2.77 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 1.63

- Top 1% of name-days: 10% of the gross P&L (12% of the absolute contributions); top 10 names: 13%.
- Returns clipped at ±30%: gross Sharpe 1.66 (return a year 2.59% against 2.77%).
- Against the market: long side 1.27% a year (Sharpe 0.68), short side 1.50% (Sharpe 0.75; positive = its names lagged the market); long share 46%. Raw: long 9.15%, short -6.39%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 78% | 2.15% | 1.50 | 0.66 |
| mid | 22% | 0.62% | 0.64 | 0.34 |
| high | -0% | -0.00% | -0.32 | 0.00 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| NLNK@2011-11-11 | NLNK | 0.072% | 2.6% | 896 |
| BAS@2005-12-09 | BAS | 0.067% | 2.4% | 1042 |
| MGNX@2013-10-10 | MGNX | 0.065% | 2.3% | 1648 |
| WATT@2014-03-28 | WATT | 0.063% | 2.3% | 595 |
| SWIR@2004-01-02 | SWIR | -0.060% | -2.2% | 1806 |
| ICPT@2012-10-11 | ICPT | 0.052% | 1.9% | 297 |
| NNBR@2004-02-06 | NNBR | 0.050% | 1.8% | 1152 |
| UIS@2004-01-02 | UIS | 0.050% | 1.8% | 2496 |
| SCL@2004-01-02 | SCL | 0.050% | 1.8% | 2517 |
| PVAC@2016-12-28 | PVAC | -0.046% | -1.7% | 439 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2012-10-11 | ICPT | 0.00146 | 281.1% | 0.4092% | 1.5% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | 0.00222 | 168.1% | 0.3733% | 1.4% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00211 | 171.6% | -0.3616% | -1.3% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00111 | 230.9% | 0.2568% | 0.9% |  |
| 2021-11-29 | KRYS@2017-09-20 | KRYS | 0.00191 | 121.7% | 0.2326% | 0.8% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.00178 | 130.4% | 0.2321% | 0.8% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | -0.00141 | 146.0% | -0.2055% | -0.7% |  |
| 2021-07-26 | DNJR@2018-03-20 | BTBT | 0.00179 | 109.7% | 0.1958% | 0.7% |  |
| 2021-10-08 | CCXI@2012-02-08 | CCXI | -0.00193 | 96.0% | -0.1851% | -0.7% |  |
| 2020-12-09 | ITEK@2015-02-18 | RCKT | 0.00221 | 83.4% | 0.1845% | 0.7% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.49 | 0.33 | -3.02 |

## Trials

Trials in this window, every evaluation counted: **67,279**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
