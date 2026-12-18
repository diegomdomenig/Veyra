# r2_nw4_overnight_news_gap_drift__lag

Daily-bar version (variant d): the main's events, scored z[t] (the full-day move of t) on rows t+1 .. t+3.

Family NW, catalogue idea NW4; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=20)** | **0.28** |
| Sharpe, gross, unsmoothed | -0.43 |
| Sharpe, gross, after momentum and reversal (h=20 / h0) | 0.32 / -0.36 |
| Sharpe, gross, returns clipped at ±30% (h=20 / h0) | 0.28 / -0.41 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 14% / 26% / 44% |
| rank IC (1 session ahead), mean | -0.0003 |
| IC information ratio, annualised | -0.19 |
| IC t-stat (Newey-West, 10 lags) | -0.32 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | -0.0038 / -0.63 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -1.45 |
| best-net smoothing half-life (sessions) | 20 |
| Sharpe, gross, best-net half-life | 0.28 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.06 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.06 |
| Sharpe, net, traded one session later | 0.12 |
| Sharpe, net of the cost model ($100M) | -0.81 |
| annual return, net of 5 bps | 0.25% |
| daily turnover | 5.8% |
| cost-model cost a year | 4.59% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.93% / 0.29% |
| beta to the equal-weighted market | -0.02 |
| universe coverage | 24% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.63.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.28 | 0.05 |
| best-gross half-life | 20 | 40 |
| Sharpe, gross, unsmoothed | -0.43 | -0.01 |
| residual Sharpe after momentum and reversal | 0.32 | 0.15 |
| Sharpe, gross, returns clipped at ±30% | 0.28 | 0.14 |
| rank IC x 100 | -0.03 | 0.06 |
| IC t-stat | -0.32 | 0.72 |
| P&L t-stat, gross, unsmoothed | -1.45 | -0.03 |
| Sharpe, gross, best-net half-life | 0.28 | 0.05 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.06 | -0.14 |
| best-net half-life | 20 | 40 |
| style R² | 0.02 | 0.08 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=20) | 0.28 | **0.32** | 0.10 | -0.11 | 0.02 |
| unsmoothed (h0) | -0.43 | -0.36 | -0.02 | -0.13 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.08 | -0.08 | 0.04 | 0.01 | -0.02 | -0.04 | 0.09 | 0.07 | 0.06 | 0.05 | -0.03 | -0.07 | -0.04 | -0.06 | 0.00 | 0.02 | 0.18 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.10 | -0.43 | -6.60% | 4.00% | 31.7% |
| 2 | -0.94 | -0.53 | -5.75% | 2.43% | 19.3% |
| 5 | -0.78 | -0.45 | -4.41% | 1.70% | 13.5% |
| 10 | -0.43 | -0.18 | -2.27% | 1.15% | 9.1% |
| 20 | 0.06 | 0.28 | 0.25% | 0.73% | 5.8% |
| 40 | -0.03 | 0.20 | -0.11% | 0.50% | 3.9% |
| 60 | -0.31 | -0.07 | -0.92% | 0.45% | 3.6% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.03 | -0.08 | -0.20 | -0.12 | 0.15 | -0.03 | -0.06 | -0.13 | -0.10 | -0.02 | 0.04 | -0.05 | 0.12 | 0.04 | -0.04 | 0.04 | 0.06 | 0.10 | 0.04 | 0.04 |

## By year

Sharpe gross / net at the best-gross half-life (h=20), unsmoothed (h0) and at the best-net half-life (h=20).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.19 | -0.10 | -0.37 | 0.55 | -0.71 | -0.10 | -0.37 |
| 2013 | 0.00 | 0.98 | 0.62 | -0.21 | -1.11 | 0.98 | 0.62 |
| 2014 | -0.18 | -0.38 | -0.64 | 0.17 | -0.97 | -0.38 | -0.64 |
| 2015 | -0.42 | -1.16 | -1.45 | -2.01 | -2.74 | -1.16 | -1.45 |
| 2016 | 0.15 | 0.73 | 0.55 | -0.11 | -0.59 | 0.73 | 0.55 |
| 2017 | -0.15 | 0.97 | 0.79 | -1.13 | -1.68 | 0.97 | 0.79 |
| 2018 | -0.13 | 0.20 | -0.04 | -0.71 | -1.38 | 0.20 | -0.04 |
| 2019 | 0.17 | 0.94 | 0.75 | -0.35 | -0.85 | 0.94 | 0.75 |
| 2020 | -0.15 | -0.23 | -0.43 | -0.26 | -0.75 | -0.23 | -0.43 |
| 2021 | 0.28 | 0.19 | -0.08 | -0.47 | -1.05 | 0.19 | -0.08 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=20), gross Sharpe 0.28

- Top 1% of name-days: 14% of the gross P&L (26% of the absolute contributions); top 10 names: 44%.
- Returns clipped at ±30%: gross Sharpe 0.28 (return a year 1.08% against 1.21%).
- Against the market: long side 0.93% a year (Sharpe 0.24), short side 0.29% (Sharpe 0.07; positive = its names lagged the market); long share 76%. Raw: long 8.75%, short -7.54%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 54% | 0.65% | 0.25 | 0.23 |
| mid | 4% | 0.04% | 0.02 | 0.32 |
| high | 43% | 0.52% | 0.19 | 0.39 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ALNY@2004-05-28 | ALNY | -0.401% | -33.1% | 1655 |
| PRTA@2012-12-21 | PRTA | 0.381% | 31.5% | 1341 |
| ARRY@2004-01-02 |  | 0.349% | 28.8% | 395 |
| AVII@2004-01-02 | SRPT | 0.279% | 23.0% | 1416 |
| CSIQ@2006-11-09 | CSIQ | -0.267% | -22.1% | 1236 |
| MCHP@2004-01-02 | MCHP | -0.251% | -20.7% | 1915 |
| RGLS@2012-10-04 | RGLS | 0.225% | 18.6% | 211 |
| QRVO@2015-01-02 | QRVO | 0.220% | 18.2% | 791 |
| ITCI@2014-01-31 | ITCI | -0.219% | -18.1% | 669 |
| MNK@2013-07-01 | MNK | 0.211% | 17.4% | 823 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2017-09-20 | ALNY@2004-05-28 | ALNY | -0.07927 | 51.7% | -4.0988% | -33.9% |  |
| 2016-06-28 | RGLS@2012-10-04 | RGLS | -0.07049 | -49.3% | 3.4752% | 28.7% |  |
| 2019-06-17 | ARRY@2004-01-02 | ARRY | 0.04271 | 56.9% | 2.4320% | 20.1% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00691 | 295.4% | -2.0424% | -16.9% |  |
| 2016-09-19 | AVII@2004-01-02 | SRPT | 0.02350 | 73.9% | 1.7357% | 14.3% |  |
| 2012-02-23 | VVUS@2004-01-02 | VVUS | 0.01963 | 77.5% | 1.5220% | 12.6% |  |
| 2018-06-05 | TXMD@2013-04-23 | TXMD | -0.10340 | 13.2% | -1.3680% | -11.3% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | -0.00998 | 130.4% | -1.3022% | -10.8% |  |
| 2020-12-21 | AGIO@2013-07-24 | AGIO | -0.04135 | 28.3% | -1.1716% | -9.7% |  |
| 2020-12-10 | EGHT@2004-01-02 | EGHT | -0.03357 | 34.7% | -1.1648% | -9.6% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.43

- Top 1% of name-days: 110% of the gross P&L (13% of the absolute contributions); top 10 names: -15%.
- Returns clipped at ±30%: gross Sharpe -0.41 (return a year -2.42% against -2.54%).
- Against the market: long side -1.72% a year (Sharpe -0.38), short side -0.82% (Sharpe -0.18; positive = its names lagged the market); long share 68%. Raw: long 1.28%, short -3.82%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -47% | 1.20% | 0.33 | 0.06 |
| mid | 83% | -2.10% | -0.51 | 0.08 |
| high | 65% | -1.64% | -0.46 | 0.10 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| PTCT@2013-06-20 | PTCT | 0.506% | -19.9% | 27 |
| VVI@2004-01-02 | VVI | 0.322% | -12.7% | 11 |
| EPZM@2013-05-31 | EPZM | 0.304% | -12.0% | 22 |
| RVNC@2014-02-06 | RVNC | -0.271% | 10.7% | 20 |
| LJPC@2004-01-02 | LJPC | -0.260% | 10.3% | 9 |
| NBIX@2004-01-02 | NBIX | 0.254% | -10.0% | 31 |
| OREX@2007-04-26 | OREX | -0.245% | 9.6% | 8 |
| TGTX@2013-05-30 | TGTX | 0.241% | -9.5% | 12 |
| NTNX@2016-09-30 | NTNX | -0.236% | 9.3% | 6 |
| FSLR@2006-11-17 | FSLR | -0.227% | 8.9% | 23 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2016-02-26 | PTCT@2013-06-20 | PTCT | -0.18407 | -29.4% | 5.4149% | -21.4% |  |
| 2020-03-18 | VVI@2004-01-02 | VVI | -0.09180 | -33.4% | 3.0705% | -12.1% |  |
| 2021-10-18 | RVNC@2014-02-06 | RVNC | 0.06862 | -39.2% | -2.6891% | 10.6% |  |
| 2021-02-08 | NABI@2004-01-02 | VXRT | -0.10436 | 23.5% | -2.4531% | 9.7% |  |
| 2020-03-09 | CCMP@2004-01-02 | CCMP | 0.13369 | -15.6% | -2.0816% | 8.2% |  |
| 2021-11-19 | KRNT@2015-04-02 | KRNT | -0.14678 | 13.8% | -2.0255% | 8.0% |  |
| 2016-01-25 | ZFGN@2014-06-19 | ZFGN | 0.17974 | -10.5% | -1.8910% | 7.5% |  |
| 2017-12-06 | TROX@2012-06-18 | TROX | 0.06898 | -27.0% | -1.8644% | 7.4% |  |
| 2020-02-27 | NTNX@2016-09-30 | NTNX | 0.06467 | -28.6% | -1.8493% | 7.3% |  |
| 2020-03-10 | FRO@2004-01-02 | FRO | 0.06627 | 27.6% | 1.8320% | -7.2% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.03 | 0.05 | -0.18 |

## Trials

Trials in this window, every evaluation counted: **41,764**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
