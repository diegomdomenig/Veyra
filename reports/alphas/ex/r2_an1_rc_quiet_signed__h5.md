# r2_an1_rc_quiet_signed__h5

As main, DECAY over 5 sessions (added after the event study: the drift sits in k+1 .. k+5).

Family AN, catalogue idea AN1; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.59** |
| Sharpe, gross, unsmoothed | 0.59 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.56 / 0.56 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.66 / 0.66 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -26% / 14% / -14% |
| rank IC (1 session ahead), mean | 0.0001 |
| IC information ratio, annualised | 0.07 |
| IC t-stat (Newey-West, 10 lags) | 0.22 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0036 / 1.37 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.80 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.49 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.01 |
| Sharpe, net of 5 bps/side, best-gross half-life | -1.11 |
| Sharpe, net, traded one session later | -0.06 |
| Sharpe, net of the cost model ($100M) | -0.45 |
| annual return, net of 5 bps | 0.01% |
| daily turnover | 4.2% |
| cost-model cost a year | 1.29% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.54% / 0.24% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 99% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.91.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.59 | 0.71 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.59 | 0.71 |
| residual Sharpe after momentum and reversal | 0.56 | 0.77 |
| Sharpe, gross, returns clipped at ±30% | 0.66 | 0.85 |
| rank IC x 100 | 0.01 | 0.05 |
| IC t-stat | 0.22 | 1.20 |
| P&L t-stat, gross, unsmoothed | 1.80 | 2.22 |
| Sharpe, gross, best-net half-life | 0.49 | 0.64 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.01 | 0.23 |
| best-net half-life | 60 | 60 |
| style R² | 0.08 | 0.11 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.59 | **0.56** | 0.06 | 0.02 | 0.00 |
| unsmoothed (h0) | 0.59 | 0.56 | 0.06 | 0.02 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.12 | 0.06 | -0.01 | 0.03 | 0.06 | -0.02 | 0.19 | -0.13 | 0.07 | -0.01 | -0.12 | -0.04 | -0.03 | -0.01 | 0.08 | 0.08 | -0.25 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.11 | 0.59 | -7.14% | 10.68% | 84.8% |
| 2 | -0.69 | 0.42 | -3.12% | 4.76% | 37.8% |
| 5 | -0.67 | 0.22 | -2.18% | 2.66% | 21.1% |
| 10 | -0.57 | 0.17 | -1.43% | 1.62% | 12.8% |
| 20 | -0.37 | 0.24 | -0.75% | 0.98% | 7.8% |
| 40 | -0.12 | 0.40 | -0.21% | 0.64% | 5.1% |
| 60 | 0.01 | 0.49 | 0.01% | 0.54% | 4.2% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.01 | 0.03 | 0.01 | 0.06 | 0.02 | 0.04 | 0.01 | -0.02 | 0.01 | 0.01 | 0.06 | 0.10 | 0.07 | 0.03 | 0.04 | -0.05 | -0.02 | -0.06 | -0.07 | -0.08 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.24 | 1.08 | -0.90 | 1.08 | -0.90 | 0.72 | 0.14 |
| 2013 | 0.05 | 1.74 | -0.44 | 1.74 | -0.44 | 2.13 | 1.58 |
| 2014 | -0.01 | 0.79 | -1.12 | 0.79 | -1.12 | 1.93 | 1.43 |
| 2015 | -0.06 | 2.26 | 0.33 | 2.26 | 0.33 | 0.89 | 0.37 |
| 2016 | 0.00 | 0.03 | -1.69 | 0.03 | -1.69 | -1.40 | -1.84 |
| 2017 | -0.01 | 1.45 | -0.24 | 1.45 | -0.24 | 2.37 | 1.84 |
| 2018 | 0.02 | -0.53 | -2.38 | -0.53 | -2.38 | -0.82 | -1.33 |
| 2019 | -0.06 | -0.32 | -1.81 | -0.32 | -1.81 | -0.08 | -0.59 |
| 2020 | 0.01 | 0.33 | -1.00 | 0.33 | -1.00 | -1.34 | -1.74 |
| 2021 | -0.08 | -0.18 | -1.62 | -0.18 | -1.62 | 1.98 | 1.56 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.59

- Top 1% of name-days: -26% of the gross P&L (14% of the absolute contributions); top 10 names: -14%.
- Returns clipped at ±30%: gross Sharpe 0.66 (return a year 4.19% against 3.78%).
- Against the market: long side 2.61% a year (Sharpe 0.49), short side 1.14% (Sharpe 0.21; positive = its names lagged the market); long share 70%. Raw: long 9.94%, short -6.16%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 26% | 0.98% | 0.28 | 0.14 |
| mid | 53% | 1.99% | 0.43 | 0.31 |
| high | 22% | 0.82% | 0.19 | 0.53 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ENPH@2012-03-30 | ENPH | 0.356% | 9.4% | 44 |
| MTSC@2004-01-02 | MTSC | -0.312% | -8.2% | 5 |
| MDCA@2004-01-02 | MDCA | -0.287% | -7.6% | 20 |
| KBH@2004-01-02 | KBH | -0.279% | -7.4% | 232 |
| SEAS@2013-04-19 | SEAS | 0.260% | 6.9% | 31 |
| MGNX@2013-10-10 | MGNX | -0.258% | -6.8% | 18 |
| OVV@2020-01-27 | OVV | 0.255% | 6.7% | 35 |
| ITMN@2004-01-02 | ITMN | -0.246% | -6.5% | 10 |
| MYGN@2004-01-02 | MYGN | -0.226% | -6.0% | 79 |
| APA@2004-01-02 | APA | 0.215% | 5.7% | 169 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2016-11-04 | MDCA@2004-01-02 | MDCA | 0.06120 | -59.5% | -3.6427% | -9.6% |  |
| 2020-03-24 | ENPH@2012-03-30 | ENPH | 0.10963 | 24.8% | 2.7218% | 7.2% |  |
| 2020-03-24 | SEAS@2013-04-19 | SEAS | 0.08945 | 27.2% | 2.4318% | 6.4% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | -0.01835 | 130.4% | -2.3928% | -6.3% |  |
| 2014-08-25 | ITMN@2004-01-02 | ITMN | -0.06377 | 35.4% | -2.2580% | -6.0% |  |
| 2016-06-13 | LNKD@2011-05-19 | LNKD | 0.04519 | 46.6% | 2.1074% | 5.6% |  |
| 2020-03-12 | MTSC@2004-01-02 | MTSC | 0.10492 | -19.4% | -2.0322% | -5.4% |  |
| 2019-02-19 | CBB@2004-01-02 | CBB | 0.09505 | 20.5% | 1.9505% | 5.2% |  |
| 2019-02-15 | TNET@2014-03-27 | TNET | 0.07257 | 23.1% | 1.6761% | 4.4% |  |
| 2020-03-16 | KBH@2004-01-02 | KBH | 0.05446 | -30.2% | -1.6457% | -4.4% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.08 | -0.03 | 0.02 |

## Trials

Trials in this window, every evaluation counted: **86,893**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
