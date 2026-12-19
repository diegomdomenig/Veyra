# r2_fc31_cfo_resid_10q__esue_h5

__esue (c residualised on the release's EPS and revenue surprises) at DECAY 5.

Family FU-C, catalogue idea FC31; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **2.13** |
| Sharpe, gross, unsmoothed | 2.13 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 2.13 / 2.13 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 2.19 / 2.19 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 38% / 22% / 18% |
| rank IC (1 session ahead), mean | 0.0067 |
| IC information ratio, annualised | 4.88 |
| IC t-stat (Newey-West, 10 lags) | 8.48 |
| years with positive IC | 100% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0269 / 9.35 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 6.62 |
| best-net smoothing half-life (sessions) | 0 |
| Sharpe, gross, best-net half-life | 2.13 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.70 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.70 |
| Sharpe, net, traded one session later | -0.47 |
| Sharpe, net of the cost model ($100M) | -5.82 |
| annual return, net of 5 bps | 2.03% |
| daily turnover | 33.0% |
| cost-model cost a year | 28.38% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 3.77% / 2.52% |
| beta to the equal-weighted market | -0.03 |
| universe coverage | 41% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.91.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 2.13 | 1.92 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 2.13 | 1.92 |
| residual Sharpe after momentum and reversal | 2.13 | 1.98 |
| Sharpe, gross, returns clipped at ±30% | 2.19 | 2.03 |
| rank IC x 100 | 0.67 | 0.66 |
| IC t-stat | 8.48 | 8.23 |
| P&L t-stat, gross, unsmoothed | 6.62 | 5.88 |
| Sharpe, gross, best-net half-life | 2.13 | 1.92 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.70 | 0.55 |
| best-net half-life | 0 | 0 |
| style R² | 0.06 | 0.06 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 2.13 | **2.13** | 0.04 | -0.02 | 0.00 |
| unsmoothed (h0) | 2.13 | 2.13 | 0.04 | -0.02 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.18 | -0.14 | 0.04 | 0.01 | -0.02 | -0.05 | 0.02 | 0.01 | -0.06 | 0.11 | -0.01 | -0.05 | -0.02 | -0.07 | 0.06 | 0.06 | 0.91 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.70 | 2.13 | 2.03% | 4.16% | 33.0% |
| 2 | 0.07 | 1.16 | 0.16% | 2.57% | 20.4% |
| 5 | -0.26 | 0.91 | -0.42% | 1.73% | 13.7% |
| 10 | -0.38 | 0.72 | -0.55% | 1.39% | 11.0% |
| 20 | 0.19 | 0.80 | 0.27% | 0.64% | 5.0% |
| 40 | 0.23 | 0.69 | 0.35% | 0.46% | 3.6% |
| 60 | 0.27 | 0.69 | 0.43% | 0.43% | 3.4% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.67 | 0.38 | 0.33 | 0.22 | 0.20 | 0.18 | 0.21 | 0.12 | 0.11 | 0.19 | 0.17 | 0.11 | 0.12 | 0.08 | 0.04 | 0.07 | 0.11 | 0.13 | 0.03 | 0.14 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=0).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.34 | 1.09 | -1.00 | 1.09 | -1.00 | 1.09 | -1.00 |
| 2013 | 0.66 | 2.83 | 0.39 | 2.83 | 0.39 | 2.83 | 0.39 |
| 2014 | 0.59 | 2.68 | 0.48 | 2.68 | 0.48 | 2.68 | 0.48 |
| 2015 | 0.74 | 3.32 | 1.49 | 3.32 | 1.49 | 3.32 | 1.49 |
| 2016 | 0.86 | 3.17 | 1.49 | 3.17 | 1.49 | 3.17 | 1.49 |
| 2017 | 1.35 | 4.22 | 2.17 | 4.22 | 2.17 | 4.22 | 2.17 |
| 2018 | 0.97 | 2.69 | 1.28 | 2.69 | 1.28 | 2.69 | 1.28 |
| 2019 | 0.44 | 1.09 | -0.76 | 1.09 | -0.76 | 1.09 | -0.76 |
| 2020 | 0.48 | 1.76 | 0.99 | 1.76 | 0.99 | 1.76 | 0.99 |
| 2021 | 0.17 | 1.41 | 0.06 | 1.41 | 0.06 | 1.41 | 0.06 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 2.13

- Top 1% of name-days: 38% of the gross P&L (22% of the absolute contributions); top 10 names: 18%.
- Returns clipped at ±30%: gross Sharpe 2.19 (return a year 6.34% against 6.29%).
- Against the market: long side 3.77% a year (Sharpe 1.66), short side 2.52% (Sharpe 1.11; positive = its names lagged the market); long share 60%. Raw: long 4.42%, short 1.87%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 60% | 3.76% | 1.88 | 0.12 |
| mid | 26% | 1.61% | 0.88 | 0.13 |
| high | 15% | 0.92% | 0.65 | 0.16 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| FLXN@2014-02-12 |  | 0.229% | 3.6% | 52 |
| CTRN@2005-05-18 | CTRN | 0.212% | 3.4% | 78 |
| ZIXI@2004-01-02 | ZIXI | 0.207% | 3.3% | 9 |
| CMTL@2004-01-02 | CMTL | 0.189% | 3.0% | 105 |
| FRAN@2011-07-22 | FRAN | -0.165% | -2.6% | 59 |
| JWN@2004-01-02 | JWN | 0.163% | 2.6% | 103 |
| NAV@2004-01-02 | NAV | 0.161% | 2.6% | 88 |
| DDS@2004-01-02 | DDS | 0.158% | 2.5% | 103 |
| HDS@2013-06-27 | HDS | -0.141% | -2.2% | 58 |
| DOMO@2018-06-29 | DOMO | 0.131% | 2.1% | 12 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-03-16 | FLXN@2014-02-12 | FLXN | -0.07021 | -32.2% | 2.2635% | 3.6% |  |
| 2020-03-19 | HDS@2013-06-27 | HDS | -0.06632 | 23.6% | -1.5665% | -2.5% |  |
| 2020-03-18 | TRMR@2013-06-27 | TLRA | -0.06484 | -20.7% | 1.3415% | 2.1% |  |
| 2020-03-18 | TROX@2012-06-18 | TROX | 0.06765 | -19.2% | -1.3006% | -2.1% |  |
| 2020-03-13 | REGI@2012-01-19 | REGI | -0.02514 | 46.8% | -1.1774% | -1.9% |  |
| 2020-03-16 | AKBA@2014-03-20 | AKBA | 0.08049 | -14.5% | -1.1636% | -1.9% |  |
| 2018-03-20 | ARNA@2004-01-02 | ARNA | 0.03655 | 28.7% | 1.0484% | 1.7% |  |
| 2020-03-18 | FLXN@2014-02-12 | FLXN | -0.04473 | -21.8% | 0.9754% | 1.6% |  |
| 2020-03-16 | REGI@2012-01-19 | REGI | -0.03545 | -26.6% | 0.9429% | 1.5% |  |
| 2020-03-18 | SLS@2004-01-02 | IIN | -0.06022 | -15.5% | 0.9329% | 1.5% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 1.06 | 0.47 | 0.49 |

## Trials

Trials in this window, every evaluation counted: **74,797**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
