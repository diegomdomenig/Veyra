# dx_rumor_fade

Fade takeover rumours: -1 after a session with a Benzinga 'rumors' article, a market-model residual above +3% and no merger/tender filing or item-1.01/2.01 8-K known that session; linear decay over h sessions [h=10, rank].

Family D, catalogue idea NW6; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=10)** | **0.84** |
| Sharpe, gross, unsmoothed | 0.76 |
| Sharpe, gross, after momentum and reversal (h=10 / h0) | 0.77 / 0.67 |
| Sharpe, gross, returns clipped at ±30% (h=10 / h0) | 1.09 / 0.94 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -6% / 37% / -34% |
| rank IC (1 session ahead), mean | -0.0036 |
| IC information ratio, annualised | -0.55 |
| IC t-stat (Newey-West, 10 lags) | -1.90 |
| years with positive IC | 20% |
| share of names scored exactly 0 (sparse above 50%) | 99% |
| event IC (scored names only), mean / t-stat | -0.0056 / -0.95 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.35 |
| best-net smoothing half-life (sessions) | 10 |
| Sharpe, gross, best-net half-life | 0.84 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.53 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.53 |
| Sharpe, net, traded one session later | 0.46 |
| Sharpe, net of the cost model ($100M) | 0.04 |
| annual return, net of 5 bps | 2.06% |
| daily turnover | 7.6% |
| cost-model cost a year | 2.88% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -0.64% / 3.88% |
| beta to the equal-weighted market | 0.05 |
| universe coverage | 100% |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=10) | 0.84 | **0.77** | -0.02 | 0.11 | 0.01 |
| unsmoothed (h0) | 0.76 | 0.67 | -0.03 | 0.25 | 0.02 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.23 | 0.21 | -0.03 | -0.01 | -0.02 | -0.14 | 0.01 | -0.13 | 0.05 | -0.12 | 0.02 | 0.09 | 0.06 | 0.01 | -0.01 | 0.12 | 0.40 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.23 | 0.76 | 1.50% | 3.14% | 24.9% |
| 2 | 0.36 | 0.75 | 1.96% | 1.91% | 15.1% |
| 5 | 0.45 | 0.79 | 2.08% | 1.36% | 10.8% |
| 10 | 0.53 | 0.84 | 2.06% | 0.96% | 7.6% |
| 20 | 0.45 | 0.72 | 1.55% | 0.68% | 5.4% |
| 40 | 0.24 | 0.48 | 0.77% | 0.52% | 4.1% |
| 60 | 0.08 | 0.30 | 0.26% | 0.46% | 3.7% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.36 | -0.29 | -0.32 | -0.31 | -0.38 | -0.31 | -0.33 | -0.36 | -0.35 | -0.35 | -0.39 | -0.53 | -0.59 | -0.49 | -0.43 | -0.45 | -0.42 | -0.45 | -0.44 | -0.42 |

## By year

Sharpe gross / net at the best-gross half-life (h=10), unsmoothed (h0) and at the best-net half-life (h=10).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -1.03 | 3.01 | 2.71 | 3.37 | 2.85 | 3.01 | 2.71 |
| 2013 | -0.81 | 2.60 | 2.23 | 1.39 | 0.71 | 2.60 | 2.23 |
| 2014 | -0.49 | 2.09 | 1.76 | 2.11 | 1.57 | 2.09 | 1.76 |
| 2015 | -0.27 | -0.45 | -0.86 | -0.39 | -0.99 | -0.45 | -0.86 |
| 2016 | 0.12 | 1.69 | 1.33 | 1.54 | 0.98 | 1.69 | 1.33 |
| 2017 | -0.06 | 1.27 | 0.83 | 0.42 | -0.27 | 1.27 | 0.83 |
| 2018 | -0.18 | 0.53 | 0.16 | 0.43 | -0.22 | 0.53 | 0.16 |
| 2019 | -0.13 | 1.00 | 0.62 | 1.22 | 0.56 | 1.00 | 0.62 |
| 2020 | 0.57 | -0.57 | -0.83 | -0.13 | -0.59 | -0.57 | -0.83 |
| 2021 | -1.31 | -0.81 | -1.00 | -1.00 | -1.36 | -0.81 | -1.00 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=10), gross Sharpe 0.84

- Top 1% of name-days: -6% of the gross P&L (37% of the absolute contributions); top 10 names: -34%.
- Returns clipped at ±30%: gross Sharpe 1.09 (return a year 3.86% against 3.28%).
- Against the market: long side -0.64% a year (Sharpe -0.29), short side 3.88% (Sharpe 0.89; positive = its names lagged the market); long share -20%. Raw: long 7.22%, short -3.94%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 2% | 0.08% | 0.05 | 0.21 |
| mid | 47% | 1.55% | 0.72 | 0.30 |
| high | 50% | 1.65% | 0.48 | 0.49 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| TSLA@2010-06-29 | TSLA | -0.595% | -18.2% | 2517 |
| GME@2004-01-02 | GME | -0.530% | -16.2% | 2285 |
| MRNA@2018-12-07 | MRNA | -0.298% | -9.1% | 525 |
| AMC@2013-12-18 | AMC | -0.291% | -8.9% | 1491 |
| WKHS@2016-01-07 | WKHS | 0.281% | 8.6% | 379 |
| RIMM@2004-01-02 | BB | 0.281% | 8.6% | 2307 |
| AVII@2004-01-02 | SRPT | 0.230% | 7.0% | 2328 |
| INHX@2004-06-04 |  | -0.193% | -5.9% | 40 |
| OCZ@2010-04-23 | OCZ | 0.188% | 5.7% | 168 |
| BLNK@2018-02-14 | BLNK | -0.173% | -5.3% | 336 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-01-27 | GME@2004-01-02 | GME | -0.01733 | 134.8% | -2.3367% | -7.1% |  |
| 2012-01-09 | INHX@2004-06-04 | INHX | -0.01387 | 140.1% | -1.9440% | -5.9% |  |
| 2021-01-26 | GME@2004-01-02 | GME | -0.01630 | 92.7% | -1.5109% | -4.6% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | -0.01346 | 95.2% | -1.2815% | -3.9% |  |
| 2021-02-24 | GME@2004-01-02 | GME | -0.01226 | 103.9% | -1.2742% | -3.9% |  |
| 2021-01-29 | GME@2004-01-02 | GME | -0.01835 | 67.9% | -1.2454% | -3.8% |  |
| 2021-02-02 | GME@2004-01-02 | GME | -0.01905 | -60.0% | 1.1429% | 3.5% |  |
| 2021-03-25 | GME@2004-01-02 | GME | -0.01811 | 52.7% | -0.9541% | -2.9% |  |
| 2016-03-15 | VRX@2004-01-02 | VRX | -0.01724 | -51.5% | 0.8871% | 2.7% |  |
| 2019-06-06 | HOME@2016-08-04 | HOME | -0.01485 | -57.2% | 0.8490% | 2.6% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.76

- Top 1% of name-days: 32% of the gross P&L (49% of the absolute contributions); top 10 names: -19%.
- Returns clipped at ±30%: gross Sharpe 0.94 (return a year 5.46% against 4.89%).
- Against the market: long side -0.52% a year (Sharpe -0.23), short side 5.42% (Sharpe 0.80; positive = its names lagged the market); long share -11%. Raw: long 7.36%, short -2.47%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 22% | 1.09% | 0.49 | 0.22 |
| mid | 29% | 1.44% | 0.42 | 0.30 |
| high | 48% | 2.36% | 0.45 | 0.48 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | -0.868% | -17.8% | 2285 |
| TSLA@2010-06-29 | TSLA | -0.452% | -9.2% | 2517 |
| SOLR@2008-07-24 |  | 0.404% | 8.3% | 495 |
| AMC@2013-12-18 | AMC | -0.395% | -8.1% | 1491 |
| MRNA@2018-12-07 | MRNA | -0.369% | -7.6% | 525 |
| RIMM@2004-01-02 | BB | 0.259% | 5.3% | 2307 |
| PLAY@2014-10-10 | PLAY | 0.258% | 5.3% | 1574 |
| WKHS@2016-01-07 | WKHS | 0.241% | 4.9% | 379 |
| TDSC@2004-01-02 | DDD | 0.216% | 4.4% | 2434 |
| IGT@2004-01-02 | IGT | -0.215% | -4.4% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-01-27 | GME@2004-01-02 | GME | -0.02347 | 134.8% | -3.1648% | -6.5% |  |
| 2021-01-26 | GME@2004-01-02 | GME | -0.03131 | 92.7% | -2.9024% | -5.9% |  |
| 2016-09-19 | AVII@2004-01-02 | SRPT | -0.03617 | 73.9% | -2.6714% | -5.5% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | -0.02253 | 95.2% | -2.1455% | -4.4% |  |
| 2014-05-16 | WWE@2004-01-02 | WWE | -0.04879 | -43.5% | 2.1199% | 4.3% |  |
| 2012-04-30 | BKS@2004-01-02 | BKS | -0.04071 | 51.7% | -2.1041% | -4.3% |  |
| 2014-10-06 | SOLR@2008-07-24 | GTAT | -0.02088 | -92.8% | 1.9367% | 4.0% | yes |
| 2014-10-16 | SOLR@2008-07-24 |  | -0.03280 | -55.0% | 1.8042% | 3.7% |  |
| 2021-01-22 | GME@2004-01-02 | GME | -0.03407 | 51.1% | -1.7403% | -3.6% |  |
| 2020-03-02 | FTSV@2018-06-28 | FTSV | -0.02803 | 61.9% | -1.7357% | -3.6% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.67 | -0.53 | -0.39 |

## Trials

Trials in this window, every evaluation counted: **79,984**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
