# r2_ma21_release_morning_gap__dur_split

Release morning gap: on the headline days of releases at 08:30 ET (payrolls, CPI, PPI, retail sales, advance GDP), a stock's within-industry exposure to TLT's release-day shock times this morning's TLT shock, the part not in its own move: Bw(DUR) x (TLT's open-to-15:30 move minus its overnight move): follow the intraday revision, fade the opening read; orthogonal to the stock's residual move to 15:30, hold 1.

Family MA, catalogue idea MA21; neutralisation: industry+style; window cf (2022-01-03 to 2023-12-29); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.89** |
| Sharpe, gross, unsmoothed | 0.21 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 1.02 / 0.22 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.86 / 0.14 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 116% / 13% / 64% |
| rank IC (1 session ahead), mean | 0.0001 |
| IC information ratio, annualised | 0.02 |
| IC t-stat (Newey-West, 10 lags) | 0.02 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0004 / 0.08 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.30 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.89 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.52 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.52 |
| Sharpe, net, traded one session later | 0.30 |
| Sharpe, net of the cost model ($100M) | -0.05 |
| annual return, net of 5 bps | 1.42% |
| daily turnover | 6.2% |
| cost-model cost a year | 2.33% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 2.41% / 0.02% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 20% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.94.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.89 | 0.59 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | 0.21 | 0.51 |
| residual Sharpe after momentum and reversal | 1.02 | 0.85 |
| Sharpe, gross, returns clipped at ±30% | 0.86 | 0.52 |
| rank IC x 100 | 0.01 | 0.34 |
| IC t-stat | 0.02 | 0.73 |
| P&L t-stat, gross, unsmoothed | 0.30 | 0.78 |
| Sharpe, gross, best-net half-life | 0.89 | 0.59 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.52 | 0.24 |
| best-net half-life | 60 | 60 |
| style R² | 0.27 | 0.33 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.89 | **1.02** | -0.11 | -0.14 | 0.08 |
| unsmoothed (h0) | 0.21 | 0.22 | -0.01 | 0.01 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.04 | 0.02 | -0.18 | 0.02 | 0.10 | -0.06 | -0.28 | 0.18 | -0.23 | 0.03 | -0.06 | -0.22 | -0.06 | -0.16 | -0.13 | 0.27 | 0.38 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -3.00 | 0.21 | -3.98% | 4.20% | 33.4% |
| 2 | -1.24 | 0.26 | -2.87% | 3.32% | 26.3% |
| 5 | -0.36 | 0.53 | -0.96% | 2.16% | 17.2% |
| 10 | -0.37 | 0.25 | -1.02% | 1.48% | 11.7% |
| 20 | -0.23 | 0.27 | -0.66% | 1.19% | 9.4% |
| 40 | 0.18 | 0.58 | 0.50% | 0.91% | 7.2% |
| 60 | 0.52 | 0.89 | 1.42% | 0.78% | 6.2% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.01 | -1.15 | 0.05 | -0.27 | 0.26 | 0.92 | -0.25 | -0.05 | -0.89 | 0.39 | 0.24 | -0.60 | -0.65 | -0.26 | 0.33 | -0.51 | -0.60 | 0.11 | -1.99 | -0.02 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2022 | -0.13 | 1.21 | 0.79 | 0.05 | -2.81 | 1.21 | 0.79 |
| 2023 | 0.16 | 0.52 | 0.19 | 0.47 | -3.48 | 0.52 | 0.19 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.89

- Top 1% of name-days: 116% of the gross P&L (13% of the absolute contributions); top 10 names: 64%.
- Returns clipped at ±30%: gross Sharpe 0.86 (return a year 2.25% against 2.45%).
- Against the market: long side 2.41% a year (Sharpe 1.48), short side 0.02% (Sharpe 0.01; positive = its names lagged the market); long share 99%. Raw: long 3.34%, short -0.89%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 41% | 1.01% | 0.63 | 0.31 |
| mid | 13% | 0.33% | 0.25 | 0.32 |
| high | 45% | 1.11% | 0.78 | 0.37 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| AMPH@2014-06-25 | AMPH | 0.219% | 9.0% | 395 |
| MPET@2004-01-02 | TELL | 0.211% | 8.6% | 20 |
| CRK@2004-01-02 | CRK | 0.210% | 8.6% | 501 |
| OPHT@2013-09-25 |  | 0.200% | 8.2% | 372 |
| PRVB@2018-07-24 |  | 0.199% | 8.1% | 78 |
| IMGN@2004-01-02 | IMGN | 0.179% | 7.3% | 207 |
| OII@2004-01-02 | OII | 0.170% | 6.9% | 372 |
| RES@2004-01-02 | RES | 0.164% | 6.7% | 414 |
| IPI@2008-04-22 | IPI | 0.132% | 5.4% | 414 |
| SNTA@2007-02-06 | MDGL | -0.109% | -4.4% | 501 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2023-03-13 | PRVB@2018-07-24 | PRVB | 0.00175 | 259.7% | 0.4557% | 9.4% |  |
| 2022-05-09 | RES@2004-01-02 | RES | -0.02519 | -14.0% | 0.3538% | 7.3% |  |
| 2022-06-09 | AMPH@2014-06-25 | AMPH | -0.01647 | -21.2% | 0.3484% | 7.2% |  |
| 2023-05-03 | IMGN@2004-01-02 | IMGN | 0.00238 | 135.8% | 0.3232% | 6.6% |  |
| 2022-12-19 | SNTA@2007-02-06 | MDGL | -0.00083 | 268.1% | -0.2233% | -4.6% |  |
| 2023-10-10 | GRPN@2011-11-04 | GRPN | -0.00629 | -35.0% | 0.2203% | 4.5% |  |
| 2022-08-04 | CCXI@2012-02-08 | CCXI | 0.00161 | 109.2% | 0.1761% | 3.6% |  |
| 2022-04-08 | FRAC@2017-01-20 | NEX | 0.02139 | 8.2% | 0.1746% | 3.6% |  |
| 2022-06-07 | AMPH@2014-06-25 | AMPH | -0.01635 | 10.5% | -0.1720% | -3.5% |  |
| 2023-08-10 | CLSK@2020-01-24 | CLSK | -0.01051 | 16.0% | -0.1685% | -3.5% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.21

- Top 1% of name-days: 50% of the gross P&L (9% of the absolute contributions); top 10 names: 57%.
- Returns clipped at ±30%: gross Sharpe 0.14 (return a year 0.19% against 0.27%).
- Against the market: long side 0.56% a year (Sharpe 0.64), short side -0.29% (Sharpe -0.28; positive = its names lagged the market); long share 207%. Raw: long -3.72%, short 3.99%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 74% | 0.20% | 0.32 | 0.06 |
| mid | 73% | 0.20% | 0.31 | 0.06 |
| high | -47% | -0.13% | -0.20 | 0.08 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| PRVB@2018-07-24 | PRVB | 0.104% | 38.3% | 15 |
| NSTG@2013-06-26 | NSTG | 0.053% | 19.6% | 76 |
| CDXS@2010-04-22 | CDXS | -0.048% | -17.5% | 52 |
| RLGY@2012-10-11 | HOUS | 0.041% | 15.0% | 93 |
| RUN@2015-08-05 | RUN | 0.037% | 13.6% | 100 |
| CVNA@2017-04-28 | CVNA | -0.036% | -13.2% | 96 |
| SBCF@2004-01-02 | SBCF | 0.031% | 11.2% | 100 |
| ALEC@2019-02-07 | ALEC | -0.028% | -10.4% | 100 |
| NOVA@2019-07-25 | NOVA | 0.027% | 10.0% | 100 |
| BYND@2019-05-02 | BYND | -0.026% | -9.5% | 100 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2023-03-13 | PRVB@2018-07-24 | PRVB | 0.00080 | 259.7% | 0.2090% | 38.6% |  |
| 2022-07-15 | CDXS@2010-04-22 | CDXS | 0.00110 | -44.7% | -0.0491% | -9.1% |  |
| 2022-04-13 | NSTG@2013-06-26 | NSTG | -0.00106 | -33.6% | 0.0358% | 6.6% |  |
| 2023-08-14 | X@2004-01-02 | X | 0.00087 | 36.8% | 0.0320% | 5.9% |  |
| 2023-08-14 | HE@2004-01-02 | HE | -0.00092 | -33.8% | 0.0311% | 5.8% |  |
| 2023-07-19 | CVNA@2017-04-28 | CVNA | -0.00074 | 40.2% | -0.0296% | -5.5% |  |
| 2022-02-11 | GT@2004-01-02 | GT | 0.00107 | -27.4% | -0.0294% | -5.4% |  |
| 2022-08-08 | BBBY@2004-01-02 | BBBY | 0.00072 | 39.8% | 0.0287% | 5.3% |  |
| 2023-02-15 | TTD@2016-09-21 | TTD | 0.00087 | 32.8% | 0.0286% | 5.3% |  |
| 2023-03-13 | QTWO@2014-03-20 | QTWO | -0.00112 | -23.5% | 0.0263% | 4.9% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.14 | -0.02 | -0.14 |

## Trials

Trials in this window, every evaluation counted: **3,396**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
