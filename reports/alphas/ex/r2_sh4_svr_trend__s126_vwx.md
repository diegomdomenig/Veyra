# r2_sh4_svr_trend__s126_vwx

SH4: a stock acquiring short sellers underperforms; raw = -T, T = the mean of the daily FINRA logit short ratio q* (minus its daily median over members) over the last s sessions against the mean of the l sessions before them, in units of their sd / sqrt s (sd floored at its 20th percentile across members), clipped to +-5; (s, l) = (21, 126) unless stated; FINRA files and bars through t-1; (126, 252), volume-weighted short window, the earnings-reaction days out.

Family SH, catalogue idea SH4; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **1.29** |
| Sharpe, gross, unsmoothed | 1.29 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 1.18 / 1.18 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 1.35 / 1.35 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 23% / 11% / -1% |
| rank IC (1 session ahead), mean | 0.0012 |
| IC information ratio, annualised | 0.72 |
| IC t-stat (Newey-West, 10 lags) | 2.18 |
| years with positive IC | 70% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0012 / 2.18 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 3.98 |
| best-net smoothing half-life (sessions) | 5 |
| Sharpe, gross, best-net half-life | 1.17 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.61 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.50 |
| Sharpe, net, traded one session later | 0.56 |
| Sharpe, net of the cost model ($100M) | 0.12 |
| annual return, net of 5 bps | 0.67% |
| daily turnover | 3.0% |
| cost-model cost a year | 0.92% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.58% / 0.75% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 99% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.88.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.29 | 1.07 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 1.29 | 1.07 |
| residual Sharpe after momentum and reversal | 1.18 | 1.03 |
| Sharpe, gross, returns clipped at ±30% | 1.35 | 1.12 |
| rank IC x 100 | 0.12 | 0.14 |
| IC t-stat | 2.18 | 1.97 |
| P&L t-stat, gross, unsmoothed | 3.98 | 3.37 |
| Sharpe, gross, best-net half-life | 1.17 | 0.97 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.61 | 0.49 |
| best-net half-life | 5 | 5 |
| style R² | 0.08 | 0.14 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 1.29 | **1.18** | 0.02 | 0.04 | 0.02 |
| unsmoothed (h0) | 1.29 | 1.18 | 0.02 | 0.04 | 0.02 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.07 | -0.05 | -0.08 | -0.04 | 0.06 | -0.03 | 0.02 | -0.13 | -0.09 | 0.15 | -0.04 | 0.05 | 0.03 | 0.07 | 0.01 | 0.08 | 0.49 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.50 | 1.29 | 0.56% | 0.64% | 5.1% |
| 2 | 0.60 | 1.22 | 0.67% | 0.45% | 3.5% |
| 5 | 0.61 | 1.17 | 0.67% | 0.38% | 3.0% |
| 10 | 0.59 | 1.13 | 0.65% | 0.35% | 2.8% |
| 20 | 0.57 | 1.10 | 0.63% | 0.32% | 2.6% |
| 40 | 0.52 | 1.03 | 0.56% | 0.30% | 2.4% |
| 60 | 0.45 | 0.95 | 0.50% | 0.30% | 2.4% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.12 | 0.11 | 0.10 | 0.09 | 0.10 | 0.09 | 0.09 | 0.09 | 0.09 | 0.08 | 0.08 | 0.08 | 0.07 | 0.07 | 0.06 | 0.06 | 0.05 | 0.05 | 0.05 | 0.05 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=5).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.43 | 2.75 | 1.82 | 2.75 | 1.82 | 2.63 | 1.99 |
| 2013 | 0.11 | 0.03 | -0.95 | 0.03 | -0.95 | -0.26 | -0.91 |
| 2014 | 0.29 | 2.10 | 1.06 | 2.10 | 1.06 | 1.52 | 0.82 |
| 2015 | -0.18 | -0.09 | -1.01 | -0.09 | -1.01 | -0.18 | -0.83 |
| 2016 | 0.23 | 2.60 | 1.81 | 2.60 | 1.81 | 2.63 | 2.05 |
| 2017 | 0.04 | 2.62 | 1.70 | 2.62 | 1.70 | 2.38 | 1.74 |
| 2018 | -0.02 | 0.88 | 0.00 | 0.88 | 0.00 | 0.69 | 0.05 |
| 2019 | 0.13 | 1.54 | 0.70 | 1.54 | 0.70 | 1.33 | 0.72 |
| 2020 | 0.15 | 0.03 | -0.47 | 0.03 | -0.47 | 0.08 | -0.32 |
| 2021 | -0.01 | 1.89 | 1.15 | 1.89 | 1.15 | 1.97 | 1.41 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 1.29

- Top 1% of name-days: 23% of the gross P&L (11% of the absolute contributions); top 10 names: -1%.
- Returns clipped at ±30%: gross Sharpe 1.35 (return a year 1.49% against 1.45%).
- Against the market: long side 0.65% a year (Sharpe 1.02), short side 0.83% (Sharpe 1.35; positive = its names lagged the market); long share 44%. Raw: long 8.50%, short -7.05%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 18% | 0.27% | 0.37 | 0.32 |
| mid | 53% | 0.77% | 1.04 | 0.34 |
| high | 29% | 0.42% | 0.65 | 0.34 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| CLR@2007-05-15 | CLR | -0.037% | -2.5% | 2517 |
| CWEI@2004-01-02 |  | 0.031% | 2.2% | 1340 |
| CDIS@2004-01-02 | HLX | -0.027% | -1.9% | 1968 |
| IMMU@2004-01-02 |  | 0.026% | 1.8% | 926 |
| ESPR@2013-06-26 | ESPR | -0.025% | -1.7% | 1762 |
| BLUE@2013-06-19 | BLUE | 0.025% | 1.7% | 1868 |
| PENN@2004-01-02 | PENN | -0.024% | -1.7% | 2517 |
| SGMS@2004-01-02 | SGMS | -0.023% | -1.6% | 2517 |
| BOOT@2014-10-30 | BOOT | 0.022% | 1.5% | 1471 |
| SSTK@2012-10-11 | SSTK | 0.022% | 1.5% | 2055 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00078 | 230.9% | 0.1801% | 1.2% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00093 | 193.5% | -0.1801% | -1.2% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | 0.00099 | 170.8% | 0.1696% | 1.2% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | -0.00085 | 145.0% | -0.1230% | -0.8% |  |
| 2014-10-06 | SOLR@2008-07-24 | GTAT | 0.00130 | -92.8% | -0.1202% | -0.8% | yes |
| 2021-07-26 | DNJR@2018-03-20 | BTBT | -0.00102 | 109.7% | -0.1119% | -0.8% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | 0.00081 | 130.0% | 0.1052% | 0.7% |  |
| 2019-08-05 | ALLK@2018-07-19 | ALLK | -0.00094 | 110.5% | -0.1043% | -0.7% |  |
| 2020-09-14 | IMMU@2004-01-02 | IMMU | 0.00101 | 98.0% | 0.0992% | 0.7% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | 0.00099 | 95.2% | 0.0939% | 0.6% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.01 | 0.18 | 0.16 |

## Trials

Trials in this window, every evaluation counted: **62,232**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
