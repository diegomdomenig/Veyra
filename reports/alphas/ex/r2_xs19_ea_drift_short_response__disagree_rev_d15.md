# r2_xs19_ea_drift_short_response__disagree_rev_d15

As __disagree_rev, decayed over 15 sessions.

Family XS, catalogue idea XS19; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=5)** | **1.07** |
| Sharpe, gross, unsmoothed | 0.54 |
| Sharpe, gross, after momentum and reversal (h=5 / h0) | 1.02 / 0.42 |
| Sharpe, gross, returns clipped at ±30% (h=5 / h0) | 1.06 / 0.57 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 36% / 27% / 26% |
| rank IC (1 session ahead), mean | 0.0020 |
| IC information ratio, annualised | 1.27 |
| IC t-stat (Newey-West, 10 lags) | 3.71 |
| years with positive IC | 80% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0093 / 3.84 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.87 |
| best-net smoothing half-life (sessions) | 20 |
| Sharpe, gross, best-net half-life | 0.96 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.68 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.50 |
| Sharpe, net, traded one session later | 0.68 |
| Sharpe, net of the cost model ($100M) | 0.38 |
| annual return, net of 5 bps | 2.08% |
| daily turnover | 4.8% |
| cost-model cost a year | 1.54% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 2.35% / 0.58% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 82% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.93.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.07 | 0.83 |
| best-gross half-life | 5 | 5 |
| Sharpe, gross, unsmoothed | 0.54 | 0.45 |
| residual Sharpe after momentum and reversal | 1.02 | 0.92 |
| Sharpe, gross, returns clipped at ±30% | 1.06 | 0.83 |
| rank IC x 100 | 0.20 | 0.28 |
| IC t-stat | 3.71 | 4.64 |
| P&L t-stat, gross, unsmoothed | 1.87 | 1.55 |
| Sharpe, gross, best-net half-life | 0.96 | 0.82 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.68 | 0.53 |
| best-net half-life | 20 | 10 |
| style R² | 0.62 | 0.61 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=5) | 1.07 | **1.02** | 0.42 | 0.01 | 0.30 |
| unsmoothed (h0) | 0.54 | 0.42 | 0.39 | 0.03 | 0.12 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.02 | -0.10 | 0.28 | 0.03 | -0.06 | 0.12 | 0.62 | -0.05 | 0.48 | 0.00 | -0.39 | -0.39 | -0.30 | -0.32 | 0.50 | 0.62 | 0.72 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.38 | 0.54 | -1.96% | 4.53% | 35.9% |
| 2 | 0.18 | 0.83 | 0.79% | 2.67% | 21.2% |
| 5 | 0.50 | 1.07 | 1.75% | 1.77% | 14.0% |
| 10 | 0.60 | 0.98 | 1.91% | 0.96% | 7.6% |
| 20 | 0.68 | 0.96 | 2.08% | 0.61% | 4.8% |
| 40 | 0.67 | 0.90 | 2.04% | 0.45% | 3.6% |
| 60 | 0.66 | 0.88 | 2.02% | 0.40% | 3.2% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.20 | 0.24 | 0.26 | 0.28 | 0.27 | 0.25 | 0.22 | 0.15 | 0.17 | 0.14 | 0.19 | 0.17 | 0.13 | 0.08 | 0.06 | 0.06 | 0.06 | 0.12 | 0.15 | 0.11 |

## By year

Sharpe gross / net at the best-gross half-life (h=5), unsmoothed (h0) and at the best-net half-life (h=20).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.22 | -0.30 | -1.06 | -0.66 | -1.91 | 0.52 | 0.14 |
| 2013 | -0.18 | -0.73 | -1.65 | -0.34 | -1.94 | -1.08 | -1.61 |
| 2014 | 0.24 | 1.07 | 0.34 | 0.07 | -0.86 | 2.22 | 1.74 |
| 2015 | 0.33 | 1.96 | 1.31 | 1.51 | 0.37 | 1.66 | 1.34 |
| 2016 | 0.07 | -1.41 | -2.02 | -2.16 | -3.21 | -1.23 | -1.53 |
| 2017 | 0.39 | 4.34 | 3.58 | 1.67 | 0.58 | 3.61 | 3.27 |
| 2018 | 0.27 | 1.78 | 0.96 | 2.20 | 0.81 | 1.68 | 1.29 |
| 2019 | 0.47 | 1.22 | 0.62 | 2.14 | 1.17 | -0.07 | -0.37 |
| 2020 | 0.36 | 2.08 | 1.75 | 0.73 | 0.23 | 1.70 | 1.54 |
| 2021 | 0.21 | 0.32 | -0.13 | 0.39 | -0.37 | 0.67 | 0.46 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=5), gross Sharpe 1.07

- Top 1% of name-days: 36% of the gross P&L (27% of the absolute contributions); top 10 names: 26%.
- Returns clipped at ±30%: gross Sharpe 1.06 (return a year 3.70% against 3.75%).
- Against the market: long side 2.56% a year (Sharpe 0.81), short side 1.20% (Sharpe 0.54; positive = its names lagged the market); long share 68%. Raw: long 9.90%, short -6.15%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 19% | 0.71% | 0.44 | 0.27 |
| mid | 62% | 2.31% | 1.08 | 0.32 |
| high | 19% | 0.73% | 0.37 | 0.36 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| DOMO@2018-06-29 | DOMO | 0.204% | 5.4% | 269 |
| WGO@2004-01-02 | WGO | 0.198% | 5.3% | 875 |
| KMRT@2004-01-02 | SHLD | 0.162% | 4.3% | 820 |
| ZUMZ@2005-05-06 | ZUMZ | 0.160% | 4.3% | 911 |
| LULU@2007-07-30 | LULU | 0.127% | 3.4% | 794 |
| HOME@2016-08-04 | HOME | 0.127% | 3.4% | 325 |
| GME@2004-01-02 | GME | -0.124% | -3.3% | 990 |
| RHAT@2004-01-02 | RHT | 0.113% | 3.0% | 592 |
| LLTC@2004-01-02 |  | -0.111% | -3.0% | 798 |
| KEY@2004-01-02 | KEY | 0.106% | 2.8% | 640 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2015-10-22 | LLTC@2004-01-02 | LLTC | -0.22446 | 5.8% | -1.3085% | -3.5% |  |
| 2020-09-14 | IMMU@2004-01-02 | IMMU | 0.00946 | 98.0% | 0.9270% | 2.5% |  |
| 2014-07-28 | FDO@2004-01-02 | FDO | -0.03552 | 24.9% | -0.8830% | -2.4% |  |
| 2021-01-13 | GME@2004-01-02 | GME | -0.01391 | 57.4% | -0.7985% | -2.1% |  |
| 2020-10-27 | CFG@2014-09-24 | CFG | 0.16491 | -4.6% | -0.7617% | -2.0% |  |
| 2014-10-21 | GPN@2004-01-02 | GPN | 0.20910 | 3.6% | 0.7571% | 2.0% |  |
| 2016-06-27 | BOX@2015-01-23 | BOX | 0.05820 | -9.8% | -0.5710% | -1.5% |  |
| 2020-09-08 | CODX@2017-07-12 | CODX | 0.01302 | 42.0% | 0.5469% | 1.5% |  |
| 2020-11-04 | BIIB@2004-01-02 | BIIB | -0.01227 | 44.0% | -0.5394% | -1.4% |  |
| 2020-10-26 | CFG@2014-09-24 | CFG | 0.20244 | -2.6% | -0.5351% | -1.4% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.54

- Top 1% of name-days: 30% of the gross P&L (25% of the absolute contributions); top 10 names: -4%.
- Returns clipped at ±30%: gross Sharpe 0.57 (return a year 2.87% against 2.77%).
- Against the market: long side 1.64% a year (Sharpe 0.38), short side 1.15% (Sharpe 0.30; positive = its names lagged the market); long share 59%. Raw: long 7.97%, short -5.19%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -6% | -0.16% | -0.05 | 0.23 |
| mid | 51% | 1.43% | 0.41 | 0.27 |
| high | 54% | 1.51% | 0.56 | 0.32 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| BLUE@2013-06-19 | BLUE | -0.372% | -13.4% | 255 |
| DOMO@2018-06-29 | DOMO | -0.327% | -11.8% | 88 |
| WGO@2004-01-02 | WGO | 0.313% | 11.3% | 175 |
| RHAT@2004-01-02 | RHT | 0.299% | 10.8% | 77 |
| HOME@2016-08-04 | HOME | 0.285% | 10.3% | 67 |
| BOX@2015-01-23 | BOX | -0.278% | -10.0% | 210 |
| GME@2004-01-02 | GME | -0.269% | -9.7% | 252 |
| RAD@2004-01-02 | RAD | -0.251% | -9.0% | 101 |
| FIVE@2012-07-19 | FIVE | 0.251% | 9.0% | 256 |
| SMAR@2018-04-27 | SMAR | 0.228% | 8.2% | 98 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-12-09 | BLUE@2013-06-19 | BLUE | -0.05004 | 72.4% | -3.6220% | -13.1% |  |
| 2020-04-06 | AIR@2004-01-02 | AIR | -0.12863 | 15.5% | -1.9915% | -7.2% |  |
| 2020-04-08 | WGO@2004-01-02 | WGO | 0.13269 | 14.9% | 1.9801% | 7.1% |  |
| 2017-04-19 | FRED@2004-01-02 | FRED | -0.19525 | -9.1% | 1.7773% | 6.4% |  |
| 2016-06-27 | BOX@2015-01-23 | BOX | 0.16590 | -9.8% | -1.6277% | -5.9% |  |
| 2020-04-03 | AIR@2004-01-02 | AIR | -0.12126 | -13.2% | 1.6013% | 5.8% |  |
| 2020-04-13 | WGO@2004-01-02 | WGO | 0.17993 | -8.9% | -1.5996% | -5.8% |  |
| 2020-04-13 | AIR@2004-01-02 | AIR | -0.17993 | -8.8% | 1.5748% | 5.7% |  |
| 2021-04-22 | APPY@2007-08-28 | RIOT | 0.12145 | -11.7% | -1.4170% | -5.1% |  |
| 2020-04-06 | WGO@2004-01-02 | WGO | 0.12863 | 11.0% | 1.4157% | 5.1% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.16 | 0.24 | 0.19 |

## Trials

Trials in this window, every evaluation counted: **35,912**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
