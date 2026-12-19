# r2_an1_rc_quiet_signed__muted_all0

As muted_all with sign(x) * z1530[k] < 0.

Family AN, catalogue idea AN1; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.77** |
| Sharpe, gross, unsmoothed | 0.77 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.71 / 0.71 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.78 / 0.78 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 26% / 13% / -4% |
| rank IC (1 session ahead), mean | 0.0010 |
| IC information ratio, annualised | 0.70 |
| IC t-stat (Newey-West, 10 lags) | 2.24 |
| years with positive IC | 70% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0081 / 2.57 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.43 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.55 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.23 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.18 |
| Sharpe, net, traded one session later | 0.16 |
| Sharpe, net of the cost model ($100M) | -0.07 |
| annual return, net of 5 bps | 0.57% |
| daily turnover | 4.2% |
| cost-model cost a year | 1.25% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.40% / 0.91% |
| beta to the equal-weighted market | 0.03 |
| universe coverage | 95% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.87.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.77 | 0.80 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.77 | 0.80 |
| residual Sharpe after momentum and reversal | 0.71 | 0.70 |
| Sharpe, gross, returns clipped at ±30% | 0.78 | 0.81 |
| rank IC x 100 | 0.10 | 0.10 |
| IC t-stat | 2.24 | 2.19 |
| P&L t-stat, gross, unsmoothed | 2.43 | 2.62 |
| Sharpe, gross, best-net half-life | 0.55 | 0.44 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.23 | 0.18 |
| best-net half-life | 60 | 60 |
| style R² | 0.11 | 0.15 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.77 | **0.71** | -0.10 | 0.25 | 0.02 |
| unsmoothed (h0) | 0.77 | 0.71 | -0.10 | 0.25 | 0.02 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.25 | 0.20 | 0.14 | 0.00 | 0.02 | 0.08 | 0.05 | -0.18 | -0.09 | -0.08 | -0.03 | 0.07 | -0.04 | 0.08 | 0.01 | 0.11 | 0.04 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.18 | 0.77 | -1.36% | 6.99% | 55.4% |
| 2 | -0.06 | 0.53 | -0.38% | 3.67% | 29.1% |
| 5 | -0.04 | 0.42 | -0.21% | 2.21% | 17.5% |
| 10 | 0.02 | 0.43 | 0.09% | 1.41% | 11.2% |
| 20 | 0.09 | 0.45 | 0.30% | 0.91% | 7.2% |
| 40 | 0.19 | 0.52 | 0.51% | 0.62% | 4.9% |
| 60 | 0.23 | 0.55 | 0.57% | 0.53% | 4.2% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.10 | 0.08 | 0.06 | -0.01 | 0.04 | 0.09 | 0.08 | 0.06 | 0.04 | 0.00 | -0.00 | 0.02 | 0.04 | 0.04 | -0.01 | -0.02 | -0.01 | 0.05 | 0.05 | 0.01 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.14 | 0.50 | -0.63 | 0.50 | -0.63 | 0.13 | -0.17 |
| 2013 | -0.01 | 0.40 | -0.80 | 0.40 | -0.80 | 1.64 | 1.19 |
| 2014 | 0.07 | -0.76 | -1.77 | -0.76 | -1.77 | 0.26 | -0.09 |
| 2015 | 0.36 | 1.69 | 0.70 | 1.69 | 0.70 | 0.75 | 0.43 |
| 2016 | 0.01 | 1.14 | 0.16 | 1.14 | 0.16 | -1.09 | -1.47 |
| 2017 | 0.15 | 1.05 | 0.03 | 1.05 | 0.03 | 0.47 | 0.14 |
| 2018 | -0.01 | 0.81 | -0.26 | 0.81 | -0.26 | 0.67 | 0.40 |
| 2019 | -0.07 | 0.79 | -0.18 | 0.79 | -0.18 | 0.77 | 0.46 |
| 2020 | 0.23 | 1.02 | 0.30 | 1.02 | 0.30 | -0.55 | -0.84 |
| 2021 | 0.10 | 0.86 | 0.11 | 0.86 | 0.11 | 2.61 | 2.35 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.77

- Top 1% of name-days: 26% of the gross P&L (13% of the absolute contributions); top 10 names: -4%.
- Returns clipped at ±30%: gross Sharpe 0.78 (return a year 5.85% against 5.85%).
- Against the market: long side 3.99% a year (Sharpe 0.62), short side 1.85% (Sharpe 0.31; positive = its names lagged the market); long share 68%. Raw: long 11.21%, short -5.35%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 13% | 0.78% | 0.27 | 0.07 |
| mid | 44% | 2.60% | 0.53 | 0.24 |
| high | 42% | 2.47% | 0.43 | 0.57 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| OAS@2010-06-17 | OAS | -0.607% | -10.4% | 204 |
| OXY@2004-01-02 | OXY | -0.537% | -9.2% | 224 |
| RIMM@2004-01-02 | BB | 0.431% | 7.4% | 140 |
| SWN@2004-01-02 | SWN | 0.405% | 6.9% | 137 |
| RIG@2004-01-02 | RIG | 0.379% | 6.5% | 198 |
| WLK@2004-08-11 | WLK | -0.336% | -5.7% | 92 |
| NYLD@2013-07-17 | CWEN | -0.320% | -5.5% | 20 |
| STM@2004-01-02 | STM | 0.315% | 5.4% | 113 |
| ATW@2004-01-02 | ATW | 0.305% | 5.2% | 152 |
| REXX@2007-07-25 | REXX | -0.291% | -5.0% | 39 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2021-01-27 | GME@2004-01-02 | GME | 0.02380 | 134.8% | 3.2091% | 5.5% |  |
| 2019-08-30 | ULTA@2007-10-25 | ULTA | -0.10680 | -29.6% | 3.1562% | 5.4% |  |
| 2015-05-15 | NYLD@2013-07-17 | NYLD | 0.05961 | -48.8% | -2.9096% | -5.0% |  |
| 2018-12-26 | NBL@2004-01-02 | NBL | 0.25418 | 9.9% | 2.5183% | 4.3% |  |
| 2017-10-26 | CELG@2004-01-02 | CELG | 0.14422 | -16.4% | -2.3606% | -4.0% |  |
| 2020-06-05 | OXY@2004-01-02 | OXY | -0.06607 | 33.7% | -2.2264% | -3.8% |  |
| 2020-01-28 | DLPH@2017-12-05 | DLPH | -0.03559 | 59.8% | -2.1284% | -3.6% |  |
| 2019-04-02 | IRWD@2010-02-03 | IRWD | 0.15892 | -12.2% | -1.9383% | -3.3% |  |
| 2021-08-09 | MRNA@2018-12-07 | MRNA | -0.10872 | 17.1% | -1.8591% | -3.2% |  |
| 2014-11-18 | WFR@2004-01-02 | SUNE | 0.06242 | 29.3% | 1.8302% | 3.1% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.02 | 0.22 | 0.06 |

## Trials

Trials in this window, every evaluation counted: **88,118**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
