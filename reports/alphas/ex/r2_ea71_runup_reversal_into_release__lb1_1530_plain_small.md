# r2_ea71_runup_reversal_into_release__lb1_1530_plain_small

EA71: minus the industry-relative move from the close of t-1 to 15:30 of t over its 63-session std, only in the expected window W(w) of the next release (X - w .. X + 10 until a release is known; X: the next fiscal quarter's release date a year earlier + 364 days); W(2), all reporters, no JR weight, less liquid half (63-session dollar volume rank through t-1); ranked.

Family EA, catalogue idea EA71; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.51** |
| Sharpe, gross, unsmoothed | 0.51 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.51 / 0.51 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.57 / 0.57 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -4% / 24% / 53% |
| rank IC (1 session ahead), mean | 0.0024 |
| IC information ratio, annualised | 1.50 |
| IC t-stat (Newey-West, 10 lags) | 2.99 |
| years with positive IC | 80% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0058 / 1.09 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.50 |
| best-net smoothing half-life (sessions) | 2 |
| Sharpe, gross, best-net half-life | 0.24 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.32 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.36 |
| Sharpe, net, traded one session later | -1.04 |
| Sharpe, net of the cost model ($100M) | -5.13 |
| annual return, net of 5 bps | -2.40% |
| daily turnover | 32.1% |
| cost-model cost a year | 46.51% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.82% / -0.02% |
| beta to the equal-weighted market | 0.05 |
| universe coverage | 49% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.41.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.51 | 0.71 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.51 | 0.71 |
| residual Sharpe after momentum and reversal | 0.51 | 0.72 |
| Sharpe, gross, returns clipped at ±30% | 0.57 | 0.74 |
| rank IC x 100 | 0.24 | 0.27 |
| IC t-stat | 2.99 | 3.26 |
| P&L t-stat, gross, unsmoothed | 1.50 | 2.14 |
| Sharpe, gross, best-net half-life | 0.24 | 0.71 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.32 | 0.02 |
| best-net half-life | 2 | 0 |
| style R² | 0.06 | 0.01 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.51 | **0.51** | -0.06 | 0.04 | 0.00 |
| unsmoothed (h0) | 0.51 | 0.51 | -0.06 | 0.04 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.13 | 0.08 | 0.04 | -0.08 | 0.04 | 0.05 | -0.01 | -0.23 | 0.04 | -0.05 | 0.03 | 0.03 | -0.01 | 0.03 | 0.01 | 0.06 | -0.65 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.36 | 0.51 | -3.19% | 7.64% | 60.7% |
| 2 | -0.32 | 0.24 | -2.40% | 4.05% | 32.1% |
| 5 | -0.55 | 0.15 | -2.32% | 2.76% | 21.9% |
| 10 | -0.60 | 0.12 | -1.87% | 2.03% | 16.1% |
| 20 | -0.58 | -0.07 | -1.39% | 0.99% | 7.9% |
| 40 | -0.71 | -0.28 | -1.65% | 0.78% | 6.2% |
| 60 | -0.79 | -0.39 | -1.83% | 0.70% | 5.6% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.24 | 0.10 | 0.06 | 0.01 | -0.06 | -0.07 | 0.06 | -0.05 | -0.05 | -0.02 | -0.08 | -0.04 | 0.03 | 0.07 | -0.01 | 0.03 | 0.01 | 0.02 | -0.07 | 0.01 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=2).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | nan | n/a | n/a | n/a | n/a | n/a | n/a |
| 2013 | 0.18 | 1.25 | 0.61 | 1.25 | 0.61 | 2.59 | 2.00 |
| 2014 | 0.39 | -0.12 | -1.13 | -0.12 | -1.13 | -0.46 | -1.14 |
| 2015 | 0.03 | 1.03 | -0.06 | 1.03 | -0.06 | 0.27 | -0.45 |
| 2016 | 0.28 | 0.91 | 0.07 | 0.91 | 0.07 | 0.05 | -0.61 |
| 2017 | 0.31 | 0.07 | -0.99 | 0.07 | -0.99 | -0.47 | -1.30 |
| 2018 | 0.13 | 0.20 | -0.63 | 0.20 | -0.63 | 0.07 | -0.53 |
| 2019 | -0.24 | -0.23 | -1.12 | -0.23 | -1.12 | -0.77 | -1.26 |
| 2020 | 0.47 | 0.76 | -0.11 | 0.76 | -0.11 | 0.37 | -0.08 |
| 2021 | 0.55 | 1.05 | -0.08 | 1.05 | -0.08 | 1.10 | 0.55 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.51

- Top 1% of name-days: -4% of the gross P&L (24% of the absolute contributions); top 10 names: 53%.
- Returns clipped at ±30%: gross Sharpe 0.57 (return a year 4.87% against 4.55%).
- Against the market: long side 1.30% a year (Sharpe 0.19), short side 3.25% (Sharpe 0.49; positive = its names lagged the market); long share 29%. Raw: long 4.64%, short -0.09%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 64% | 2.90% | 0.38 | 0.26 |
| mid | 36% | 1.65% | 0.36 | 0.12 |
| high | 0% | 0.00% | n/a | 0.00 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| METH@2004-01-09 | MEI | 0.955% | 21.0% | 42 |
| KRNT@2015-04-02 | KRNT | -0.608% | -13.4% | 42 |
| GLNG@2004-01-02 | GLNG | 0.533% | 11.7% | 28 |
| PLCE@2004-01-02 | PLCE | 0.532% | 11.7% | 20 |
| HOME@2016-08-04 | HOME | 0.497% | 10.9% | 3 |
| ZUMZ@2005-05-06 | ZUMZ | 0.485% | 10.7% | 44 |
| HOLI@2008-08-01 | HOLI | -0.484% | -10.6% | 101 |
| NVEE@2013-09-30 | NVEE | 0.479% | 10.5% | 58 |
| STGS@2004-01-02 | SSI | 0.463% | 10.2% | 12 |
| EGBN@2004-01-02 | EGBN | -0.458% | -10.1% | 87 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2013-12-05 | METH@2004-01-09 | MEI | 0.17078 | 43.1% | 7.3546% | 16.2% |  |
| 2019-12-05 | HOME@2016-08-04 | HOME | -0.12973 | -35.9% | 4.6581% | 10.2% |  |
| 2019-03-13 | VRA@2010-10-21 | VRA | -0.19687 | 21.8% | -4.2967% | -9.5% |  |
| 2020-09-03 | ZUO@2018-04-12 | ZUO | -0.13537 | -30.6% | 4.1440% | 9.1% |  |
| 2018-09-06 | CLDR@2017-04-28 | CLDR | 0.16832 | 24.4% | 4.1115% | 9.0% |  |
| 2019-03-08 | NVEE@2013-09-30 | NVEE | -0.12670 | -32.3% | 4.0895% | 9.0% |  |
| 2015-11-19 | STGS@2004-01-02 | SSI | -0.12157 | -30.8% | 3.7385% | 8.2% |  |
| 2014-12-05 | FRAN@2011-07-22 | FRAN | 0.11732 | 30.5% | 3.5825% | 7.9% |  |
| 2020-05-18 | GLNG@2004-01-02 | GLNG | 0.13306 | 26.1% | 3.4668% | 7.6% |  |
| 2020-05-18 | KRNT@2015-04-02 | KRNT | -0.19925 | 16.9% | -3.3591% | -7.4% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.34 | 0.18 | nan |

## Trials

Trials in this window, every evaluation counted: **70,128**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
