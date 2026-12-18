# r2_ea71_runup_reversal_into_release__w5_plain

EA71: minus the industry-relative move over the last k sessions over its 63-session std, only in the expected window W(w) of the next release (X - w .. X + 10 until a release is known; X: the next fiscal quarter's release date a year earlier + 364 days); k = 3, W(5), all reporters, no JR weight; ranked.

Family EA, catalogue idea EA71; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.29** |
| Sharpe, gross, unsmoothed | 0.29 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.07 / 0.07 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.32 / 0.32 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 63% / 34% / -44% |
| rank IC (1 session ahead), mean | 0.0008 |
| IC information ratio, annualised | 0.45 |
| IC t-stat (Newey-West, 10 lags) | 1.23 |
| years with positive IC | 60% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0019 / 0.66 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.87 |
| best-net smoothing half-life (sessions) | 40 |
| Sharpe, gross, best-net half-life | -0.03 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.46 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.76 |
| Sharpe, net, traded one session later | -0.55 |
| Sharpe, net of the cost model ($100M) | -1.17 |
| annual return, net of 5 bps | -1.07% |
| daily turnover | 6.2% |
| cost-model cost a year | 2.42% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.13% / -0.20% |
| beta to the equal-weighted market | 0.02 |
| universe coverage | 77% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.74.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.29 | 0.35 |
| best-gross half-life | 0 | 5 |
| Sharpe, gross, unsmoothed | 0.29 | 0.34 |
| residual Sharpe after momentum and reversal | 0.07 | 0.04 |
| Sharpe, gross, returns clipped at ±30% | 0.32 | 0.39 |
| rank IC x 100 | 0.08 | 0.12 |
| IC t-stat | 1.23 | 1.64 |
| P&L t-stat, gross, unsmoothed | 0.87 | 1.06 |
| Sharpe, gross, best-net half-life | -0.03 | 0.34 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.46 | -0.25 |
| best-net half-life | 40 | 10 |
| style R² | 0.21 | 0.20 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.29 | **0.07** | -0.01 | 0.76 | 0.08 |
| unsmoothed (h0) | 0.29 | 0.07 | -0.01 | 0.76 | 0.08 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.15 | 0.18 | 0.04 | -0.10 | 0.07 | 0.09 | -0.35 | -0.20 | -0.13 | -0.19 | 0.16 | 0.20 | 0.09 | 0.14 | -0.11 | 0.21 | -0.63 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.76 | 0.29 | -7.62% | 10.29% | 81.7% |
| 2 | -0.74 | -0.07 | -5.72% | 4.98% | 39.6% |
| 5 | -0.73 | 0.01 | -2.58% | 2.40% | 19.1% |
| 10 | -0.58 | 0.11 | -1.46% | 1.52% | 12.0% |
| 20 | -0.52 | 0.03 | -1.20% | 1.04% | 8.2% |
| 40 | -0.46 | -0.03 | -1.07% | 0.78% | 6.2% |
| 60 | -0.53 | -0.13 | -1.22% | 0.69% | 5.5% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.08 | -0.02 | -0.00 | -0.13 | -0.00 | -0.05 | -0.03 | 0.07 | -0.04 | 0.02 | 0.09 | 0.05 | 0.03 | -0.02 | -0.03 | -0.06 | -0.08 | 0.07 | -0.03 | -0.01 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=40).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -2.07 | -1.00 | -1.08 | -1.00 | -1.08 | -0.46 | -0.51 |
| 2013 | 0.31 | 2.01 | 0.65 | 2.01 | 0.65 | 1.06 | 0.52 |
| 2014 | 0.26 | -0.29 | -1.63 | -0.29 | -1.63 | 0.38 | -0.23 |
| 2015 | 0.10 | 0.98 | -0.05 | 0.98 | -0.05 | -0.44 | -0.98 |
| 2016 | 0.04 | 0.12 | -1.15 | 0.12 | -1.15 | 0.15 | -0.40 |
| 2017 | -0.18 | -0.77 | -2.05 | -0.77 | -2.05 | -1.48 | -2.01 |
| 2018 | 0.02 | -1.11 | -2.22 | -1.11 | -2.22 | -0.42 | -1.03 |
| 2019 | -0.28 | -1.56 | -2.64 | -1.56 | -2.64 | -0.39 | -1.01 |
| 2020 | 0.43 | 1.83 | 0.99 | 1.83 | 0.99 | 0.91 | 0.53 |
| 2021 | -0.01 | 1.03 | 0.04 | 1.03 | 0.04 | -0.25 | -0.70 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.29

- Top 1% of name-days: 63% of the gross P&L (34% of the absolute contributions); top 10 names: -44%.
- Returns clipped at ±30%: gross Sharpe 0.32 (return a year 3.11% against 2.86%).
- Against the market: long side 0.66% a year (Sharpe 0.08), short side 2.13% (Sharpe 0.29; positive = its names lagged the market); long share 24%. Raw: long 6.51%, short -3.65%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -38% | -1.08% | -0.17 | 0.25 |
| mid | 82% | 2.34% | 0.38 | 0.24 |
| high | 56% | 1.60% | 0.31 | 0.26 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| CONN@2004-01-02 | CONN | -0.816% | -28.6% | 139 |
| FRAN@2011-07-22 | FRAN | 0.547% | 19.1% | 136 |
| GME@2004-01-02 | GME | -0.545% | -19.1% | 201 |
| SAIC@2013-09-30 | SAIC | 0.515% | 18.0% | 145 |
| COUP@2016-10-06 | COUP | -0.504% | -17.6% | 122 |
| DSW@2005-06-29 | DBI | -0.451% | -15.8% | 178 |
| MU@2004-01-02 | MU | 0.448% | 15.7% | 164 |
| REVG@2017-01-27 | REVG | -0.447% | -15.6% | 54 |
| DOMO@2018-06-29 | DOMO | -0.441% | -15.4% | 51 |
| GCO@2004-01-02 | GCO | 0.438% | 15.3% | 210 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-03-19 | GES@2004-01-02 | GES | 0.02875 | 124.5% | 3.5793% | 12.5% |  |
| 2017-06-07 | DLTH@2015-11-20 | DLTH | -0.18161 | -18.6% | 3.3727% | 11.8% |  |
| 2021-03-24 | GME@2004-01-02 | GME | 0.09959 | -33.8% | -3.3649% | -11.8% |  |
| 2018-09-07 | KFY@2004-01-02 | KFY | 0.14291 | -23.4% | -3.3510% | -11.7% |  |
| 2019-12-10 | CONN@2004-01-02 | CONN | 0.09200 | -33.4% | -3.0741% | -10.8% |  |
| 2019-03-28 | LULU@2007-07-30 | LULU | 0.20317 | 14.1% | 2.8704% | 10.1% |  |
| 2014-06-03 | ZQK@2004-01-02 | ZQK | 0.06917 | -41.1% | -2.8433% | -10.0% |  |
| 2019-12-11 | PLAB@2004-01-02 | PLAB | -0.13480 | 20.4% | -2.7453% | -9.6% |  |
| 2018-12-19 | WGO@2004-01-02 | WGO | -0.19974 | 13.6% | -2.7119% | -9.5% |  |
| 2020-03-12 | ZAGG@2009-11-10 | ZAGG | -0.04863 | -54.4% | 2.6458% | 9.3% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.06 | 0.12 | 0.14 |

## Trials

Trials in this window, every evaluation counted: **69,820**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
