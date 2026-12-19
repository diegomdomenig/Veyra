# r2_nw41_rumor_unconfirmed_fade__k2

As main, starting at row k+2 (variant c), 15 rows.

Family NW, catalogue idea NW41; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=10)** | **0.63** |
| Sharpe, gross, unsmoothed | 0.26 |
| Sharpe, gross, after momentum and reversal (h=10 / h0) | 0.58 / 0.18 |
| Sharpe, gross, returns clipped at ±30% (h=10 / h0) | 0.82 / 0.54 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -94% / 31% / -68% |
| rank IC (1 session ahead), mean | -0.0007 |
| IC information ratio, annualised | -0.11 |
| IC t-stat (Newey-West, 10 lags) | -0.37 |
| years with positive IC | 60% |
| share of names scored exactly 0 (sparse above 50%) | 98% |
| event IC (scored names only), mean / t-stat | -0.0073 / -1.82 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.84 |
| best-net smoothing half-life (sessions) | 10 |
| Sharpe, gross, best-net half-life | 0.63 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.27 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.27 |
| Sharpe, net, traded one session later | 0.28 |
| Sharpe, net of the cost model ($100M) | -0.10 |
| annual return, net of 5 bps | 0.78% |
| daily turnover | 6.4% |
| cost-model cost a year | 1.86% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -0.65% / 2.49% |
| beta to the equal-weighted market | 0.02 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.80.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.63 | 0.64 |
| best-gross half-life | 10 | 10 |
| Sharpe, gross, unsmoothed | 0.26 | 0.33 |
| residual Sharpe after momentum and reversal | 0.58 | 0.71 |
| Sharpe, gross, returns clipped at ±30% | 0.82 | 0.80 |
| rank IC x 100 | -0.07 | -0.09 |
| IC t-stat | -0.37 | -0.61 |
| P&L t-stat, gross, unsmoothed | 0.84 | 1.07 |
| Sharpe, gross, best-net half-life | 0.63 | 0.64 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.27 | 0.39 |
| best-net half-life | 10 | 10 |
| style R² | 0.09 | 0.38 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=10) | 0.63 | **0.58** | -0.00 | 0.05 | 0.00 |
| unsmoothed (h0) | 0.26 | 0.18 | 0.01 | 0.10 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.16 | 0.15 | -0.05 | 0.05 | -0.08 | -0.14 | 0.02 | -0.08 | 0.06 | -0.07 | 0.04 | 0.07 | 0.09 | 0.01 | -0.01 | 0.09 | 0.20 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.35 | 0.26 | -1.37% | 2.14% | 16.9% |
| 2 | -0.02 | 0.42 | -0.07% | 1.37% | 10.9% |
| 5 | 0.16 | 0.55 | 0.52% | 1.06% | 8.4% |
| 10 | 0.27 | 0.63 | 0.78% | 0.80% | 6.4% |
| 20 | 0.26 | 0.58 | 0.68% | 0.59% | 4.7% |
| 40 | 0.10 | 0.38 | 0.24% | 0.45% | 3.6% |
| 60 | -0.03 | 0.24 | -0.07% | 0.41% | 3.2% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.07 | -0.05 | -0.08 | -0.05 | -0.05 | -0.04 | -0.07 | -0.07 | -0.08 | -0.12 | -0.11 | -0.14 | -0.07 | -0.10 | -0.10 | -0.07 | -0.09 | -0.12 | -0.14 | -0.16 |

## By year

Sharpe gross / net at the best-gross half-life (h=10), unsmoothed (h0) and at the best-net half-life (h=10).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.75 | 1.80 | 1.46 | 2.04 | 1.43 | 1.80 | 1.46 |
| 2013 | -0.37 | -0.21 | -0.56 | 0.23 | -0.41 | -0.21 | -0.56 |
| 2014 | 0.07 | 1.67 | 1.24 | 1.98 | 1.17 | 1.67 | 1.24 |
| 2015 | 0.13 | 1.63 | 1.14 | -0.17 | -1.00 | 1.63 | 1.14 |
| 2016 | -0.73 | 1.04 | 0.62 | 0.62 | -0.18 | 1.04 | 0.62 |
| 2017 | 0.78 | 1.84 | 1.36 | 0.76 | -0.11 | 1.84 | 1.36 |
| 2018 | 0.40 | -0.20 | -0.64 | -0.61 | -1.44 | -0.20 | -0.64 |
| 2019 | 0.50 | 1.34 | 0.91 | 0.79 | 0.03 | 1.34 | 0.91 |
| 2020 | 0.18 | -0.36 | -0.69 | -0.04 | -0.57 | -0.36 | -0.69 |
| 2021 | -0.90 | -0.48 | -0.70 | -1.16 | -1.52 | -0.48 | -0.70 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=10), gross Sharpe 0.63

- Top 1% of name-days: -94% of the gross P&L (31% of the absolute contributions); top 10 names: -68%.
- Returns clipped at ±30%: gross Sharpe 0.82 (return a year 2.20% against 1.83%).
- Against the market: long side -0.65% a year (Sharpe -0.37), short side 2.49% (Sharpe 0.76; positive = its names lagged the market); long share -35%. Raw: long 7.21%, short -5.38%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -47% | -0.86% | -0.69 | 0.18 |
| mid | 73% | 1.33% | 0.77 | 0.27 |
| high | 74% | 1.36% | 0.54 | 0.55 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| TSLA@2010-06-29 | TSLA | -0.484% | -26.5% | 2517 |
| GME@2004-01-02 | GME | -0.314% | -17.2% | 2285 |
| AAPL@2004-01-02 | AAPL | -0.207% | -11.3% | 2517 |
| FB@2012-05-18 | FB | -0.189% | -10.3% | 2162 |
| LEAP@2005-06-29 |  | -0.163% | -8.9% | 564 |
| NFLX@2004-01-02 | NFLX | -0.153% | -8.4% | 2517 |
| RIMM@2004-01-02 | BB | 0.142% | 7.7% | 2307 |
| JCP@2004-01-02 | JCP | 0.119% | 6.5% | 1385 |
| TLRY@2018-07-19 | TLRY | -0.117% | -6.4% | 588 |
| SOLR@2008-07-24 |  | 0.117% | 6.4% | 506 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2013-07-15 | LEAP@2005-06-29 | LEAP | -0.01233 | 112.4% | -1.3859% | -7.6% |  |
| 2021-02-24 | GME@2004-01-02 | GME | -0.01197 | 103.9% | -1.2443% | -6.8% |  |
| 2021-01-27 | GME@2004-01-02 | GME | -0.00790 | 134.8% | -1.0648% | -5.8% |  |
| 2021-01-29 | NVAX@2004-01-02 | NVAX | -0.01176 | 64.9% | -0.7626% | -4.2% |  |
| 2021-03-25 | GME@2004-01-02 | GME | -0.01361 | 52.7% | -0.7173% | -3.9% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | -0.00737 | 95.2% | -0.7021% | -3.8% |  |
| 2021-02-02 | AMC@2013-12-18 | AMC | -0.01630 | -41.2% | 0.6717% | 3.7% |  |
| 2012-07-12 | SVU@2004-01-02 | SVU | -0.01353 | -49.1% | 0.6652% | 3.6% |  |
| 2012-04-19 | HGSI@2004-01-02 | HGSI | -0.00662 | 97.6% | -0.6462% | -3.5% |  |
| 2021-01-26 | GME@2004-01-02 | GME | -0.00697 | 92.7% | -0.6460% | -3.5% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.26

- Top 1% of name-days: -336% of the gross P&L (40% of the absolute contributions); top 10 names: -174%.
- Returns clipped at ±30%: gross Sharpe 0.54 (return a year 1.84% against 1.02%).
- Against the market: long side -0.53% a year (Sharpe -0.29), short side 1.55% (Sharpe 0.36; positive = its names lagged the market); long share -52%. Raw: long 7.25%, short -6.24%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -81% | -0.83% | -0.53 | 0.19 |
| mid | 72% | 0.73% | 0.36 | 0.26 |
| high | 109% | 1.11% | 0.33 | 0.55 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | -0.756% | -74.3% | 2283 |
| TSLA@2010-06-29 | TSLA | -0.425% | -41.8% | 2515 |
| LEAP@2005-06-29 |  | -0.254% | -25.0% | 564 |
| AAPL@2004-01-02 | AAPL | -0.247% | -24.3% | 2515 |
| AMC@2013-12-18 | AMC | -0.190% | -18.7% | 1489 |
| PLUG@2004-01-02 | PLUG | -0.161% | -15.8% | 440 |
| RIMM@2004-01-02 | BB | 0.140% | 13.7% | 2305 |
| SNAP@2017-03-02 | SNAP | -0.137% | -13.5% | 965 |
| HOME@2016-08-04 |  | 0.134% | 13.2% | 668 |
| TDSC@2004-01-02 | DDD | 0.128% | 12.6% | 2432 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-01-27 | GME@2004-01-02 | GME | -0.01821 | 134.8% | -2.4547% | -24.2% |  |
| 2013-07-15 | LEAP@2005-06-29 | LEAP | -0.01969 | 112.4% | -2.2129% | -21.8% |  |
| 2021-01-26 | GME@2004-01-02 | GME | -0.01935 | 92.7% | -1.7940% | -17.7% |  |
| 2016-09-19 | AVII@2004-01-02 | SRPT | -0.02002 | 73.9% | -1.4782% | -14.6% |  |
| 2021-02-24 | GME@2004-01-02 | GME | -0.01368 | 103.9% | -1.4224% | -14.0% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | -0.01242 | 95.2% | -1.1825% | -11.6% |  |
| 2021-01-22 | GME@2004-01-02 | GME | -0.02223 | 51.1% | -1.1353% | -11.2% |  |
| 2021-01-12 | PLUG@2004-01-02 | PLUG | -0.04507 | 22.3% | -1.0063% | -9.9% |  |
| 2021-01-29 | GME@2004-01-02 | GME | -0.01322 | 67.9% | -0.8975% | -8.8% |  |
| 2021-03-25 | GME@2004-01-02 | GME | -0.01570 | 52.7% | -0.8275% | -8.1% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.54 | -0.44 | -0.12 |

## Trials

Trials in this window, every evaluation counted: **79,123**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
