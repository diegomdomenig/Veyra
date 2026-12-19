# r2_an32_pt_rev_own_prev__own

As main minus the stock's own 42-session log return through t-1 (the old idea's form: the revision beyond the price move).

Family AN, catalogue idea AN32; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.76** |
| Sharpe, gross, unsmoothed | 0.76 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.42 / 0.42 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.80 / 0.80 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 17% / 23% / -13% |
| rank IC (1 session ahead), mean | 0.0027 |
| IC information ratio, annualised | 1.34 |
| IC t-stat (Newey-West, 10 lags) | 4.41 |
| years with positive IC | 80% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0054 / 3.56 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.40 |
| best-net smoothing half-life (sessions) | 2 |
| Sharpe, gross, best-net half-life | 0.59 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.24 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.20 |
| Sharpe, net, traded one session later | 0.15 |
| Sharpe, net of the cost model ($100M) | -0.45 |
| annual return, net of 5 bps | 1.16% |
| daily turnover | 11.6% |
| cost-model cost a year | 4.82% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 2.21% / 0.68% |
| beta to the equal-weighted market | 0.04 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.70.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.76 | 0.74 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.76 | 0.74 |
| residual Sharpe after momentum and reversal | 0.42 | 0.48 |
| Sharpe, gross, returns clipped at ±30% | 0.80 | 0.74 |
| rank IC x 100 | 0.27 | 0.24 |
| IC t-stat | 4.41 | 2.95 |
| P&L t-stat, gross, unsmoothed | 2.40 | 2.46 |
| Sharpe, gross, best-net half-life | 0.59 | 0.60 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.24 | 0.42 |
| best-net half-life | 2 | 20 |
| style R² | 0.19 | 0.23 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.76 | **0.42** | 0.33 | 0.51 | 0.20 |
| unsmoothed (h0) | 0.76 | 0.42 | 0.33 | 0.51 | 0.20 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.17 | 0.11 | 0.08 | -0.01 | -0.02 | 0.12 | 0.31 | -0.27 | 0.18 | -0.05 | -0.13 | -0.05 | -0.07 | -0.04 | 0.08 | 0.19 | -0.24 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.20 | 0.76 | 1.08% | 2.71% | 21.5% |
| 2 | 0.24 | 0.59 | 1.16% | 1.46% | 11.6% |
| 5 | 0.21 | 0.51 | 0.95% | 1.09% | 8.7% |
| 10 | 0.17 | 0.44 | 0.71% | 0.86% | 6.8% |
| 20 | 0.16 | 0.41 | 0.60% | 0.67% | 5.3% |
| 40 | 0.11 | 0.34 | 0.35% | 0.53% | 4.2% |
| 60 | 0.08 | 0.31 | 0.24% | 0.48% | 3.8% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.27 | 0.21 | 0.21 | 0.17 | 0.19 | 0.16 | 0.15 | 0.16 | 0.14 | 0.17 | 0.16 | 0.15 | 0.13 | 0.13 | 0.14 | 0.16 | 0.13 | 0.14 | 0.12 | 0.10 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=2).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.40 | 2.51 | 1.00 | 2.51 | 1.00 | 2.25 | 1.43 |
| 2013 | 0.62 | 1.89 | 0.82 | 1.89 | 0.82 | 1.67 | 1.01 |
| 2014 | 0.13 | -0.81 | -1.52 | -0.81 | -1.52 | -0.46 | -0.91 |
| 2015 | 0.24 | 2.04 | 1.50 | 2.04 | 1.50 | 2.07 | 1.72 |
| 2016 | -0.13 | -1.34 | -1.81 | -1.34 | -1.81 | -1.55 | -1.84 |
| 2017 | -0.07 | -0.15 | -0.48 | -0.15 | -0.48 | -0.44 | -0.67 |
| 2018 | 0.21 | 1.71 | 0.92 | 1.71 | 0.92 | 1.11 | 0.65 |
| 2019 | 0.24 | 0.68 | -0.06 | 0.68 | -0.06 | 0.50 | 0.05 |
| 2020 | 0.74 | 2.52 | 2.02 | 2.52 | 2.02 | 2.06 | 1.74 |
| 2021 | 0.30 | 1.49 | 0.79 | 1.49 | 0.79 | 1.80 | 1.38 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.76

- Top 1% of name-days: 17% of the gross P&L (23% of the absolute contributions); top 10 names: -13%.
- Returns clipped at ±30%: gross Sharpe 0.80 (return a year 3.98% against 4.04%).
- Against the market: long side 3.13% a year (Sharpe 0.72), short side 0.92% (Sharpe 0.23; positive = its names lagged the market); long share 77%. Raw: long 11.00%, short -6.96%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 2% | 0.08% | 0.04 | 0.15 |
| mid | 52% | 2.09% | 0.76 | 0.30 |
| high | 46% | 1.87% | 0.46 | 0.54 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| KITE@2014-06-20 | KITE | -1.020% | -25.3% | 87 |
| ALNY@2004-05-28 | ALNY | 0.579% | 14.3% | 1286 |
| ATW@2004-01-02 | ATW | -0.357% | -8.8% | 471 |
| AXON@2015-06-11 | AXON | -0.300% | -7.4% | 42 |
| MNK@2013-07-01 | MNK | 0.280% | 6.9% | 252 |
| ESPR@2013-06-26 | ESPR | 0.275% | 6.8% | 649 |
| SOLR@2008-07-24 |  | -0.273% | -6.7% | 241 |
| SM@2004-01-02 | SM | 0.257% | 6.4% | 907 |
| AMD@2004-01-02 | AMD | 0.252% | 6.2% | 1078 |
| NKTR@2004-01-02 | NKTR | -0.212% | -5.3% | 839 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2017-08-28 | KITE@2014-06-20 | KITE | -0.20391 | 28.0% | -5.7099% | -14.2% |  |
| 2017-09-20 | ALNY@2004-05-28 | ALNY | 0.09119 | 51.7% | 4.7152% | 11.7% |  |
| 2017-11-07 | MNK@2013-07-01 | MNK | -0.06279 | -35.5% | 2.2294% | 5.5% |  |
| 2017-10-02 | ZGNX@2010-11-23 | ZGNX | 0.16037 | 11.0% | 1.7616% | 4.4% |  |
| 2017-08-09 | ZYNE@2015-08-05 | ZYNE | 0.08289 | 21.2% | 1.7583% | 4.4% |  |
| 2016-02-23 | PTCT@2013-06-20 | PTCT | -0.02215 | -61.6% | 1.3656% | 3.4% |  |
| 2014-10-13 | SOLR@2008-07-24 | GTAT | 0.02508 | -51.9% | -1.3007% | -3.2% |  |
| 2016-08-08 | MFRM@2011-11-18 | MFRM | -0.01118 | 114.4% | -1.2784% | -3.2% |  |
| 2017-05-05 | NCMI@2007-02-08 | NCMI | -0.04309 | -26.1% | 1.1233% | 2.8% |  |
| 2015-12-07 | GMCR@2004-01-02 | GMCR | -0.01542 | 71.9% | -1.1094% | -2.8% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.10 | 0.37 | 0.31 |

## Trials

Trials in this window, every evaluation counted: **91,142**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
