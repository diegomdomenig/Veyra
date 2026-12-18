# r2_ea71_runup_reversal_into_release__lb1_1530_all

EA71: minus the industry-relative move from the close of t-1 to 15:30 of t over its 63-session std, only in the expected window W(w) of the next release (X - w .. X + 10 until a release is known; X: the next fiscal quarter's release date a year earlier + 364 days); W(2), all reporters, JR weight; ranked.

Family EA, catalogue idea EA71; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.81** |
| Sharpe, gross, unsmoothed | 0.81 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.82 / 0.82 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.88 / 0.88 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 54% / 27% / 35% |
| rank IC (1 session ahead), mean | 0.0035 |
| IC information ratio, annualised | 1.98 |
| IC t-stat (Newey-West, 10 lags) | 4.52 |
| years with positive IC | 90% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0108 / 3.23 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.56 |
| best-net smoothing half-life (sessions) | 5 |
| Sharpe, gross, best-net half-life | 0.64 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.30 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.42 |
| Sharpe, net, traded one session later | -0.92 |
| Sharpe, net of the cost model ($100M) | -3.33 |
| annual return, net of 5 bps | -1.02% |
| daily turnover | 23.8% |
| cost-model cost a year | 14.62% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.75% / 0.41% |
| beta to the equal-weighted market | 0.03 |
| universe coverage | 50% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.88.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.81 | 0.72 |
| best-gross half-life | 0 | 5 |
| Sharpe, gross, unsmoothed | 0.81 | 0.59 |
| residual Sharpe after momentum and reversal | 0.82 | 0.52 |
| Sharpe, gross, returns clipped at ±30% | 0.88 | 0.79 |
| rank IC x 100 | 0.35 | 0.38 |
| IC t-stat | 4.52 | 4.02 |
| P&L t-stat, gross, unsmoothed | 2.56 | 1.86 |
| Sharpe, gross, best-net half-life | 0.64 | 0.72 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.30 | -0.07 |
| best-net half-life | 5 | 5 |
| style R² | 0.12 | 0.18 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.81 | **0.82** | -0.07 | -0.00 | 0.00 |
| unsmoothed (h0) | 0.81 | 0.82 | -0.07 | -0.00 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.19 | 0.14 | 0.03 | -0.06 | 0.03 | 0.08 | -0.07 | -0.29 | 0.02 | -0.15 | 0.05 | 0.07 | 0.00 | 0.07 | -0.00 | 0.12 | -0.68 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.42 | 0.81 | -3.50% | 10.06% | 79.8% |
| 2 | -0.50 | 0.40 | -2.67% | 4.66% | 37.0% |
| 5 | -0.30 | 0.64 | -1.02% | 3.00% | 23.8% |
| 10 | -0.45 | 0.45 | -1.19% | 2.16% | 17.1% |
| 20 | -0.48 | 0.12 | -0.98% | 1.00% | 8.0% |
| 40 | -0.63 | -0.14 | -1.29% | 0.78% | 6.2% |
| 60 | -0.73 | -0.29 | -1.51% | 0.70% | 5.5% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.35 | 0.11 | -0.03 | 0.05 | -0.21 | -0.09 | -0.01 | -0.06 | 0.01 | -0.01 | 0.04 | -0.03 | 0.05 | 0.08 | -0.00 | -0.03 | 0.01 | -0.04 | 0.03 | -0.08 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=5).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | nan | n/a | n/a | n/a | n/a | n/a | n/a |
| 2013 | 0.35 | 0.95 | -0.27 | 0.95 | -0.27 | 1.10 | 0.23 |
| 2014 | 0.77 | 0.90 | -1.00 | 0.90 | -1.00 | 1.21 | -0.05 |
| 2015 | 0.54 | 1.00 | -0.49 | 1.00 | -0.49 | 0.84 | -0.27 |
| 2016 | 0.24 | 0.80 | -0.48 | 0.80 | -0.48 | 0.97 | -0.07 |
| 2017 | 0.19 | 1.09 | -0.13 | 1.09 | -0.13 | 0.67 | -0.80 |
| 2018 | 0.27 | 0.86 | -0.50 | 0.86 | -0.50 | -0.41 | -1.68 |
| 2019 | 0.12 | 0.15 | -0.83 | 0.15 | -0.83 | 0.14 | -0.83 |
| 2020 | 0.26 | 0.91 | -0.33 | 0.91 | -0.33 | 0.96 | 0.26 |
| 2021 | 0.39 | 1.39 | -0.03 | 1.39 | -0.03 | 0.53 | -0.50 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.81

- Top 1% of name-days: 54% of the gross P&L (27% of the absolute contributions); top 10 names: 35%.
- Returns clipped at ±30%: gross Sharpe 0.88 (return a year 7.11% against 6.69%).
- Against the market: long side 2.27% a year (Sharpe 0.34), short side 4.41% (Sharpe 0.73; positive = its names lagged the market); long share 34%. Raw: long 7.34%, short -0.65%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 41% | 2.74% | 0.48 | 0.17 |
| mid | 22% | 1.48% | 0.31 | 0.16 |
| high | 37% | 2.47% | 0.54 | 0.17 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| METH@2004-01-09 | MEI | 0.915% | 13.7% | 64 |
| GLNG@2004-01-02 | GLNG | 0.523% | 7.8% | 77 |
| GCO@2004-01-02 | GCO | 0.511% | 7.6% | 79 |
| DKS@2004-01-02 | DKS | 0.480% | 7.2% | 95 |
| GIII@2004-01-02 | GIII | -0.471% | -7.0% | 41 |
| GWRE@2012-01-25 | GWRE | 0.428% | 6.4% | 96 |
| SFIX@2017-11-17 | SFIX | -0.416% | -6.2% | 14 |
| URBN@2004-01-02 | URBN | -0.401% | -6.0% | 118 |
| SIG@2004-11-16 | SIG | 0.384% | 5.7% | 94 |
| VEEV@2013-10-16 | VEEV | 0.361% | 5.4% | 90 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2013-12-05 | METH@2004-01-09 | MEI | 0.11340 | 43.1% | 4.8836% | 7.3% |  |
| 2020-12-04 | PD@2019-04-11 | PD | 0.11238 | 26.2% | 2.9448% | 4.4% |  |
| 2016-12-08 | CMTL@2004-01-02 | CMTL | -0.14949 | -17.3% | 2.5794% | 3.9% |  |
| 2014-12-05 | FRAN@2011-07-22 | FRAN | 0.08353 | 30.5% | 2.5507% | 3.8% |  |
| 2019-05-31 | ZUO@2018-04-12 | ZUO | 0.08450 | -29.7% | -2.5096% | -3.8% |  |
| 2020-06-25 | RAD@2004-01-02 | RAD | -0.09375 | 26.6% | -2.4913% | -3.7% |  |
| 2015-11-13 | FOSL@2004-01-02 | FOSL | 0.06618 | -36.5% | -2.4158% | -3.6% |  |
| 2017-11-17 | ANF@2004-01-02 | ANF | 0.09933 | 23.9% | 2.3744% | 3.6% |  |
| 2019-11-15 | FTCH@2018-09-21 | FTCH | 0.08083 | 29.3% | 2.3666% | 3.5% |  |
| 2020-03-12 | ZAGG@2009-11-10 | ZAGG | 0.04292 | -54.4% | -2.3353% | -3.5% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.29 | 0.39 | 0.37 |

## Trials

Trials in this window, every evaluation counted: **69,344**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
