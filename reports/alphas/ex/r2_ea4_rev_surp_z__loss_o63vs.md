# r2_ea4_rev_surp_z__loss_o63vs

EA4 __own63_vs on loss-making releases only (actual EPS < 0; catalogue: stronger there).

Family EA, catalogue idea EA4; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.29** |
| Sharpe, gross, unsmoothed | 0.29 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.17 / 0.17 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.39 / 0.39 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 6% / 12% / -6% |
| rank IC (1 session ahead), mean | 0.0024 |
| IC information ratio, annualised | 1.29 |
| IC t-stat (Newey-West, 10 lags) | 3.47 |
| years with positive IC | 80% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0050 / 2.67 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.87 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.27 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.09 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.01 |
| Sharpe, net, traded one session later | 0.11 |
| Sharpe, net of the cost model ($100M) | -0.34 |
| annual return, net of 5 bps | 0.35% |
| daily turnover | 3.6% |
| cost-model cost a year | 2.10% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.40% / -0.38% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 84% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.95.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.29 | 0.48 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.29 | 0.48 |
| residual Sharpe after momentum and reversal | 0.17 | 0.49 |
| Sharpe, gross, returns clipped at ±30% | 0.39 | 0.56 |
| rank IC x 100 | 0.24 | 0.31 |
| IC t-stat | 3.47 | 4.45 |
| P&L t-stat, gross, unsmoothed | 0.87 | 1.46 |
| Sharpe, gross, best-net half-life | 0.27 | 0.43 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.09 | 0.28 |
| best-net half-life | 60 | 60 |
| style R² | 0.21 | 0.26 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.29 | **0.17** | 0.32 | 0.01 | 0.11 |
| unsmoothed (h0) | 0.29 | 0.17 | 0.32 | 0.01 | 0.11 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.01 | -0.06 | 0.10 | 0.05 | -0.07 | 0.06 | 0.39 | -0.01 | 0.23 | 0.08 | -0.21 | -0.19 | -0.17 | -0.13 | 0.27 | 0.21 | -0.08 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.01 | 0.29 | -0.04% | 1.07% | 8.5% |
| 2 | -0.06 | 0.18 | -0.23% | 0.76% | 6.0% |
| 5 | -0.06 | 0.15 | -0.24% | 0.64% | 5.1% |
| 10 | -0.04 | 0.16 | -0.15% | 0.58% | 4.6% |
| 20 | 0.04 | 0.23 | 0.15% | 0.52% | 4.2% |
| 40 | 0.08 | 0.26 | 0.30% | 0.48% | 3.8% |
| 60 | 0.09 | 0.27 | 0.35% | 0.46% | 3.6% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.24 | 0.25 | 0.27 | 0.26 | 0.27 | 0.30 | 0.31 | 0.29 | 0.31 | 0.30 | 0.31 | 0.29 | 0.29 | 0.28 | 0.28 | 0.27 | 0.30 | 0.29 | 0.29 | 0.28 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | nan | n/a | n/a | n/a | n/a | n/a | n/a |
| 2013 | 0.27 | 0.82 | 0.61 | 0.82 | 0.61 | -0.47 | -0.62 |
| 2014 | 0.04 | 0.09 | -0.25 | 0.09 | -0.25 | 1.43 | 1.23 |
| 2015 | 0.22 | 0.04 | -0.29 | 0.04 | -0.29 | -0.43 | -0.60 |
| 2016 | 0.29 | -0.65 | -0.97 | -0.65 | -0.97 | -2.48 | -2.69 |
| 2017 | 0.14 | 0.64 | 0.22 | 0.64 | 0.22 | 1.54 | 1.31 |
| 2018 | -0.02 | 0.31 | 0.00 | 0.31 | 0.00 | 1.18 | 1.00 |
| 2019 | 0.16 | 0.48 | 0.15 | 0.48 | 0.15 | -0.56 | -0.78 |
| 2020 | 0.64 | 0.89 | 0.62 | 0.89 | 0.62 | 1.22 | 1.06 |
| 2021 | 0.40 | 0.16 | -0.16 | 0.16 | -0.16 | 0.81 | 0.62 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.29

- Top 1% of name-days: 6% of the gross P&L (12% of the absolute contributions); top 10 names: -6%.
- Returns clipped at ±30%: gross Sharpe 0.39 (return a year 1.56% against 1.24%).
- Against the market: long side 1.25% a year (Sharpe 0.24), short side -0.01% (Sharpe -0.00; positive = its names lagged the market); long share 101%. Raw: long 7.21%, short -5.96%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 2% | 0.02% | 0.01 | 0.36 |
| mid | 57% | 0.71% | 0.26 | 0.30 |
| high | 41% | 0.51% | 0.28 | 0.19 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ONCE@2015-01-30 | ONCE | -0.322% | -25.9% | 723 |
| CWEI@2004-01-02 |  | 0.315% | 25.4% | 517 |
| ZINC@2007-08-10 | ZINC | -0.201% | -16.1% | 279 |
| ARIA@2004-01-02 | ARIA | -0.190% | -15.3% | 806 |
| BCRX@2004-01-02 | BCRX | -0.177% | -14.2% | 878 |
| TXMD@2013-04-23 | TXMD | 0.174% | 14.0% | 702 |
| VNDA@2006-04-12 | VNDA | 0.159% | 12.8% | 783 |
| EXTN@2015-11-04 | EXTN | 0.159% | 12.8% | 259 |
| BLUE@2013-06-19 | BLUE | 0.152% | 12.2% | 1353 |
| BE@2018-07-25 | BE | -0.149% | -12.0% | 441 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-02-25 | ONCE@2015-01-30 | ONCE | -0.02128 | 120.1% | -2.5550% | -20.6% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.01040 | 130.4% | 1.3568% | 10.9% |  |
| 2013-10-09 | ARIA@2004-01-02 | ARIA | 0.01861 | -66.0% | -1.2282% | -9.9% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00505 | 230.9% | 1.1666% | 9.4% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | -0.00673 | 168.1% | -1.1321% | -9.1% |  |
| 2020-04-06 | IMMU@2004-01-02 | IMMU | -0.01021 | 99.8% | -1.0186% | -8.2% |  |
| 2013-11-12 | VNDA@2006-04-12 | VNDA | 0.01044 | 95.9% | 1.0014% | 8.1% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | 0.00561 | 172.2% | 0.9663% | 7.8% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | -0.00541 | 170.8% | -0.9242% | -7.4% |  |
| 2021-11-18 | DRNA@2014-01-30 | DRNA | 0.01129 | 78.7% | 0.8883% | 7.1% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.12 | 0.31 | 0.32 |

## Trials

Trials in this window, every evaluation counted: **32,104**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
