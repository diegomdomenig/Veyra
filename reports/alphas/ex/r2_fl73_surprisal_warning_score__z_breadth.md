# r2_fl73_surprisal_warning_score__z_breadth

FL73 breadth: minus the number of distinct warning kinds (the full set of the main) with an event known on rows t-251 .. t; others 0; z transform (the weights size the bets).

Family FL, catalogue idea FL73; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.51** |
| Sharpe, gross, unsmoothed | 0.51 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.46 / 0.46 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.37 / 0.37 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -85% / 12% / -38% |
| rank IC (1 session ahead), mean | 0.0006 |
| IC information ratio, annualised | 0.35 |
| IC t-stat (Newey-West, 10 lags) | 1.15 |
| years with positive IC | 70% |
| share of names scored exactly 0 (sparse above 50%) | 57% |
| event IC (scored names only), mean / t-stat | -0.0004 / -0.39 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.53 |
| best-net smoothing half-life (sessions) | 0 |
| Sharpe, gross, best-net half-life | 0.51 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.06 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.06 |
| Sharpe, net, traded one session later | -0.12 |
| Sharpe, net of the cost model ($100M) | -0.66 |
| annual return, net of 5 bps | -0.06% |
| daily turnover | 2.8% |
| cost-model cost a year | 1.00% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.23% / 0.27% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.90.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.51 | 0.37 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.51 | 0.37 |
| residual Sharpe after momentum and reversal | 0.46 | 0.49 |
| Sharpe, gross, returns clipped at ±30% | 0.37 | 0.26 |
| rank IC x 100 | 0.06 | 0.15 |
| IC t-stat | 1.15 | 2.36 |
| P&L t-stat, gross, unsmoothed | 1.53 | 1.12 |
| Sharpe, gross, best-net half-life | 0.51 | 0.37 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.06 | -0.12 |
| best-net half-life | 0 | 0 |
| style R² | 0.14 | 0.27 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.51 | **0.46** | 0.07 | -0.01 | 0.10 |
| unsmoothed (h0) | 0.51 | 0.46 | 0.07 | -0.01 | 0.10 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.02 | -0.01 | 0.09 | 0.07 | -0.07 | -0.07 | 0.29 | 0.06 | 0.15 | 0.09 | -0.11 | -0.18 | -0.14 | -0.21 | 0.09 | 0.14 | 0.02 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.06 | 0.51 | -0.06% | 0.36% | 2.8% |
| 2 | -0.09 | 0.44 | -0.09% | 0.31% | 2.5% |
| 5 | -0.12 | 0.39 | -0.13% | 0.30% | 2.4% |
| 10 | -0.14 | 0.35 | -0.16% | 0.28% | 2.3% |
| 20 | -0.15 | 0.33 | -0.17% | 0.27% | 2.2% |
| 40 | -0.14 | 0.32 | -0.16% | 0.26% | 2.1% |
| 60 | -0.12 | 0.33 | -0.14% | 0.26% | 2.0% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.06 | 0.05 | 0.05 | 0.05 | 0.04 | 0.04 | 0.04 | 0.05 | 0.04 | 0.04 | 0.05 | 0.05 | 0.05 | 0.05 | 0.06 | 0.07 | 0.06 | 0.06 | 0.06 | 0.06 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=0).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.06 | 0.29 | -0.35 | 0.29 | -0.35 | 0.29 | -0.35 |
| 2013 | -0.18 | 0.30 | -0.39 | 0.30 | -0.39 | 0.30 | -0.39 |
| 2014 | -0.14 | 0.17 | -0.45 | 0.17 | -0.45 | 0.17 | -0.45 |
| 2015 | 0.07 | 0.59 | 0.02 | 0.59 | 0.02 | 0.59 | 0.02 |
| 2016 | 0.01 | -0.60 | -1.21 | -0.60 | -1.21 | -0.60 | -1.21 |
| 2017 | 0.08 | 1.73 | 1.15 | 1.73 | 1.15 | 1.73 | 1.15 |
| 2018 | 0.32 | 0.63 | 0.06 | 0.63 | 0.06 | 0.63 | 0.06 |
| 2019 | 0.12 | 0.40 | -0.14 | 0.40 | -0.14 | 0.40 | -0.14 |
| 2020 | 0.35 | 1.09 | 0.58 | 1.09 | 0.58 | 1.09 | 0.58 |
| 2021 | 0.05 | 0.34 | -0.17 | 0.34 | -0.17 | 0.34 | -0.17 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.51

- Top 1% of name-days: -85% of the gross P&L (12% of the absolute contributions); top 10 names: -38%.
- Returns clipped at ±30%: gross Sharpe 0.37 (return a year 0.38% against 0.55%).
- Against the market: long side 0.23% a year (Sharpe 0.45), short side 0.27% (Sharpe 0.34; positive = its names lagged the market); long share 46%. Raw: long 8.11%, short -7.56%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 122% | 0.67% | 0.91 | 0.34 |
| mid | -30% | -0.17% | -0.24 | 0.33 |
| high | 8% | 0.04% | 0.08 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| MDV@2006-03-15 |  | -0.040% | -7.3% | 1196 |
| BE@2018-07-25 | BE | -0.038% | -7.0% | 547 |
| SOLR@2008-07-24 |  | 0.037% | 6.8% | 506 |
| RCII@2004-01-02 | RCII | -0.036% | -6.6% | 2517 |
| TSLA@2010-06-29 | TSLA | -0.035% | -6.4% | 2517 |
| MU@2004-01-02 | MU | -0.033% | -6.1% | 2517 |
| RUBI@2014-04-02 | MGNI | -0.033% | -5.9% | 944 |
| ADPT@2014-06-25 | ADPT | 0.032% | 5.8% | 442 |
| EXPw@2004-01-14 | EXP | -0.031% | -5.7% | 2517 |
| CSC@2004-01-02 |  | -0.030% | -5.5% | 1340 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-03-19 | PVAC@2016-12-28 | PVAC | -0.00123 | 146.0% | -0.1802% | -3.3% |  |
| 2014-10-06 | SOLR@2008-07-24 | GTAT | -0.00181 | -92.8% | 0.1683% | 3.1% | yes |
| 2014-01-09 | ICPT@2012-10-11 | ICPT | 0.00054 | 281.1% | 0.1506% | 2.8% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00051 | 295.4% | 0.1498% | 2.7% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00069 | 199.7% | 0.1387% | 2.5% |  |
| 2017-10-30 | CAND@2004-01-02 | ICON | -0.00203 | -62.3% | 0.1265% | 2.3% |  |
| 2021-01-29 | NVAX@2004-01-02 | NVAX | -0.00191 | 64.9% | -0.1241% | -2.3% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00050 | 230.9% | -0.1164% | -2.1% |  |
| 2020-09-08 | CRBP@2015-04-16 | CRBP | -0.00143 | -75.9% | 0.1082% | 2.0% |  |
| 2017-09-26 | AXON@2015-06-11 | AXON | -0.00145 | -73.9% | 0.1070% | 2.0% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.31 | -0.11 | -0.01 |

## Trials

Trials in this window, every evaluation counted: **62,890**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
