# r2_ea5_surp_rev_margin_split__mar_pre

EA5: the EPS surprise split into a revenue part, actual EPS x (1 - consensus / actual revenue) / close[a-1], and a margin part, (actual EPS x consensus / actual revenue - consensus EPS) / close[a-1], each clipped at +-0.1 and z-scored over the releases of the trailing 252 sessions; only where actual and consensus EPS and revenue are positive; from the release's known session; score z(margin) alone, held from 42 sessions after the release until the next release's first session (at most 125): does a margin surprise carry into the next quarter's release?.

Family EA, catalogue idea EA5; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=20)** | **0.51** |
| Sharpe, gross, unsmoothed | -0.15 |
| Sharpe, gross, after momentum and reversal (h=20 / h0) | 0.50 / -0.15 |
| Sharpe, gross, returns clipped at ±30% (h=20 / h0) | 0.44 / -0.26 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 10% / 16% / 21% |
| rank IC (1 session ahead), mean | 0.0001 |
| IC information ratio, annualised | 0.09 |
| IC t-stat (Newey-West, 10 lags) | 0.31 |
| years with positive IC | 70% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | -0.0004 / -0.28 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.50 |
| best-net smoothing half-life (sessions) | 40 |
| Sharpe, gross, best-net half-life | 0.46 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.02 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.01 |
| Sharpe, net, traded one session later | -0.00 |
| Sharpe, net of the cost model ($100M) | -0.48 |
| annual return, net of 5 bps | 0.02% |
| daily turnover | 3.3% |
| cost-model cost a year | 1.23% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.42% / 0.24% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 94% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.84.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.51 | 0.77 |
| best-gross half-life | 20 | 20 |
| Sharpe, gross, unsmoothed | -0.15 | -0.01 |
| residual Sharpe after momentum and reversal | 0.50 | 0.76 |
| Sharpe, gross, returns clipped at ±30% | 0.44 | 0.70 |
| rank IC x 100 | 0.01 | 0.00 |
| IC t-stat | 0.31 | 0.00 |
| P&L t-stat, gross, unsmoothed | -0.50 | -0.04 |
| Sharpe, gross, best-net half-life | 0.46 | 0.71 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.02 | 0.34 |
| best-net half-life | 40 | 40 |
| style R² | 0.11 | 0.20 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=20) | 0.51 | **0.50** | 0.06 | -0.03 | 0.04 |
| unsmoothed (h0) | -0.15 | -0.15 | -0.01 | 0.00 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.02 | -0.06 | -0.11 | -0.00 | 0.04 | 0.01 | 0.17 | 0.05 | -0.12 | 0.13 | -0.04 | 0.01 | 0.06 | 0.06 | -0.05 | 0.11 | -0.12 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.95 | -0.15 | -4.16% | 3.26% | 25.9% |
| 2 | -0.45 | 0.16 | -1.63% | 1.99% | 15.8% |
| 5 | -0.29 | 0.34 | -0.67% | 1.24% | 9.8% |
| 10 | -0.15 | 0.46 | -0.25% | 0.78% | 6.2% |
| 20 | -0.01 | 0.51 | -0.02% | 0.54% | 4.3% |
| 40 | 0.02 | 0.46 | 0.02% | 0.42% | 3.3% |
| 60 | -0.01 | 0.40 | -0.01% | 0.38% | 3.0% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.01 | 0.03 | 0.05 | 0.07 | 0.09 | 0.05 | 0.07 | 0.02 | 0.01 | -0.02 | -0.01 | -0.02 | 0.01 | 0.02 | 0.02 | 0.05 | 0.05 | 0.06 | 0.05 | 0.04 |

## By year

Sharpe gross / net at the best-gross half-life (h=20), unsmoothed (h0) and at the best-net half-life (h=40).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.51 | 0.54 | 0.32 | 1.30 | 0.77 | 0.46 | 0.25 |
| 2013 | 0.01 | 0.80 | 0.01 | 0.84 | -0.37 | 1.00 | 0.30 |
| 2014 | 0.16 | 0.86 | 0.06 | 0.99 | -0.06 | 1.11 | 0.43 |
| 2015 | -0.12 | -0.36 | -1.01 | -0.57 | -1.47 | -0.17 | -0.72 |
| 2016 | 0.10 | -0.19 | -0.75 | -0.27 | -1.02 | -0.38 | -0.87 |
| 2017 | 0.10 | 0.36 | -0.34 | -0.97 | -1.78 | 0.64 | 0.06 |
| 2018 | -0.28 | -0.70 | -1.36 | -2.25 | -3.06 | -0.76 | -1.33 |
| 2019 | -0.23 | 0.18 | -0.48 | 0.62 | -0.30 | -0.06 | -0.62 |
| 2020 | 0.10 | 1.19 | 0.66 | -0.02 | -0.62 | 0.73 | 0.26 |
| 2021 | 0.08 | 1.76 | 1.37 | -0.08 | -0.90 | 1.61 | 1.29 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=20), gross Sharpe 0.51

- Top 1% of name-days: 10% of the gross P&L (16% of the absolute contributions); top 10 names: 21%.
- Returns clipped at ±30%: gross Sharpe 0.44 (return a year 0.64% against 0.76%).
- Against the market: long side 0.43% a year (Sharpe 0.27), short side 0.31% (Sharpe 0.19; positive = its names lagged the market); long share 59%. Raw: long 7.83%, short -7.07%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 95% | 0.72% | 0.67 | 0.32 |
| mid | 48% | 0.36% | 0.36 | 0.31 |
| high | -42% | -0.32% | -0.39 | 0.31 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| COO@2004-01-02 | COO | -0.233% | -30.5% | 2365 |
| TITN@2007-12-06 | TITN | 0.161% | 21.1% | 1000 |
| ALOG@2004-01-02 |  | 0.131% | 17.2% | 1483 |
| LULU@2007-07-30 | LULU | -0.131% | -17.1% | 2365 |
| OXM@2004-01-02 | OXM | 0.090% | 11.8% | 2365 |
| ULTA@2007-10-25 | ULTA | 0.058% | 7.6% | 2365 |
| CDIS@2004-01-02 | HLX | -0.049% | -6.4% | 1559 |
| ATKR@2016-06-10 | ATKR | 0.044% | 5.8% | 1129 |
| NNBR@2004-02-06 | NNBR | 0.044% | 5.8% | 1129 |
| FNSR@2004-01-02 |  | 0.043% | 5.6% | 1795 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-09-10 | TITN@2007-12-06 | TITN | -0.04977 | -23.5% | 1.1678% | 15.3% |  |
| 2012-08-15 | COO@2004-01-02 | COO | -0.16223 | 4.6% | -0.7430% | -9.8% |  |
| 2012-09-07 | COO@2004-01-02 | COO | -0.08337 | 8.5% | -0.7074% | -9.3% |  |
| 2012-09-14 | ALOG@2004-01-02 | ALOG | 0.03454 | 16.3% | 0.5615% | 7.4% |  |
| 2012-09-05 | MIND@2004-01-02 | MIND | -0.08189 | 6.6% | -0.5430% | -7.1% |  |
| 2012-08-30 | FNSR@2004-01-02 | FNSR | 0.05161 | -9.5% | -0.4890% | -6.4% |  |
| 2012-08-30 | MIND@2004-01-02 | MIND | -0.09131 | -5.3% | 0.4837% | 6.4% |  |
| 2012-09-06 | MIND@2004-01-02 | MIND | -0.07984 | 5.9% | -0.4709% | -6.2% |  |
| 2012-08-10 | MIND@2004-01-02 | MIND | -0.14268 | -3.1% | 0.4438% | 5.8% |  |
| 2012-08-23 | MIND@2004-01-02 | MIND | -0.11505 | -3.6% | 0.4150% | 5.4% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.15

- Top 1% of name-days: 98% of the gross P&L (28% of the absolute contributions); top 10 names: 43%.
- Returns clipped at ±30%: gross Sharpe -0.26 (return a year -1.12% against -0.66%).
- Against the market: long side -1.64% a year (Sharpe -0.43), short side 0.90% (Sharpe 0.24; positive = its names lagged the market); long share 220%. Raw: long 5.76%, short -6.42%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -46% | 0.30% | 0.10 | 0.32 |
| mid | -156% | 1.04% | 0.38 | 0.31 |
| high | 302% | -2.00% | -0.86 | 0.32 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| NNBR@2004-02-06 | NNBR | 0.313% | -47.2% | 408 |
| GME@2004-01-02 | GME | -0.284% | 42.9% | 591 |
| EXPR@2010-05-13 | EXPR | 0.266% | -40.2% | 418 |
| PLCE@2004-01-02 | PLCE | 0.244% | -36.8% | 546 |
| TITN@2007-12-06 | TITN | 0.239% | -36.0% | 261 |
| COO@2004-01-02 | COO | -0.231% | 34.8% | 726 |
| PANW@2012-07-20 | PANW | -0.214% | 32.3% | 706 |
| METH@2004-01-09 | MEI | -0.209% | 31.6% | 691 |
| ZM@2019-04-18 | ZM | -0.208% | 31.4% | 141 |
| HIBB@2004-01-02 | HIBB | -0.204% | 30.7% | 699 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-09-01 | ZM@2019-04-18 | ZM | -0.03549 | 40.8% | -1.4475% | 21.9% |  |
| 2020-03-16 | DSW@2005-06-29 | DBI | -0.03497 | -39.9% | 1.3951% | -21.1% |  |
| 2014-12-09 | CONN@2004-01-02 | CONN | -0.03144 | -40.6% | 1.2778% | -19.3% |  |
| 2012-09-10 | TITN@2007-12-06 | TITN | -0.05239 | -23.5% | 1.2292% | -18.6% |  |
| 2020-03-12 | ZAGG@2009-11-10 | ZAGG | 0.02145 | -54.4% | -1.1671% | 17.6% |  |
| 2016-09-01 | GCO@2004-01-02 | GCO | 0.03486 | -32.8% | -1.1447% | 17.3% |  |
| 2020-03-09 | PUMP@2017-03-17 | PUMP | -0.02738 | -41.8% | 1.1434% | -17.3% |  |
| 2019-06-06 | HOME@2016-08-04 | HOME | -0.01941 | -57.2% | 1.1097% | -16.8% |  |
| 2019-12-11 | PLCE@2004-01-02 | PLCE | -0.04350 | -23.1% | 1.0065% | -15.2% |  |
| 2020-03-19 | GIII@2004-01-02 | GIII | 0.01451 | 69.1% | 1.0025% | -15.1% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.10 | 0.08 | -0.17 |

## Trials

Trials in this window, every evaluation counted: **40,308**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
