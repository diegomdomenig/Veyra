# r2_ps42_extreme_day_info_split__1530_ts_news

Validation, not a bar alpha: __1530_ts with the fade on big moves without a non-LIST Benzinga article (the true news flag) instead of low info.

Family PS, catalogue idea PS42; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.84** |
| Sharpe, gross, unsmoothed | 0.84 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.73 / 0.73 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.91 / 0.91 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 45% / 16% / 2% |
| rank IC (1 session ahead), mean | 0.0012 |
| IC information ratio, annualised | 0.70 |
| IC t-stat (Newey-West, 10 lags) | 1.83 |
| years with positive IC | 80% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0068 / 2.46 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.42 |
| best-net smoothing half-life (sessions) | 40 |
| Sharpe, gross, best-net half-life | 0.52 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.03 |
| Sharpe, net of 5 bps/side, best-gross half-life | -1.07 |
| Sharpe, net, traded one session later | -0.28 |
| Sharpe, net of the cost model ($100M) | -0.80 |
| annual return, net of 5 bps | 0.06% |
| daily turnover | 6.1% |
| cost-model cost a year | 2.48% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.42% / 0.67% |
| beta to the equal-weighted market | 0.02 |
| universe coverage | 94% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.76.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.84 | 0.88 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.84 | 0.88 |
| residual Sharpe after momentum and reversal | 0.73 | 0.72 |
| Sharpe, gross, returns clipped at ±30% | 0.91 | 0.94 |
| rank IC x 100 | 0.12 | 0.20 |
| IC t-stat | 1.83 | 2.42 |
| P&L t-stat, gross, unsmoothed | 2.42 | 2.63 |
| Sharpe, gross, best-net half-life | 0.52 | 0.64 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.03 | 0.38 |
| best-net half-life | 40 | 60 |
| style R² | 0.10 | 0.38 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.84 | **0.73** | 0.01 | 0.32 | 0.02 |
| unsmoothed (h0) | 0.84 | 0.73 | 0.01 | 0.32 | 0.02 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.17 | 0.11 | 0.02 | -0.07 | 0.01 | 0.14 | 0.07 | -0.19 | 0.10 | -0.05 | 0.03 | 0.06 | 0.08 | 0.08 | 0.08 | 0.10 | -0.46 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.07 | 0.84 | -8.60% | 15.13% | 120.1% |
| 2 | -0.57 | 0.77 | -2.71% | 6.13% | 48.6% |
| 5 | -0.47 | 0.54 | -1.61% | 3.24% | 25.7% |
| 10 | -0.26 | 0.52 | -0.72% | 1.90% | 15.1% |
| 20 | -0.15 | 0.44 | -0.37% | 1.18% | 9.4% |
| 40 | 0.03 | 0.52 | 0.06% | 0.76% | 6.1% |
| 60 | -0.05 | 0.38 | -0.11% | 0.65% | 5.2% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.12 | 0.10 | 0.08 | 0.09 | 0.05 | 0.13 | 0.16 | 0.09 | 0.02 | 0.05 | 0.07 | 0.06 | -0.02 | -0.01 | 0.08 | 0.09 | 0.04 | 0.09 | 0.01 | -0.03 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=40).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.29 | 1.01 | -1.33 | 1.01 | -1.33 | 0.18 | -0.60 |
| 2013 | 0.16 | 1.27 | -1.48 | 1.27 | -1.48 | 0.26 | -0.62 |
| 2014 | -0.30 | -1.04 | -3.15 | -1.04 | -3.15 | 0.50 | -0.18 |
| 2015 | 0.02 | 1.41 | -0.72 | 1.41 | -0.72 | 0.88 | 0.23 |
| 2016 | 0.21 | 1.24 | -0.36 | 1.24 | -0.36 | 1.37 | 0.67 |
| 2017 | 0.18 | 0.44 | -1.77 | 0.44 | -1.77 | 1.46 | 0.82 |
| 2018 | -0.01 | -0.32 | -2.55 | -0.32 | -2.55 | 0.26 | -0.46 |
| 2019 | 0.01 | 0.76 | -1.31 | 0.76 | -1.31 | -0.80 | -1.12 |
| 2020 | 0.50 | 1.95 | 0.71 | 1.95 | 0.71 | 0.77 | 0.47 |
| 2021 | 0.31 | 1.31 | -0.03 | 1.31 | -0.03 | 1.29 | 0.90 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.84

- Top 1% of name-days: 45% of the gross P&L (16% of the absolute contributions); top 10 names: 2%.
- Returns clipped at ±30%: gross Sharpe 0.91 (return a year 6.89% against 6.76%).
- Against the market: long side -0.86% a year (Sharpe -0.15), short side 7.63% (Sharpe 1.28; positive = its names lagged the market); long share -13%. Raw: long 5.27%, short 1.49%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 33% | 2.20% | 0.43 | 0.36 |
| mid | 51% | 3.45% | 0.73 | 0.32 |
| high | 16% | 1.10% | 0.30 | 0.25 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| AVN@2004-01-02 | AVNR | -0.397% | -5.9% | 12 |
| GME@2004-01-02 | GME | 0.372% | 5.5% | 54 |
| IPOC@2020-06-12 | CLOV | 0.340% | 5.0% | 7 |
| ESPR@2013-06-26 | ESPR | -0.333% | -4.9% | 123 |
| ACOR@2006-02-10 | ACOR | 0.327% | 4.8% | 89 |
| ASPS@2009-08-10 | ASPS | 0.320% | 4.7% | 189 |
| ICPT@2012-10-11 | ICPT | 0.302% | 4.5% | 88 |
| WVE@2015-11-11 | WVE | -0.272% | -4.0% | 57 |
| APPY@2007-08-28 | RIOT | -0.253% | -3.7% | 39 |
| EIDX@2018-06-20 | EIDX | -0.251% | -3.7% | 17 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-06-08 | IPOC@2020-06-12 | CLOV | 0.04554 | 85.8% | 3.9086% | 5.8% |  |
| 2014-09-15 | AVN@2004-01-02 | AVNR | -0.03987 | 85.3% | -3.4016% | -5.0% |  |
| 2021-01-27 | GME@2004-01-02 | GME | 0.02022 | 134.8% | 2.7264% | 4.0% |  |
| 2020-10-05 | EIDX@2018-06-20 | EIDX | -0.05707 | 41.6% | -2.3731% | -3.5% |  |
| 2021-11-29 | KRYS@2017-09-20 | KRYS | 0.01845 | 121.7% | 2.2450% | 3.3% |  |
| 2016-07-26 | STRP@2013-08-01 | STRP | -0.07522 | -27.4% | 2.0646% | 3.1% |  |
| 2018-07-24 | APPY@2007-08-28 | RIOT | -0.06925 | 27.5% | -1.9020% | -2.8% |  |
| 2018-05-25 | ZOES@2014-04-11 | ZOES | 0.04589 | -40.2% | -1.8456% | -2.7% |  |
| 2016-09-06 | DVAX@2004-02-19 | DVAX | -0.06490 | 28.3% | -1.8381% | -2.7% |  |
| 2016-03-15 | CSTM@2013-05-23 | CSTM | -0.04636 | -37.3% | 1.7276% | 2.6% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.16 | 0.12 | 0.10 |

## Trials

Trials in this window, every evaluation counted: **37,858**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
