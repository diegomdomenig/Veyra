# r2_ea2_surp_in_surprise__ez_edlate

EA2 DIAGNOSTIC (decision 2, not tradable): the usual surprise (__ez) on records last edited more than two years after the release.

Family EA, catalogue idea EA2; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=20)** | **0.90** |
| Sharpe, gross, unsmoothed | -0.09 |
| Sharpe, gross, after momentum and reversal (h=20 / h0) | 0.88 / -0.12 |
| Sharpe, gross, returns clipped at ±30% (h=20 / h0) | 0.90 / -0.09 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 54% / 35% / -4% |
| rank IC (1 session ahead), mean | 0.0002 |
| IC information ratio, annualised | 0.13 |
| IC t-stat (Newey-West, 10 lags) | 0.39 |
| years with positive IC | 30% |
| share of names scored exactly 0 (sparse above 50%) | 7% |
| event IC (scored names only), mean / t-stat | 0.0006 / 0.34 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.29 |
| best-net smoothing half-life (sessions) | 20 |
| Sharpe, gross, best-net half-life | 0.90 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.63 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.63 |
| Sharpe, net, traded one session later | 0.60 |
| Sharpe, net of the cost model ($100M) | 0.27 |
| annual return, net of 5 bps | 1.65% |
| daily turnover | 3.8% |
| cost-model cost a year | 1.42% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.44% / 1.93% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 96% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.85.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.90 | 1.06 |
| best-gross half-life | 20 | 20 |
| Sharpe, gross, unsmoothed | -0.09 | -0.07 |
| residual Sharpe after momentum and reversal | 0.88 | 1.20 |
| Sharpe, gross, returns clipped at ±30% | 0.90 | 1.10 |
| rank IC x 100 | 0.02 | 0.09 |
| IC t-stat | 0.39 | 1.77 |
| P&L t-stat, gross, unsmoothed | -0.29 | -0.22 |
| Sharpe, gross, best-net half-life | 0.90 | 1.06 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.63 | 0.86 |
| best-net half-life | 20 | 20 |
| style R² | 0.04 | 0.23 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=20) | 0.90 | **0.88** | 0.06 | -0.01 | 0.01 |
| unsmoothed (h0) | -0.09 | -0.12 | 0.07 | 0.00 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.05 | -0.05 | -0.09 | 0.11 | -0.01 | -0.01 | 0.08 | 0.05 | 0.10 | 0.02 | -0.06 | -0.08 | 0.03 | -0.04 | 0.05 | 0.04 | 0.60 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.86 | -0.09 | -3.07% | 2.52% | 20.0% |
| 2 | -0.33 | 0.21 | -1.06% | 1.50% | 11.9% |
| 5 | 0.22 | 0.64 | 0.63% | 0.96% | 7.6% |
| 10 | 0.53 | 0.86 | 1.41% | 0.65% | 5.2% |
| 20 | 0.63 | 0.90 | 1.65% | 0.48% | 3.8% |
| 40 | 0.57 | 0.82 | 1.46% | 0.39% | 3.1% |
| 60 | 0.51 | 0.75 | 1.29% | 0.36% | 2.8% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.02 | 0.05 | 0.05 | 0.04 | 0.04 | 0.03 | 0.07 | 0.08 | 0.09 | 0.08 | 0.08 | 0.10 | 0.11 | 0.09 | 0.13 | 0.13 | 0.13 | 0.14 | 0.15 | 0.12 |

## By year

Sharpe gross / net at the best-gross half-life (h=20), unsmoothed (h0) and at the best-net half-life (h=20).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.07 | 0.06 | -0.57 | 1.55 | -0.08 | 0.06 | -0.57 |
| 2013 | -0.00 | 0.69 | -0.15 | -0.70 | -3.22 | 0.69 | -0.15 |
| 2014 | 0.32 | 1.71 | 1.18 | 1.78 | 0.30 | 1.71 | 1.18 |
| 2015 | 0.26 | 1.55 | 1.18 | 0.29 | -0.51 | 1.55 | 1.18 |
| 2016 | -0.20 | 0.70 | 0.38 | -0.76 | -1.55 | 0.70 | 0.38 |
| 2017 | -0.03 | 1.33 | 1.09 | -0.42 | -1.14 | 1.33 | 1.09 |
| 2018 | 0.20 | 1.13 | 0.85 | 1.10 | 0.34 | 1.13 | 0.85 |
| 2019 | -0.02 | 0.66 | 0.42 | 0.05 | -0.72 | 0.66 | 0.42 |
| 2020 | -0.14 | 0.37 | 0.16 | -1.36 | -1.92 | 0.37 | 0.16 |
| 2021 | -0.18 | 1.57 | 1.38 | -0.19 | -0.75 | 1.57 | 1.38 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=20), gross Sharpe 0.90

- Top 1% of name-days: 54% of the gross P&L (35% of the absolute contributions); top 10 names: -4%.
- Returns clipped at ±30%: gross Sharpe 0.90 (return a year 2.26% against 2.37%).
- Against the market: long side 0.44% a year (Sharpe 0.19), short side 1.93% (Sharpe 0.75; positive = its names lagged the market); long share 19%. Raw: long 7.74%, short -5.37%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 58% | 1.38% | 0.72 | 0.29 |
| mid | 7% | 0.16% | 0.10 | 0.30 |
| high | 35% | 0.82% | 0.48 | 0.38 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| TSLA@2010-06-29 | TSLA | -0.252% | -10.7% | 2374 |
| MWK@2019-06-12 | ATER | 0.245% | 10.4% | 169 |
| BLDR@2005-06-22 | BLDR | 0.219% | 9.3% | 1595 |
| CVNA@2017-04-28 | CVNA | -0.216% | -9.1% | 903 |
| TSE@2014-06-12 | TSE | -0.209% | -8.8% | 1469 |
| BLDP@2004-01-02 | BLDP | -0.208% | -8.8% | 525 |
| VRM@2020-06-09 | VRM | -0.202% | -8.5% | 149 |
| NVDA@2004-01-02 | NVDA | 0.195% | 8.2% | 2426 |
| SHOP@2015-05-21 | SHOP | 0.176% | 7.4% | 1407 |
| ANET@2014-06-06 | ANET | 0.168% | 7.1% | 1660 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2017-12-27 | WATT@2014-03-28 | WATT | -0.00988 | 168.1% | -1.6603% | -7.0% |  |
| 2020-03-19 | NCMI@2007-02-08 | NCMI | 0.01318 | 62.4% | 0.8219% | 3.5% |  |
| 2021-01-25 | AXK@2004-01-02 | AXDX | 0.01686 | 47.6% | 0.8028% | 3.4% |  |
| 2020-09-08 | CRBP@2015-04-16 | CRBP | -0.00930 | -75.9% | 0.7060% | 3.0% |  |
| 2020-03-09 | NOI@2004-01-02 | NOV | -0.02194 | -29.0% | 0.6354% | 2.7% |  |
| 2021-01-19 | DTIL@2019-03-28 | DTIL | 0.02071 | 29.6% | 0.6121% | 2.6% |  |
| 2021-03-01 | ATNX@2017-06-14 | ATNX | -0.01026 | -54.9% | 0.5628% | 2.4% |  |
| 2021-11-05 | BLUE@2013-06-19 | BLUE | -0.01151 | -47.8% | 0.5505% | 2.3% |  |
| 2021-01-28 | AXK@2004-01-02 | AXDX | 0.01629 | -31.1% | -0.5068% | -2.1% |  |
| 2017-09-26 | AXON@2015-06-11 | AXON | -0.00684 | -73.9% | 0.5053% | 2.1% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.09

- Top 1% of name-days: 134% of the gross P&L (23% of the absolute contributions); top 10 names: 202%.
- Returns clipped at ±30%: gross Sharpe -0.09 (return a year -0.31% against -0.32%).
- Against the market: long side -0.56% a year (Sharpe -0.17), short side 0.24% (Sharpe 0.07; positive = its names lagged the market); long share 177%. Raw: long 6.64%, short -6.96%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -186% | 0.59% | 0.24 | 0.29 |
| mid | 222% | -0.70% | -0.32 | 0.29 |
| high | 64% | -0.20% | -0.09 | 0.38 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| MSTR@2004-01-02 | MSTR | -0.389% | 123.1% | 1637 |
| MVG@2007-07-09 | MAG | 0.349% | -110.5% | 268 |
| BLDP@2004-01-02 | BLDP | -0.291% | 92.2% | 310 |
| TSLA@2010-06-29 | TSLA | -0.274% | 86.7% | 1372 |
| NVTL@2004-01-02 | INSG | -0.264% | 83.6% | 330 |
| BTAI@2018-03-08 | BTAI | 0.236% | -74.7% | 306 |
| GPS@2004-01-02 | GPS | -0.222% | 70.2% | 1296 |
| PBYI@2012-10-19 | PBYI | 0.215% | -68.0% | 765 |
| FCEL@2004-01-02 | FCEL | 0.212% | -67.1% | 150 |
| TSE@2014-06-12 | TSE | -0.211% | 66.8% | 1003 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2017-12-27 | WATT@2014-03-28 | WATT | -0.01268 | 168.1% | -2.1310% | 67.5% |  |
| 2015-07-14 | VNCE@2013-11-22 | VNCE | 0.08970 | -18.7% | -1.6801% | 53.2% |  |
| 2021-02-08 | MSTR@2004-01-02 | MSTR | -0.04824 | 29.2% | -1.4066% | 44.6% |  |
| 2019-10-10 | CGC@2018-05-24 | CGC | -0.10900 | -10.6% | 1.1506% | -36.5% |  |
| 2021-02-09 | MSTR@2004-01-02 | MSTR | -0.04812 | 22.3% | -1.0720% | 34.0% |  |
| 2020-03-19 | NCMI@2007-02-08 | NCMI | 0.01678 | 62.4% | 1.0465% | -33.2% |  |
| 2021-02-10 | MSTR@2004-01-02 | MSTR | -0.04137 | -23.4% | 0.9701% | -30.7% |  |
| 2021-10-27 | UBSH@2004-01-02 | AUB | -0.15991 | -5.7% | 0.9067% | -28.7% |  |
| 2019-10-15 | CGC@2018-05-24 | CGC | -0.13220 | 6.6% | -0.8692% | 27.5% |  |
| 2019-07-10 | SGH@2017-05-24 | SGH | 0.03424 | 24.8% | 0.8497% | -26.9% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.01 | -0.04 | 0.06 |

## Trials

Trials in this window, every evaluation counted: **22,528**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
