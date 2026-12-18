# r2_fc6_sue_streak__blend_fs

Mean of the centred ranks of the 12-quarter track record (state) and the release-day streak score (main, held 60): the slow trait plus the fresh news.

Family FU-C, catalogue idea FC6; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.73** |
| Sharpe, gross, unsmoothed | 0.73 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.58 / 0.58 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.78 / 0.78 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -97% / 12% / 11% |
| rank IC (1 session ahead), mean | 0.0076 |
| IC information ratio, annualised | 2.87 |
| IC t-stat (Newey-West, 10 lags) | 8.86 |
| years with positive IC | 100% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0076 / 8.86 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.35 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.56 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.22 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.19 |
| Sharpe, net, traded one session later | 0.21 |
| Sharpe, net of the cost model ($100M) | -0.09 |
| annual return, net of 5 bps | 0.33% |
| daily turnover | 2.2% |
| cost-model cost a year | 0.74% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.81% / 0.04% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 87% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.79.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.73 | 0.45 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.73 | 0.45 |
| residual Sharpe after momentum and reversal | 0.58 | 0.61 |
| Sharpe, gross, returns clipped at ±30% | 0.78 | 0.52 |
| rank IC x 100 | 0.76 | 0.94 |
| IC t-stat | 8.86 | 7.91 |
| P&L t-stat, gross, unsmoothed | 2.35 | 1.38 |
| Sharpe, gross, best-net half-life | 0.56 | 0.33 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.22 | 0.10 |
| best-net half-life | 60 | 60 |
| style R² | 0.43 | 0.68 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.73 | **0.58** | 0.23 | 0.02 | 0.40 |
| unsmoothed (h0) | 0.73 | 0.58 | 0.23 | 0.02 | 0.40 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.03 | -0.13 | -0.03 | 0.06 | -0.02 | -0.03 | 0.50 | -0.04 | 0.34 | 0.14 | -0.21 | -0.26 | 0.09 | -0.17 | 0.28 | 0.43 | -0.26 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.19 | 0.73 | 0.32% | 0.62% | 4.9% |
| 2 | 0.15 | 0.59 | 0.24% | 0.46% | 3.7% |
| 5 | 0.17 | 0.57 | 0.26% | 0.39% | 3.1% |
| 10 | 0.16 | 0.53 | 0.25% | 0.35% | 2.8% |
| 20 | 0.14 | 0.49 | 0.22% | 0.31% | 2.5% |
| 40 | 0.17 | 0.51 | 0.26% | 0.29% | 2.3% |
| 60 | 0.22 | 0.56 | 0.33% | 0.28% | 2.2% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.76 | 0.70 | 0.69 | 0.68 | 0.65 | 0.66 | 0.66 | 0.65 | 0.64 | 0.62 | 0.62 | 0.61 | 0.61 | 0.59 | 0.59 | 0.59 | 0.59 | 0.58 | 0.59 | 0.58 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.92 | 1.34 | 0.53 | 1.34 | 0.53 | 0.38 | -0.02 |
| 2013 | 0.79 | 1.06 | 0.24 | 1.06 | 0.24 | 0.01 | -0.46 |
| 2014 | 0.70 | 1.44 | 0.68 | 1.44 | 0.68 | 1.13 | 0.70 |
| 2015 | 1.43 | 2.35 | 1.82 | 2.35 | 1.82 | 2.05 | 1.69 |
| 2016 | 0.55 | -0.30 | -0.83 | -0.30 | -0.83 | -0.72 | -1.04 |
| 2017 | 1.44 | 2.37 | 1.77 | 2.37 | 1.77 | 1.16 | 0.78 |
| 2018 | 0.42 | 0.25 | -0.38 | 0.25 | -0.38 | 0.54 | 0.19 |
| 2019 | 0.12 | -0.91 | -1.52 | -0.91 | -1.52 | -0.06 | -0.43 |
| 2020 | 0.14 | -0.66 | -1.00 | -0.66 | -1.00 | -0.37 | -0.66 |
| 2021 | 1.10 | 2.18 | 1.72 | 2.18 | 1.72 | 1.92 | 1.63 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.73

- Top 1% of name-days: -97% of the gross P&L (12% of the absolute contributions); top 10 names: 11%.
- Returns clipped at ±30%: gross Sharpe 0.78 (return a year 1.24% against 1.19%).
- Against the market: long side 0.97% a year (Sharpe 0.88), short side 0.21% (Sharpe 0.24; positive = its names lagged the market); long share 82%. Raw: long 8.85%, short -7.66%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 43% | 0.51% | 0.63 | 0.32 |
| mid | 46% | 0.55% | 0.62 | 0.34 |
| high | 11% | 0.13% | 0.14 | 0.35 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| BE@2018-07-25 | BE | 0.036% | 3.0% | 513 |
| CROX@2006-02-08 | CROX | 0.036% | 3.0% | 2349 |
| W@2014-10-02 | W | -0.035% | -2.9% | 1526 |
| UBNT@2011-10-14 | UI | 0.034% | 2.9% | 2290 |
| LSCC@2004-01-02 | LSCC | 0.034% | 2.8% | 1828 |
| GME@2004-01-02 | GME | -0.033% | -2.8% | 2285 |
| ATKR@2016-06-10 | ATKR | 0.032% | 2.7% | 1133 |
| PAYC@2014-04-15 | PAYC | 0.032% | 2.7% | 1664 |
| SGMS@2004-01-02 | SGMS | -0.031% | -2.6% | 2497 |
| IDXX@2004-01-02 | IDXX | 0.031% | 2.6% | 2508 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2012-10-11 | ICPT | 0.00086 | 281.1% | 0.2428% | 2.0% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00109 | 199.7% | 0.2176% | 1.8% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00053 | 295.4% | -0.1573% | -1.3% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00090 | 171.6% | -0.1538% | -1.3% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | 0.00078 | 193.5% | 0.1516% | 1.3% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | 0.00111 | 130.0% | 0.1446% | 1.2% |  |
| 2020-03-19 | GES@2004-01-02 | GES | -0.00097 | 124.5% | -0.1207% | -1.0% |  |
| 2013-01-31 | CLN@2004-01-02 | CLSN | 0.00147 | -81.2% | -0.1193% | -1.0% | yes |
| 2015-05-06 | GEVA@2011-11-04 | GEVA | -0.00103 | 112.2% | -0.1156% | -1.0% |  |
| 2021-10-11 | FLXN@2014-02-12 | FLXN | 0.00196 | 58.7% | 0.1152% | 1.0% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.73 | 0.77 | 0.80 |

## Trials

Trials in this window, every evaluation counted: **46,734**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
