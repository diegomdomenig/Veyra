# r2_sh4_svr_trend__s126_vw

SH4: a stock acquiring short sellers underperforms; raw = -T, T = the mean of the daily FINRA logit short ratio q* (minus its daily median over members) over the last s sessions against the mean of the l sessions before them, in units of their sd / sqrt s (sd floored at its 20th percentile across members), clipped to +-5; (s, l) = (21, 126) unless stated; FINRA files and bars through t-1; (126, 252), the short window's mean is the volume-weighted Q_126.

Family SH, catalogue idea SH4; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **1.27** |
| Sharpe, gross, unsmoothed | 1.27 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 1.16 / 1.16 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 1.35 / 1.35 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 15% / 11% / -0% |
| rank IC (1 session ahead), mean | 0.0013 |
| IC information ratio, annualised | 0.76 |
| IC t-stat (Newey-West, 10 lags) | 2.29 |
| years with positive IC | 70% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0013 / 2.29 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 3.94 |
| best-net smoothing half-life (sessions) | 5 |
| Sharpe, gross, best-net half-life | 1.17 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.61 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.50 |
| Sharpe, net, traded one session later | 0.57 |
| Sharpe, net of the cost model ($100M) | 0.13 |
| annual return, net of 5 bps | 0.69% |
| daily turnover | 3.0% |
| cost-model cost a year | 0.92% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.63% / 0.71% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 99% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.89.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.27 | 1.06 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 1.27 | 1.06 |
| residual Sharpe after momentum and reversal | 1.16 | 1.02 |
| Sharpe, gross, returns clipped at ±30% | 1.35 | 1.11 |
| rank IC x 100 | 0.13 | 0.14 |
| IC t-stat | 2.29 | 1.94 |
| P&L t-stat, gross, unsmoothed | 3.94 | 3.33 |
| Sharpe, gross, best-net half-life | 1.17 | 1.01 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.61 | 0.49 |
| best-net half-life | 5 | 2 |
| style R² | 0.08 | 0.15 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 1.27 | **1.16** | 0.02 | 0.04 | 0.02 |
| unsmoothed (h0) | 1.27 | 1.16 | 0.02 | 0.04 | 0.02 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.10 | -0.08 | -0.09 | -0.03 | 0.05 | -0.03 | 0.03 | -0.12 | -0.09 | 0.17 | -0.05 | 0.03 | 0.02 | 0.06 | 0.02 | 0.08 | 0.51 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.50 | 1.27 | 0.57% | 0.63% | 5.0% |
| 2 | 0.61 | 1.22 | 0.69% | 0.44% | 3.5% |
| 5 | 0.61 | 1.17 | 0.69% | 0.38% | 3.0% |
| 10 | 0.61 | 1.14 | 0.67% | 0.35% | 2.7% |
| 20 | 0.58 | 1.10 | 0.64% | 0.32% | 2.5% |
| 40 | 0.51 | 1.02 | 0.56% | 0.30% | 2.4% |
| 60 | 0.44 | 0.93 | 0.49% | 0.30% | 2.3% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.13 | 0.11 | 0.11 | 0.10 | 0.10 | 0.10 | 0.10 | 0.10 | 0.09 | 0.09 | 0.09 | 0.08 | 0.08 | 0.08 | 0.07 | 0.07 | 0.06 | 0.07 | 0.06 | 0.06 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=5).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.44 | 2.83 | 1.90 | 2.83 | 1.90 | 2.71 | 2.06 |
| 2013 | 0.12 | -0.10 | -1.06 | -0.10 | -1.06 | -0.32 | -0.97 |
| 2014 | 0.29 | 1.99 | 0.99 | 1.99 | 0.99 | 1.45 | 0.78 |
| 2015 | -0.15 | -0.04 | -0.96 | -0.04 | -0.96 | -0.12 | -0.77 |
| 2016 | 0.23 | 2.54 | 1.76 | 2.54 | 1.76 | 2.54 | 1.97 |
| 2017 | 0.10 | 2.67 | 1.77 | 2.67 | 1.77 | 2.45 | 1.82 |
| 2018 | -0.03 | 0.94 | 0.09 | 0.94 | 0.09 | 0.81 | 0.19 |
| 2019 | 0.12 | 1.59 | 0.79 | 1.59 | 0.79 | 1.45 | 0.86 |
| 2020 | 0.17 | -0.06 | -0.55 | -0.06 | -0.55 | -0.02 | -0.41 |
| 2021 | -0.01 | 1.85 | 1.13 | 1.85 | 1.13 | 1.90 | 1.35 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 1.27

- Top 1% of name-days: 15% of the gross P&L (11% of the absolute contributions); top 10 names: -0%.
- Returns clipped at ±30%: gross Sharpe 1.35 (return a year 1.50% against 1.45%).
- Against the market: long side 0.69% a year (Sharpe 1.09), short side 0.78% (Sharpe 1.26; positive = its names lagged the market); long share 47%. Raw: long 8.54%, short -7.09%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 20% | 0.29% | 0.40 | 0.33 |
| mid | 53% | 0.77% | 1.02 | 0.34 |
| high | 27% | 0.39% | 0.61 | 0.34 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| CLR@2007-05-15 | CLR | -0.035% | -2.4% | 2517 |
| CWEI@2004-01-02 |  | 0.032% | 2.2% | 1340 |
| CDIS@2004-01-02 | HLX | -0.028% | -2.0% | 1968 |
| IMMU@2004-01-02 |  | 0.027% | 1.8% | 926 |
| ESPR@2013-06-26 | ESPR | -0.025% | -1.7% | 1762 |
| BLUE@2013-06-19 | BLUE | 0.024% | 1.7% | 1868 |
| PENN@2004-01-02 | PENN | -0.022% | -1.5% | 2517 |
| FLGT@2016-09-29 | FLGT | -0.022% | -1.5% | 442 |
| OLN@2004-01-02 | OLN | 0.022% | 1.5% | 2517 |
| X@2004-01-02 | X | 0.022% | 1.5% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00078 | 230.9% | 0.1812% | 1.3% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00092 | 193.5% | -0.1780% | -1.2% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | 0.00088 | 170.8% | 0.1499% | 1.0% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | -0.00086 | 145.0% | -0.1241% | -0.9% |  |
| 2021-07-26 | DNJR@2018-03-20 | BTBT | -0.00102 | 109.7% | -0.1124% | -0.8% |  |
| 2019-08-05 | ALLK@2018-07-19 | ALLK | -0.00096 | 110.5% | -0.1060% | -0.7% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | 0.00081 | 130.0% | 0.1050% | 0.7% |  |
| 2014-10-06 | SOLR@2008-07-24 | GTAT | 0.00108 | -92.8% | -0.1002% | -0.7% | yes |
| 2020-09-14 | IMMU@2004-01-02 | IMMU | 0.00101 | 98.0% | 0.0987% | 0.7% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | 0.00094 | 95.2% | 0.0900% | 0.6% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.04 | 0.19 | 0.14 |

## Trials

Trials in this window, every evaluation counted: **61,658**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
