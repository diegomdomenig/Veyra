# r2_ea71_runup_reversal_into_release__lb1_1530_plain_z

EA71: minus the industry-relative move from the close of t-1 to 15:30 of t over its 63-session std, only in the expected window W(w) of the next release (X - w .. X + 10 until a release is known; X: the next fiscal quarter's release date a year earlier + 364 days); W(2), all reporters, no JR weight; z-scored.

Family EA, catalogue idea EA71; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.93** |
| Sharpe, gross, unsmoothed | 0.93 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.94 / 0.94 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.99 / 0.99 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 66% / 29% / 11% |
| rank IC (1 session ahead), mean | 0.0037 |
| IC information ratio, annualised | 2.16 |
| IC t-stat (Newey-West, 10 lags) | 4.56 |
| years with positive IC | 80% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0118 / 3.36 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.96 |
| best-net smoothing half-life (sessions) | 0 |
| Sharpe, gross, best-net half-life | 0.93 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.22 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.22 |
| Sharpe, net, traded one session later | -0.88 |
| Sharpe, net of the cost model ($100M) | -8.05 |
| annual return, net of 5 bps | -1.98% |
| daily turnover | 82.0% |
| cost-model cost a year | 107.43% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 2.56% / 5.92% |
| beta to the equal-weighted market | 0.02 |
| universe coverage | 50% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.30.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.93 | 0.79 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.93 | 0.79 |
| residual Sharpe after momentum and reversal | 0.94 | 0.78 |
| Sharpe, gross, returns clipped at ±30% | 0.99 | 0.86 |
| rank IC x 100 | 0.37 | 0.41 |
| IC t-stat | 4.56 | 4.41 |
| P&L t-stat, gross, unsmoothed | 2.96 | 2.52 |
| Sharpe, gross, best-net half-life | 0.93 | 0.71 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.22 | -0.03 |
| best-net half-life | 0 | 5 |
| style R² | 0.01 | 0.20 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.93 | **0.94** | -0.05 | -0.01 | 0.00 |
| unsmoothed (h0) | 0.93 | 0.94 | -0.05 | -0.01 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.04 | 0.01 | 0.00 | 0.00 | 0.00 | 0.01 | -0.02 | -0.08 | 0.01 | 0.00 | 0.01 | 0.01 | -0.02 | 0.02 | 0.00 | 0.01 | -0.33 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.22 | 0.93 | -1.98% | 10.33% | 82.0% |
| 2 | -0.40 | 0.45 | -2.22% | 4.59% | 36.4% |
| 5 | -0.28 | 0.62 | -0.98% | 2.94% | 23.3% |
| 10 | -0.43 | 0.45 | -1.14% | 2.11% | 16.8% |
| 20 | -0.56 | 0.02 | -1.16% | 0.97% | 7.7% |
| 40 | -0.76 | -0.28 | -1.55% | 0.75% | 5.9% |
| 60 | -0.88 | -0.44 | -1.81% | 0.68% | 5.4% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.37 | 0.11 | -0.05 | 0.06 | -0.21 | -0.05 | -0.07 | -0.16 | 0.03 | -0.01 | 0.07 | 0.03 | 0.09 | 0.09 | -0.01 | -0.04 | 0.05 | -0.06 | 0.01 | -0.07 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=0).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | nan | n/a | n/a | n/a | n/a | n/a | n/a |
| 2013 | 0.35 | 1.66 | 0.62 | 1.66 | 0.62 | 1.66 | 0.62 |
| 2014 | 0.92 | 1.27 | -0.35 | 1.27 | -0.35 | 1.27 | -0.35 |
| 2015 | 0.62 | 0.98 | -0.43 | 0.98 | -0.43 | 0.98 | -0.43 |
| 2016 | 0.37 | 0.55 | -0.59 | 0.55 | -0.59 | 0.55 | -0.59 |
| 2017 | 0.38 | 1.21 | 0.08 | 1.21 | 0.08 | 1.21 | 0.08 |
| 2018 | 0.11 | 0.87 | -0.45 | 0.87 | -0.45 | 0.87 | -0.45 |
| 2019 | -0.04 | -0.18 | -1.16 | -0.18 | -1.16 | -0.18 | -1.16 |
| 2020 | 0.25 | 1.48 | 0.34 | 1.48 | 0.34 | 1.48 | 0.34 |
| 2021 | 0.40 | 1.48 | 0.05 | 1.48 | 0.05 | 1.48 | 0.05 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.93

- Top 1% of name-days: 66% of the gross P&L (29% of the absolute contributions); top 10 names: 11%.
- Returns clipped at ±30%: gross Sharpe 0.99 (return a year 8.75% against 8.48%).
- Against the market: long side 2.56% a year (Sharpe 0.35), short side 5.92% (Sharpe 0.90; positive = its names lagged the market); long share 30%. Raw: long 7.63%, short 0.85%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 42% | 3.56% | 0.55 | 0.17 |
| mid | 26% | 2.21% | 0.42 | 0.16 |
| high | 32% | 2.71% | 0.59 | 0.18 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| METH@2004-01-09 | MEI | 1.131% | 13.3% | 64 |
| GLNG@2004-01-02 | GLNG | 0.658% | 7.8% | 77 |
| LE@2014-04-07 | LE | -0.638% | -7.5% | 36 |
| GCO@2004-01-02 | GCO | 0.531% | 6.3% | 79 |
| DKS@2004-01-02 | DKS | 0.511% | 6.0% | 95 |
| JCP@2004-01-02 | JCP | 0.505% | 6.0% | 54 |
| URBN@2004-01-02 | URBN | -0.469% | -5.5% | 118 |
| SFIX@2017-11-17 | SFIX | -0.440% | -5.2% | 14 |
| VRA@2010-10-21 | VRA | -0.438% | -5.2% | 21 |
| RAD@2004-01-02 | RAD | -0.423% | -5.0% | 6 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2013-12-05 | METH@2004-01-09 | MEI | 0.17330 | 43.1% | 7.4634% | 8.8% |  |
| 2019-09-05 | LE@2014-04-07 | LE | -0.11913 | 35.2% | -4.1886% | -4.9% |  |
| 2015-08-21 | STGS@2004-01-02 | SSI | 0.22453 | -17.8% | -4.0021% | -4.7% |  |
| 2020-12-04 | PD@2019-04-11 | PD | 0.13869 | 26.2% | 3.6344% | 4.3% |  |
| 2019-11-15 | FTCH@2018-09-21 | FTCH | 0.11904 | 29.3% | 3.4854% | 4.1% |  |
| 2016-12-08 | CMTL@2004-01-02 | CMTL | -0.19073 | -17.3% | 3.2910% | 3.9% |  |
| 2014-12-05 | FRAN@2011-07-22 | FRAN | 0.10582 | 30.5% | 3.2315% | 3.8% |  |
| 2017-11-17 | ANF@2004-01-02 | ANF | 0.13078 | 23.9% | 3.1262% | 3.7% |  |
| 2020-06-25 | RAD@2004-01-02 | RAD | -0.10905 | 26.6% | -2.8977% | -3.4% |  |
| 2019-03-13 | VRA@2010-10-21 | VRA | -0.11818 | 21.8% | -2.5792% | -3.0% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.33 | 0.34 | 0.47 |

## Trials

Trials in this window, every evaluation counted: **69,974**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
