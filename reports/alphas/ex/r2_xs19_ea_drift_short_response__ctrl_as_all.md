# r2_xs19_ea_drift_short_response__ctrl_as_all

Control: the plain short-volume change for every member, -rk of the mean abnormal FINRA short ratio Z_63(q*) over the trade dates t-3 .. t-1 (no release, no surprise).

Family XS, catalogue idea XS19; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **1.16** |
| Sharpe, gross, unsmoothed | 1.16 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 1.06 / 1.06 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 1.37 / 1.37 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 40% / 11% / -5% |
| rank IC (1 session ahead), mean | 0.0005 |
| IC information ratio, annualised | 0.30 |
| IC t-stat (Newey-West, 10 lags) | 0.86 |
| years with positive IC | 40% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0005 / 0.86 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 3.40 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.44 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.39 |
| Sharpe, net of 5 bps/side, best-gross half-life | -5.32 |
| Sharpe, net, traded one session later | -0.42 |
| Sharpe, net of the cost model ($100M) | -1.56 |
| annual return, net of 5 bps | -0.64% |
| daily turnover | 8.8% |
| cost-model cost a year | 3.01% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.79% / -0.07% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 99% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.92.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.16 | 1.02 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 1.16 | 1.02 |
| residual Sharpe after momentum and reversal | 1.06 | 0.97 |
| Sharpe, gross, returns clipped at ±30% | 1.37 | 1.19 |
| rank IC x 100 | 0.05 | 0.05 |
| IC t-stat | 0.86 | 0.84 |
| P&L t-stat, gross, unsmoothed | 3.40 | 3.14 |
| Sharpe, gross, best-net half-life | 0.44 | 0.35 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.39 | -0.36 |
| best-net half-life | 60 | 60 |
| style R² | 0.11 | 0.17 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 1.16 | **1.06** | 0.01 | 0.04 | 0.02 |
| unsmoothed (h0) | 1.16 | 1.06 | 0.01 | 0.04 | 0.02 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.18 | -0.21 | -0.05 | 0.01 | 0.00 | -0.00 | 0.02 | -0.14 | -0.06 | 0.19 | -0.03 | -0.04 | -0.01 | -0.02 | 0.02 | 0.11 | -0.55 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -5.32 | 1.16 | -5.60% | 6.58% | 52.2% |
| 2 | -2.94 | 0.52 | -3.26% | 3.59% | 28.5% |
| 5 | -1.90 | 0.41 | -2.18% | 2.40% | 19.1% |
| 10 | -1.29 | 0.41 | -1.54% | 1.79% | 14.2% |
| 20 | -0.89 | 0.39 | -1.16% | 1.41% | 11.2% |
| 40 | -0.56 | 0.42 | -0.82% | 1.19% | 9.5% |
| 60 | -0.39 | 0.44 | -0.64% | 1.11% | 8.8% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.05 | -0.04 | -0.13 | -0.11 | -0.06 | -0.06 | -0.07 | -0.09 | -0.03 | -0.01 | 0.01 | 0.00 | 0.03 | 0.04 | 0.03 | -0.01 | -0.01 | -0.02 | -0.00 | 0.00 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.08 | 1.49 | -6.01 | 1.49 | -6.01 | 1.07 | 0.20 |
| 2013 | 0.27 | 2.08 | -6.58 | 2.08 | -6.58 | 1.17 | -0.05 |
| 2014 | 0.44 | 2.95 | -3.95 | 2.95 | -3.95 | 0.51 | -0.17 |
| 2015 | 0.43 | 2.48 | -4.83 | 2.48 | -4.83 | -0.78 | -1.84 |
| 2016 | -0.06 | 1.19 | -5.62 | 1.19 | -5.62 | 1.04 | -0.04 |
| 2017 | 0.30 | 2.84 | -5.59 | 2.84 | -5.59 | -0.01 | -1.06 |
| 2018 | -0.25 | 0.29 | -6.41 | 0.29 | -6.41 | 1.04 | 0.06 |
| 2019 | -0.18 | -0.94 | -7.66 | -0.94 | -7.66 | -0.08 | -0.98 |
| 2020 | -0.10 | 0.51 | -3.80 | 0.51 | -3.80 | -0.24 | -0.84 |
| 2021 | -0.30 | 0.14 | -5.09 | 0.14 | -5.09 | 1.02 | 0.36 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 1.16

- Top 1% of name-days: 40% of the gross P&L (11% of the absolute contributions); top 10 names: -5%.
- Returns clipped at ±30%: gross Sharpe 1.37 (return a year 1.38% against 1.23%).
- Against the market: long side 0.95% a year (Sharpe 1.62), short side 0.28% (Sharpe 0.47; positive = its names lagged the market); long share 77%. Raw: long 8.83%, short -7.60%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -5% | -0.06% | -0.09 | 0.33 |
| mid | 46% | 0.57% | 0.82 | 0.34 |
| high | 59% | 0.72% | 1.27 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| MGNX@2013-10-10 | MGNX | -0.037% | -3.0% | 1741 |
| GME@2004-01-02 | GME | 0.033% | 2.7% | 2283 |
| SNTA@2007-02-06 | MDGL | -0.033% | -2.7% | 1315 |
| ZGNX@2010-11-23 | ZGNX | -0.032% | -2.6% | 1573 |
| HP@2004-01-02 | HP | 0.032% | 2.6% | 2517 |
| YELL@2004-01-02 | YRCW | -0.027% | -2.2% | 1385 |
| AGIO@2013-07-24 | AGIO | 0.027% | 2.2% | 1867 |
| LXU@2004-01-02 | LXU | -0.026% | -2.2% | 1592 |
| ESPR@2013-06-26 | ESPR | -0.026% | -2.1% | 1761 |
| MEOH@2004-01-02 | MEOH | 0.026% | 2.1% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00090 | 281.1% | -0.2526% | -2.1% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00090 | 230.9% | -0.2082% | -1.7% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | -0.00117 | 151.2% | -0.1774% | -1.4% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | -0.00105 | 145.0% | -0.1529% | -1.2% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00076 | 193.5% | -0.1479% | -1.2% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | -0.00072 | 199.7% | -0.1445% | -1.2% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | -0.00108 | 130.4% | -0.1407% | -1.1% |  |
| 2012-01-09 | INHX@2004-06-04 | INHX | 0.00100 | 140.1% | 0.1399% | 1.1% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | -0.00081 | 146.0% | -0.1184% | -1.0% |  |
| 2021-01-26 | GME@2004-01-02 | GME | 0.00116 | 92.7% | 0.1076% | 0.9% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.25 | 0.20 | 0.23 |

## Trials

Trials in this window, every evaluation counted: **34,162**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
