# r2_an79_sr_confirmed_move__conf

Confirmed leg only: x = s min(conf, 5) / 2 where conf >= 2.

Family AN, catalogue idea AN79; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=40)** | **0.56** |
| Sharpe, gross, unsmoothed | -0.12 |
| Sharpe, gross, after momentum and reversal (h=40 / h0) | 0.44 / -0.16 |
| Sharpe, gross, returns clipped at ±30% (h=40 / h0) | 0.57 / -0.15 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -11% / 27% / 52% |
| rank IC (1 session ahead), mean | 0.0010 |
| IC information ratio, annualised | 0.68 |
| IC t-stat (Newey-West, 10 lags) | 1.82 |
| years with positive IC | 80% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0053 / 1.51 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.37 |
| best-net smoothing half-life (sessions) | 40 |
| Sharpe, gross, best-net half-life | 0.56 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.39 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.39 |
| Sharpe, net, traded one session later | 0.38 |
| Sharpe, net of the cost model ($100M) | 0.19 |
| annual return, net of 5 bps | 1.70% |
| daily turnover | 4.1% |
| cost-model cost a year | 1.39% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 2.83% / -0.36% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 80% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.86.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.56 | 0.38 |
| best-gross half-life | 40 | 40 |
| Sharpe, gross, unsmoothed | -0.12 | -0.59 |
| residual Sharpe after momentum and reversal | 0.44 | 0.45 |
| Sharpe, gross, returns clipped at ±30% | 0.57 | 0.41 |
| rank IC x 100 | 0.10 | 0.12 |
| IC t-stat | 1.82 | 1.85 |
| P&L t-stat, gross, unsmoothed | -0.37 | -1.84 |
| Sharpe, gross, best-net half-life | 0.56 | 0.38 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.39 | 0.24 |
| best-net half-life | 40 | 40 |
| style R² | 0.34 | 0.43 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=40) | 0.56 | **0.44** | 0.55 | -0.02 | 0.33 |
| unsmoothed (h0) | -0.12 | -0.16 | 0.32 | -0.12 | 0.06 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.02 | -0.04 | 0.13 | 0.03 | -0.04 | -0.00 | 0.55 | -0.01 | 0.23 | 0.11 | -0.23 | -0.25 | -0.21 | -0.20 | 0.19 | 0.34 | 0.30 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.67 | -0.12 | -4.33% | 3.34% | 26.5% |
| 2 | -0.71 | -0.35 | -4.49% | 2.06% | 16.4% |
| 5 | -0.55 | -0.27 | -3.19% | 1.43% | 11.4% |
| 10 | -0.21 | 0.03 | -1.11% | 1.02% | 8.1% |
| 20 | 0.21 | 0.41 | 0.96% | 0.68% | 5.4% |
| 40 | 0.39 | 0.56 | 1.70% | 0.52% | 4.1% |
| 60 | 0.31 | 0.50 | 1.17% | 0.43% | 3.4% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.10 | 0.14 | 0.14 | 0.12 | 0.11 | 0.09 | 0.09 | 0.08 | 0.01 | 0.01 | 0.05 | 0.09 | 0.03 | 0.04 | 0.01 | 0.01 | 0.01 | 0.04 | 0.09 | 0.08 |

## By year

Sharpe gross / net at the best-gross half-life (h=40), unsmoothed (h0) and at the best-net half-life (h=40).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.25 | 0.34 | 0.09 | -2.16 | -2.91 | 0.34 | 0.09 |
| 2013 | 0.21 | 0.74 | 0.49 | 0.22 | -0.36 | 0.74 | 0.49 |
| 2014 | 0.19 | 1.56 | 1.32 | 0.51 | -0.08 | 1.56 | 1.32 |
| 2015 | 0.08 | 0.50 | 0.34 | 1.80 | 1.34 | 0.50 | 0.34 |
| 2016 | 0.15 | -0.71 | -0.89 | -0.01 | -0.52 | -0.71 | -0.89 |
| 2017 | 0.09 | 0.97 | 0.85 | -1.40 | -1.59 | 0.97 | 0.85 |
| 2018 | -0.07 | 2.25 | 2.09 | -0.45 | -1.15 | 2.25 | 2.09 |
| 2019 | 0.18 | -1.23 | -1.44 | 0.30 | -0.40 | -1.23 | -1.44 |
| 2020 | 0.13 | -0.39 | -0.58 | 0.16 | -0.39 | -0.39 | -0.58 |
| 2021 | 0.32 | 1.37 | 1.20 | -0.35 | -0.84 | 1.37 | 1.20 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=40), gross Sharpe 0.56

- Top 1% of name-days: -11% of the gross P&L (27% of the absolute contributions); top 10 names: 52%.
- Returns clipped at ±30%: gross Sharpe 0.57 (return a year 2.45% against 2.46%).
- Against the market: long side 2.83% a year (Sharpe 0.71), short side -0.36% (Sharpe -0.12; positive = its names lagged the market); long share 115%. Raw: long 10.66%, short -8.20%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 55% | 1.35% | 0.97 | 0.11 |
| mid | 9% | 0.21% | 0.09 | 0.27 |
| high | 37% | 0.90% | 0.27 | 0.62 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ANET@2014-06-06 | ANET | 0.449% | 18.2% | 1107 |
| STX@2004-01-02 | STX | -0.284% | -11.5% | 2492 |
| NVDA@2004-01-02 | NVDA | 0.278% | 11.3% | 2421 |
| SAGE@2014-07-18 | SAGE | 0.256% | 10.4% | 1039 |
| LNKD@2011-05-19 |  | -0.233% | -9.4% | 979 |
| PTCT@2013-06-20 | PTCT | 0.182% | 7.4% | 1228 |
| QDEL@2004-01-02 | QDEL | 0.171% | 6.9% | 1109 |
| TDSC@2004-01-02 | DDD | 0.164% | 6.7% | 1344 |
| GPRO@2014-06-26 | GPRO | 0.151% | 6.1% | 898 |
| FB@2012-05-18 | FB | 0.135% | 5.5% | 1977 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2017-10-23 | STX@2004-01-02 | STX | -0.16387 | 12.6% | -2.0683% | -8.4% |  |
| 2017-11-03 | ANET@2014-06-06 | ANET | 0.15683 | 11.2% | 1.7590% | 7.1% |  |
| 2017-12-07 | SAGE@2014-07-18 | SAGE | 0.02106 | 70.0% | 1.4749% | 6.0% |  |
| 2017-08-22 | DSW@2005-06-29 | DSW | 0.08160 | 17.5% | 1.4251% | 5.8% |  |
| 2018-02-07 | MTSI@2012-03-15 | MTSI | -0.03879 | -36.7% | 1.4245% | 5.8% |  |
| 2015-11-06 | CAND@2004-01-02 | ICON | -0.02339 | -57.2% | 1.3392% | 5.4% |  |
| 2017-11-02 | ANET@2014-06-06 | ANET | 0.15953 | -8.2% | -1.3013% | -5.3% |  |
| 2017-09-18 | QDEL@2004-01-02 | QDEL | 0.08446 | 14.2% | 1.2029% | 4.9% |  |
| 2016-12-29 | CEMP@2012-02-03 | CEMP | -0.01951 | -57.4% | 1.1197% | 4.6% |  |
| 2016-02-05 | LNKD@2011-05-19 | LNKD | 0.02224 | -43.6% | -0.9703% | -3.9% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.12

- Top 1% of name-days: 140% of the gross P&L (15% of the absolute contributions); top 10 names: 130%.
- Returns clipped at ±30%: gross Sharpe -0.15 (return a year -0.97% against -0.80%).
- Against the market: long side 0.70% a year (Sharpe 0.13), short side -1.51% (Sharpe -0.27; positive = its names lagged the market); long share -86%. Raw: long 7.70%, short -8.51%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -68% | 0.55% | 0.22 | 0.08 |
| mid | 27% | -0.22% | -0.06 | 0.19 |
| high | 141% | -1.13% | -0.22 | 0.49 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ARCT@2017-11-16 | ARCT | -0.652% | 81.2% | 14 |
| ORCL@2004-01-02 | ORCL | -0.354% | 44.2% | 222 |
| SPLK@2012-04-19 | SPLK | -0.317% | 39.6% | 263 |
| HAQ.U@2005-07-29 | ALT | -0.305% | 38.1% | 30 |
| JCP@2004-01-02 | JCP | 0.284% | -35.4% | 136 |
| ZM@2019-04-18 | ZM | 0.278% | -34.6% | 64 |
| URBN@2004-01-02 | URBN | 0.276% | -34.3% | 245 |
| HDP@2014-12-12 | HDP | 0.275% | -34.3% | 33 |
| ALXN@2004-01-02 | ALXN | -0.264% | 32.9% | 211 |
| AVII@2004-01-02 | SRPT | -0.261% | 32.5% | 371 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-01-07 | ARCT@2017-11-16 | ARCT | -0.15926 | 35.6% | -5.6774% | 70.8% |  |
| 2013-10-18 | ARIA@2004-01-02 | ARIA | -0.10343 | -40.7% | 4.2061% | -52.5% |  |
| 2021-06-30 | HAQ.U@2005-07-29 | ALT | 0.06145 | -38.1% | -2.3380% | 29.2% |  |
| 2016-11-04 | HDP@2014-12-12 | HDP | 0.09736 | 22.1% | 2.1488% | -26.8% |  |
| 2021-02-12 | PRTA@2012-12-21 | PRTA | 0.04480 | 45.5% | 2.0404% | -25.5% |  |
| 2016-11-08 | CEMP@2012-02-03 | CEMP | -0.12201 | -13.9% | 1.6921% | -21.1% |  |
| 2019-02-06 | ATVI@2004-01-02 | ATVI | -0.16545 | -10.1% | 1.6739% | -20.9% |  |
| 2015-08-28 | CJES@2011-07-29 | CJES | -0.07558 | 22.1% | -1.6735% | 20.9% |  |
| 2020-12-15 | TGTX@2013-05-30 | TGTX | 0.08749 | 17.0% | 1.4838% | -18.5% |  |
| 2021-10-04 | RGNX@2015-09-17 | RGNX | 0.07273 | -19.7% | -1.4354% | 17.9% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.00 | 0.09 | 0.18 |

## Trials

Trials in this window, every evaluation counted: **94,355**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
