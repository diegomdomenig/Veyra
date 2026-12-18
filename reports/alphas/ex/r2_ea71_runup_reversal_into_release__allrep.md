# r2_ea71_runup_reversal_into_release__allrep

EA71: minus the industry-relative move over the last k sessions over its 63-session std, only in the expected window W(w) of the next release (X - w .. X + 10 until a release is known; X: the next fiscal quarter's release date a year earlier + 364 days); k = 3, W(2), all reporters, JR weight; ranked.

Family EA, catalogue idea EA71; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.14** |
| Sharpe, gross, unsmoothed | 0.14 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | -0.13 / -0.13 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.07 / 0.07 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -10% / 31% / 227% |
| rank IC (1 session ahead), mean | 0.0012 |
| IC information ratio, annualised | 0.70 |
| IC t-stat (Newey-West, 10 lags) | 1.67 |
| years with positive IC | 70% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0027 / 0.78 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.41 |
| best-net smoothing half-life (sessions) | 0 |
| Sharpe, gross, best-net half-life | 0.14 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.61 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.61 |
| Sharpe, net, traded one session later | -0.82 |
| Sharpe, net of the cost model ($100M) | -6.73 |
| annual return, net of 5 bps | -7.45% |
| daily turnover | 71.7% |
| cost-model cost a year | 96.51% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.17% / 1.56% |
| beta to the equal-weighted market | 0.05 |
| universe coverage | 60% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.56.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.14 | 0.39 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.14 | 0.39 |
| residual Sharpe after momentum and reversal | -0.13 | 0.17 |
| Sharpe, gross, returns clipped at ±30% | 0.07 | 0.39 |
| rank IC x 100 | 0.12 | 0.14 |
| IC t-stat | 1.67 | 1.84 |
| P&L t-stat, gross, unsmoothed | 0.41 | 1.19 |
| Sharpe, gross, best-net half-life | 0.14 | 0.26 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.61 | -0.24 |
| best-net half-life | 0 | 2 |
| style R² | 0.13 | 0.18 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.14 | **-0.13** | 0.02 | 1.07 | 0.11 |
| unsmoothed (h0) | 0.14 | -0.13 | 0.02 | 1.07 | 0.11 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.09 | 0.03 | 0.06 | -0.09 | 0.05 | 0.02 | 0.00 | -0.34 | 0.04 | -0.05 | -0.02 | 0.03 | 0.04 | -0.03 | 0.06 | 0.13 | -1.04 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.61 | 0.14 | -7.45% | 9.04% | 71.7% |
| 2 | -0.77 | -0.20 | -5.76% | 4.10% | 32.6% |
| 5 | -0.99 | -0.25 | -3.51% | 2.42% | 19.2% |
| 10 | -0.77 | -0.02 | -1.78% | 1.51% | 12.0% |
| 20 | -0.64 | -0.09 | -1.24% | 0.85% | 6.8% |
| 40 | -0.72 | -0.26 | -1.37% | 0.65% | 5.2% |
| 60 | -0.80 | -0.38 | -1.55% | 0.58% | 4.6% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.12 | 0.06 | -0.03 | 0.00 | 0.06 | -0.05 | -0.02 | -0.03 | -0.02 | 0.04 | 0.07 | 0.09 | 0.03 | -0.02 | 0.01 | -0.00 | -0.01 | 0.09 | 0.02 | -0.02 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=0).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | nan | n/a | n/a | n/a | n/a | n/a | n/a |
| 2013 | 0.50 | 2.11 | 1.05 | 2.11 | 1.05 | 2.11 | 1.05 |
| 2014 | 0.21 | -0.31 | -1.33 | -0.31 | -1.33 | -0.31 | -1.33 |
| 2015 | 0.01 | -0.32 | -1.22 | -0.32 | -1.22 | -0.32 | -1.22 |
| 2016 | 0.28 | 0.75 | -0.16 | 0.75 | -0.16 | 0.75 | -0.16 |
| 2017 | -0.09 | -1.02 | -2.09 | -1.02 | -2.09 | -1.02 | -2.09 |
| 2018 | 0.17 | -0.65 | -1.63 | -0.65 | -1.63 | -0.65 | -1.63 |
| 2019 | -0.35 | -1.13 | -1.78 | -1.13 | -1.78 | -1.13 | -1.78 |
| 2020 | 0.33 | 1.48 | 0.98 | 1.48 | 0.98 | 1.48 | 0.98 |
| 2021 | 0.04 | 0.09 | -0.83 | 0.09 | -0.83 | 0.09 | -0.83 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.14

- Top 1% of name-days: -10% of the gross P&L (31% of the absolute contributions); top 10 names: 227%.
- Returns clipped at ±30%: gross Sharpe 0.07 (return a year 0.78% against 1.73%).
- Against the market: long side 0.17% a year (Sharpe 0.02), short side 1.56% (Sharpe 0.19; positive = its names lagged the market); long share 10%. Raw: long 6.22%, short -4.49%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -81% | -1.40% | -0.17 | 0.19 |
| mid | 169% | 2.92% | 0.29 | 0.18 |
| high | 12% | 0.21% | 0.04 | 0.19 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GES@2004-01-02 | GES | 1.482% | 85.6% | 93 |
| CONN@2004-01-02 | CONN | -0.824% | -47.6% | 37 |
| JWN@2004-01-02 | JWN | 0.648% | 37.4% | 133 |
| COUP@2016-10-06 | COUP | -0.640% | -37.0% | 59 |
| CSTM@2013-05-23 | CSTM | 0.636% | 36.7% | 54 |
| GCO@2004-01-02 | GCO | 0.570% | 32.9% | 94 |
| HQY@2014-07-31 | HQY | 0.538% | 31.1% | 66 |
| HOME@2016-08-04 | HOME | 0.533% | 30.8% | 28 |
| BLOX@2012-04-20 | BLOX | 0.506% | 29.3% | 45 |
| FRAN@2011-07-22 | FRAN | 0.489% | 28.3% | 42 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-03-19 | GES@2004-01-02 | GES | 0.18375 | 124.5% | 22.8750% | 132.3% |  |
| 2020-03-18 | GES@2004-01-02 | GES | 0.18084 | -38.1% | -6.8852% | -39.8% |  |
| 2019-12-10 | CONN@2004-01-02 | CONN | 0.18125 | -33.4% | -6.0563% | -35.0% |  |
| 2016-03-15 | CSTM@2013-05-23 | CSTM | -0.15993 | -37.3% | 5.9595% | 34.5% |  |
| 2020-03-19 | GIII@2004-01-02 | GIII | -0.08111 | 69.1% | -5.6055% | -32.4% |  |
| 2015-09-04 | VNCE@2013-11-22 | VNCE | 0.09043 | -43.5% | -3.9314% | -22.7% |  |
| 2020-03-12 | ZAGG@2009-11-10 | ZAGG | -0.06930 | -54.4% | 3.7703% | 21.8% |  |
| 2020-03-18 | GIII@2004-01-02 | GIII | -0.09726 | -38.5% | 3.7469% | 21.7% |  |
| 2017-06-07 | DLTH@2015-11-20 | DLTH | -0.20002 | -18.6% | 3.7144% | 21.5% |  |
| 2015-12-01 | BLOX@2012-04-20 | BLOX | 0.15893 | 22.0% | 3.4977% | 20.2% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.13 | 0.17 | 0.05 |

## Trials

Trials in this window, every evaluation counted: **68,546**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
