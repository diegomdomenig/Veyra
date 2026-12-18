# r2_ea71_runup_reversal_into_release__lb1_1530_plain_w5

EA71: minus the industry-relative move from the close of t-1 to 15:30 of t over its 63-session std, only in the expected window W(w) of the next release (X - w .. X + 10 until a release is known; X: the next fiscal quarter's release date a year earlier + 364 days); W(5), all reporters, no JR weight; ranked.

Family EA, catalogue idea EA71; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **1.08** |
| Sharpe, gross, unsmoothed | 1.08 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 1.01 / 1.01 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 1.19 / 1.19 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 45% / 32% / 15% |
| rank IC (1 session ahead), mean | 0.0047 |
| IC information ratio, annualised | 2.52 |
| IC t-stat (Newey-West, 10 lags) | 6.46 |
| years with positive IC | 90% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0147 / 5.34 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 3.60 |
| best-net smoothing half-life (sessions) | 2 |
| Sharpe, gross, best-net half-life | 0.84 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.12 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.38 |
| Sharpe, net, traded one session later | -0.90 |
| Sharpe, net of the cost model ($100M) | -4.77 |
| annual return, net of 5 bps | -0.81% |
| daily turnover | 51.4% |
| cost-model cost a year | 40.87% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 2.99% / 2.89% |
| beta to the equal-weighted market | 0.06 |
| universe coverage | 70% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.41.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.08 | 0.69 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 1.08 | 0.69 |
| residual Sharpe after momentum and reversal | 1.01 | 0.57 |
| Sharpe, gross, returns clipped at ±30% | 1.19 | 0.76 |
| rank IC x 100 | 0.47 | 0.46 |
| IC t-stat | 6.46 | 5.49 |
| P&L t-stat, gross, unsmoothed | 3.60 | 2.42 |
| Sharpe, gross, best-net half-life | 0.84 | 0.49 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.12 | -0.12 |
| best-net half-life | 2 | 20 |
| style R² | 0.13 | 0.32 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 1.08 | **1.01** | -0.03 | 0.24 | 0.01 |
| unsmoothed (h0) | 1.08 | 1.01 | -0.03 | 0.24 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.17 | 0.10 | 0.05 | -0.06 | 0.06 | 0.05 | -0.01 | -0.34 | 0.04 | -0.06 | 0.03 | 0.03 | 0.04 | 0.00 | 0.05 | 0.13 | -0.58 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.38 | 1.08 | -3.51% | 13.31% | 105.7% |
| 2 | -0.12 | 0.84 | -0.81% | 6.48% | 51.4% |
| 5 | -0.35 | 0.66 | -1.26% | 3.44% | 27.3% |
| 10 | -0.27 | 0.69 | -0.65% | 2.11% | 16.7% |
| 20 | -0.17 | 0.59 | -0.35% | 1.37% | 10.9% |
| 40 | -0.27 | 0.33 | -0.56% | 1.03% | 8.2% |
| 60 | -0.36 | 0.18 | -0.75% | 0.91% | 7.2% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.47 | 0.12 | -0.04 | 0.06 | -0.09 | -0.11 | 0.00 | -0.13 | -0.02 | -0.08 | 0.08 | 0.05 | 0.06 | 0.03 | -0.02 | -0.09 | 0.05 | -0.03 | -0.03 | -0.03 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=2).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | nan | n/a | n/a | n/a | n/a | n/a | n/a |
| 2013 | 0.46 | 1.94 | 0.11 | 1.94 | 0.11 | 1.46 | 0.15 |
| 2014 | 0.82 | 0.90 | -0.93 | 0.90 | -0.93 | 0.65 | -0.47 |
| 2015 | 0.50 | 0.89 | -1.03 | 0.89 | -1.03 | 0.77 | -0.37 |
| 2016 | 0.60 | 0.74 | -1.09 | 0.74 | -1.09 | 2.02 | 0.85 |
| 2017 | 0.72 | 1.78 | 0.17 | 1.78 | 0.17 | 0.93 | -0.17 |
| 2018 | 0.17 | 0.61 | -0.98 | 0.61 | -0.98 | 0.57 | -0.44 |
| 2019 | 0.21 | 0.65 | -0.39 | 0.65 | -0.39 | -0.66 | -1.54 |
| 2020 | 0.39 | 1.40 | 0.22 | 1.40 | 0.22 | 1.32 | 0.61 |
| 2021 | 0.27 | 2.00 | 0.10 | 2.00 | 0.10 | 1.17 | 0.15 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 1.08

- Top 1% of name-days: 45% of the gross P&L (32% of the absolute contributions); top 10 names: 15%.
- Returns clipped at ±30%: gross Sharpe 1.19 (return a year 10.47% against 9.98%).
- Against the market: long side 1.84% a year (Sharpe 0.26), short side 8.13% (Sharpe 1.22; positive = its names lagged the market); long share 18%. Raw: long 7.57%, short 2.41%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 65% | 6.46% | 1.06 | 0.23 |
| mid | 25% | 2.52% | 0.48 | 0.22 |
| high | 10% | 1.00% | 0.23 | 0.25 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| METH@2004-01-09 | MEI | 0.998% | 10.0% | 175 |
| DSW@2005-06-29 | DBI | -0.637% | -6.4% | 178 |
| GCO@2004-01-02 | GCO | 0.571% | 5.7% | 208 |
| PLCE@2004-01-02 | PLCE | 0.516% | 5.2% | 212 |
| RSC@2004-01-02 | REX | 0.484% | 4.9% | 90 |
| REVG@2017-01-27 | REVG | 0.450% | 4.5% | 51 |
| PAY@2005-04-29 | PAY | -0.449% | -4.5% | 123 |
| BLI@2004-01-02 | BIG | -0.438% | -4.4% | 231 |
| CSIQ@2006-11-09 | CSIQ | 0.435% | 4.4% | 203 |
| LE@2014-04-07 | LE | -0.415% | -4.2% | 126 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-12-10 | CONN@2004-01-02 | CONN | -0.13916 | -33.4% | 4.6501% | 4.7% |  |
| 2013-12-05 | METH@2004-01-09 | MEI | 0.07700 | 43.1% | 3.3159% | 3.3% |  |
| 2020-03-16 | DSW@2005-06-29 | DBI | 0.07923 | -39.9% | -3.1612% | -3.2% |  |
| 2020-06-18 | ABM@2004-01-02 | ABM | 0.15161 | 20.0% | 3.0293% | 3.0% |  |
| 2017-06-21 | LZB@2004-01-02 | LZB | 0.12871 | 22.1% | 2.8494% | 2.9% |  |
| 2020-03-17 | DSW@2005-06-29 | DBI | 0.09015 | -31.4% | -2.8332% | -2.8% |  |
| 2019-06-06 | CLDR@2017-04-28 | CLDR | 0.06771 | -40.8% | -2.7624% | -2.8% |  |
| 2018-06-07 | REVG@2017-01-27 | REVG | -0.14478 | -18.9% | 2.7404% | 2.7% |  |
| 2020-03-16 | PLCE@2004-01-02 | PLCE | -0.10838 | -23.6% | 2.5629% | 2.6% |  |
| 2020-03-19 | GES@2004-01-02 | GES | 0.02044 | 124.5% | 2.5444% | 2.6% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.53 | 0.46 | 0.39 |

## Trials

Trials in this window, every evaluation counted: **70,030**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
