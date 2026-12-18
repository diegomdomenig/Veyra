# r2_ea71_runup_reversal_into_release__lb1_1530_w5

EA71: minus the industry-relative move from the close of t-1 to 15:30 of t over its 63-session std, only in the expected window W(w) of the next release (X - w .. X + 10 until a release is known; X: the next fiscal quarter's release date a year earlier + 364 days); W(5), regular reporters, JR weight; ranked.

Family EA, catalogue idea EA71; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=2)** | **0.83** |
| Sharpe, gross, unsmoothed | 0.66 |
| Sharpe, gross, after momentum and reversal (h=2 / h0) | 0.64 / 0.64 |
| Sharpe, gross, returns clipped at ±30% (h=2 / h0) | 0.90 / 0.80 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 63% / 39% / 27% |
| rank IC (1 session ahead), mean | 0.0040 |
| IC information ratio, annualised | 2.37 |
| IC t-stat (Newey-West, 10 lags) | 5.05 |
| years with positive IC | 80% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0145 / 4.48 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.07 |
| best-net smoothing half-life (sessions) | 2 |
| Sharpe, gross, best-net half-life | 0.83 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.05 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.05 |
| Sharpe, net, traded one session later | -0.48 |
| Sharpe, net of the cost model ($100M) | -3.74 |
| annual return, net of 5 bps | -0.26% |
| daily turnover | 35.7% |
| cost-model cost a year | 25.31% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 3.76% / 0.63% |
| beta to the equal-weighted market | 0.04 |
| universe coverage | 49% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.87.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.83 | 0.51 |
| best-gross half-life | 2 | 0 |
| Sharpe, gross, unsmoothed | 0.66 | 0.51 |
| residual Sharpe after momentum and reversal | 0.64 | 0.49 |
| Sharpe, gross, returns clipped at ±30% | 0.90 | 0.64 |
| rank IC x 100 | 0.40 | 0.40 |
| IC t-stat | 5.05 | 4.35 |
| P&L t-stat, gross, unsmoothed | 2.07 | 1.59 |
| Sharpe, gross, best-net half-life | 0.83 | 0.46 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.05 | -0.24 |
| best-net half-life | 2 | 2 |
| style R² | 0.13 | 0.24 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=2) | 0.83 | **0.64** | 0.01 | 0.37 | 0.07 |
| unsmoothed (h0) | 0.66 | 0.64 | -0.01 | 0.04 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.15 | 0.06 | 0.03 | -0.07 | 0.05 | 0.01 | 0.02 | -0.34 | 0.03 | -0.04 | 0.05 | 0.04 | 0.04 | 0.04 | 0.00 | 0.13 | -0.49 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.63 | 0.66 | -4.57% | 9.25% | 73.4% |
| 2 | -0.05 | 0.83 | -0.26% | 4.50% | 35.7% |
| 5 | -0.34 | 0.67 | -1.01% | 2.88% | 22.9% |
| 10 | -0.62 | 0.33 | -1.49% | 2.10% | 16.7% |
| 20 | -0.50 | 0.14 | -1.00% | 1.08% | 8.6% |
| 40 | -0.57 | -0.07 | -1.10% | 0.77% | 6.1% |
| 60 | -0.62 | -0.16 | -1.18% | 0.67% | 5.3% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.40 | 0.04 | 0.08 | 0.04 | -0.08 | -0.10 | 0.10 | 0.03 | -0.03 | -0.07 | 0.04 | 0.09 | 0.03 | 0.07 | -0.11 | -0.05 | 0.07 | -0.01 | -0.07 | -0.01 |

## By year

Sharpe gross / net at the best-gross half-life (h=2), unsmoothed (h0) and at the best-net half-life (h=2).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | nan | n/a | n/a | n/a | n/a | n/a | n/a |
| 2013 | nan | n/a | n/a | n/a | n/a | n/a | n/a |
| 2014 | 0.74 | 1.12 | 0.13 | 1.70 | -0.29 | 1.12 | 0.13 |
| 2015 | 0.45 | 1.74 | 0.24 | 0.76 | -0.92 | 1.74 | 0.24 |
| 2016 | 0.71 | 1.40 | 0.38 | 1.19 | -0.23 | 1.40 | 0.38 |
| 2017 | 0.24 | -0.19 | -1.61 | 1.18 | -0.34 | -0.19 | -1.61 |
| 2018 | 0.39 | 2.20 | 1.40 | 0.98 | -0.64 | 2.20 | 1.40 |
| 2019 | 0.13 | -0.12 | -1.32 | -0.76 | -2.17 | -0.12 | -1.32 |
| 2020 | 0.49 | 0.65 | -0.10 | 0.67 | -0.54 | 0.65 | -0.10 |
| 2021 | 0.15 | 0.38 | -0.67 | 0.84 | -0.50 | 0.38 | -0.67 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=2), gross Sharpe 0.83

- Top 1% of name-days: 63% of the gross P&L (39% of the absolute contributions); top 10 names: 27%.
- Returns clipped at ±30%: gross Sharpe 0.90 (return a year 4.54% against 4.37%).
- Against the market: long side 3.76% a year (Sharpe 0.92), short side 0.63% (Sharpe 0.15; positive = its names lagged the market); long share 86%. Raw: long 6.94%, short -2.57%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 45% | 1.96% | 0.54 | 0.17 |
| mid | 13% | 0.59% | 0.21 | 0.18 |
| high | 42% | 1.82% | 0.72 | 0.20 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ZUMZ@2005-05-06 | ZUMZ | 0.442% | 10.1% | 204 |
| GCO@2004-01-02 | GCO | 0.317% | 7.3% | 242 |
| CONN@2004-01-02 | CONN | 0.256% | 5.9% | 69 |
| EXPR@2010-05-13 | EXPR | -0.253% | -5.8% | 240 |
| FRAN@2011-07-22 | FRAN | 0.251% | 5.7% | 78 |
| COUP@2016-10-06 | COUP | -0.251% | -5.7% | 136 |
| CTR@2004-01-02 | CATO | -0.248% | -5.7% | 292 |
| METH@2004-01-09 | MEI | 0.239% | 5.5% | 153 |
| RI@2004-01-02 | RT | 0.219% | 5.0% | 299 |
| CAMP@2004-01-02 | CAMP | 0.219% | 5.0% | 201 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-03-19 | GES@2004-01-02 | GES | 0.01937 | 124.5% | 2.4109% | 5.5% |  |
| 2016-09-01 | GCO@2004-01-02 | GCO | -0.07239 | -32.8% | 2.3769% | 5.4% |  |
| 2020-12-08 | SFIX@2017-11-17 | SFIX | 0.05501 | 39.2% | 2.1588% | 4.9% |  |
| 2018-12-19 | ABM@2004-01-02 | ABM | 0.12839 | 13.7% | 1.7649% | 4.0% |  |
| 2018-12-06 | METH@2004-01-09 | MEI | -0.08560 | -19.8% | 1.6960% | 3.9% |  |
| 2020-05-20 | KRNT@2015-04-02 | KRNT | -0.04769 | 33.8% | -1.6121% | -3.7% |  |
| 2018-03-22 | LE@2014-04-07 | LE | -0.06091 | 26.1% | -1.5906% | -3.6% |  |
| 2021-05-28 | YEXT@2017-04-13 | YEXT | 0.08325 | 17.5% | 1.4608% | 3.3% |  |
| 2018-08-24 | HIBB@2004-01-02 | HIBB | -0.04837 | -30.2% | 1.4602% | 3.3% |  |
| 2014-08-20 | IRF@2004-01-02 | IRF | -0.02900 | 47.2% | -1.3692% | -3.1% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.66

- Top 1% of name-days: 36% of the gross P&L (30% of the absolute contributions); top 10 names: -36%.
- Returns clipped at ±30%: gross Sharpe 0.80 (return a year 5.60% against 4.80%).
- Against the market: long side 0.24% a year (Sharpe 0.04), short side 4.55% (Sharpe 0.78; positive = its names lagged the market); long share 5%. Raw: long 4.13%, short 0.66%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 56% | 2.69% | 0.57 | 0.15 |
| mid | 35% | 1.70% | 0.42 | 0.16 |
| high | 9% | 0.41% | 0.10 | 0.18 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| AMBA@2012-10-10 | AMBA | 0.728% | 15.2% | 124 |
| URBN@2004-01-02 | URBN | -0.597% | -12.4% | 204 |
| JWN@2004-01-02 | JWN | -0.596% | -12.4% | 162 |
| VRA@2010-10-21 | VRA | -0.492% | -10.3% | 43 |
| ZUMZ@2005-05-06 | ZUMZ | 0.466% | 9.7% | 94 |
| LE@2014-04-07 | LE | -0.453% | -9.4% | 64 |
| GCO@2004-01-02 | GCO | 0.447% | 9.3% | 106 |
| DOCU@2018-04-27 | DOCU | -0.428% | -8.9% | 36 |
| BGG@2004-01-02 | BGG | -0.425% | -8.9% | 82 |
| SFIX@2017-11-17 | SFIX | -0.389% | -8.1% | 20 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-09-01 | AMBA@2012-10-10 | AMBA | 0.12264 | 27.4% | 3.3617% | 7.0% |  |
| 2019-03-13 | VRA@2010-10-21 | VRA | -0.15015 | 21.8% | -3.2770% | -6.8% |  |
| 2019-03-14 | MW@2004-01-02 | TLRD | 0.12394 | -25.1% | -3.1171% | -6.5% |  |
| 2018-03-22 | LE@2014-04-07 | LE | -0.11526 | 26.1% | -3.0097% | -6.3% |  |
| 2020-03-12 | ZAGG@2009-11-10 | ZAGG | 0.05232 | -54.4% | -2.8468% | -5.9% |  |
| 2016-06-02 | CONN@2004-01-02 | CONN | -0.09995 | -26.3% | 2.6290% | 5.5% |  |
| 2021-05-28 | YEXT@2017-04-13 | YEXT | 0.14340 | 17.5% | 2.5162% | 5.3% |  |
| 2021-06-01 | LE@2014-04-07 | LE | -0.13626 | 17.2% | -2.3464% | -4.9% |  |
| 2019-08-15 | BGG@2004-01-02 | BGG | 0.05267 | -44.5% | -2.3438% | -4.9% |  |
| 2016-03-08 | URBN@2004-01-02 | URBN | -0.14446 | 16.1% | -2.3238% | -4.9% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.39 | 0.38 | 0.31 |

## Trials

Trials in this window, every evaluation counted: **69,498**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
