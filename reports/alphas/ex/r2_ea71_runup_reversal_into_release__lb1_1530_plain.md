# r2_ea71_runup_reversal_into_release__lb1_1530_plain

EA71: minus the industry-relative move from the close of t-1 to 15:30 of t over its 63-session std, only in the expected window W(w) of the next release (X - w .. X + 10 until a release is known; X: the next fiscal quarter's release date a year earlier + 364 days); W(2), all reporters, no JR weight; ranked.

Family EA, catalogue idea EA71; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.94** |
| Sharpe, gross, unsmoothed | 0.94 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.95 / 0.95 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 1.00 / 1.00 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 61% / 27% / 20% |
| rank IC (1 session ahead), mean | 0.0039 |
| IC information ratio, annualised | 2.22 |
| IC t-stat (Newey-West, 10 lags) | 4.91 |
| years with positive IC | 90% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0123 / 3.58 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 3.01 |
| best-net smoothing half-life (sessions) | 0 |
| Sharpe, gross, best-net half-life | 0.94 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.29 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.29 |
| Sharpe, net, traded one session later | -1.07 |
| Sharpe, net of the cost model ($100M) | -8.16 |
| annual return, net of 5 bps | -2.39% |
| daily turnover | 80.2% |
| cost-model cost a year | 100.91% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 2.66% / 5.18% |
| beta to the equal-weighted market | 0.02 |
| universe coverage | 50% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.29.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.94 | 0.71 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.94 | 0.71 |
| residual Sharpe after momentum and reversal | 0.95 | 0.69 |
| Sharpe, gross, returns clipped at ±30% | 1.00 | 0.78 |
| rank IC x 100 | 0.39 | 0.39 |
| IC t-stat | 4.91 | 4.16 |
| P&L t-stat, gross, unsmoothed | 3.01 | 2.25 |
| Sharpe, gross, best-net half-life | 0.94 | 0.70 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.29 | -0.08 |
| best-net half-life | 0 | 5 |
| style R² | 0.01 | 0.19 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.94 | **0.95** | -0.06 | 0.02 | 0.00 |
| unsmoothed (h0) | 0.94 | 0.95 | -0.06 | 0.02 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.04 | 0.02 | 0.00 | 0.00 | 0.01 | 0.01 | -0.02 | -0.10 | -0.00 | -0.00 | 0.02 | 0.02 | -0.01 | 0.02 | -0.00 | 0.01 | -0.40 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.29 | 0.94 | -2.39% | 10.10% | 80.2% |
| 2 | -0.47 | 0.43 | -2.50% | 4.65% | 36.9% |
| 5 | -0.31 | 0.63 | -1.04% | 2.99% | 23.7% |
| 10 | -0.41 | 0.50 | -1.07% | 2.15% | 17.1% |
| 20 | -0.46 | 0.14 | -0.94% | 1.00% | 7.9% |
| 40 | -0.62 | -0.13 | -1.27% | 0.78% | 6.2% |
| 60 | -0.71 | -0.27 | -1.48% | 0.70% | 5.6% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.39 | 0.13 | -0.04 | 0.07 | -0.20 | -0.07 | -0.01 | -0.11 | -0.01 | 0.01 | 0.08 | -0.02 | 0.05 | 0.08 | 0.02 | -0.02 | 0.00 | -0.05 | 0.06 | -0.08 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=0).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | nan | n/a | n/a | n/a | n/a | n/a | n/a |
| 2013 | 0.45 | 1.38 | 0.25 | 1.38 | 0.25 | 1.38 | 0.25 |
| 2014 | 0.81 | 1.00 | -0.91 | 1.00 | -0.91 | 1.00 | -0.91 |
| 2015 | 0.54 | 0.89 | -0.63 | 0.89 | -0.63 | 0.89 | -0.63 |
| 2016 | 0.39 | 0.90 | -0.36 | 0.90 | -0.36 | 0.90 | -0.36 |
| 2017 | 0.39 | 1.05 | -0.18 | 1.05 | -0.18 | 1.05 | -0.18 |
| 2018 | 0.19 | 0.95 | -0.39 | 0.95 | -0.39 | 0.95 | -0.39 |
| 2019 | 0.07 | 0.42 | -0.59 | 0.42 | -0.59 | 0.42 | -0.59 |
| 2020 | 0.31 | 1.18 | -0.07 | 1.18 | -0.07 | 1.18 | -0.07 |
| 2021 | 0.38 | 1.45 | 0.02 | 1.45 | 0.02 | 1.45 | 0.02 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.94

- Top 1% of name-days: 61% of the gross P&L (27% of the absolute contributions); top 10 names: 20%.
- Returns clipped at ±30%: gross Sharpe 1.00 (return a year 8.13% against 7.84%).
- Against the market: long side 2.66% a year (Sharpe 0.40), short side 5.18% (Sharpe 0.85; positive = its names lagged the market); long share 34%. Raw: long 7.72%, short 0.12%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 45% | 3.55% | 0.61 | 0.16 |
| mid | 22% | 1.69% | 0.36 | 0.16 |
| high | 33% | 2.60% | 0.58 | 0.18 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| METH@2004-01-09 | MEI | 0.941% | 12.0% | 64 |
| GLNG@2004-01-02 | GLNG | 0.602% | 7.7% | 77 |
| DKS@2004-01-02 | DKS | 0.509% | 6.5% | 95 |
| URBN@2004-01-02 | URBN | -0.482% | -6.1% | 118 |
| GCO@2004-01-02 | GCO | 0.467% | 6.0% | 79 |
| GIII@2004-01-02 | GIII | -0.449% | -5.7% | 41 |
| GWRE@2012-01-25 | GWRE | 0.411% | 5.2% | 96 |
| RAD@2004-01-02 | RAD | -0.406% | -5.2% | 6 |
| SFIX@2017-11-17 | SFIX | -0.396% | -5.1% | 14 |
| VEEV@2013-10-16 | VEEV | 0.378% | 4.8% | 90 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2013-12-05 | METH@2004-01-09 | MEI | 0.13194 | 43.1% | 5.6820% | 7.3% |  |
| 2020-06-25 | RAD@2004-01-02 | RAD | -0.10687 | 26.6% | -2.8400% | -3.6% |  |
| 2016-12-08 | CMTL@2004-01-02 | CMTL | -0.15419 | -17.3% | 2.6605% | 3.4% |  |
| 2020-12-04 | PD@2019-04-11 | PD | 0.10147 | 26.2% | 2.6589% | 3.4% |  |
| 2019-11-15 | FTCH@2018-09-21 | FTCH | 0.08796 | 29.3% | 2.5752% | 3.3% |  |
| 2017-11-17 | ANF@2004-01-02 | ANF | 0.10730 | 23.9% | 2.5649% | 3.3% |  |
| 2015-11-13 | FOSL@2004-01-02 | FOSL | 0.06348 | -36.5% | -2.3172% | -3.0% |  |
| 2015-08-21 | STGS@2004-01-02 | SSI | 0.12878 | -17.8% | -2.2954% | -2.9% |  |
| 2016-03-10 | OME@2004-01-02 | OME | -0.10027 | -22.1% | 2.2185% | 2.8% |  |
| 2020-09-03 | ZUO@2018-04-12 | ZUO | -0.07244 | -30.6% | 2.2177% | 2.8% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.32 | 0.37 | 0.46 |

## Trials

Trials in this window, every evaluation counted: **69,442**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
