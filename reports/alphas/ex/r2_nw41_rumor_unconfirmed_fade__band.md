# r2_nw41_rumor_unconfirmed_fade__band

Post-hoc: as main, 2% <= CAR(k-1, k) < 10% (pops of 10%+ did not fade in the ex event study).

Family NW, catalogue idea NW41; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=10)** | **0.57** |
| Sharpe, gross, unsmoothed | 0.51 |
| Sharpe, gross, after momentum and reversal (h=10 / h0) | 0.54 / 0.48 |
| Sharpe, gross, returns clipped at ±30% (h=10 / h0) | 0.64 / 0.62 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -140% / 31% / -95% |
| rank IC (1 session ahead), mean | 0.0002 |
| IC information ratio, annualised | 0.03 |
| IC t-stat (Newey-West, 10 lags) | 0.09 |
| years with positive IC | 60% |
| share of names scored exactly 0 (sparse above 50%) | 99% |
| event IC (scored names only), mean / t-stat | -0.0066 / -1.57 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.66 |
| best-net smoothing half-life (sessions) | 10 |
| Sharpe, gross, best-net half-life | 0.57 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.18 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.18 |
| Sharpe, net, traded one session later | 0.16 |
| Sharpe, net of the cost model ($100M) | -0.17 |
| annual return, net of 5 bps | 0.47% |
| daily turnover | 6.3% |
| cost-model cost a year | 1.71% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -0.65% / 2.17% |
| beta to the equal-weighted market | 0.02 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.78.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.57 | 0.61 |
| best-gross half-life | 10 | 5 |
| Sharpe, gross, unsmoothed | 0.51 | 0.55 |
| residual Sharpe after momentum and reversal | 0.54 | 0.67 |
| Sharpe, gross, returns clipped at ±30% | 0.64 | 0.70 |
| rank IC x 100 | 0.02 | -0.05 |
| IC t-stat | 0.09 | -0.32 |
| P&L t-stat, gross, unsmoothed | 1.66 | 1.87 |
| Sharpe, gross, best-net half-life | 0.57 | 0.60 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.18 | 0.34 |
| best-net half-life | 10 | 10 |
| style R² | 0.07 | 0.38 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=10) | 0.57 | **0.54** | -0.01 | 0.03 | 0.00 |
| unsmoothed (h0) | 0.51 | 0.48 | -0.02 | 0.05 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.12 | 0.13 | -0.04 | 0.05 | -0.10 | -0.14 | -0.01 | -0.06 | 0.01 | -0.01 | 0.06 | 0.07 | 0.09 | 0.00 | -0.02 | 0.07 | 0.16 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.18 | 0.51 | -0.63% | 2.15% | 17.1% |
| 2 | 0.05 | 0.55 | 0.15% | 1.37% | 10.9% |
| 5 | 0.12 | 0.57 | 0.36% | 1.05% | 8.3% |
| 10 | 0.18 | 0.57 | 0.47% | 0.79% | 6.3% |
| 20 | 0.13 | 0.47 | 0.31% | 0.57% | 4.6% |
| 40 | -0.06 | 0.24 | -0.15% | 0.44% | 3.5% |
| 60 | -0.23 | 0.06 | -0.52% | 0.39% | 3.1% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.02 | -0.01 | 0.01 | -0.03 | -0.01 | -0.01 | -0.03 | -0.04 | -0.05 | -0.06 | -0.08 | -0.07 | -0.08 | -0.03 | -0.03 | -0.03 | -0.01 | -0.02 | -0.05 | -0.06 |

## By year

Sharpe gross / net at the best-gross half-life (h=10), unsmoothed (h0) and at the best-net half-life (h=10).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.52 | 1.39 | 1.04 | 2.10 | 1.47 | 1.39 | 1.04 |
| 2013 | -0.32 | -0.28 | -0.62 | 0.24 | -0.36 | -0.28 | -0.62 |
| 2014 | 0.10 | 1.39 | 0.98 | 1.62 | 0.86 | 1.39 | 0.98 |
| 2015 | 0.23 | 1.19 | 0.71 | -0.13 | -0.94 | 1.19 | 0.71 |
| 2016 | -0.73 | 1.30 | 0.86 | 0.67 | -0.19 | 1.30 | 0.86 |
| 2017 | 0.57 | 2.20 | 1.71 | 1.40 | 0.57 | 2.20 | 1.71 |
| 2018 | 0.44 | -1.14 | -1.61 | -0.65 | -1.51 | -1.14 | -1.61 |
| 2019 | 0.59 | 1.04 | 0.55 | 1.10 | 0.24 | 1.04 | 0.55 |
| 2020 | 0.24 | -0.92 | -1.26 | -0.54 | -1.10 | -0.92 | -1.26 |
| 2021 | -0.44 | 0.35 | 0.03 | -0.23 | -0.77 | 0.35 | 0.03 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=10), gross Sharpe 0.57

- Top 1% of name-days: -140% of the gross P&L (31% of the absolute contributions); top 10 names: -95%.
- Returns clipped at ±30%: gross Sharpe 0.64 (return a year 1.62% against 1.51%).
- Against the market: long side -0.65% a year (Sharpe -0.40), short side 2.17% (Sharpe 0.72; positive = its names lagged the market); long share -43%. Raw: long 7.21%, short -5.69%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -73% | -1.10% | -0.82 | 0.17 |
| mid | 74% | 1.12% | 0.67 | 0.25 |
| high | 99% | 1.50% | 0.64 | 0.57 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| TSLA@2010-06-29 | TSLA | -0.576% | -38.1% | 2517 |
| AAPL@2004-01-02 | AAPL | -0.235% | -15.5% | 2517 |
| FB@2012-05-18 | FB | -0.202% | -13.4% | 2162 |
| LEAP@2005-06-29 |  | -0.187% | -12.4% | 564 |
| RIMM@2004-01-02 | BB | 0.174% | 11.5% | 2307 |
| NFLX@2004-01-02 | NFLX | -0.155% | -10.2% | 2517 |
| SOLR@2008-07-24 |  | 0.147% | 9.7% | 506 |
| PBF@2012-12-13 | PBF | -0.140% | -9.2% | 1974 |
| AMC@2013-12-18 | AMC | -0.128% | -8.5% | 1491 |
| AMZN@2004-01-02 | AMZN | -0.128% | -8.4% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2013-07-15 | LEAP@2005-06-29 | LEAP | -0.01395 | 112.4% | -1.5676% | -10.4% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | -0.01068 | 95.2% | -1.0168% | -6.7% |  |
| 2012-07-12 | SVU@2004-01-02 | SVU | -0.01549 | -49.1% | 0.7613% | 5.0% |  |
| 2018-02-14 | FOSL@2004-01-02 | FOSL | -0.00822 | 87.7% | -0.7212% | -4.8% |  |
| 2021-02-02 | AMC@2013-12-18 | AMC | -0.01556 | -41.2% | 0.6409% | 4.2% |  |
| 2012-04-19 | HGSI@2004-01-02 | HGSI | -0.00656 | 97.6% | -0.6405% | -4.2% |  |
| 2013-01-11 | DNDN@2004-01-02 | DNDN | -0.02568 | 21.0% | -0.5387% | -3.6% |  |
| 2021-02-23 | WKHS@2016-01-07 | WKHS | -0.01044 | -47.5% | 0.4953% | 3.3% |  |
| 2021-05-14 | FEAC@2020-04-27 | SKLZ | -0.04048 | 12.2% | -0.4953% | -3.3% |  |
| 2015-01-14 | RIMM@2004-01-02 | BBRY | -0.01587 | 29.7% | -0.4716% | -3.1% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.51

- Top 1% of name-days: -163% of the gross P&L (41% of the absolute contributions); top 10 names: -78%.
- Returns clipped at ±30%: gross Sharpe 0.62 (return a year 2.03% against 1.77%).
- Against the market: long side -0.44% a year (Sharpe -0.25), short side 2.21% (Sharpe 0.57; positive = its names lagged the market); long share -25%. Raw: long 7.40%, short -5.63%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -53% | -0.93% | -0.56 | 0.18 |
| mid | 62% | 1.10% | 0.54 | 0.25 |
| high | 90% | 1.60% | 0.53 | 0.57 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| TSLA@2010-06-29 | TSLA | -0.523% | -29.6% | 2514 |
| PLUG@2004-01-02 | PLUG | -0.367% | -20.8% | 439 |
| AMC@2013-12-18 | AMC | -0.244% | -13.8% | 1488 |
| AAPL@2004-01-02 | AAPL | -0.238% | -13.4% | 2514 |
| LEAP@2005-06-29 |  | -0.222% | -12.5% | 564 |
| SOLR@2008-07-24 |  | 0.192% | 10.9% | 506 |
| PENN@2004-01-02 | PENN | 0.174% | 9.9% | 2514 |
| SNAP@2017-03-02 | SNAP | -0.170% | -9.6% | 964 |
| SPOT@2018-04-03 | SPOT | 0.169% | 9.5% | 692 |
| NFLX@2004-01-02 | NFLX | -0.151% | -8.6% | 2514 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2013-07-15 | LEAP@2005-06-29 | LEAP | -0.02102 | 112.4% | -2.3629% | -13.4% |  |
| 2021-01-07 | PLUG@2004-01-02 | PLUG | -0.04321 | 35.1% | -1.5173% | -8.6% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | -0.01344 | 95.2% | -1.2799% | -7.2% |  |
| 2014-10-06 | SOLR@2008-07-24 | GTAT | -0.01224 | -92.8% | 1.1358% | 6.4% | yes |
| 2021-01-12 | PLUG@2004-01-02 | PLUG | -0.04950 | 22.3% | -1.1053% | -6.3% |  |
| 2021-04-28 | SPOT@2018-04-03 | SPOT | -0.08699 | -12.3% | 1.0715% | 6.1% |  |
| 2018-04-10 | PAY@2005-04-29 | PAY | -0.01653 | 51.9% | -0.8575% | -4.9% |  |
| 2012-07-12 | SVU@2004-01-02 | SVU | -0.01723 | -49.1% | 0.8469% | 4.8% |  |
| 2015-07-13 | ANAC@2010-11-24 | ANAC | -0.01491 | 55.9% | -0.8340% | -4.7% |  |
| 2016-04-07 | RLYP@2013-11-15 | RLYP | -0.01082 | 67.6% | -0.7317% | -4.1% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.42 | -0.34 | -0.06 |

## Trials

Trials in this window, every evaluation counted: **79,921**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
