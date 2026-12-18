# r2_fs42_bb_price_anchor__q4

As the main score, anchor over the last 4 quarters.

Family FU-S, catalogue idea FS42; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.19** |
| Sharpe, gross, unsmoothed | 0.19 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.20 / 0.20 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.18 / 0.18 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 150% / 13% / -61% |
| rank IC (1 session ahead), mean | -0.0013 |
| IC information ratio, annualised | -0.64 |
| IC t-stat (Newey-West, 10 lags) | -2.02 |
| years with positive IC | 20% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | -0.0043 / -2.01 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.57 |
| best-net smoothing half-life (sessions) | 2 |
| Sharpe, gross, best-net half-life | 0.15 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.15 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.30 |
| Sharpe, net, traded one session later | -0.18 |
| Sharpe, net of the cost model ($100M) | -0.48 |
| annual return, net of 5 bps | -0.53% |
| daily turnover | 6.5% |
| cost-model cost a year | 1.98% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.30% / -0.78% |
| beta to the equal-weighted market | 0.04 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.91.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.19 | 0.19 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.19 | 0.19 |
| residual Sharpe after momentum and reversal | 0.20 | 0.01 |
| Sharpe, gross, returns clipped at ±30% | 0.18 | 0.18 |
| rank IC x 100 | -0.13 | -0.19 |
| IC t-stat | -2.02 | -2.69 |
| P&L t-stat, gross, unsmoothed | 0.57 | 0.62 |
| Sharpe, gross, best-net half-life | 0.15 | 0.14 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.15 | -0.03 |
| best-net half-life | 2 | 5 |
| style R² | 0.48 | 0.55 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.19 | **0.20** | -0.48 | 0.34 | 0.47 |
| unsmoothed (h0) | 0.19 | 0.20 | -0.48 | 0.34 | 0.47 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.22 | 0.24 | -0.07 | -0.11 | 0.07 | 0.12 | -0.59 | -0.25 | -0.20 | -0.19 | 0.24 | 0.29 | 0.25 | 0.23 | -0.16 | 0.48 | -0.55 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.30 | 0.19 | -1.12% | 1.58% | 12.5% |
| 2 | -0.15 | 0.15 | -0.53% | 0.82% | 6.5% |
| 5 | -0.16 | 0.09 | -0.54% | 0.61% | 4.8% |
| 10 | -0.25 | -0.02 | -0.82% | 0.50% | 4.0% |
| 20 | -0.35 | -0.15 | -1.14% | 0.41% | 3.3% |
| 40 | -0.41 | -0.22 | -1.29% | 0.35% | 2.8% |
| 60 | -0.43 | -0.25 | -1.34% | 0.32% | 2.6% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.13 | -0.14 | -0.14 | -0.15 | -0.16 | -0.17 | -0.15 | -0.16 | -0.16 | -0.15 | -0.15 | -0.14 | -0.16 | -0.16 | -0.17 | -0.15 | -0.15 | -0.15 | -0.17 | -0.17 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=2).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.06 | 0.99 | 0.31 | 0.99 | 0.31 | 1.20 | 0.81 |
| 2013 | -0.14 | 0.16 | -0.57 | 0.16 | -0.57 | -0.14 | -0.57 |
| 2014 | 0.02 | -0.66 | -1.38 | -0.66 | -1.38 | -0.70 | -1.12 |
| 2015 | -0.38 | -0.98 | -1.46 | -0.98 | -1.46 | -1.16 | -1.45 |
| 2016 | -0.11 | 0.59 | -0.06 | 0.59 | -0.06 | 0.46 | 0.08 |
| 2017 | -0.23 | -0.49 | -1.08 | -0.49 | -1.08 | -0.44 | -0.80 |
| 2018 | -0.22 | -1.59 | -2.09 | -1.59 | -2.09 | -1.57 | -1.86 |
| 2019 | -0.02 | 1.00 | 0.43 | 1.00 | 0.43 | 1.12 | 0.79 |
| 2020 | 0.00 | 1.33 | 1.04 | 1.33 | 1.04 | 1.32 | 1.12 |
| 2021 | -0.11 | 0.38 | -0.14 | 0.38 | -0.14 | 0.45 | 0.15 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.19

- Top 1% of name-days: 150% of the gross P&L (13% of the absolute contributions); top 10 names: -61%.
- Returns clipped at ±30%: gross Sharpe 0.18 (return a year 0.67% against 0.70%).
- Against the market: long side 1.52% a year (Sharpe 0.55), short side -0.84% (Sharpe -0.29; positive = its names lagged the market); long share 222%. Raw: long 9.41%, short -8.71%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -28% | -0.19% | -0.14 | 0.22 |
| mid | 3% | 0.02% | 0.01 | 0.31 |
| high | 124% | 0.87% | 0.32 | 0.47 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| FLEX@2004-01-02 | FLEX | 0.213% | 30.3% | 1940 |
| VRTS@2009-01-02 | VRTS | -0.145% | -20.6% | 1526 |
| QCOM@2004-01-02 | QCOM | 0.141% | 20.1% | 1493 |
| RCII@2004-01-02 | RCII | -0.141% | -20.1% | 263 |
| CDN@2004-01-02 | CDNS | -0.134% | -19.1% | 1630 |
| DXC@2017-04-03 | DXC | -0.131% | -18.7% | 513 |
| QDEL@2004-01-02 | QDEL | 0.126% | 18.0% | 670 |
| UEIC@2004-01-02 | UEIC | -0.122% | -17.4% | 2004 |
| VSI@2009-10-28 | VSI | -0.119% | -17.0% | 400 |
| HTI@2004-11-01 | HALO | -0.118% | -16.8% | 401 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2013-08-15 | VLTR@2004-07-29 | VLTR | 0.01171 | 54.8% | 0.6416% | 9.1% |  |
| 2018-04-10 | PAY@2005-04-29 | PAY | 0.01197 | 51.9% | 0.6210% | 8.9% |  |
| 2020-03-16 | EXTN@2015-11-04 | EXTN | 0.01708 | -35.2% | -0.6006% | -8.6% |  |
| 2015-02-11 | PIR@2004-01-02 | PIR | 0.02378 | -24.3% | -0.5787% | -8.2% |  |
| 2020-03-19 | HCA@2011-03-10 | HCA | 0.02031 | 22.6% | 0.4581% | 6.5% |  |
| 2021-06-18 | CAP@2007-05-16 | CAI | -0.00973 | 46.9% | -0.4560% | -6.5% |  |
| 2020-03-13 | EXTN@2015-11-04 | EXTN | 0.00771 | 55.7% | 0.4295% | 6.1% |  |
| 2020-11-09 | WAL@2005-06-30 | WAL | -0.01782 | 23.6% | -0.4212% | -6.0% |  |
| 2020-03-19 | MTG@2004-01-02 | MTG | 0.01624 | 25.2% | 0.4096% | 5.8% |  |
| 2020-03-24 | YUM@2004-01-02 | YUM | 0.01736 | 23.2% | 0.4037% | 5.8% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.08 | -0.15 | -0.17 |

## Trials

Trials in this window, every evaluation counted: **57,248**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
