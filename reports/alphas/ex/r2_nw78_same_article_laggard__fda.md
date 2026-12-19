# r2_nw78_same_article_laggard__fda

As main on fda-channel articles only (variant c).

Family NW, catalogue idea NW78; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=10)** | **0.45** |
| Sharpe, gross, unsmoothed | -0.60 |
| Sharpe, gross, after momentum and reversal (h=10 / h0) | 0.43 / -0.59 |
| Sharpe, gross, returns clipped at ±30% (h=10 / h0) | 0.44 / -0.60 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 90% / 47% / 61% |
| rank IC (1 session ahead), mean | -0.0158 |
| IC information ratio, annualised | -1.88 |
| IC t-stat (Newey-West, 10 lags) | -2.47 |
| years with positive IC | 30% |
| share of names scored exactly 0 (sparse above 50%) | 100% |
| event IC (scored names only), mean / t-stat | n/a / n/a |
| P&L t-stat, gross, unsmoothed (Newey-West) | -1.73 |
| best-net smoothing half-life (sessions) | 10 |
| Sharpe, gross, best-net half-life | 0.45 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.27 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.27 |
| Sharpe, net, traded one session later | 0.36 |
| Sharpe, net of the cost model ($100M) | -0.23 |
| annual return, net of 5 bps | 1.72% |
| daily turnover | 7.5% |
| cost-model cost a year | 4.14% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.20% / 1.64% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 18% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.91.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.45 | 0.47 |
| best-gross half-life | 10 | 10 |
| Sharpe, gross, unsmoothed | -0.60 | -0.37 |
| residual Sharpe after momentum and reversal | 0.43 | 0.49 |
| Sharpe, gross, returns clipped at ±30% | 0.44 | 0.47 |
| rank IC x 100 | -1.58 | -0.45 |
| IC t-stat | -2.47 | -1.03 |
| P&L t-stat, gross, unsmoothed | -1.73 | -1.07 |
| Sharpe, gross, best-net half-life | 0.45 | 0.47 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.27 | 0.37 |
| best-net half-life | 10 | 10 |
| style R² | 0.01 | 0.01 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=10) | 0.45 | **0.43** | -0.01 | 0.04 | 0.00 |
| unsmoothed (h0) | -0.60 | -0.59 | 0.02 | -0.03 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.03 | -0.00 | 0.03 | -0.02 | 0.03 | 0.02 | -0.01 | -0.03 | 0.01 | -0.01 | 0.01 | -0.02 | 0.01 | -0.02 | 0.03 | 0.01 | 0.30 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.08 | -0.60 | -3.85% | 1.68% | 13.3% |
| 2 | -0.63 | -0.31 | -3.03% | 1.43% | 11.3% |
| 5 | 0.23 | 0.44 | 1.43% | 1.17% | 9.3% |
| 10 | 0.27 | 0.45 | 1.72% | 0.94% | 7.5% |
| 20 | 0.19 | 0.34 | 1.16% | 0.68% | 5.4% |
| 40 | -0.15 | -0.02 | -0.89% | 0.52% | 4.1% |
| 60 | -0.11 | 0.01 | -0.66% | 0.47% | 3.7% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -1.58 | -1.27 | -1.15 | -0.74 | 0.25 | 0.03 | -0.29 | -0.39 | 0.37 | 0.19 | 0.07 | 0.11 | 0.83 | 0.59 | 0.55 | 0.73 | 0.50 | -0.06 | -0.37 | -0.21 |

## By year

Sharpe gross / net at the best-gross half-life (h=10), unsmoothed (h0) and at the best-net half-life (h=10).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -2.59 | 0.93 | 0.65 | 0.94 | 0.44 | 0.93 | 0.65 |
| 2013 | -3.03 | 0.33 | 0.13 | -0.25 | -0.96 | 0.33 | 0.13 |
| 2014 | 1.07 | 0.57 | 0.43 | 0.69 | 0.27 | 0.57 | 0.43 |
| 2015 | 0.81 | 0.71 | 0.52 | -0.42 | -1.05 | 0.71 | 0.52 |
| 2016 | -5.70 | 0.25 | 0.05 | -0.47 | -1.14 | 0.25 | 0.05 |
| 2017 | 2.75 | -1.04 | -1.31 | 0.03 | -0.53 | -1.04 | -1.31 |
| 2018 | -1.88 | 0.70 | 0.57 | -0.85 | -1.24 | 0.70 | 0.57 |
| 2019 | -3.20 | -2.43 | -2.65 | -3.05 | -3.47 | -2.43 | -2.65 |
| 2020 | -2.10 | 2.13 | 1.97 | -1.01 | -1.44 | 2.13 | 1.97 |
| 2021 | -1.74 | 0.92 | 0.72 | -1.27 | -1.92 | 0.92 | 0.72 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=10), gross Sharpe 0.45

- Top 1% of name-days: 90% of the gross P&L (47% of the absolute contributions); top 10 names: 61%.
- Returns clipped at ±30%: gross Sharpe 0.44 (return a year 2.76% against 2.85%).
- Against the market: long side 1.20% a year (Sharpe 0.20), short side 1.64% (Sharpe 0.35; positive = its names lagged the market); long share 42%. Raw: long 6.08%, short -3.23%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -12% | -0.33% | -0.12 | 0.17 |
| mid | 23% | 0.65% | 0.18 | 0.16 |
| high | 89% | 2.53% | 0.51 | 0.40 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| BTAI@2018-03-08 | BTAI | 0.865% | 30.4% | 368 |
| TSRO@2012-06-28 |  | 0.781% | 27.4% | 997 |
| MYL@2004-01-02 |  | -0.646% | -22.7% | 1572 |
| INCY@2004-01-02 | INCY | 0.594% | 20.9% | 1830 |
| BMY@2004-01-02 | BMY | -0.575% | -20.2% | 1830 |
| DGX@2004-01-02 | DGX | 0.538% | 18.9% | 1830 |
| MRNA@2018-12-07 | MRNA | 0.508% | 17.9% | 446 |
| LLY@2004-01-02 | LLY | 0.459% | 16.1% | 1830 |
| ISIS@2004-01-02 | IONS | -0.425% | -14.9% | 1830 |
| PFE@2004-01-02 | PFE | -0.370% | -13.0% | 1830 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2018-11-16 | TSRO@2012-06-28 | TSRO | 0.13541 | 31.5% | 4.2625% | 15.0% |  |
| 2018-11-09 | TSRO@2012-06-28 | TSRO | 0.17303 | -18.8% | -3.2523% | -11.4% |  |
| 2018-12-03 | TSRO@2012-06-28 | TSRO | 0.04860 | 58.5% | 2.8420% | 10.0% |  |
| 2018-04-04 | BLUE@2013-06-19 | BLUE | 0.33497 | 7.9% | 2.6409% | 9.3% |  |
| 2014-09-22 | TKMR@2010-11-15 | TKMR | 0.15165 | 17.1% | 2.5952% | 9.1% |  |
| 2018-09-10 | ACOR@2006-02-10 | ACOR | 0.10193 | -24.5% | -2.4973% | -8.8% |  |
| 2020-03-16 | CTLT@2014-07-31 | CTLT | 0.13001 | -18.7% | -2.4363% | -8.6% |  |
| 2016-01-28 | INCY@2004-01-02 | INCY | 0.23707 | -9.6% | -2.2699% | -8.0% |  |
| 2014-10-01 | TKMR@2010-11-15 | TKMR | 0.12304 | 18.2% | 2.2408% | 7.9% |  |
| 2014-10-06 | TKMR@2010-11-15 | TKMR | 0.11892 | -18.7% | -2.2269% | -7.8% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.60

- Top 1% of name-days: 75% of the gross P&L (40% of the absolute contributions); top 10 names: 58%.
- Returns clipped at ±30%: gross Sharpe -0.60 (return a year -2.10% against -2.12%).
- Against the market: long side -1.76% a year (Sharpe -0.53), short side -0.36% (Sharpe -0.13; positive = its names lagged the market); long share 83%. Raw: long 0.83%, short -2.95%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 58% | -1.24% | -0.62 | 0.05 |
| mid | 32% | -0.68% | -0.31 | 0.04 |
| high | 10% | -0.21% | -0.07 | 0.09 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| PFE@2004-01-02 | PFE | -1.000% | 47.1% | 461 |
| RGNX@2015-09-17 | RGNX | 0.540% | -25.4% | 248 |
| LLY@2004-01-02 | LLY | -0.436% | 20.6% | 461 |
| INCY@2004-01-02 | INCY | 0.342% | -16.1% | 461 |
| CHRS@2014-11-06 | CHRS | -0.336% | 15.8% | 332 |
| ABBVw@2012-12-10 | ABBV | -0.321% | 15.1% | 416 |
| ADXS@2013-10-17 | ADXS | -0.307% | 14.5% | 126 |
| ALNY@2004-05-28 | ALNY | 0.289% | -13.6% | 461 |
| BEAM@2020-02-06 | BEAM | 0.278% | -13.1% | 87 |
| WPI@2004-01-02 |  | -0.274% | 12.9% | 354 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2018-11-01 | TSRO@2012-06-28 | TSRO | 0.28448 | 10.4% | 2.9552% | -13.9% |  |
| 2018-04-04 | BLUE@2013-06-19 | BLUE | 0.35875 | 7.9% | 2.8284% | -13.3% |  |
| 2020-04-06 | RGNX@2015-09-17 | RGNX | 0.33592 | 8.4% | 2.8205% | -13.3% |  |
| 2017-03-21 | ALNY@2004-05-28 | ALNY | -0.28522 | -9.2% | 2.6272% | -12.4% |  |
| 2016-11-09 | BIIB@2004-01-02 | BIIB | 0.30691 | 8.2% | 2.5188% | -11.9% |  |
| 2021-04-26 | BEAM@2020-02-06 | BEAM | 0.32913 | 6.6% | 2.1822% | -10.3% |  |
| 2016-11-09 | PFE@2004-01-02 | PFE | -0.30450 | 7.1% | -2.1518% | 10.1% |  |
| 2018-01-11 | RGNX@2015-09-17 | RGNX | 0.31661 | 6.8% | 2.1484% | -10.1% |  |
| 2019-06-24 | IRWD@2010-02-03 | IRWD | 0.34328 | -6.1% | -2.1005% | 9.9% |  |
| 2018-10-31 | TSRO@2012-06-28 | TSRO | 0.28353 | -7.3% | -2.0830% | 9.8% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.73 | -1.52 | -1.34 |

## Trials

Trials in this window, every evaluation counted: **86,291**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
