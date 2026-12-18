# r2_sh4_svr_trend__sto_s42_xtv

SH4: a stock acquiring short sellers underperforms; raw = -T, T = the mean of the daily FINRA logit short ratio q* (minus its daily median over members) over the last s sessions against the mean of the l sessions before them, in units of their sd / sqrt s (sd floored at its 20th percentile across members), clipped to +-5; (s, l) = (21, 126) unless stated; FINRA files and bars through t-1; (42, 168), T of ln(sto) residual (cross-sectional OLS among members, inputs winsorised) on T of ln(TV / sh): the short turnover trend net of the off-exchange turnover trend.

Family SH, catalogue idea SH4; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.90** |
| Sharpe, gross, unsmoothed | 0.90 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.77 / 0.77 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 1.02 / 1.02 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 5% / 11% / -1% |
| rank IC (1 session ahead), mean | 0.0010 |
| IC information ratio, annualised | 0.60 |
| IC t-stat (Newey-West, 10 lags) | 1.81 |
| years with positive IC | 80% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0010 / 1.81 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.91 |
| best-net smoothing half-life (sessions) | 40 |
| Sharpe, gross, best-net half-life | 0.50 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.05 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.41 |
| Sharpe, net, traded one session later | -0.04 |
| Sharpe, net of the cost model ($100M) | -0.53 |
| annual return, net of 5 bps | -0.06% |
| daily turnover | 3.3% |
| cost-model cost a year | 1.00% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.62% / 0.01% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 92% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.88.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.90 | 0.65 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 0.90 | 0.65 |
| residual Sharpe after momentum and reversal | 0.77 | 0.55 |
| Sharpe, gross, returns clipped at ±30% | 1.02 | 0.77 |
| rank IC x 100 | 0.10 | 0.12 |
| IC t-stat | 1.81 | 1.86 |
| P&L t-stat, gross, unsmoothed | 2.91 | 2.09 |
| Sharpe, gross, best-net half-life | 0.50 | 0.34 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.05 | -0.13 |
| best-net half-life | 40 | 40 |
| style R² | 0.11 | 0.14 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.90 | **0.77** | 0.02 | 0.04 | 0.02 |
| unsmoothed (h0) | 0.90 | 0.77 | 0.02 | 0.04 | 0.02 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.12 | -0.11 | 0.11 | -0.02 | 0.02 | 0.10 | 0.09 | -0.17 | -0.01 | -0.03 | -0.11 | -0.08 | -0.11 | -0.09 | 0.10 | 0.11 | -0.06 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.41 | 0.90 | -0.45% | 1.19% | 9.5% |
| 2 | -0.14 | 0.78 | -0.15% | 0.77% | 6.1% |
| 5 | -0.09 | 0.70 | -0.10% | 0.63% | 5.0% |
| 10 | -0.10 | 0.60 | -0.11% | 0.54% | 4.3% |
| 20 | -0.07 | 0.55 | -0.08% | 0.47% | 3.7% |
| 40 | -0.05 | 0.50 | -0.06% | 0.41% | 3.3% |
| 60 | -0.06 | 0.45 | -0.08% | 0.39% | 3.1% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.10 | 0.09 | 0.08 | 0.08 | 0.08 | 0.08 | 0.08 | 0.09 | 0.09 | 0.08 | 0.07 | 0.07 | 0.07 | 0.06 | 0.07 | 0.05 | 0.05 | 0.05 | 0.04 | 0.03 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=40).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.03 | 1.78 | -0.05 | 1.78 | -0.05 | 1.39 | 0.63 |
| 2013 | 0.33 | 1.93 | -0.04 | 1.93 | -0.04 | -0.53 | -1.26 |
| 2014 | 0.42 | 1.42 | -0.28 | 1.42 | -0.28 | 0.22 | -0.42 |
| 2015 | -0.14 | -1.06 | -2.53 | -1.06 | -2.53 | -1.73 | -2.39 |
| 2016 | 0.11 | 0.99 | -0.40 | 0.99 | -0.40 | 1.33 | 0.74 |
| 2017 | 0.00 | 1.70 | 0.12 | 1.70 | 0.12 | 1.14 | 0.48 |
| 2018 | 0.16 | 1.37 | -0.03 | 1.37 | -0.03 | 1.69 | 1.02 |
| 2019 | 0.02 | -0.04 | -1.32 | -0.04 | -1.32 | 0.28 | -0.32 |
| 2020 | 0.09 | 0.57 | -0.17 | 0.57 | -0.17 | 0.30 | -0.04 |
| 2021 | -0.02 | 1.45 | 0.26 | 1.45 | 0.26 | 1.15 | 0.68 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.90

- Top 1% of name-days: 5% of the gross P&L (11% of the absolute contributions); top 10 names: -1%.
- Returns clipped at ±30%: gross Sharpe 1.02 (return a year 1.10% against 0.99%).
- Against the market: long side 0.80% a year (Sharpe 1.10), short side 0.19% (Sharpe 0.26; positive = its names lagged the market); long share 81%. Raw: long 8.67%, short -7.68%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -10% | -0.10% | -0.13 | 0.33 |
| mid | 50% | 0.49% | 0.70 | 0.33 |
| high | 60% | 0.59% | 1.02 | 0.34 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| CLR@2007-05-15 | CLR | -0.034% | -3.5% | 2517 |
| X@2004-01-02 | X | 0.033% | 3.4% | 2517 |
| IRBT@2005-11-09 | IRBT | -0.027% | -2.7% | 2491 |
| TDSC@2004-01-02 | DDD | -0.026% | -2.6% | 2413 |
| CMTL@2004-01-02 | CMTL | 0.025% | 2.5% | 2517 |
| ZGNX@2010-11-23 | ZGNX | -0.024% | -2.4% | 1573 |
| APA@2004-01-02 | APA | -0.023% | -2.4% | 2495 |
| CCw@2015-06-19 | CC | 0.023% | 2.3% | 1384 |
| AMBA@2012-10-10 | AMBA | 0.023% | 2.3% | 2077 |
| SMTC@2004-01-02 | SMTC | 0.023% | 2.3% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00085 | 193.5% | -0.1637% | -1.7% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00095 | 171.6% | -0.1637% | -1.7% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00050 | 295.4% | -0.1474% | -1.5% |  |
| 2016-08-08 | MFRM@2011-11-18 | MFRM | 0.00109 | 114.4% | 0.1251% | 1.3% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | -0.00082 | 145.0% | -0.1196% | -1.2% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00048 | 230.9% | 0.1098% | 1.1% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | 0.00084 | 130.0% | 0.1097% | 1.1% |  |
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00034 | 281.1% | -0.0944% | -1.0% |  |
| 2019-08-05 | ALLK@2018-07-19 | ALLK | -0.00085 | 110.5% | -0.0943% | -1.0% |  |
| 2012-06-22 | HNR@2004-01-02 | HNR | -0.00103 | 86.9% | -0.0898% | -0.9% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.16 | 0.15 | 0.32 |

## Trials

Trials in this window, every evaluation counted: **62,512**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
