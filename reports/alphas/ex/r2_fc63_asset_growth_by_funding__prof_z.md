# r2_fc63_asset_growth_by_funding__prof_z

__prof with a winsorised z-score.

Family FU-C, catalogue idea FC63; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **-0.10** |
| Sharpe, gross, unsmoothed | -0.10 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | -0.23 / -0.23 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | -0.11 / -0.11 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 544% / 18% / -64% |
| rank IC (1 session ahead), mean | 0.0032 |
| IC information ratio, annualised | 1.63 |
| IC t-stat (Newey-West, 10 lags) | 4.96 |
| years with positive IC | 80% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0038 / 3.66 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.33 |
| best-net smoothing half-life (sessions) | 0 |
| Sharpe, gross, best-net half-life | -0.10 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.43 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.43 |
| Sharpe, net, traded one session later | -0.58 |
| Sharpe, net of the cost model ($100M) | -0.88 |
| annual return, net of 5 bps | -1.01% |
| daily turnover | 4.1% |
| cost-model cost a year | 1.57% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -0.10% / -0.14% |
| beta to the equal-weighted market | -0.02 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.96.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | -0.10 | -0.19 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | -0.10 | -0.19 |
| residual Sharpe after momentum and reversal | -0.23 | -0.20 |
| Sharpe, gross, returns clipped at ±30% | -0.11 | -0.20 |
| rank IC x 100 | 0.32 | 0.26 |
| IC t-stat | 4.96 | 3.88 |
| P&L t-stat, gross, unsmoothed | -0.33 | -0.62 |
| Sharpe, gross, best-net half-life | -0.10 | -0.19 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.43 | -0.46 |
| best-net half-life | 0 | 0 |
| style R² | 0.22 | 0.28 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | -0.10 | **-0.23** | 0.19 | -0.02 | 0.14 |
| unsmoothed (h0) | -0.10 | -0.23 | 0.19 | -0.02 | 0.14 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.15 | -0.17 | 0.12 | -0.01 | -0.00 | -0.00 | 0.31 | 0.02 | 0.16 | 0.04 | -0.21 | -0.27 | -0.10 | -0.37 | 0.14 | 0.22 | -0.42 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.43 | -0.10 | -1.01% | 0.52% | 4.1% |
| 2 | -0.55 | -0.26 | -1.30% | 0.42% | 3.4% |
| 5 | -0.61 | -0.34 | -1.44% | 0.39% | 3.1% |
| 10 | -0.65 | -0.38 | -1.49% | 0.36% | 2.9% |
| 20 | -0.65 | -0.40 | -1.47% | 0.33% | 2.6% |
| 40 | -0.59 | -0.33 | -1.27% | 0.30% | 2.4% |
| 60 | -0.51 | -0.25 | -1.06% | 0.29% | 2.3% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.32 | 0.28 | 0.28 | 0.27 | 0.26 | 0.26 | 0.26 | 0.27 | 0.26 | 0.25 | 0.26 | 0.27 | 0.26 | 0.25 | 0.26 | 0.27 | 0.26 | 0.26 | 0.26 | 0.25 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=0).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.21 | -0.69 | -1.12 | -0.69 | -1.12 | -0.69 | -1.12 |
| 2013 | -0.08 | -0.44 | -0.88 | -0.44 | -0.88 | -0.44 | -0.88 |
| 2014 | 0.26 | 1.07 | 0.68 | 1.07 | 0.68 | 1.07 | 0.68 |
| 2015 | 0.62 | 0.34 | 0.04 | 0.34 | 0.04 | 0.34 | 0.04 |
| 2016 | 0.16 | -0.21 | -0.50 | -0.21 | -0.50 | -0.21 | -0.50 |
| 2017 | 0.64 | -1.11 | -1.56 | -1.11 | -1.56 | -1.11 | -1.56 |
| 2018 | 0.54 | 0.91 | 0.57 | 0.91 | 0.57 | 0.91 | 0.57 |
| 2019 | -0.18 | -2.28 | -2.62 | -2.28 | -2.62 | -2.28 | -2.62 |
| 2020 | 0.44 | 0.58 | 0.34 | 0.58 | 0.34 | 0.58 | 0.34 |
| 2021 | 0.55 | 0.02 | -0.28 | 0.02 | -0.28 | 0.02 | -0.28 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe -0.10

- Top 1% of name-days: 544% of the gross P&L (18% of the absolute contributions); top 10 names: -64%.
- Returns clipped at ±30%: gross Sharpe -0.11 (return a year -0.25% against -0.25%).
- Against the market: long side -0.10% a year (Sharpe -0.04), short side -0.14% (Sharpe -0.07; positive = its names lagged the market); long share 42%. Raw: long 7.77%, short -8.02%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 57% | -0.14% | -0.11 | 0.27 |
| mid | 105% | -0.26% | -0.17 | 0.36 |
| high | -63% | 0.16% | 0.12 | 0.37 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ETSY@2015-04-16 | ETSY | -0.166% | 67.2% | 918 |
| ADPT@2014-06-25 | ADPT | -0.134% | 54.2% | 420 |
| FLGT@2016-09-29 | FLGT | 0.127% | -51.1% | 354 |
| ALGN@2004-01-02 | ALGN | 0.122% | -49.4% | 2310 |
| REGI@2012-01-19 | REGI | 0.115% | -46.5% | 1236 |
| EXXI@2007-08-01 | EXXI | 0.094% | -37.9% | 579 |
| MKTX@2004-11-05 | MKTX | 0.086% | -34.7% | 2170 |
| MRNA@2018-12-07 | MRNA | -0.084% | 33.8% | 165 |
| TMHC@2013-04-10 | TMHC | -0.080% | 32.2% | 902 |
| TWP@2004-01-02 | TREX | 0.079% | -31.9% | 1756 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2018-10-30 | ESIO@2004-01-02 | ESIO | 0.00702 | 91.1% | 0.6396% | -25.9% |  |
| 2016-11-02 | ADPT@2014-06-25 | ADPT | 0.00728 | -68.0% | -0.4953% | 20.0% |  |
| 2019-08-07 | CBM@2004-01-02 | CBM | -0.00871 | 47.1% | -0.4105% | 16.6% |  |
| 2020-02-20 | AMHC@2004-01-02 | TVTY | -0.00870 | -45.5% | 0.3957% | -16.0% |  |
| 2021-04-13 | NVCR@2015-10-02 | NVCR | -0.00740 | 49.6% | -0.3675% | 14.9% |  |
| 2020-03-19 | UCO@2004-01-02 | AROC | 0.00541 | 66.2% | 0.3581% | -14.5% |  |
| 2020-09-08 | CODX@2017-07-12 | CODX | -0.00841 | 42.0% | -0.3530% | 14.3% |  |
| 2019-05-09 | TEN@2004-01-02 | TEN | -0.00872 | -37.5% | 0.3269% | -13.2% |  |
| 2016-03-22 | AKN@2004-11-24 | AKRX | -0.00788 | 40.6% | -0.3198% | 12.9% |  |
| 2016-03-15 | VRX@2004-01-02 | VRX | -0.00604 | -51.5% | 0.3107% | -12.6% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.31 | 0.35 | 0.32 |

## Trials

Trials in this window, every evaluation counted: **88,377**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
