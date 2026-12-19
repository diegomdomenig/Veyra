# r2_nw78_same_article_laggard__leg

As main on legal-channel articles only (variant c).

Family NW, catalogue idea NW78; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.17** |
| Sharpe, gross, unsmoothed | -0.04 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.10 / -0.08 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.15 / -0.05 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 278% / 44% / 238% |
| rank IC (1 session ahead), mean | 0.0028 |
| IC information ratio, annualised | 0.38 |
| IC t-stat (Newey-West, 10 lags) | 0.57 |
| years with positive IC | 60% |
| share of names scored exactly 0 (sparse above 50%) | 100% |
| event IC (scored names only), mean / t-stat | n/a / n/a |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.13 |
| best-net smoothing half-life (sessions) | 40 |
| Sharpe, gross, best-net half-life | 0.17 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.01 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.01 |
| Sharpe, net, traded one session later | -0.03 |
| Sharpe, net of the cost model ($100M) | -0.23 |
| annual return, net of 5 bps | -0.05% |
| daily turnover | 3.6% |
| cost-model cost a year | 1.30% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.16% / 0.46% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 23% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.92.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.17 | 0.32 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | -0.04 | 0.05 |
| residual Sharpe after momentum and reversal | 0.10 | 0.26 |
| Sharpe, gross, returns clipped at ±30% | 0.15 | 0.32 |
| rank IC x 100 | 0.28 | -0.12 |
| IC t-stat | 0.57 | -0.41 |
| P&L t-stat, gross, unsmoothed | -0.13 | 0.16 |
| Sharpe, gross, best-net half-life | 0.17 | 0.32 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.01 | 0.20 |
| best-net half-life | 40 | 60 |
| style R² | 0.03 | 0.07 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.17 | **0.10** | -0.00 | 0.10 | 0.01 |
| unsmoothed (h0) | -0.04 | -0.08 | 0.00 | 0.07 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.03 | -0.02 | 0.01 | 0.02 | 0.03 | -0.04 | -0.03 | -0.10 | -0.01 | 0.07 | 0.01 | 0.03 | -0.01 | 0.02 | -0.02 | 0.03 | -0.05 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.43 | -0.04 | -2.44% | 2.14% | 17.0% |
| 2 | -0.31 | -0.01 | -1.96% | 1.77% | 14.0% |
| 5 | -0.33 | -0.11 | -2.41% | 1.48% | 11.7% |
| 10 | -0.16 | 0.03 | -1.05% | 1.05% | 8.4% |
| 20 | -0.04 | 0.14 | -0.19% | 0.64% | 5.1% |
| 40 | -0.01 | 0.17 | -0.05% | 0.45% | 3.6% |
| 60 | -0.01 | 0.17 | -0.04% | 0.42% | 3.3% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.28 | 0.30 | 0.29 | 0.17 | -0.02 | -0.00 | -0.18 | -0.58 | -0.08 | -0.24 | -0.10 | 0.03 | 0.64 | 0.30 | 0.45 | 0.10 | 0.40 | -0.01 | -0.26 | 0.25 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=40).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -1.52 | 2.66 | 2.45 | 0.12 | -0.42 | 2.65 | 2.43 |
| 2013 | -0.41 | 1.17 | 0.92 | 0.48 | -0.35 | 1.29 | 1.03 |
| 2014 | 1.61 | -1.04 | -1.32 | 1.76 | 1.36 | -0.85 | -1.13 |
| 2015 | -0.06 | -2.19 | -2.42 | -0.74 | -1.06 | -2.10 | -2.31 |
| 2016 | 0.85 | -0.12 | -0.32 | -0.26 | -1.24 | -0.13 | -0.32 |
| 2017 | -0.45 | -0.96 | -1.22 | -0.58 | -1.45 | -1.03 | -1.28 |
| 2018 | 2.38 | 0.15 | -0.07 | 0.04 | -0.55 | 0.09 | -0.12 |
| 2019 | 0.13 | -0.91 | -1.06 | 0.18 | -0.58 | -1.03 | -1.17 |
| 2020 | 0.50 | -0.10 | -0.28 | -1.13 | -1.20 | 0.28 | 0.11 |
| 2021 | 0.11 | 1.85 | 1.73 | 0.12 | -0.39 | 1.84 | 1.71 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.17

- Top 1% of name-days: 278% of the gross P&L (44% of the absolute contributions); top 10 names: 238%.
- Returns clipped at ±30%: gross Sharpe 0.15 (return a year 0.53% against 0.62%).
- Against the market: long side 0.31% a year (Sharpe 0.10), short side 0.29% (Sharpe 0.09; positive = its names lagged the market); long share 51%. Raw: long 8.18%, short -7.55%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -165% | -1.03% | -0.58 | 0.20 |
| mid | -138% | -0.87% | -0.42 | 0.21 |
| high | 404% | 2.52% | 0.81 | 0.59 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| WKHS@2016-01-07 | WKHS | 0.602% | 96.3% | 352 |
| ZS@2018-03-16 | ZS | 0.526% | 84.1% | 708 |
| BAC@2004-01-02 | BAC | 0.514% | 82.2% | 2517 |
| SNAP@2017-03-02 | SNAP | 0.484% | 77.4% | 948 |
| PFSI@2013-05-09 | PFSI | -0.416% | -66.6% | 588 |
| MA@2006-05-25 | MA | 0.344% | 55.1% | 2517 |
| TSLA@2010-06-29 | TSLA | 0.311% | 49.7% | 2517 |
| CRSP@2016-10-19 | CRSP | -0.307% | -49.2% | 948 |
| TPB@2016-05-11 | TPB | -0.301% | -48.2% | 591 |
| ACOR@2006-02-10 | ACOR | -0.268% | -42.9% | 1929 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-06-03 | WKHS@2016-01-07 | WKHS | -0.09670 | 28.2% | -2.7280% | -43.7% |  |
| 2021-06-02 | WKHS@2016-01-07 | WKHS | -0.09669 | 19.6% | -1.8977% | -30.4% |  |
| 2021-05-10 | WKHS@2016-01-07 | WKHS | -0.09637 | -14.9% | 1.4395% | 23.1% |  |
| 2021-04-16 | WKHS@2016-01-07 | WKHS | -0.10544 | 13.6% | -1.4301% | -22.9% |  |
| 2016-01-15 | AVII@2004-01-02 | SRPT | 0.02275 | -54.9% | -1.2478% | -20.0% |  |
| 2019-02-25 | CRSP@2016-10-19 | CRSP | -0.04795 | 25.2% | -1.2082% | -19.4% |  |
| 2021-05-06 | WKHS@2016-01-07 | WKHS | -0.09659 | -12.5% | 1.2052% | 19.3% |  |
| 2021-05-26 | WKHS@2016-01-07 | WKHS | -0.09658 | 12.2% | -1.1747% | -18.8% |  |
| 2019-10-29 | PCG@2004-01-02 | PCG | 0.03619 | 32.4% | 1.1713% | 18.8% |  |
| 2019-10-10 | PCG@2004-01-02 | PCG | 0.03935 | -29.1% | -1.1432% | -18.3% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.04

- Top 1% of name-days: 202% of the gross P&L (46% of the absolute contributions); top 10 names: 217%.
- Returns clipped at ±30%: gross Sharpe -0.05 (return a year -0.27% against -0.24%).
- Against the market: long side 2.09% a year (Sharpe 0.66), short side -2.36% (Sharpe -0.46; positive = its names lagged the market); long share -754%. Raw: long 5.60%, short -5.84%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -240% | 0.58% | 0.30 | 0.06 |
| mid | 708% | -1.70% | -0.40 | 0.05 |
| high | -368% | 0.88% | 0.25 | 0.12 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| FEYE@2013-09-20 | MNDT | -1.276% | 531.1% | 386 |
| ACTG@2004-01-02 | ACTG | 0.545% | -227.0% | 268 |
| SOLR@2008-07-24 |  | 0.528% | -219.8% | 162 |
| UAUA@2006-02-02 | UAL | 0.370% | -154.1% | 591 |
| SNAP@2017-03-02 | SNAP | -0.364% | 151.5% | 186 |
| MYL@2004-01-02 | MYL | -0.344% | 143.3% | 547 |
| AMZN@2004-01-02 | AMZN | 0.340% | -141.7% | 591 |
| LUV@2004-01-02 | LUV | -0.315% | 130.9% | 591 |
| TSN@2004-01-02 | TSN | -0.305% | 127.1% | 591 |
| VHC@2007-12-26 | VHC | 0.298% | -123.9% | 250 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-12-18 | FEYE@2013-09-20 | FEYE | -0.35723 | 33.7% | -12.0484% | 502.1% |  |
| 2014-10-16 | SOLR@2008-07-24 |  | -0.09488 | -55.0% | 5.2185% | -217.5% |  |
| 2014-10-24 | ACTG@2004-01-02 | ACTG | 0.37829 | 9.5% | 3.6039% | -150.2% |  |
| 2015-10-06 | AVII@2004-01-02 | SRPT | 0.36948 | -9.1% | -3.3509% | 139.6% |  |
| 2013-07-17 | UAUA@2006-02-02 | UAL | 0.30807 | 8.1% | 2.5014% | -104.2% |  |
| 2012-07-27 | VHC@2007-12-26 | VHC | -0.23574 | -10.3% | 2.4339% | -101.4% |  |
| 2018-11-19 | SNAP@2017-03-02 | SNAP | 0.33286 | -6.8% | -2.2567% | 94.0% |  |
| 2020-03-02 | TSLA@2010-06-29 | TSLA | 0.18506 | 11.3% | 2.0953% | -87.3% |  |
| 2020-03-05 | TIVO@2004-01-02 | TIVO | 0.29414 | -7.0% | -2.0675% | 86.2% |  |
| 2021-03-11 | WKHS@2016-01-07 | WKHS | -0.20615 | 9.8% | -2.0175% | 84.1% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.47 | -0.11 | 0.15 |

## Trials

Trials in this window, every evaluation counted: **86,263**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
