# r2_nw41_rumor_unconfirmed_fade__k5_svol

Post-hoc: as k5, risk-equalised sizing (scale vol: weights over each name's 63-session volatility).

Family NW, catalogue idea NW41; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=10)** | **0.46** |
| Sharpe, gross, unsmoothed | 0.45 |
| Sharpe, gross, after momentum and reversal (h=10 / h0) | 0.46 / 0.44 |
| Sharpe, gross, returns clipped at ±30% (h=10 / h0) | 0.54 / 0.64 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -385% / 29% / -117% |
| rank IC (1 session ahead), mean | -0.0007 |
| IC information ratio, annualised | -0.12 |
| IC t-stat (Newey-West, 10 lags) | -0.39 |
| years with positive IC | 60% |
| share of names scored exactly 0 (sparse above 50%) | 98% |
| event IC (scored names only), mean / t-stat | -0.0042 / -1.07 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.41 |
| best-net smoothing half-life (sessions) | 10 |
| Sharpe, gross, best-net half-life | 0.46 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.03 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.03 |
| Sharpe, net, traded one session later | -0.03 |
| Sharpe, net of the cost model ($100M) | -0.34 |
| annual return, net of 5 bps | -0.07% |
| daily turnover | 6.6% |
| cost-model cost a year | 1.49% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -0.47% / 1.48% |
| beta to the equal-weighted market | 0.02 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.76.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.46 | 0.53 |
| best-gross half-life | 10 | 10 |
| Sharpe, gross, unsmoothed | 0.45 | 0.46 |
| residual Sharpe after momentum and reversal | 0.46 | 0.64 |
| Sharpe, gross, returns clipped at ±30% | 0.54 | 0.60 |
| rank IC x 100 | -0.07 | -0.09 |
| IC t-stat | -0.39 | -0.61 |
| P&L t-stat, gross, unsmoothed | 1.41 | 1.44 |
| Sharpe, gross, best-net half-life | 0.46 | 0.53 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.03 | 0.21 |
| best-net half-life | 10 | 10 |
| style R² | 0.11 | 0.42 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=10) | 0.46 | **0.46** | -0.04 | 0.02 | 0.01 |
| unsmoothed (h0) | 0.45 | 0.44 | -0.01 | 0.02 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.19 | 0.17 | -0.08 | 0.06 | -0.12 | -0.14 | -0.06 | -0.07 | -0.01 | -0.03 | 0.07 | 0.11 | 0.11 | 0.06 | -0.06 | 0.11 | -0.15 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.37 | 0.45 | -1.09% | 2.18% | 17.3% |
| 2 | -0.21 | 0.38 | -0.59% | 1.41% | 11.2% |
| 5 | -0.10 | 0.45 | -0.24% | 1.09% | 8.6% |
| 10 | -0.03 | 0.46 | -0.07% | 0.83% | 6.6% |
| 20 | -0.08 | 0.35 | -0.16% | 0.61% | 4.8% |
| 40 | -0.25 | 0.14 | -0.47% | 0.47% | 3.7% |
| 60 | -0.39 | -0.02 | -0.72% | 0.42% | 3.4% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.07 | -0.07 | -0.07 | -0.09 | -0.09 | -0.12 | -0.14 | -0.13 | -0.12 | -0.06 | -0.08 | -0.11 | -0.07 | -0.08 | -0.11 | -0.12 | -0.16 | -0.16 | -0.19 | -0.20 |

## By year

Sharpe gross / net at the best-gross half-life (h=10), unsmoothed (h0) and at the best-net half-life (h=10).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.77 | 1.33 | 0.88 | 2.38 | 1.62 | 1.33 | 0.88 |
| 2013 | -0.21 | -0.89 | -1.36 | 0.03 | -0.64 | -0.89 | -1.36 |
| 2014 | 0.21 | 0.72 | 0.14 | 1.11 | 0.06 | 0.72 | 0.14 |
| 2015 | 0.01 | 1.82 | 1.21 | 0.45 | -0.57 | 1.82 | 1.21 |
| 2016 | -0.75 | 0.59 | 0.08 | 0.38 | -0.61 | 0.59 | 0.08 |
| 2017 | 0.86 | 1.98 | 1.38 | 0.55 | -0.57 | 1.98 | 1.38 |
| 2018 | 0.55 | -0.25 | -0.86 | -1.73 | -2.77 | -0.25 | -0.86 |
| 2019 | 0.48 | 1.46 | 0.90 | 2.14 | 1.18 | 1.46 | 0.90 |
| 2020 | 0.19 | -0.83 | -1.22 | 0.14 | -0.53 | -0.83 | -1.22 |
| 2021 | -1.31 | -0.19 | -0.57 | -0.43 | -1.02 | -0.19 | -0.57 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=10), gross Sharpe 0.46

- Top 1% of name-days: -385% of the gross P&L (29% of the absolute contributions); top 10 names: -117%.
- Returns clipped at ±30%: gross Sharpe 0.54 (return a year 1.14% against 1.00%).
- Against the market: long side -0.47% a year (Sharpe -0.28), short side 1.48% (Sharpe 0.54; positive = its names lagged the market); long share -47%. Raw: long 7.39%, short -6.38%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -77% | -0.77% | -0.77 | 0.17 |
| mid | 101% | 1.02% | 0.79 | 0.24 |
| high | 75% | 0.76% | 0.39 | 0.59 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| TSLA@2010-06-29 | TSLA | -0.385% | -38.4% | 2517 |
| AAPL@2004-01-02 | AAPL | -0.294% | -29.3% | 2517 |
| FB@2012-05-18 | FB | -0.183% | -18.2% | 2162 |
| NFLX@2004-01-02 | NFLX | -0.136% | -13.6% | 2517 |
| YHOO@2004-01-02 | AABA | -0.115% | -11.5% | 1427 |
| JCP@2004-01-02 | JCP | 0.114% | 11.4% | 1385 |
| RIMM@2004-01-02 | BB | 0.104% | 10.4% | 2307 |
| AMZN@2004-01-02 | AMZN | -0.101% | -10.1% | 2517 |
| LEAP@2005-06-29 |  | -0.100% | -10.0% | 564 |
| MRNA@2018-12-07 | MRNA | -0.082% | -8.2% | 525 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2013-07-15 | LEAP@2005-06-29 | LEAP | -0.00802 | 112.4% | -0.9013% | -9.0% |  |
| 2013-07-25 | FB@2012-05-18 | FB | -0.01817 | 29.6% | -0.5378% | -5.4% |  |
| 2021-01-29 | NVAX@2004-01-02 | NVAX | -0.00821 | 64.9% | -0.5328% | -5.3% |  |
| 2012-04-19 | HGSI@2004-01-02 | HGSI | -0.00540 | 97.6% | -0.5272% | -5.3% |  |
| 2012-07-12 | SVU@2004-01-02 | SVU | -0.01043 | -49.1% | 0.5126% | 5.1% |  |
| 2020-09-01 | ZM@2019-04-18 | ZM | -0.01129 | 40.8% | -0.4603% | -4.6% |  |
| 2021-02-24 | GME@2004-01-02 | GME | -0.00377 | 103.9% | -0.3919% | -3.9% |  |
| 2015-11-02 | HPQ@2004-01-02 | HPQ | -0.00788 | -48.7% | 0.3839% | 3.8% |  |
| 2018-10-10 | ESL@2004-01-02 | ESL | -0.01250 | 30.0% | -0.3748% | -3.7% |  |
| 2020-03-09 | OXY@2004-01-02 | OXY | -0.00717 | -50.5% | 0.3622% | 3.6% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.45

- Top 1% of name-days: -306% of the gross P&L (39% of the absolute contributions); top 10 names: -115%.
- Returns clipped at ±30%: gross Sharpe 0.64 (return a year 1.76% against 1.33%).
- Against the market: long side -0.32% a year (Sharpe -0.17), short side 1.64% (Sharpe 0.48; positive = its names lagged the market); long share -24%. Raw: long 7.55%, short -6.22%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -63% | -0.84% | -0.60 | 0.18 |
| mid | 71% | 0.95% | 0.60 | 0.24 |
| high | 92% | 1.23% | 0.49 | 0.58 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| AAPL@2004-01-02 | AAPL | -0.364% | -27.3% | 2516 |
| LEAP@2005-06-29 |  | -0.299% | -22.4% | 564 |
| GME@2004-01-02 | GME | -0.295% | -22.1% | 2284 |
| TSLA@2010-06-29 | TSLA | -0.274% | -20.5% | 2516 |
| AMZN@2004-01-02 | AMZN | -0.175% | -13.1% | 2516 |
| OXY@2004-01-02 | OXY | 0.136% | 10.2% | 2516 |
| FB@2012-05-18 | FB | -0.135% | -10.1% | 2161 |
| NFLX@2004-01-02 | NFLX | -0.135% | -10.1% | 2516 |
| RIMM@2004-01-02 | BB | 0.109% | 8.2% | 2306 |
| TLRY@2018-07-19 | TLRY | -0.106% | -8.0% | 587 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2013-07-15 | LEAP@2005-06-29 | LEAP | -0.02373 | 112.4% | -2.6670% | -20.0% |  |
| 2021-01-27 | GME@2004-01-02 | GME | -0.00840 | 134.8% | -1.1328% | -8.5% |  |
| 2021-01-26 | GME@2004-01-02 | GME | -0.00966 | 92.7% | -0.8953% | -6.7% |  |
| 2012-07-12 | SVU@2004-01-02 | SVU | -0.01395 | -49.1% | 0.6857% | 5.1% |  |
| 2021-05-07 | MTW@2004-01-02 | MTW | -0.05226 | 12.4% | -0.6462% | -4.8% |  |
| 2021-01-22 | GME@2004-01-02 | GME | -0.01210 | 51.1% | -0.6179% | -4.6% |  |
| 2020-03-09 | OXY@2004-01-02 | OXY | -0.01052 | -50.5% | 0.5311% | 4.0% |  |
| 2012-04-09 | AOL@2009-12-10 | AOL | -0.01190 | 43.3% | -0.5156% | -3.9% |  |
| 2016-10-03 | CAB@2004-06-25 | CAB | -0.03390 | 15.0% | -0.5091% | -3.8% |  |
| 2015-01-14 | RIMM@2004-01-02 | BBRY | -0.01703 | 29.7% | -0.5059% | -3.8% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.56 | -0.40 | -0.14 |

## Trials

Trials in this window, every evaluation counted: **79,963**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
