# r2_an32_pt_rev_own_prev__w63

As main over the last 63 sessions.

Family AN, catalogue idea AN32; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.58** |
| Sharpe, gross, unsmoothed | 0.45 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.52 / 0.38 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.60 / 0.43 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -30% / 25% / 25% |
| rank IC (1 session ahead), mean | 0.0032 |
| IC information ratio, annualised | 1.11 |
| IC t-stat (Newey-West, 10 lags) | 3.60 |
| years with positive IC | 80% |
| share of names scored exactly 0 (sparse above 50%) | 4% |
| event IC (scored names only), mean / t-stat | 0.0072 / 3.97 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.58 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.58 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.43 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.43 |
| Sharpe, net, traded one session later | 0.43 |
| Sharpe, net of the cost model ($100M) | 0.25 |
| annual return, net of 5 bps | 2.03% |
| daily turnover | 3.3% |
| cost-model cost a year | 1.28% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 2.29% / 0.44% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.92.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.58 | 0.46 |
| best-gross half-life | 60 | 40 |
| Sharpe, gross, unsmoothed | 0.45 | 0.33 |
| residual Sharpe after momentum and reversal | 0.52 | 0.76 |
| Sharpe, gross, returns clipped at ±30% | 0.60 | 0.49 |
| rank IC x 100 | 0.32 | 0.37 |
| IC t-stat | 3.60 | 3.32 |
| P&L t-stat, gross, unsmoothed | 1.58 | 1.09 |
| Sharpe, gross, best-net half-life | 0.58 | 0.46 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.43 | 0.35 |
| best-net half-life | 60 | 40 |
| style R² | 0.73 | 0.71 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.58 | **0.52** | 0.88 | -0.03 | 0.73 |
| unsmoothed (h0) | 0.45 | 0.38 | 0.79 | -0.15 | 0.49 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.05 | -0.15 | 0.14 | 0.05 | -0.06 | -0.02 | 0.82 | 0.01 | 0.36 | 0.16 | -0.34 | -0.34 | -0.26 | -0.25 | 0.24 | 0.73 | 0.44 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.18 | 0.45 | 0.91% | 1.16% | 9.2% |
| 2 | 0.17 | 0.38 | 0.88% | 0.84% | 6.7% |
| 5 | 0.23 | 0.41 | 1.17% | 0.72% | 5.7% |
| 10 | 0.27 | 0.45 | 1.40% | 0.62% | 5.0% |
| 20 | 0.36 | 0.52 | 1.76% | 0.53% | 4.2% |
| 40 | 0.42 | 0.57 | 2.01% | 0.45% | 3.5% |
| 60 | 0.43 | 0.58 | 2.03% | 0.41% | 3.3% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.32 | 0.32 | 0.32 | 0.30 | 0.32 | 0.34 | 0.33 | 0.34 | 0.32 | 0.33 | 0.33 | 0.33 | 0.33 | 0.33 | 0.34 | 0.34 | 0.34 | 0.35 | 0.34 | 0.35 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.36 | 0.75 | 0.58 | 0.79 | 0.40 | 0.75 | 0.58 |
| 2013 | 0.51 | 1.56 | 1.36 | 1.42 | 1.02 | 1.56 | 1.36 |
| 2014 | 0.18 | 1.22 | 1.01 | 1.24 | 0.87 | 1.22 | 1.01 |
| 2015 | 0.50 | 1.16 | 1.03 | 1.75 | 1.49 | 1.16 | 1.03 |
| 2016 | -0.14 | -1.34 | -1.50 | -0.79 | -1.09 | -1.34 | -1.50 |
| 2017 | -0.11 | 1.45 | 1.29 | -0.01 | -0.24 | 1.45 | 1.29 |
| 2018 | 0.35 | 0.60 | 0.46 | 0.66 | 0.38 | 0.60 | 0.46 |
| 2019 | 0.02 | -1.04 | -1.17 | -0.85 | -1.12 | -1.04 | -1.17 |
| 2020 | 0.71 | 0.71 | 0.61 | 0.45 | 0.24 | 0.71 | 0.61 |
| 2021 | 0.78 | 1.58 | 1.43 | 0.97 | 0.65 | 1.58 | 1.43 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.58

- Top 1% of name-days: -30% of the gross P&L (25% of the absolute contributions); top 10 names: 25%.
- Returns clipped at ±30%: gross Sharpe 0.60 (return a year 2.71% against 2.70%).
- Against the market: long side 2.29% a year (Sharpe 0.68), short side 0.44% (Sharpe 0.14; positive = its names lagged the market); long share 84%. Raw: long 10.14%, short -7.44%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -10% | -0.26% | -0.16 | 0.20 |
| mid | 67% | 1.81% | 0.80 | 0.34 |
| high | 43% | 1.15% | 0.44 | 0.47 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ZYNE@2015-08-05 | ZYNE | -0.170% | -6.3% | 444 |
| FOSL@2004-01-02 | FOSL | -0.144% | -5.3% | 2053 |
| AMD@2004-01-02 | AMD | 0.141% | 5.2% | 1532 |
| VSI@2009-10-28 | VSI | 0.136% | 5.0% | 1469 |
| TDSC@2004-01-02 | DDD | 0.135% | 5.0% | 2434 |
| AXON@2015-06-11 | AXON | 0.133% | 4.9% | 88 |
| INHX@2004-06-04 |  | 0.126% | 4.7% | 40 |
| SQ@2015-11-19 | SQ | 0.109% | 4.0% | 1279 |
| VNCE@2013-11-22 | VNCE | 0.098% | 3.6% | 187 |
| SHOP@2015-05-21 | SHOP | 0.098% | 3.6% | 1324 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2018-02-14 | FOSL@2004-01-02 | FOSL | -0.01548 | 87.7% | -1.3576% | -5.0% |  |
| 2012-01-09 | INHX@2004-06-04 | INHX | 0.00857 | 140.1% | 1.2013% | 4.5% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00768 | 145.0% | 1.1135% | 4.1% |  |
| 2018-01-08 | AXON@2015-06-11 | AXON | -0.01716 | -57.0% | 0.9780% | 3.6% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00414 | 199.7% | 0.8270% | 3.1% |  |
| 2015-11-04 | FBST@2004-01-02 | EFOI | 0.02036 | 37.0% | 0.7530% | 2.8% |  |
| 2016-11-11 | PTCT@2013-06-20 | PTCT | -0.00830 | 88.3% | -0.7333% | -2.7% |  |
| 2019-02-25 | ONCE@2015-01-30 | ONCE | -0.00599 | 120.1% | -0.7190% | -2.7% |  |
| 2018-09-18 | VKTX@2015-04-29 | VKTX | 0.00801 | 87.3% | 0.6994% | 2.6% |  |
| 2017-08-09 | VSI@2009-10-28 | VSI | -0.01754 | -36.5% | 0.6396% | 2.4% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.45

- Top 1% of name-days: -30% of the gross P&L (22% of the absolute contributions); top 10 names: 13%.
- Returns clipped at ±30%: gross Sharpe 0.43 (return a year 2.14% against 2.32%).
- Against the market: long side 1.53% a year (Sharpe 0.43), short side 0.81% (Sharpe 0.20; positive = its names lagged the market); long share 66%. Raw: long 9.40%, short -7.08%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -0% | -0.00% | -0.00 | 0.17 |
| mid | 22% | 0.51% | 0.19 | 0.32 |
| high | 78% | 1.81% | 0.55 | 0.51 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| VSI@2009-10-28 | VSI | 0.353% | 15.2% | 659 |
| MNK@2013-07-01 | MNK | 0.324% | 14.0% | 347 |
| ALNY@2004-05-28 | ALNY | 0.318% | 13.7% | 1550 |
| ZYNE@2015-08-05 | ZYNE | -0.267% | -11.5% | 195 |
| ATW@2004-01-02 | ATW | -0.221% | -9.5% | 639 |
| OMER@2009-10-08 | OMER | -0.186% | -8.0% | 323 |
| FOSL@2004-01-02 | FOSL | -0.169% | -7.3% | 587 |
| CENX@2004-01-02 | CENX | -0.168% | -7.2% | 358 |
| TROX@2012-06-18 | TROX | 0.162% | 7.0% | 179 |
| TDSC@2004-01-02 | DDD | 0.153% | 6.6% | 1287 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2017-11-07 | MNK@2013-07-01 | MNK | -0.07311 | -35.5% | 2.5958% | 11.2% |  |
| 2017-08-03 | CENX@2004-01-02 | CENX | 0.12665 | -20.4% | -2.5799% | -11.1% |  |
| 2017-09-20 | ALNY@2004-05-28 | ALNY | 0.04385 | 51.7% | 2.2675% | 9.8% |  |
| 2017-09-28 | ZYNE@2015-08-05 | ZYNE | -0.04104 | 52.5% | -2.1547% | -9.3% |  |
| 2017-08-09 | VSI@2009-10-28 | VSI | -0.05524 | -36.5% | 2.0138% | 8.7% |  |
| 2017-10-02 | ZGNX@2010-11-23 | ZGNX | 0.12590 | 11.0% | 1.3830% | 6.0% |  |
| 2017-08-14 | ZYNE@2015-08-05 | ZYNE | -0.14449 | -8.7% | 1.2538% | 5.4% |  |
| 2017-08-09 | ZYNE@2015-08-05 | ZYNE | -0.05434 | 21.2% | -1.1526% | -5.0% |  |
| 2017-09-27 | AXON@2015-06-11 | AXON | -0.11028 | 10.4% | -1.1498% | -5.0% |  |
| 2017-10-03 | ZYNE@2015-08-05 | ZYNE | -0.08426 | 12.5% | -1.0569% | -4.6% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.31 | 0.33 | 0.41 |

## Trials

Trials in this window, every evaluation counted: **90,904**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
