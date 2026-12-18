# r2_pa25_cluster_rel_rev__ctrl_rev5_1530

Control: plain reversal over the last 4 full sessions plus the partial day t.

Family PX-A, catalogue idea PA25; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.92** |
| Sharpe, gross, unsmoothed | 0.92 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.48 / 0.48 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.94 / 0.94 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 45% / 13% / -5% |
| rank IC (1 session ahead), mean | 0.0040 |
| IC information ratio, annualised | 0.81 |
| IC t-stat (Newey-West, 10 lags) | 2.26 |
| years with positive IC | 90% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0040 / 2.26 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.43 |
| best-net smoothing half-life (sessions) | 10 |
| Sharpe, gross, best-net half-life | 0.79 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.19 |
| Sharpe, net of 5 bps/side, best-gross half-life | -1.05 |
| Sharpe, net, traded one session later | 0.04 |
| Sharpe, net of the cost model ($100M) | -0.80 |
| annual return, net of 5 bps | 0.77% |
| daily turnover | 18.1% |
| cost-model cost a year | 6.35% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.81% / 1.49% |
| beta to the equal-weighted market | 0.08 |
| universe coverage | 97% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.91.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.92 | 0.69 |
| best-gross half-life | 0 | 2 |
| Sharpe, gross, unsmoothed | 0.92 | 0.67 |
| residual Sharpe after momentum and reversal | 0.48 | 0.18 |
| Sharpe, gross, returns clipped at ±30% | 0.94 | 0.70 |
| rank IC x 100 | 0.40 | 0.51 |
| IC t-stat | 2.26 | 2.42 |
| P&L t-stat, gross, unsmoothed | 2.43 | 1.99 |
| Sharpe, gross, best-net half-life | 0.79 | 0.52 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.19 | 0.09 |
| best-net half-life | 10 | 10 |
| style R² | 0.63 | 0.61 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.92 | **0.48** | 0.01 | 0.95 | 0.78 |
| unsmoothed (h0) | 0.92 | 0.48 | 0.01 | 0.95 | 0.78 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.38 | 0.37 | 0.05 | -0.10 | 0.07 | 0.25 | -0.25 | -0.68 | -0.03 | -0.30 | 0.14 | 0.25 | 0.15 | 0.18 | -0.02 | 0.63 | -0.92 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.05 | 0.92 | -4.23% | 7.67% | 60.9% |
| 2 | -0.20 | 0.89 | -0.84% | 4.24% | 33.7% |
| 5 | 0.06 | 0.85 | 0.23% | 3.03% | 24.0% |
| 10 | 0.19 | 0.79 | 0.77% | 2.28% | 18.1% |
| 20 | 0.11 | 0.57 | 0.49% | 1.70% | 13.5% |
| 40 | -0.06 | 0.28 | -0.27% | 1.29% | 10.2% |
| 60 | -0.15 | 0.13 | -0.74% | 1.12% | 8.9% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.40 | 0.01 | 0.03 | -0.03 | -0.06 | -0.13 | -0.17 | -0.09 | -0.06 | 0.02 | 0.05 | 0.02 | 0.01 | -0.08 | -0.12 | -0.04 | 0.04 | -0.05 | -0.07 | -0.07 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=10).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.13 | 1.49 | -2.82 | 1.49 | -2.82 | 2.07 | 1.08 |
| 2013 | 0.56 | 1.88 | -3.02 | 1.88 | -3.02 | 0.38 | -0.88 |
| 2014 | 0.29 | 0.25 | -2.85 | 0.25 | -2.85 | -0.50 | -1.29 |
| 2015 | 0.57 | 1.09 | -1.76 | 1.09 | -1.76 | -0.55 | -1.27 |
| 2016 | 0.13 | 0.79 | -1.99 | 0.79 | -1.99 | 1.35 | 0.52 |
| 2017 | 0.61 | 0.86 | -3.02 | 0.86 | -3.02 | 1.23 | 0.19 |
| 2018 | 0.55 | 1.91 | -1.68 | 1.91 | -1.68 | 0.29 | -0.69 |
| 2019 | -0.28 | -0.74 | -3.76 | -0.74 | -3.76 | 1.60 | 0.68 |
| 2020 | 1.28 | 2.00 | 1.13 | 2.00 | 1.13 | 1.38 | 1.10 |
| 2021 | 0.14 | 0.43 | -1.13 | 0.43 | -1.13 | 1.07 | 0.56 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.92

- Top 1% of name-days: 45% of the gross P&L (13% of the absolute contributions); top 10 names: -5%.
- Returns clipped at ±30%: gross Sharpe 0.94 (return a year 3.67% against 3.69%).
- Against the market: long side 1.74% a year (Sharpe 0.74), short side 1.95% (Sharpe 0.96; positive = its names lagged the market); long share 47%. Raw: long 9.63%, short -5.93%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 47% | 1.74% | 1.16 | 0.34 |
| mid | 35% | 1.30% | 0.79 | 0.34 |
| high | 18% | 0.65% | 0.42 | 0.31 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ICPT@2012-10-11 | ICPT | -0.046% | -1.2% | 2008 |
| CWEI@2004-01-02 |  | -0.045% | -1.2% | 1336 |
| STRP@2013-08-01 |  | -0.041% | -1.1% | 564 |
| SRNE@2013-10-25 | SRNE | -0.037% | -1.0% | 885 |
| INSM@2004-01-02 | INSM | 0.033% | 0.9% | 2049 |
| SGMS@2004-01-02 | SGMS | -0.033% | -0.9% | 2517 |
| IPOA@2017-09-29 | SPCE | -0.032% | -0.9% | 545 |
| AVAN@2008-04-07 | CLDX | -0.032% | -0.9% | 921 |
| ZAGG@2009-11-10 | ZAGG | 0.031% | 0.8% | 1087 |
| HOLI@2008-08-01 | HOLI | 0.031% | 0.8% | 2390 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-07-23 | PBYI@2012-10-19 | PBYI | 0.00105 | 295.4% | 0.3095% | 0.8% |  |
| 2012-01-09 | INHX@2004-06-04 | INHX | 0.00181 | 140.1% | 0.2533% | 0.7% |  |
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00088 | 281.1% | -0.2478% | -0.7% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | 0.00178 | 119.6% | 0.2127% | 0.6% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.00146 | 130.4% | 0.1900% | 0.5% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | 0.00097 | 193.5% | 0.1869% | 0.5% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00126 | 145.0% | 0.1823% | 0.5% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00069 | 230.9% | -0.1603% | -0.4% |  |
| 2021-07-26 | DNJR@2018-03-20 | BTBT | 0.00145 | 109.7% | 0.1596% | 0.4% |  |
| 2016-01-20 | ZFGN@2014-06-19 | ZFGN | -0.00200 | 78.6% | -0.1571% | -0.4% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.40 | 0.25 | 0.54 |

## Trials

Trials in this window, every evaluation counted: **47,308**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
