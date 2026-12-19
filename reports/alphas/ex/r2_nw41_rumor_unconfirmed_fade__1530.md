# r2_nw41_rumor_unconfirmed_fade__1530

Post-hoc [1530]: a NARROW rumour article known by 15:30 of t with CAR(t-1, t at 15:30) >= +2%; -zr on rows t .. t+14, same confirmation exit (a confirmation known by 15:30 of t blanks row t).

Family NW, catalogue idea NW41; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=10)** | **0.66** |
| Sharpe, gross, unsmoothed | 0.37 |
| Sharpe, gross, after momentum and reversal (h=10 / h0) | 0.59 / 0.28 |
| Sharpe, gross, returns clipped at ±30% (h=10 / h0) | 0.81 / 0.56 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -102% / 31% / -65% |
| rank IC (1 session ahead), mean | -0.0005 |
| IC information ratio, annualised | -0.09 |
| IC t-stat (Newey-West, 10 lags) | -0.30 |
| years with positive IC | 60% |
| share of names scored exactly 0 (sparse above 50%) | 98% |
| event IC (scored names only), mean / t-stat | -0.0036 / -0.86 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.24 |
| best-net smoothing half-life (sessions) | 10 |
| Sharpe, gross, best-net half-life | 0.66 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.29 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.29 |
| Sharpe, net, traded one session later | 0.26 |
| Sharpe, net of the cost model ($100M) | -0.06 |
| annual return, net of 5 bps | 0.83% |
| daily turnover | 6.3% |
| cost-model cost a year | 1.80% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -0.58% / 2.46% |
| beta to the equal-weighted market | 0.03 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.80.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.66 | 0.66 |
| best-gross half-life | 10 | 10 |
| Sharpe, gross, unsmoothed | 0.37 | 0.43 |
| residual Sharpe after momentum and reversal | 0.59 | 0.72 |
| Sharpe, gross, returns clipped at ±30% | 0.81 | 0.80 |
| rank IC x 100 | -0.05 | -0.03 |
| IC t-stat | -0.30 | -0.20 |
| P&L t-stat, gross, unsmoothed | 1.24 | 1.42 |
| Sharpe, gross, best-net half-life | 0.66 | 0.66 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.29 | 0.41 |
| best-net half-life | 10 | 10 |
| style R² | 0.10 | 0.39 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=10) | 0.66 | **0.59** | -0.01 | 0.07 | 0.01 |
| unsmoothed (h0) | 0.37 | 0.28 | -0.02 | 0.14 | 0.02 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.19 | 0.17 | -0.04 | 0.04 | -0.08 | -0.14 | 0.01 | -0.11 | 0.07 | -0.08 | 0.05 | 0.09 | 0.08 | 0.01 | -0.02 | 0.10 | 0.18 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.24 | 0.37 | -0.93% | 2.13% | 16.9% |
| 2 | -0.05 | 0.41 | -0.17% | 1.36% | 10.8% |
| 5 | 0.16 | 0.56 | 0.50% | 1.05% | 8.3% |
| 10 | 0.29 | 0.66 | 0.83% | 0.79% | 6.3% |
| 20 | 0.27 | 0.59 | 0.69% | 0.58% | 4.6% |
| 40 | 0.08 | 0.37 | 0.19% | 0.44% | 3.5% |
| 60 | -0.06 | 0.21 | -0.15% | 0.40% | 3.1% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.05 | -0.06 | -0.06 | -0.05 | -0.09 | -0.05 | -0.05 | -0.05 | -0.05 | -0.05 | -0.05 | -0.13 | -0.13 | -0.12 | -0.05 | -0.06 | -0.05 | -0.05 | -0.05 | -0.08 |

## By year

Sharpe gross / net at the best-gross half-life (h=10), unsmoothed (h0) and at the best-net half-life (h=10).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.73 | 2.04 | 1.70 | 2.02 | 1.39 | 2.04 | 1.70 |
| 2013 | -0.49 | 0.27 | -0.16 | 0.65 | -0.13 | 0.27 | -0.16 |
| 2014 | 0.19 | 1.67 | 1.23 | 1.69 | 0.92 | 1.67 | 1.23 |
| 2015 | 0.12 | 1.20 | 0.69 | -0.50 | -1.29 | 1.20 | 0.69 |
| 2016 | -0.53 | 1.09 | 0.66 | 0.93 | 0.19 | 1.09 | 0.66 |
| 2017 | 0.72 | 1.60 | 1.13 | 0.36 | -0.38 | 1.60 | 1.13 |
| 2018 | 0.26 | -0.98 | -1.46 | -0.95 | -1.73 | -0.98 | -1.46 |
| 2019 | 0.20 | 1.51 | 1.08 | 1.30 | 0.56 | 1.51 | 1.08 |
| 2020 | 0.41 | 0.21 | -0.10 | -0.09 | -0.60 | 0.21 | -0.10 |
| 2021 | -0.68 | -0.57 | -0.79 | -0.56 | -0.93 | -0.57 | -0.79 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=10), gross Sharpe 0.66

- Top 1% of name-days: -102% of the gross P&L (31% of the absolute contributions); top 10 names: -65%.
- Returns clipped at ±30%: gross Sharpe 0.81 (return a year 2.15% against 1.87%).
- Against the market: long side -0.58% a year (Sharpe -0.33), short side 2.46% (Sharpe 0.76; positive = its names lagged the market); long share -31%. Raw: long 7.28%, short -5.40%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -38% | -0.71% | -0.61 | 0.18 |
| mid | 66% | 1.23% | 0.73 | 0.26 |
| high | 72% | 1.35% | 0.53 | 0.56 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| TSLA@2010-06-29 | TSLA | -0.486% | -26.0% | 2517 |
| GME@2004-01-02 | GME | -0.340% | -18.2% | 2285 |
| AAPL@2004-01-02 | AAPL | -0.186% | -9.9% | 2517 |
| FB@2012-05-18 | FB | -0.180% | -9.6% | 2162 |
| NFLX@2004-01-02 | NFLX | -0.176% | -9.4% | 2517 |
| TDSC@2004-01-02 | DDD | 0.149% | 7.9% | 2434 |
| AMC@2013-12-18 | AMC | -0.135% | -7.2% | 1491 |
| RIMM@2004-01-02 | BB | 0.127% | 6.8% | 2307 |
| SOLR@2008-07-24 |  | 0.117% | 6.2% | 506 |
| MRNA@2018-12-07 | MRNA | -0.111% | -5.9% | 525 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-02-24 | GME@2004-01-02 | GME | -0.01090 | 103.9% | -1.1328% | -6.1% |  |
| 2021-01-27 | GME@2004-01-02 | GME | -0.00804 | 134.8% | -1.0845% | -5.8% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | -0.00966 | 95.2% | -0.9200% | -4.9% |  |
| 2012-07-12 | SVU@2004-01-02 | SVU | -0.01467 | -49.1% | 0.7212% | 3.9% |  |
| 2021-03-25 | GME@2004-01-02 | GME | -0.01358 | 52.7% | -0.7157% | -3.8% |  |
| 2021-01-26 | GME@2004-01-02 | GME | -0.00764 | 92.7% | -0.7079% | -3.8% |  |
| 2021-02-02 | AMC@2013-12-18 | AMC | -0.01546 | -41.2% | 0.6371% | 3.4% |  |
| 2021-01-29 | NVAX@2004-01-02 | NVAX | -0.00923 | 64.9% | -0.5988% | -3.2% |  |
| 2019-06-06 | HOME@2016-08-04 | HOME | -0.01040 | -57.2% | 0.5946% | 3.2% |  |
| 2021-01-29 | GME@2004-01-02 | GME | -0.00864 | 67.9% | -0.5863% | -3.1% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.37

- Top 1% of name-days: -218% of the gross P&L (41% of the absolute contributions); top 10 names: -90%.
- Returns clipped at ±30%: gross Sharpe 0.56 (return a year 2.01% against 1.45%).
- Against the market: long side -0.45% a year (Sharpe -0.25), short side 1.89% (Sharpe 0.44; positive = its names lagged the market); long share -31%. Raw: long 7.42%, short -5.97%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -41% | -0.60% | -0.41 | 0.19 |
| mid | 59% | 0.86% | 0.41 | 0.26 |
| high | 82% | 1.19% | 0.36 | 0.55 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | -0.495% | -34.1% | 2284 |
| TSLA@2010-06-29 | TSLA | -0.334% | -23.0% | 2516 |
| PLUG@2004-01-02 | PLUG | -0.241% | -16.6% | 441 |
| TDSC@2004-01-02 | DDD | 0.210% | 14.5% | 2433 |
| SNAP@2017-03-02 | SNAP | -0.208% | -14.3% | 966 |
| AAPL@2004-01-02 | AAPL | -0.195% | -13.4% | 2516 |
| NFLX@2004-01-02 | NFLX | -0.183% | -12.6% | 2516 |
| AMC@2013-12-18 | AMC | -0.174% | -12.0% | 1490 |
| SPOT@2018-04-03 | SPOT | 0.168% | 11.6% | 694 |
| HOME@2016-08-04 |  | 0.138% | 9.5% | 669 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2016-09-19 | AVII@2004-01-02 | SRPT | -0.02211 | 73.9% | -1.6328% | -11.3% |  |
| 2021-01-27 | GME@2004-01-02 | GME | -0.01123 | 134.8% | -1.5144% | -10.4% |  |
| 2021-01-26 | GME@2004-01-02 | GME | -0.01342 | 92.7% | -1.2446% | -8.6% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | -0.01261 | 95.2% | -1.2009% | -8.3% |  |
| 2021-01-07 | PLUG@2004-01-02 | PLUG | -0.03122 | 35.1% | -1.0963% | -7.6% |  |
| 2014-10-06 | SOLR@2008-07-24 | GTAT | -0.01108 | -92.8% | 1.0275% | 7.1% | yes |
| 2021-09-09 | GEVO@2011-02-09 | GEVO | -0.02387 | 37.1% | -0.8863% | -6.1% |  |
| 2021-04-28 | SPOT@2018-04-03 | SPOT | -0.06892 | -12.3% | 0.8489% | 5.9% |  |
| 2016-04-07 | RLYP@2013-11-15 | RLYP | -0.01223 | 67.6% | -0.8267% | -5.7% |  |
| 2012-07-12 | SVU@2004-01-02 | SVU | -0.01653 | -49.1% | 0.8125% | 5.6% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.53 | -0.40 | -0.05 |

## Trials

Trials in this window, every evaluation counted: **80,138**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
