# r2_sh4_svr_trend__s126_xeaq

SH4: a stock acquiring short sellers underperforms; raw = -T, T = the mean of the daily FINRA logit short ratio q* (minus its daily median over members) over the last s sessions against the mean of the l sessions before them, in units of their sd / sqrt s (sd floored at its 20th percentile across members), clipped to +-5; (s, l) = (21, 126) unless stated; FINRA files and bars through t-1; (126, 252), q* without the earnings-reaction days.

Family SH, catalogue idea SH4; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **1.16** |
| Sharpe, gross, unsmoothed | 1.16 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 1.02 / 1.02 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 1.20 / 1.20 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 48% / 11% / 1% |
| rank IC (1 session ahead), mean | 0.0003 |
| IC information ratio, annualised | 0.21 |
| IC t-stat (Newey-West, 10 lags) | 0.62 |
| years with positive IC | 60% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0003 / 0.62 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 3.55 |
| best-net smoothing half-life (sessions) | 5 |
| Sharpe, gross, best-net half-life | 1.10 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.55 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.41 |
| Sharpe, net, traded one session later | 0.53 |
| Sharpe, net of the cost model ($100M) | 0.09 |
| annual return, net of 5 bps | 0.63% |
| daily turnover | 3.0% |
| cost-model cost a year | 0.91% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.54% / 0.74% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 99% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.85.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.16 | 0.84 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 1.16 | 0.84 |
| residual Sharpe after momentum and reversal | 1.02 | 0.80 |
| Sharpe, gross, returns clipped at ±30% | 1.20 | 0.87 |
| rank IC x 100 | 0.03 | 0.08 |
| IC t-stat | 0.62 | 1.02 |
| P&L t-stat, gross, unsmoothed | 3.55 | 2.63 |
| Sharpe, gross, best-net half-life | 1.10 | 0.79 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.55 | 0.36 |
| best-net half-life | 5 | 5 |
| style R² | 0.10 | 0.18 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 1.16 | **1.02** | 0.04 | 0.04 | 0.04 |
| unsmoothed (h0) | 1.16 | 1.02 | 0.04 | 0.04 | 0.04 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.05 | -0.03 | 0.09 | -0.04 | 0.02 | 0.15 | 0.10 | -0.15 | -0.09 | 0.09 | -0.07 | 0.01 | -0.05 | 0.03 | 0.07 | 0.10 | 0.43 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.41 | 1.16 | 0.47% | 0.62% | 4.9% |
| 2 | 0.53 | 1.13 | 0.61% | 0.43% | 3.4% |
| 5 | 0.55 | 1.10 | 0.63% | 0.38% | 3.0% |
| 10 | 0.54 | 1.06 | 0.60% | 0.34% | 2.7% |
| 20 | 0.50 | 1.01 | 0.56% | 0.32% | 2.5% |
| 40 | 0.42 | 0.91 | 0.47% | 0.30% | 2.4% |
| 60 | 0.33 | 0.81 | 0.37% | 0.30% | 2.3% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.03 | 0.03 | 0.02 | 0.02 | 0.02 | 0.03 | 0.03 | 0.02 | 0.02 | 0.02 | 0.02 | 0.01 | 0.01 | 0.01 | 0.00 | -0.00 | -0.01 | -0.01 | -0.01 | -0.01 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=5).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.26 | 2.69 | 1.78 | 2.69 | 1.78 | 2.57 | 1.94 |
| 2013 | -0.00 | -0.41 | -1.42 | -0.41 | -1.42 | -0.59 | -1.26 |
| 2014 | 0.20 | 1.03 | 0.09 | 1.03 | 0.09 | 0.56 | -0.09 |
| 2015 | -0.30 | -0.60 | -1.56 | -0.60 | -1.56 | -0.53 | -1.24 |
| 2016 | 0.14 | 2.28 | 1.51 | 2.28 | 1.51 | 2.37 | 1.81 |
| 2017 | 0.05 | 2.82 | 1.96 | 2.82 | 1.96 | 2.73 | 2.12 |
| 2018 | -0.10 | 0.74 | -0.11 | 0.74 | -0.11 | 0.52 | -0.10 |
| 2019 | 0.03 | 1.28 | 0.45 | 1.28 | 0.45 | 1.14 | 0.52 |
| 2020 | 0.17 | 0.48 | 0.02 | 0.48 | 0.02 | 0.61 | 0.23 |
| 2021 | -0.12 | 1.87 | 1.22 | 1.87 | 1.22 | 1.87 | 1.37 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 1.16

- Top 1% of name-days: 48% of the gross P&L (11% of the absolute contributions); top 10 names: 1%.
- Returns clipped at ±30%: gross Sharpe 1.20 (return a year 1.35% against 1.34%).
- Against the market: long side 0.59% a year (Sharpe 0.90), short side 0.76% (Sharpe 1.22; positive = its names lagged the market); long share 44%. Raw: long 8.45%, short -7.11%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -3% | -0.04% | -0.05 | 0.32 |
| mid | 62% | 0.83% | 1.10 | 0.34 |
| high | 40% | 0.54% | 0.86 | 0.34 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| CWEI@2004-01-02 |  | 0.037% | 2.8% | 1340 |
| CLR@2007-05-15 | CLR | -0.028% | -2.1% | 2517 |
| IMMU@2004-01-02 |  | 0.028% | 2.1% | 926 |
| SSTK@2012-10-11 | SSTK | 0.024% | 1.8% | 2055 |
| CDIS@2004-01-02 | HLX | -0.024% | -1.8% | 1968 |
| RDFN@2017-07-28 | RDFN | 0.024% | 1.8% | 861 |
| ANF@2004-01-02 | ANF | -0.023% | -1.7% | 2517 |
| SGMS@2004-01-02 | SGMS | -0.023% | -1.7% | 2517 |
| APPY@2007-08-28 | RIOT | 0.023% | 1.7% | 439 |
| ADPT@2014-06-25 | ADPT | -0.023% | -1.7% | 442 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00080 | 230.9% | 0.1837% | 1.4% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00072 | 193.5% | -0.1386% | -1.0% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | -0.00092 | 145.0% | -0.1334% | -1.0% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00063 | 199.7% | 0.1251% | 0.9% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | 0.00073 | 170.8% | 0.1242% | 0.9% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | 0.00074 | 151.2% | 0.1124% | 0.8% |  |
| 2014-10-06 | SOLR@2008-07-24 | GTAT | 0.00120 | -92.8% | -0.1114% | -0.8% | yes |
| 2019-08-05 | ALLK@2018-07-19 | ALLK | -0.00095 | 110.5% | -0.1047% | -0.8% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | 0.00080 | 130.0% | 0.1043% | 0.8% |  |
| 2012-01-09 | INHX@2004-06-04 | INHX | 0.00071 | 140.1% | 0.0997% | 0.7% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.15 | 0.13 | 0.06 |

## Trials

Trials in this window, every evaluation counted: **62,372**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
