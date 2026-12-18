# r2_sh1_svr_level_structural__small

SH1: minus the persistent off-exchange short ratio net of where the stock trades: -(Q_w ⟂ K), Q_w the volume-weighted logit FINRA short ratio (SV/TV) over w sessions minus its daily median, K = 21-session off-exchange share and log trade size, log price, log 63-session dollar volume, log 63-session volatility; FINRA files and bars through t-1; w = 126; traded in the less liquid half only (catalogue: stronger in half S).

Family SH, catalogue idea SH1; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=2)** | **1.20** |
| Sharpe, gross, unsmoothed | 1.17 |
| Sharpe, gross, after momentum and reversal (h=2 / h0) | 1.05 / 1.05 |
| Sharpe, gross, returns clipped at ±30% (h=2 / h0) | 1.21 / 1.20 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 24% / 12% / -1% |
| rank IC (1 session ahead), mean | 0.0009 |
| IC information ratio, annualised | 0.53 |
| IC t-stat (Newey-West, 10 lags) | 1.59 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0019 / 2.28 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 3.24 |
| best-net smoothing half-life (sessions) | 5 |
| Sharpe, gross, best-net half-life | 1.20 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.86 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.83 |
| Sharpe, net, traded one session later | 0.83 |
| Sharpe, net of the cost model ($100M) | 0.34 |
| annual return, net of 5 bps | 1.62% |
| daily turnover | 3.1% |
| cost-model cost a year | 1.37% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.40% / 0.86% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.95.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.20 | 1.23 |
| best-gross half-life | 2 | 2 |
| Sharpe, gross, unsmoothed | 1.17 | 1.21 |
| residual Sharpe after momentum and reversal | 1.05 | 1.10 |
| Sharpe, gross, returns clipped at ±30% | 1.21 | 1.21 |
| rank IC x 100 | 0.09 | 0.05 |
| IC t-stat | 1.59 | 0.91 |
| P&L t-stat, gross, unsmoothed | 3.24 | 3.45 |
| Sharpe, gross, best-net half-life | 1.20 | 1.22 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.86 | 0.90 |
| best-net half-life | 5 | 5 |
| style R² | 0.19 | 0.19 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=2) | 1.20 | **1.05** | 0.10 | 0.07 | 0.08 |
| unsmoothed (h0) | 1.17 | 1.05 | 0.10 | 0.04 | 0.06 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.02 | -0.00 | -0.14 | 0.05 | 0.04 | -0.10 | 0.22 | -0.23 | 0.17 | 0.13 | -0.14 | -0.01 | 0.06 | 0.01 | 0.07 | 0.19 | 0.48 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.68 | 1.17 | 1.28% | 0.66% | 5.2% |
| 2 | 0.83 | 1.20 | 1.55% | 0.45% | 3.6% |
| 5 | 0.86 | 1.20 | 1.62% | 0.39% | 3.1% |
| 10 | 0.85 | 1.17 | 1.61% | 0.35% | 2.8% |
| 20 | 0.82 | 1.12 | 1.54% | 0.32% | 2.5% |
| 40 | 0.72 | 1.01 | 1.37% | 0.30% | 2.3% |
| 60 | 0.65 | 0.93 | 1.25% | 0.29% | 2.3% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.09 | 0.08 | 0.09 | 0.09 | 0.09 | 0.10 | 0.09 | 0.09 | 0.09 | 0.08 | 0.08 | 0.08 | 0.08 | 0.07 | 0.06 | 0.07 | 0.06 | 0.07 | 0.07 | 0.06 |

## By year

Sharpe gross / net at the best-gross half-life (h=2), unsmoothed (h0) and at the best-net half-life (h=5).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.43 | 3.00 | 2.47 | 2.95 | 2.25 | 3.08 | 2.61 |
| 2013 | -0.10 | -0.22 | -0.80 | -0.10 | -0.85 | -0.28 | -0.81 |
| 2014 | -0.19 | 2.38 | 1.90 | 2.27 | 1.66 | 2.28 | 1.86 |
| 2015 | -0.07 | 1.25 | 0.80 | 1.21 | 0.64 | 1.25 | 0.83 |
| 2016 | 0.28 | 2.05 | 1.62 | 2.10 | 1.56 | 2.06 | 1.67 |
| 2017 | 0.21 | 2.14 | 1.71 | 2.29 | 1.73 | 1.98 | 1.59 |
| 2018 | -0.22 | 0.00 | -0.35 | -0.04 | -0.50 | -0.04 | -0.37 |
| 2019 | 0.36 | 3.74 | 3.33 | 3.72 | 3.19 | 3.70 | 3.32 |
| 2020 | -0.03 | -0.60 | -0.86 | -0.92 | -1.25 | -0.41 | -0.64 |
| 2021 | 0.25 | 1.08 | 0.77 | 1.11 | 0.70 | 1.10 | 0.81 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=2), gross Sharpe 1.20

- Top 1% of name-days: 24% of the gross P&L (12% of the absolute contributions); top 10 names: -1%.
- Returns clipped at ±30%: gross Sharpe 1.21 (return a year 2.20% against 2.25%).
- Against the market: long side 1.40% a year (Sharpe 0.79), short side 0.85% (Sharpe 0.45; positive = its names lagged the market); long share 62%. Raw: long 9.28%, short -7.03%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 74% | 1.66% | 1.06 | 0.65 |
| mid | 26% | 0.58% | 0.50 | 0.35 |
| high | 0% | 0.01% | 0.19 | 0.00 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| CTRN@2005-05-18 | CTRN | 0.064% | 2.8% | 2517 |
| SGMS@2004-01-02 | SGMS | -0.060% | -2.6% | 2331 |
| ALLK@2018-07-19 | ALLK | -0.054% | -2.4% | 609 |
| USNA@2004-01-02 | USNA | -0.053% | -2.3% | 2517 |
| PRTA@2012-12-21 | PRTA | 0.053% | 2.3% | 1910 |
| SCSS@2004-01-02 | SNBR | -0.048% | -2.1% | 2265 |
| LOGI@2004-01-02 | LOGI | -0.046% | -2.1% | 2483 |
| WAL@2005-06-30 | WAL | 0.046% | 2.0% | 2308 |
| MGNX@2013-10-10 | MGNX | 0.045% | 2.0% | 1741 |
| ASF@2004-01-02 | NSP | 0.042% | 1.9% | 2409 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00188 | 230.9% | 0.4346% | 1.9% |  |
| 2014-01-09 | ICPT@2012-10-11 | ICPT | 0.00091 | 281.1% | 0.2571% | 1.1% |  |
| 2021-11-29 | KRYS@2017-09-20 | KRYS | -0.00184 | 121.7% | -0.2233% | -1.0% |  |
| 2019-12-03 | BOLD@2016-07-20 | BOLD | 0.00205 | 106.0% | 0.2175% | 1.0% |  |
| 2020-03-19 | GES@2004-01-02 | GES | -0.00142 | 124.5% | -0.1773% | -0.8% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00090 | 193.5% | -0.1739% | -0.8% |  |
| 2021-12-22 | ALLK@2018-07-19 | ALLK | 0.00193 | -89.9% | -0.1736% | -0.8% | yes |
| 2017-09-05 | INSM@2004-01-02 | INSM | 0.00140 | 119.6% | 0.1673% | 0.7% |  |
| 2013-07-15 | LEAP@2005-06-29 | LEAP | -0.00143 | 112.4% | -0.1612% | -0.7% |  |
| 2017-09-26 | AXON@2015-06-11 | AXON | 0.00215 | -73.9% | -0.1587% | -0.7% |  |

### Book at the unsmoothed (h=0), gross Sharpe 1.17

- Top 1% of name-days: 13% of the gross P&L (11% of the absolute contributions); top 10 names: -5%.
- Returns clipped at ±30%: gross Sharpe 1.20 (return a year 2.16% against 2.19%).
- Against the market: long side 1.36% a year (Sharpe 0.77), short side 0.82% (Sharpe 0.42; positive = its names lagged the market); long share 63%. Raw: long 9.25%, short -7.07%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 73% | 1.59% | 1.02 | 0.66 |
| mid | 27% | 0.59% | 0.51 | 0.34 |
| high | 0% | 0.01% | 0.19 | 0.00 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ALLK@2018-07-19 | ALLK | -0.065% | -3.0% | 485 |
| CTRN@2005-05-18 | CTRN | 0.062% | 2.8% | 2498 |
| SGMS@2004-01-02 | SGMS | -0.060% | -2.8% | 1802 |
| PRTA@2012-12-21 | PRTA | 0.053% | 2.4% | 1907 |
| USNA@2004-01-02 | USNA | -0.052% | -2.4% | 2517 |
| SCSS@2004-01-02 | SNBR | -0.047% | -2.2% | 1722 |
| LOGI@2004-01-02 | LOGI | -0.046% | -2.1% | 2169 |
| WAL@2005-06-30 | WAL | 0.045% | 2.1% | 1240 |
| ASF@2004-01-02 | NSP | 0.044% | 2.0% | 2113 |
| UCO@2004-01-02 | AROC | -0.041% | -1.9% | 1746 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00184 | 230.9% | 0.4252% | 1.9% |  |
| 2014-01-09 | ICPT@2012-10-11 | ICPT | 0.00092 | 281.1% | 0.2591% | 1.2% |  |
| 2021-11-29 | KRYS@2017-09-20 | KRYS | -0.00193 | 121.7% | -0.2350% | -1.1% |  |
| 2019-12-03 | BOLD@2016-07-20 | BOLD | 0.00209 | 106.0% | 0.2217% | 1.0% |  |
| 2019-08-05 | ALLK@2018-07-19 | ALLK | -0.00197 | 110.5% | -0.2182% | -1.0% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00103 | 193.5% | -0.1987% | -0.9% |  |
| 2021-12-22 | ALLK@2018-07-19 | ALLK | 0.00198 | -89.9% | -0.1783% | -0.8% | yes |
| 2020-03-19 | GES@2004-01-02 | GES | -0.00136 | 124.5% | -0.1690% | -0.8% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | 0.00136 | 119.6% | 0.1633% | 0.7% |  |
| 2016-01-29 | GGC@2004-01-02 | AXLL | 0.00196 | 83.0% | 0.1625% | 0.7% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.17 | 0.21 | 0.04 |

## Trials

Trials in this window, every evaluation counted: **15,612**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
