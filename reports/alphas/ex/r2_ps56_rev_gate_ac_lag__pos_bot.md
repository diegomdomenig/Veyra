# r2_ps56_rev_gate_ac_lag__pos_bot

The follow side (rho > 0) within the less liquid half.

Family PS, catalogue idea PS56; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **-0.25** |
| Sharpe, gross, unsmoothed | -0.25 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.25 / 0.25 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | -0.28 / -0.28 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 128% / 14% / -2% |
| rank IC (1 session ahead), mean | 0.0022 |
| IC information ratio, annualised | 1.08 |
| IC t-stat (Newey-West, 10 lags) | 3.22 |
| years with positive IC | 90% |
| share of names scored exactly 0 (sparse above 50%) | 57% |
| event IC (scored names only), mean / t-stat | 0.0015 / 1.06 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.77 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | -0.30 |
| Sharpe, net of 5 bps/side, best-net half-life | -1.06 |
| Sharpe, net of 5 bps/side, best-gross half-life | -6.21 |
| Sharpe, net, traded one session later | -1.14 |
| Sharpe, net of the cost model ($100M) | -3.49 |
| annual return, net of 5 bps | -3.35% |
| daily turnover | 17.0% |
| cost-model cost a year | 9.94% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.00% / -0.96% |
| beta to the equal-weighted market | -0.04 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.94.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | -0.25 | -0.08 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | -0.25 | -0.08 |
| residual Sharpe after momentum and reversal | 0.25 | 0.35 |
| Sharpe, gross, returns clipped at ±30% | -0.28 | -0.10 |
| rank IC x 100 | 0.22 | 0.22 |
| IC t-stat | 3.22 | 2.70 |
| P&L t-stat, gross, unsmoothed | -0.77 | -0.28 |
| Sharpe, gross, best-net half-life | -0.30 | -0.33 |
| Sharpe, net of 5 bps/side, best-net half-life | -1.06 | -0.91 |
| best-net half-life | 60 | 60 |
| style R² | 0.45 | 0.57 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | -0.25 | **0.25** | -0.02 | -0.39 | 0.33 |
| unsmoothed (h0) | -0.25 | 0.25 | -0.02 | -0.39 | 0.33 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.25 | -0.29 | -0.02 | 0.09 | -0.00 | -0.15 | 0.48 | 0.36 | 0.21 | 0.26 | -0.20 | -0.29 | -0.17 | -0.22 | 0.11 | 0.45 | -1.13 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -6.21 | -0.25 | -15.79% | 14.89% | 118.2% |
| 2 | -3.63 | -0.45 | -11.89% | 10.18% | 80.8% |
| 5 | -2.63 | -0.45 | -8.63% | 6.91% | 54.8% |
| 10 | -2.12 | -0.49 | -6.76% | 4.95% | 39.3% |
| 20 | -1.69 | -0.48 | -5.26% | 3.51% | 27.9% |
| 40 | -1.28 | -0.39 | -4.00% | 2.53% | 20.1% |
| 60 | -1.06 | -0.30 | -3.35% | 2.14% | 17.0% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.22 | 0.08 | 0.05 | 0.09 | 0.08 | 0.01 | 0.09 | 0.04 | 0.14 | 0.10 | -0.09 | 0.08 | -0.08 | 0.04 | -0.06 | 0.00 | -0.11 | 0.02 | -0.01 | 0.09 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.14 | -1.58 | -10.36 | -1.58 | -10.36 | -0.70 | -1.61 |
| 2013 | 0.27 | 0.59 | -9.35 | 0.59 | -9.35 | -0.25 | -1.64 |
| 2014 | 0.38 | 1.55 | -6.54 | 1.55 | -6.54 | 0.72 | 0.02 |
| 2015 | 0.22 | 0.39 | -7.30 | 0.39 | -7.30 | 1.78 | 1.06 |
| 2016 | 0.21 | 0.23 | -7.65 | 0.23 | -7.65 | -2.05 | -3.09 |
| 2017 | -0.05 | 0.27 | -7.45 | 0.27 | -7.45 | -1.21 | -2.24 |
| 2018 | 0.06 | -2.11 | -10.37 | -2.11 | -10.37 | -0.33 | -1.37 |
| 2019 | 0.56 | 0.69 | -6.46 | 0.69 | -6.46 | -2.05 | -2.98 |
| 2020 | 0.23 | -1.31 | -4.18 | -1.31 | -4.18 | -0.73 | -1.12 |
| 2021 | 0.16 | 0.02 | -5.32 | 0.02 | -5.32 | 0.73 | 0.06 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe -0.25

- Top 1% of name-days: 128% of the gross P&L (14% of the absolute contributions); top 10 names: -2%.
- Returns clipped at ±30%: gross Sharpe -0.28 (return a year -0.65% against -0.64%).
- Against the market: long side -0.23% a year (Sharpe -0.11), short side -0.41% (Sharpe -0.18; positive = its names lagged the market); long share 36%. Raw: long 7.65%, short -8.29%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 51% | -0.33% | -0.18 | 0.67 |
| mid | 49% | -0.32% | -0.21 | 0.33 |
| high | -0% | 0.00% | 0.32 | 0.00 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ICPT@2012-10-11 | ICPT | 0.074% | -11.4% | 297 |
| MGNX@2013-10-10 | MGNX | -0.072% | 11.2% | 1648 |
| CWEI@2004-01-02 | CWEI | 0.062% | -9.5% | 1187 |
| UNFI@2004-01-02 | UNFI | -0.054% | 8.3% | 1453 |
| MBI@2004-01-02 | MBI | 0.052% | -8.1% | 1710 |
| ZAGG@2009-11-10 | ZAGG | -0.051% | 7.9% | 1085 |
| DCPH@2017-09-28 | DCPH | -0.049% | 7.6% | 695 |
| GES@2004-01-02 | GES | 0.047% | -7.3% | 1742 |
| PTCT@2013-06-20 | PTCT | 0.047% | -7.2% | 1167 |
| ASPS@2009-08-10 | ASPS | -0.046% | 7.1% | 1886 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2012-10-11 | ICPT | 0.00224 | 281.1% | 0.6298% | -9.8% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00321 | 171.6% | -0.5509% | 8.6% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00246 | 193.5% | -0.4765% | 7.4% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | -0.00227 | 146.0% | -0.3312% | 5.1% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | 0.00179 | 172.2% | 0.3075% | -4.8% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | 0.00238 | 119.6% | 0.2841% | -4.4% |  |
| 2020-12-14 | ARVN@2018-09-27 | ARVN | 0.00292 | 95.1% | 0.2774% | -4.3% |  |
| 2021-01-26 | VIR@2019-10-11 | VIR | -0.00334 | 74.3% | -0.2485% | 3.9% |  |
| 2016-01-29 | GGC@2004-01-02 | AXLL | 0.00295 | 83.0% | 0.2449% | -3.8% |  |
| 2019-12-03 | BOLD@2016-07-20 | BOLD | 0.00214 | 106.0% | 0.2266% | -3.5% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.18 | 0.14 | 1.10 |

## Trials

Trials in this window, every evaluation counted: **66,439**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
