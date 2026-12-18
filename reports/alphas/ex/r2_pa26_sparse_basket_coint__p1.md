# r2_pa26_sparse_basket_coint__p1

Control (one partner): the same spread z against the single most return-correlated name (OLS hedge ratio), same gate.

Family PX-A, catalogue idea PA26; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.80** |
| Sharpe, gross, unsmoothed | 0.80 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.67 / 0.67 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.84 / 0.84 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 90% / 13% / 44% |
| rank IC (1 session ahead), mean | 0.0001 |
| IC information ratio, annualised | 0.04 |
| IC t-stat (Newey-West, 10 lags) | 0.11 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0004 / 0.30 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.21 |
| best-net smoothing half-life (sessions) | 5 |
| Sharpe, gross, best-net half-life | 0.66 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.18 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.75 |
| Sharpe, net, traded one session later | -0.40 |
| Sharpe, net of the cost model ($100M) | -2.02 |
| annual return, net of 5 bps | -0.41% |
| daily turnover | 13.2% |
| cost-model cost a year | 6.01% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.60% / 0.90% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 16% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.95.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.80 | 0.70 |
| best-gross half-life | 0 | 2 |
| Sharpe, gross, unsmoothed | 0.80 | 0.70 |
| residual Sharpe after momentum and reversal | 0.67 | 0.68 |
| Sharpe, gross, returns clipped at ±30% | 0.84 | 0.77 |
| rank IC x 100 | 0.01 | -0.05 |
| IC t-stat | 0.11 | -0.33 |
| P&L t-stat, gross, unsmoothed | 2.21 | 1.92 |
| Sharpe, gross, best-net half-life | 0.66 | 0.62 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.18 | -0.12 |
| best-net half-life | 5 | 5 |
| style R² | 0.17 | 0.22 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.80 | **0.67** | -0.12 | 0.24 | 0.18 |
| unsmoothed (h0) | 0.80 | 0.67 | -0.12 | 0.24 | 0.18 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.10 | 0.14 | 0.03 | -0.05 | -0.00 | 0.11 | -0.31 | -0.15 | -0.09 | -0.20 | 0.13 | 0.17 | 0.07 | 0.08 | -0.09 | 0.17 | -0.25 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.75 | 0.80 | -1.91% | 3.69% | 29.3% |
| 2 | -0.21 | 0.76 | -0.51% | 2.07% | 16.4% |
| 5 | -0.18 | 0.66 | -0.41% | 1.66% | 13.2% |
| 10 | -0.35 | 0.43 | -0.76% | 1.43% | 11.4% |
| 20 | -0.41 | 0.25 | -0.79% | 1.03% | 8.2% |
| 40 | -0.45 | 0.09 | -0.82% | 0.73% | 5.8% |
| 60 | -0.40 | 0.09 | -0.68% | 0.59% | 4.7% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.01 | 0.03 | -0.02 | -0.04 | 0.01 | -0.03 | -0.07 | -0.00 | -0.01 | 0.01 | -0.03 | -0.08 | -0.04 | -0.12 | -0.11 | -0.17 | -0.20 | -0.25 | -0.24 | -0.25 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=5).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.62 | 2.52 | 0.60 | 2.52 | 0.60 | 1.52 | 0.63 |
| 2013 | -0.33 | -0.98 | -3.22 | -0.98 | -3.22 | -1.38 | -2.52 |
| 2014 | -0.40 | -1.35 | -3.35 | -1.35 | -3.35 | -1.39 | -2.39 |
| 2015 | -0.68 | -0.06 | -1.77 | -0.06 | -1.77 | 0.15 | -0.73 |
| 2016 | 0.39 | 0.78 | -0.97 | 0.78 | -0.97 | 1.49 | 0.64 |
| 2017 | 0.21 | 1.48 | -0.37 | 1.48 | -0.37 | 1.08 | 0.14 |
| 2018 | -0.28 | -0.06 | -1.69 | -0.06 | -1.69 | -0.16 | -0.92 |
| 2019 | 0.46 | 1.06 | -0.67 | 1.06 | -0.67 | 2.25 | 1.38 |
| 2020 | 0.22 | 1.96 | 1.02 | 1.96 | 1.02 | 1.66 | 1.02 |
| 2021 | -0.04 | 1.57 | 0.09 | 1.57 | 0.09 | 0.53 | -0.25 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.80

- Top 1% of name-days: 90% of the gross P&L (13% of the absolute contributions); top 10 names: 44%.
- Returns clipped at ±30%: gross Sharpe 0.84 (return a year 2.10% against 2.04%).
- Against the market: long side 0.47% a year (Sharpe 0.24), short side 1.57% (Sharpe 0.71; positive = its names lagged the market); long share 23%. Raw: long 8.35%, short -6.31%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 5% | 0.10% | 0.06 | 0.33 |
| mid | 31% | 0.64% | 0.40 | 0.32 |
| high | 64% | 1.30% | 0.93 | 0.35 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| BHI@2004-01-02 | BKR | 0.209% | 10.3% | 273 |
| CLR@2007-05-15 | CLR | -0.136% | -6.7% | 461 |
| GIII@2004-01-02 | GIII | 0.119% | 5.9% | 579 |
| APO@2011-03-30 | APO | 0.114% | 5.6% | 116 |
| NVRO@2014-11-06 | NVRO | 0.109% | 5.3% | 225 |
| EFX@2004-01-02 | EFX | 0.105% | 5.1% | 414 |
| DLPH@2011-11-17 | APTV | 0.101% | 5.0% | 512 |
| CD@2004-01-02 | CAR | 0.093% | 4.6% | 280 |
| MA@2006-05-25 | MA | 0.088% | 4.3% | 912 |
| ARMK@2013-12-12 | ARMK | 0.088% | 4.3% | 594 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-03-24 | APO@2011-03-30 | APO | 0.06573 | 15.5% | 1.0164% | 5.0% |  |
| 2020-03-24 | V@2008-03-19 | V | -0.06753 | 13.8% | -0.9347% | -4.6% |  |
| 2020-03-24 | BHI@2004-01-02 | BKR | 0.03961 | 20.6% | 0.8150% | 4.0% |  |
| 2020-03-30 | EIDX@2018-06-20 | EIDX | -0.04938 | 16.3% | -0.8074% | -4.0% |  |
| 2020-03-24 | MA@2006-05-25 | MA | 0.04388 | 16.6% | 0.7289% | 3.6% |  |
| 2020-03-25 | MA@2006-05-25 | MA | -0.08583 | 8.2% | -0.7027% | -3.5% |  |
| 2020-04-01 | NVRO@2014-11-06 | NVRO | 0.06234 | -10.5% | -0.6565% | -3.2% |  |
| 2020-03-19 | WK@2014-12-12 | WK | 0.03258 | 19.3% | 0.6275% | 3.1% |  |
| 2020-03-09 | CLR@2007-05-15 | CLR | 0.01163 | -52.5% | -0.6110% | -3.0% |  |
| 2020-03-18 | BLX@2004-01-02 | BLX | 0.02409 | -24.5% | -0.5898% | -2.9% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.17 | -0.11 | 0.19 |

## Trials

Trials in this window, every evaluation counted: **58,578**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
