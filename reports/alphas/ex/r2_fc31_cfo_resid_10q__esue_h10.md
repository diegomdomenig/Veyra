# r2_fc31_cfo_resid_10q__esue_h10

__esue (c residualised on the release's EPS and revenue surprises) at DECAY 10.

Family FU-C, catalogue idea FC31; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **1.59** |
| Sharpe, gross, unsmoothed | 1.59 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 1.59 / 1.59 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 1.70 / 1.70 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 28% / 22% / 20% |
| rank IC (1 session ahead), mean | 0.0046 |
| IC information ratio, annualised | 3.24 |
| IC t-stat (Newey-West, 10 lags) | 7.89 |
| years with positive IC | 100% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0165 / 7.99 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 5.01 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.66 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.22 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.09 |
| Sharpe, net, traded one session later | 0.16 |
| Sharpe, net of the cost model ($100M) | -0.19 |
| annual return, net of 5 bps | 0.33% |
| daily turnover | 3.4% |
| cost-model cost a year | 1.06% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.91% / 0.10% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 68% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.95.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.59 | 1.46 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 1.59 | 1.46 |
| residual Sharpe after momentum and reversal | 1.59 | 1.51 |
| Sharpe, gross, returns clipped at ±30% | 1.70 | 1.59 |
| rank IC x 100 | 0.46 | 0.45 |
| IC t-stat | 7.89 | 7.81 |
| P&L t-stat, gross, unsmoothed | 5.01 | 4.61 |
| Sharpe, gross, best-net half-life | 0.66 | 0.53 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.22 | 0.13 |
| best-net half-life | 60 | 60 |
| style R² | 0.21 | 0.21 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 1.59 | **1.59** | 0.05 | -0.02 | 0.01 |
| unsmoothed (h0) | 1.59 | 1.59 | 0.05 | -0.02 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.06 | -0.12 | -0.00 | -0.00 | -0.01 | -0.12 | 0.38 | 0.01 | 0.08 | 0.10 | -0.12 | -0.15 | -0.02 | -0.09 | 0.21 | 0.21 | 0.20 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.09 | 1.59 | 0.26% | 4.16% | 33.0% |
| 2 | -0.22 | 0.90 | -0.52% | 2.40% | 19.1% |
| 5 | -0.30 | 0.82 | -0.49% | 1.63% | 12.9% |
| 10 | -0.41 | 0.63 | -0.60% | 1.29% | 10.3% |
| 20 | 0.05 | 0.68 | 0.06% | 0.63% | 5.0% |
| 40 | 0.19 | 0.68 | 0.27% | 0.47% | 3.8% |
| 60 | 0.22 | 0.66 | 0.33% | 0.43% | 3.4% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.46 | 0.33 | 0.23 | 0.21 | 0.21 | 0.19 | 0.14 | 0.18 | 0.16 | 0.14 | 0.16 | 0.13 | 0.14 | 0.09 | 0.09 | 0.12 | 0.14 | 0.12 | 0.13 | 0.16 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.36 | 2.02 | -0.02 | 2.02 | -0.02 | 1.80 | 1.38 |
| 2013 | 0.31 | 1.42 | -0.99 | 1.42 | -0.99 | 0.89 | 0.28 |
| 2014 | 0.49 | 2.11 | -0.25 | 2.11 | -0.25 | 1.17 | 0.64 |
| 2015 | 0.55 | 2.23 | 0.28 | 2.23 | 0.28 | 2.54 | 2.02 |
| 2016 | 0.74 | 2.87 | 1.39 | 2.87 | 1.39 | -0.15 | -0.66 |
| 2017 | 0.75 | 3.53 | 1.50 | 3.53 | 1.50 | 0.65 | 0.23 |
| 2018 | 0.66 | 2.65 | 1.10 | 2.65 | 1.10 | 2.68 | 2.20 |
| 2019 | 0.28 | 0.39 | -1.14 | 0.39 | -1.14 | -1.45 | -1.93 |
| 2020 | 0.22 | 0.63 | -0.26 | 0.63 | -0.26 | -1.80 | -2.14 |
| 2021 | 0.14 | 0.81 | -0.48 | 0.81 | -0.48 | 2.00 | 1.58 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 1.59

- Top 1% of name-days: 28% of the gross P&L (22% of the absolute contributions); top 10 names: 20%.
- Returns clipped at ±30%: gross Sharpe 1.70 (return a year 4.73% against 4.58%).
- Against the market: long side 2.38% a year (Sharpe 0.86), short side 2.19% (Sharpe 0.80; positive = its names lagged the market); long share 52%. Raw: long 8.00%, short -3.42%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 49% | 2.24% | 1.12 | 0.19 |
| mid | 15% | 0.68% | 0.36 | 0.21 |
| high | 36% | 1.66% | 0.89 | 0.28 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| FRAN@2011-07-22 | FRAN | -0.225% | -4.9% | 195 |
| CTRN@2005-05-18 | CTRN | 0.184% | 4.0% | 237 |
| JWN@2004-01-02 | JWN | 0.181% | 3.9% | 367 |
| KMRT@2004-01-02 | SHLD | 0.173% | 3.8% | 193 |
| GIII@2004-01-02 | GIII | 0.162% | 3.5% | 324 |
| OSTK@2004-01-02 | OSTK | 0.157% | 3.4% | 290 |
| DDS@2004-01-02 | DDS | 0.150% | 3.3% | 370 |
| LE@2014-04-07 | LE | -0.149% | -3.3% | 246 |
| BBY@2004-01-02 | BBY | 0.135% | 2.9% | 274 |
| CONN@2004-01-02 | CONN | 0.132% | 2.9% | 226 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2016-12-20 | FRED@2004-01-02 | FRED | -0.02574 | 81.1% | -2.0869% | -4.6% |  |
| 2020-04-06 | LE@2014-04-07 | LE | 0.04576 | 27.9% | 1.2761% | 2.8% |  |
| 2020-04-06 | DDS@2004-01-02 | DDS | 0.02980 | 38.4% | 1.1437% | 2.5% |  |
| 2021-06-02 | PETS@2004-01-23 | PETS | -0.01538 | 58.4% | -0.8983% | -2.0% |  |
| 2016-09-21 | CONN@2004-01-02 | CONN | 0.05035 | 16.9% | 0.8524% | 1.9% |  |
| 2020-03-24 | FLXN@2014-02-12 | FLXN | -0.02450 | 30.9% | -0.7577% | -1.7% |  |
| 2021-03-25 | GME@2004-01-02 | GME | 0.01398 | 52.7% | 0.7367% | 1.6% |  |
| 2020-04-06 | GIII@2004-01-02 | GIII | 0.02324 | 30.8% | 0.7160% | 1.6% |  |
| 2020-03-24 | OSTK@2004-01-02 | OSTK | 0.02636 | 25.8% | 0.6804% | 1.5% |  |
| 2020-04-07 | GIII@2004-01-02 | GIII | 0.02881 | 23.3% | 0.6708% | 1.5% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.64 | 0.27 | 0.52 |

## Trials

Trials in this window, every evaluation counted: **75,364**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
