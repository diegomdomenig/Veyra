# r2_ps31_ats_signed_move__1530_ctrl_bot

Control: plain reversal at 15:30 (as __1530_ctrl), less liquid half.

Family PS, catalogue idea PS31; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.97** |
| Sharpe, gross, unsmoothed | 0.97 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.63 / 0.63 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 1.06 / 1.06 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 11% / 12% / -1% |
| rank IC (1 session ahead), mean | 0.0039 |
| IC information ratio, annualised | 1.33 |
| IC t-stat (Newey-West, 10 lags) | 3.17 |
| years with positive IC | 100% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0054 / 2.89 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.58 |
| best-net smoothing half-life (sessions) | 20 |
| Sharpe, gross, best-net half-life | 0.62 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.05 |
| Sharpe, net of 5 bps/side, best-gross half-life | -2.37 |
| Sharpe, net, traded one session later | -0.25 |
| Sharpe, net of the cost model ($100M) | -1.81 |
| annual return, net of 5 bps | -0.19% |
| daily turnover | 18.5% |
| cost-model cost a year | 9.00% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.56% / 0.84% |
| beta to the equal-weighted market | 0.07 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.93.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.97 | 0.71 |
| best-gross half-life | 0 | 2 |
| Sharpe, gross, unsmoothed | 0.97 | 0.58 |
| residual Sharpe after momentum and reversal | 0.63 | 0.29 |
| Sharpe, gross, returns clipped at ±30% | 1.06 | 0.77 |
| rank IC x 100 | 0.39 | 0.39 |
| IC t-stat | 3.17 | 2.98 |
| P&L t-stat, gross, unsmoothed | 2.58 | 1.79 |
| Sharpe, gross, best-net half-life | 0.62 | 0.48 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.05 | -0.02 |
| best-net half-life | 20 | 20 |
| style R² | 0.65 | 0.67 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.97 | **0.63** | 0.02 | 0.53 | 0.30 |
| unsmoothed (h0) | 0.97 | 0.63 | 0.02 | 0.53 | 0.30 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.36 | 0.37 | 0.07 | -0.11 | 0.06 | 0.24 | -0.34 | -0.65 | -0.06 | -0.31 | 0.15 | 0.28 | 0.14 | 0.18 | -0.02 | 0.65 | -1.18 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -2.37 | 0.97 | -8.65% | 11.94% | 94.8% |
| 2 | -0.73 | 0.95 | -2.95% | 6.58% | 52.2% |
| 5 | -0.31 | 0.86 | -1.25% | 4.48% | 35.6% |
| 10 | -0.10 | 0.80 | -0.39% | 3.25% | 25.8% |
| 20 | -0.05 | 0.62 | -0.19% | 2.33% | 18.5% |
| 40 | -0.15 | 0.36 | -0.55% | 1.66% | 13.2% |
| 60 | -0.23 | 0.20 | -0.88% | 1.38% | 10.9% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.39 | -0.03 | -0.08 | -0.10 | -0.28 | -0.26 | -0.10 | -0.10 | -0.16 | -0.23 | -0.05 | 0.11 | 0.15 | 0.05 | -0.09 | -0.07 | -0.02 | -0.03 | 0.01 | -0.05 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=20).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.17 | 1.04 | -4.92 | 1.04 | -4.92 | 1.71 | 0.64 |
| 2013 | 0.21 | 0.58 | -5.93 | 0.58 | -5.93 | -0.75 | -2.09 |
| 2014 | 0.08 | -0.48 | -5.49 | -0.48 | -5.49 | -0.38 | -1.24 |
| 2015 | 0.20 | -0.26 | -4.96 | -0.26 | -4.96 | -0.53 | -1.26 |
| 2016 | 0.98 | 3.07 | -1.09 | 3.07 | -1.09 | 1.35 | 0.49 |
| 2017 | 0.69 | 1.50 | -3.80 | 1.50 | -3.80 | 0.46 | -0.53 |
| 2018 | 0.33 | 2.29 | -2.89 | 2.29 | -2.89 | 0.12 | -0.90 |
| 2019 | 0.01 | -0.82 | -5.53 | -0.82 | -5.53 | 0.85 | -0.06 |
| 2020 | 0.99 | 1.86 | 0.37 | 1.86 | 0.37 | 1.52 | 1.21 |
| 2021 | 0.21 | 0.65 | -2.38 | 0.65 | -2.38 | 0.86 | 0.21 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.97

- Top 1% of name-days: 11% of the gross P&L (12% of the absolute contributions); top 10 names: -1%.
- Returns clipped at ±30%: gross Sharpe 1.06 (return a year 3.69% against 3.54%).
- Against the market: long side 1.71% a year (Sharpe 0.66), short side 1.82% (Sharpe 0.75; positive = its names lagged the market); long share 48%. Raw: long 9.60%, short -6.06%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 85% | 2.99% | 1.20 | 0.66 |
| mid | 15% | 0.54% | 0.32 | 0.34 |
| high | -0% | -0.00% | -0.30 | 0.00 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ASPS@2009-08-10 | ASPS | -0.069% | -2.0% | 1813 |
| HNI@2004-01-02 | HNI | 0.064% | 1.8% | 2517 |
| VSTO@2015-02-10 | VSTO | -0.054% | -1.5% | 1377 |
| OMER@2009-10-08 | OMER | -0.051% | -1.4% | 1706 |
| MBI@2004-01-02 | MBI | -0.051% | -1.4% | 1710 |
| HOLI@2008-08-01 | HOLI | 0.047% | 1.3% | 2390 |
| ZAGG@2009-11-10 | ZAGG | 0.046% | 1.3% | 1015 |
| GCO@2004-01-02 | GCO | 0.046% | 1.3% | 2249 |
| ITRI@2004-01-02 | ITRI | 0.045% | 1.3% | 2372 |
| GGC@2004-01-02 | AXLL | -0.044% | -1.3% | 213 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00217 | 230.9% | -0.5017% | -1.4% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | -0.00221 | 130.0% | -0.2874% | -0.8% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00152 | 171.6% | -0.2600% | -0.7% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00178 | 145.0% | 0.2580% | 0.7% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | 0.00113 | 193.5% | 0.2194% | 0.6% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.00165 | 130.4% | 0.2153% | 0.6% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | 0.00180 | 119.6% | 0.2151% | 0.6% |  |
| 2021-12-13 | ARNA@2004-01-02 | ARNA | 0.00265 | 80.4% | 0.2132% | 0.6% |  |
| 2014-12-09 | BLUE@2013-06-19 | BLUE | -0.00294 | 72.4% | -0.2127% | -0.6% |  |
| 2015-08-18 | OMER@2009-10-08 | OMER | -0.00280 | 72.0% | -0.2019% | -0.6% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.66 | 0.22 | -0.27 |

## Trials

Trials in this window, every evaluation counted: **29,780**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
