# r2_xs11_uncovered_filing__negspread_hold21

As __negspread, held flat 21 sessions.

Family XS, catalogue idea XS11; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.08** |
| Sharpe, gross, unsmoothed | 0.08 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.07 / 0.07 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.17 / 0.17 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 234% / 14% / 215% |
| rank IC (1 session ahead), mean | -0.0001 |
| IC information ratio, annualised | -0.08 |
| IC t-stat (Newey-West, 10 lags) | -0.23 |
| years with positive IC | 40% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | -0.0005 / -0.38 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.24 |
| best-net smoothing half-life (sessions) | 20 |
| Sharpe, gross, best-net half-life | -0.19 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.71 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.83 |
| Sharpe, net, traded one session later | -0.70 |
| Sharpe, net of the cost model ($100M) | -1.36 |
| annual return, net of 5 bps | -1.38% |
| daily turnover | 6.0% |
| cost-model cost a year | 2.03% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -0.98% / 0.62% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.88.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.08 | 0.12 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.08 | 0.12 |
| residual Sharpe after momentum and reversal | 0.07 | 0.10 |
| Sharpe, gross, returns clipped at ±30% | 0.17 | 0.19 |
| rank IC x 100 | -0.01 | -0.02 |
| IC t-stat | -0.23 | -0.44 |
| P&L t-stat, gross, unsmoothed | 0.24 | 0.37 |
| Sharpe, gross, best-net half-life | -0.19 | -0.10 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.71 | -0.53 |
| best-net half-life | 20 | 20 |
| style R² | 0.04 | 0.17 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.08 | **0.07** | 0.01 | 0.01 | 0.00 |
| unsmoothed (h0) | 0.08 | 0.07 | 0.01 | 0.01 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.12 | -0.09 | 0.01 | 0.01 | 0.05 | 0.07 | 0.00 | 0.08 | -0.05 | 0.03 | -0.05 | -0.05 | -0.03 | -0.07 | 0.05 | 0.04 | -0.60 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.83 | 0.08 | -2.60% | 2.61% | 20.7% |
| 2 | -0.74 | -0.04 | -2.14% | 1.78% | 14.1% |
| 5 | -0.74 | -0.10 | -1.90% | 1.39% | 11.0% |
| 10 | -0.72 | -0.14 | -1.62% | 1.06% | 8.4% |
| 20 | -0.71 | -0.19 | -1.38% | 0.75% | 6.0% |
| 40 | -0.74 | -0.29 | -1.29% | 0.54% | 4.3% |
| 60 | -0.74 | -0.32 | -1.24% | 0.46% | 3.7% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.01 | -0.01 | -0.02 | -0.02 | -0.03 | -0.04 | -0.05 | -0.05 | -0.06 | -0.10 | -0.08 | -0.06 | -0.08 | -0.07 | -0.09 | -0.11 | -0.06 | -0.04 | -0.05 | -0.06 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=20).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.02 | 0.03 | -1.00 | 0.03 | -1.00 | -0.08 | -0.67 |
| 2013 | 0.04 | 1.74 | 0.58 | 1.74 | 0.58 | 2.08 | 1.41 |
| 2014 | -0.16 | -0.49 | -1.56 | -0.49 | -1.56 | -0.53 | -1.17 |
| 2015 | 0.12 | 0.49 | -0.35 | 0.49 | -0.35 | 0.49 | 0.05 |
| 2016 | 0.02 | -0.59 | -1.56 | -0.59 | -1.56 | -2.73 | -3.26 |
| 2017 | -0.06 | -1.51 | -2.48 | -1.51 | -2.48 | -1.94 | -2.49 |
| 2018 | -0.11 | -0.58 | -1.50 | -0.58 | -1.50 | -0.68 | -1.25 |
| 2019 | -0.05 | 0.09 | -0.71 | 0.09 | -0.71 | 0.30 | -0.22 |
| 2020 | 0.11 | 0.88 | 0.15 | 0.88 | 0.15 | 1.07 | 0.66 |
| 2021 | -0.00 | 0.62 | -0.25 | 0.62 | -0.25 | -0.21 | -0.67 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.08

- Top 1% of name-days: 234% of the gross P&L (14% of the absolute contributions); top 10 names: 215%.
- Returns clipped at ±30%: gross Sharpe 0.17 (return a year 0.52% against 0.26%).
- Against the market: long side -0.62% a year (Sharpe -0.23), short side 0.87% (Sharpe 0.35; positive = its names lagged the market); long share -253%. Raw: long 7.22%, short -6.96%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -34% | -0.09% | -0.04 | 0.29 |
| mid | -94% | -0.24% | -0.12 | 0.33 |
| high | 228% | 0.59% | 0.33 | 0.38 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| PBYI@2012-10-19 | PBYI | 0.183% | 70.3% | 521 |
| PENN@2004-01-02 | PENN | 0.152% | 58.4% | 512 |
| AXK@2004-01-02 | AXDX | -0.132% | -50.7% | 244 |
| CDIS@2004-01-02 | HLX | 0.130% | 49.9% | 505 |
| SAVE@2011-05-26 | SAVE | 0.118% | 45.2% | 387 |
| RIG@2004-01-02 | RIG | 0.117% | 44.9% | 447 |
| SRNE@2013-10-25 | SRNE | -0.103% | -39.3% | 332 |
| ZGNX@2010-11-23 | ZGNX | -0.101% | -38.8% | 196 |
| ERI@2014-09-22 | CZR | 0.099% | 38.0% | 272 |
| PCG@2004-01-02 | PCG | 0.097% | 37.3% | 766 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2018-02-14 | FOSL@2004-01-02 | FOSL | -0.01148 | 87.7% | -1.0072% | -38.7% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | -0.00548 | 172.2% | -0.9444% | -36.3% |  |
| 2013-02-25 | AFFY@2006-12-15 | AFFY | 0.00894 | -85.4% | -0.7631% | -29.3% | yes |
| 2015-01-16 | ASPS@2009-08-10 | ASPS | -0.01444 | 50.6% | -0.7300% | -28.0% |  |
| 2019-05-09 | CNDTw@2016-12-13 | CNDT | 0.01877 | -38.8% | -0.7281% | -27.9% |  |
| 2021-07-22 | MCRB@2015-06-26 | MCRB | 0.01156 | -61.8% | -0.7150% | -27.4% |  |
| 2015-09-29 | OVAS@2013-04-30 | OVAS | 0.01728 | -41.0% | -0.7082% | -27.2% |  |
| 2019-01-24 | PCG@2004-01-02 | PCG | 0.00871 | 74.6% | 0.6496% | 24.9% |  |
| 2017-05-22 | PBYI@2012-10-19 | PBYI | 0.01644 | 39.2% | 0.6436% | 24.7% |  |
| 2015-08-28 | ARIA@2004-01-02 | ARIA | 0.01518 | 41.7% | 0.6329% | 24.3% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.01 | -0.00 | -0.03 |

## Trials

Trials in this window, every evaluation counted: **17,992**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
