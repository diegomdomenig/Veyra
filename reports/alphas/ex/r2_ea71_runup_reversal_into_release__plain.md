# r2_ea71_runup_reversal_into_release__plain

EA71: minus the industry-relative move over the last k sessions over its 63-session std, only in the expected window W(w) of the next release (X - w .. X + 10 until a release is known; X: the next fiscal quarter's release date a year earlier + 364 days); k = 3, W(2), all reporters, no JR weight (the plain reversal inside the window); ranked.

Family EA, catalogue idea EA71; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.12** |
| Sharpe, gross, unsmoothed | 0.12 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | -0.13 / -0.13 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.07 / 0.07 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -90% / 31% / 161% |
| rank IC (1 session ahead), mean | 0.0015 |
| IC information ratio, annualised | 0.86 |
| IC t-stat (Newey-West, 10 lags) | 1.99 |
| years with positive IC | 80% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0044 / 1.25 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.34 |
| best-net smoothing half-life (sessions) | 20 |
| Sharpe, gross, best-net half-life | -0.06 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.60 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.69 |
| Sharpe, net, traded one session later | -0.66 |
| Sharpe, net of the cost model ($100M) | -1.52 |
| annual return, net of 5 bps | -1.19% |
| daily turnover | 6.8% |
| cost-model cost a year | 2.67% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.27% / -0.39% |
| beta to the equal-weighted market | 0.02 |
| universe coverage | 60% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.16.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.12 | 0.44 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.12 | 0.44 |
| residual Sharpe after momentum and reversal | -0.13 | 0.23 |
| Sharpe, gross, returns clipped at ±30% | 0.07 | 0.44 |
| rank IC x 100 | 0.15 | 0.13 |
| IC t-stat | 1.99 | 1.62 |
| P&L t-stat, gross, unsmoothed | 0.34 | 1.32 |
| Sharpe, gross, best-net half-life | -0.06 | 0.44 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.60 | -0.29 |
| best-net half-life | 20 | 0 |
| style R² | 0.18 | 0.14 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.12 | **-0.13** | 0.03 | 0.91 | 0.09 |
| unsmoothed (h0) | 0.12 | -0.13 | 0.03 | 0.91 | 0.09 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.20 | 0.20 | 0.02 | -0.07 | 0.03 | 0.11 | -0.28 | -0.21 | -0.09 | -0.20 | 0.13 | 0.16 | 0.09 | 0.13 | -0.08 | 0.18 | -0.87 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.69 | 0.12 | -7.88% | 9.06% | 71.9% |
| 2 | -0.85 | -0.28 | -6.39% | 4.09% | 32.5% |
| 5 | -1.03 | -0.30 | -3.67% | 2.40% | 19.1% |
| 10 | -0.72 | 0.02 | -1.67% | 1.51% | 12.0% |
| 20 | -0.60 | -0.06 | -1.19% | 0.85% | 6.8% |
| 40 | -0.68 | -0.23 | -1.33% | 0.65% | 5.2% |
| 60 | -0.77 | -0.36 | -1.51% | 0.58% | 4.6% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.15 | 0.02 | -0.01 | -0.03 | 0.08 | -0.09 | -0.03 | -0.06 | -0.03 | 0.02 | 0.13 | 0.07 | 0.02 | -0.05 | -0.03 | -0.01 | -0.04 | 0.13 | 0.03 | -0.03 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=20).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | nan | n/a | n/a | n/a | n/a | n/a | n/a |
| 2013 | 0.47 | 1.96 | 0.99 | 1.96 | 0.99 | -0.94 | -1.49 |
| 2014 | 0.05 | -0.35 | -1.39 | -0.35 | -1.39 | 0.20 | -0.48 |
| 2015 | 0.11 | -0.26 | -1.17 | -0.26 | -1.17 | -0.19 | -0.85 |
| 2016 | 0.30 | 0.71 | -0.20 | 0.71 | -0.20 | 0.46 | -0.19 |
| 2017 | 0.04 | -1.01 | -2.05 | -1.01 | -2.05 | -1.00 | -1.62 |
| 2018 | 0.22 | -0.62 | -1.62 | -0.62 | -1.62 | -0.66 | -1.33 |
| 2019 | -0.25 | -1.10 | -1.78 | -1.10 | -1.78 | -0.17 | -0.82 |
| 2020 | 0.37 | 1.42 | 0.81 | 1.42 | 0.81 | 0.95 | 0.51 |
| 2021 | 0.06 | 0.20 | -0.71 | 0.20 | -0.71 | 0.31 | -0.19 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.12

- Top 1% of name-days: -90% of the gross P&L (31% of the absolute contributions); top 10 names: 161%.
- Returns clipped at ±30%: gross Sharpe 0.07 (return a year 0.77% against 1.33%).
- Against the market: long side -0.75% a year (Sharpe -0.07), short side 2.08% (Sharpe 0.25; positive = its names lagged the market); long share -56%. Raw: long 5.36%, short -4.04%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -42% | -0.56% | -0.07 | 0.19 |
| mid | 167% | 2.21% | 0.25 | 0.18 |
| high | -24% | -0.32% | -0.06 | 0.20 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| CONN@2004-01-02 | CONN | -0.812% | -61.2% | 37 |
| GES@2004-01-02 | GES | 0.702% | 52.9% | 94 |
| CSTM@2013-05-23 | CSTM | 0.638% | 48.1% | 54 |
| COUP@2016-10-06 | COUP | -0.622% | -46.9% | 59 |
| JWN@2004-01-02 | JWN | 0.622% | 46.9% | 133 |
| HQY@2014-07-31 | HQY | 0.563% | 42.4% | 66 |
| GCO@2004-01-02 | GCO | 0.536% | 40.4% | 95 |
| BLOX@2012-04-20 | BLOX | 0.501% | 37.7% | 45 |
| HOME@2016-08-04 | HOME | 0.493% | 37.2% | 28 |
| XONE@2013-02-07 |  | -0.483% | -36.4% | 79 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-03-19 | GES@2004-01-02 | GES | 0.12357 | 124.5% | 15.3834% | 116.1% |  |
| 2020-03-18 | GES@2004-01-02 | GES | 0.20651 | -38.1% | -7.8623% | -59.4% |  |
| 2019-12-10 | CONN@2004-01-02 | CONN | 0.19105 | -33.4% | -6.3840% | -48.2% |  |
| 2016-03-15 | CSTM@2013-05-23 | CSTM | -0.15742 | -37.3% | 5.8660% | 44.3% |  |
| 2020-03-18 | GIII@2004-01-02 | GIII | -0.10565 | -38.5% | 4.0701% | 30.7% |  |
| 2017-06-07 | DLTH@2015-11-20 | DLTH | -0.20196 | -18.6% | 3.7506% | 28.3% |  |
| 2020-03-19 | GIII@2004-01-02 | GIII | -0.05203 | 69.1% | -3.5959% | -27.1% |  |
| 2020-03-12 | ZAGG@2009-11-10 | ZAGG | -0.06384 | -54.4% | 3.4735% | 26.2% |  |
| 2019-03-28 | LULU@2007-07-30 | LULU | 0.24108 | 14.1% | 3.4060% | 25.7% |  |
| 2015-12-01 | BLOX@2012-04-20 | BLOX | 0.15432 | 22.0% | 3.3962% | 25.6% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.28 | 0.16 | 0.02 |

## Trials

Trials in this window, every evaluation counted: **68,756**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
