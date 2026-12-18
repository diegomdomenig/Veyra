# r2_xs11_unfiled_news_move__z25

As (ii) with |z[k]| >= 2.5.

Family XS, catalogue idea XS11; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.83** |
| Sharpe, gross, unsmoothed | 0.83 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.71 / 0.71 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.84 / 0.84 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 34% / 14% / 56% |
| rank IC (1 session ahead), mean | 0.0009 |
| IC information ratio, annualised | 0.67 |
| IC t-stat (Newey-West, 10 lags) | 0.59 |
| years with positive IC | 30% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0110 / 0.98 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.29 |
| best-net smoothing half-life (sessions) | 0 |
| Sharpe, gross, best-net half-life | 0.83 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.68 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.68 |
| Sharpe, net, traded one session later | 0.45 |
| Sharpe, net of the cost model ($100M) | -1.01 |
| annual return, net of 5 bps | 2.23% |
| daily turnover | 3.8% |
| cost-model cost a year | 6.38% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.34% / 1.39% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 6% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.68.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.83 | 0.32 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.83 | 0.32 |
| residual Sharpe after momentum and reversal | 0.71 | 0.14 |
| Sharpe, gross, returns clipped at ±30% | 0.84 | 0.22 |
| rank IC x 100 | 0.09 | 0.01 |
| IC t-stat | 0.59 | 0.04 |
| P&L t-stat, gross, unsmoothed | 2.29 | 0.97 |
| Sharpe, gross, best-net half-life | 0.83 | 0.32 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.68 | 0.16 |
| best-net half-life | 0 | 0 |
| style R² | 0.04 | 0.10 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.83 | **0.71** | -0.01 | 0.15 | 0.03 |
| unsmoothed (h0) | 0.83 | 0.71 | -0.01 | 0.15 | 0.03 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.04 | 0.07 | -0.00 | -0.05 | 0.05 | 0.06 | -0.02 | -0.16 | -0.00 | 0.01 | 0.00 | 0.06 | 0.06 | -0.00 | 0.02 | 0.04 | 0.47 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.68 | 0.83 | 2.23% | 0.48% | 3.8% |
| 2 | 0.51 | 0.62 | 1.95% | 0.40% | 3.1% |
| 5 | 0.41 | 0.49 | 1.96% | 0.37% | 3.0% |
| 10 | 0.58 | 0.66 | 3.00% | 0.37% | 2.9% |
| 20 | 0.56 | 0.64 | 3.41% | 0.40% | 3.1% |
| 40 | 0.19 | 0.27 | 1.32% | 0.43% | 3.4% |
| 60 | 0.22 | 0.30 | 1.51% | 0.44% | 3.5% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.09 | -0.06 | 0.05 | 0.23 | -0.08 | -0.11 | -0.21 | -0.04 | -0.08 | -0.27 | 0.04 | 0.01 | -0.01 | 0.26 | 0.39 | 0.41 | 0.22 | 0.00 | 0.34 | 0.04 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=0).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | nan | n/a | n/a | n/a | n/a | n/a | n/a |
| 2013 | -0.24 | 1.00 | 0.96 | 1.00 | 0.96 | 1.00 | 0.96 |
| 2014 | -0.30 | 0.65 | 0.32 | 0.65 | 0.32 | 0.65 | 0.32 |
| 2015 | -0.24 | 0.01 | -0.45 | 0.01 | -0.45 | 0.01 | -0.45 |
| 2016 | 0.79 | 0.67 | 0.48 | 0.67 | 0.48 | 0.67 | 0.48 |
| 2017 | -0.05 | 0.04 | -0.14 | 0.04 | -0.14 | 0.04 | -0.14 |
| 2018 | 1.55 | 0.56 | 0.34 | 0.56 | 0.34 | 0.56 | 0.34 |
| 2019 | nan | n/a | n/a | n/a | n/a | n/a | n/a |
| 2020 | 0.26 | 2.41 | 2.29 | 2.41 | 2.29 | 2.41 | 2.29 |
| 2021 | -0.01 | 1.27 | 1.22 | 1.27 | 1.22 | 1.27 | 1.22 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.83

- Top 1% of name-days: 34% of the gross P&L (14% of the absolute contributions); top 10 names: 56%.
- Returns clipped at ±30%: gross Sharpe 0.84 (return a year 2.26% against 2.72%).
- Against the market: long side 1.34% a year (Sharpe 0.58), short side 1.39% (Sharpe 0.54; positive = its names lagged the market); long share 49%. Raw: long 2.34%, short 0.38%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 22% | 0.59% | 0.48 | 0.01 |
| mid | 53% | 1.46% | 0.60 | 0.01 |
| high | 25% | 0.68% | 0.32 | 0.03 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ALLK@2018-07-19 | ALLK | 0.572% | 21.0% | 2 |
| PII@2004-01-02 | PII | 0.263% | 9.7% | 15 |
| NVAX@2004-01-02 | NVAX | 0.192% | 7.0% | 4 |
| OCGN@2019-09-30 | OCGN | 0.188% | 6.9% | 1 |
| BMY@2004-01-02 | BMY | -0.183% | -6.7% | 17 |
| SSRI@2004-01-02 | SSRI | 0.174% | 6.4% | 17 |
| STL@2004-01-02 | STL | 0.169% | 6.2% | 4 |
| MNK@2013-07-01 | MNK | -0.162% | -5.9% | 5 |
| HUM@2004-01-02 | HUM | 0.162% | 5.9% | 12 |
| OCN@2004-01-02 | OCN | 0.152% | 5.6% | 3 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-12-22 | ALLK@2018-07-19 | ALLK | -0.06442 | -89.9% | 5.7889% | 21.3% | yes |
| 2020-03-19 | DXC@2017-04-03 | DXC | 0.07807 | 33.9% | 2.6500% | 9.7% |  |
| 2020-03-16 | MCO@2004-01-02 | MCO | -0.16711 | -13.0% | 2.1701% | 8.0% |  |
| 2016-11-29 | MNK@2013-07-01 | MNK | 0.23564 | -9.1% | -2.1452% | -7.9% |  |
| 2021-11-01 | OCGN@2019-09-30 | OCGN | 0.10402 | 18.1% | 1.8802% | 6.9% |  |
| 2020-03-18 | STL@2004-01-02 | STL | -0.08297 | -21.2% | 1.7592% | 6.5% |  |
| 2020-03-24 | AER@2006-11-21 | AER | 0.04782 | 33.8% | 1.6186% | 6.0% |  |
| 2020-03-19 | STL@2004-01-02 | STL | -0.08751 | 18.4% | -1.6101% | -5.9% |  |
| 2020-03-16 | ACN@2004-01-02 | ACN | 0.18147 | -8.4% | -1.5225% | -5.6% |  |
| 2020-03-16 | LGND@2004-01-02 | LGND | -0.06843 | -22.2% | 1.5177% | 5.6% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.13 | 0.27 | 0.11 |

## Trials

Trials in this window, every evaluation counted: **16,816**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
