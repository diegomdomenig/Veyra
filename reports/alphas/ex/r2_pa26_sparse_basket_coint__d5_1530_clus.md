# r2_pa26_sparse_basket_coint__d5_1530_clus

__d5_1530 with candidates from the stock's PA5 cluster of ~12.

Family PX-A, catalogue idea PA26; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **1.44** |
| Sharpe, gross, unsmoothed | 1.44 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 1.29 / 1.29 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 1.50 / 1.50 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 43% / 11% / 5% |
| rank IC (1 session ahead), mean | 0.0038 |
| IC information ratio, annualised | 1.45 |
| IC t-stat (Newey-West, 10 lags) | 3.75 |
| years with positive IC | 100% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0038 / 3.75 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 3.63 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.18 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.34 |
| Sharpe, net of 5 bps/side, best-gross half-life | -2.02 |
| Sharpe, net, traded one session later | -0.42 |
| Sharpe, net of the cost model ($100M) | -1.10 |
| annual return, net of 5 bps | -0.79% |
| daily turnover | 7.5% |
| cost-model cost a year | 2.70% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.15% / 0.24% |
| beta to the equal-weighted market | 0.02 |
| universe coverage | 62% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.92.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.44 | 1.26 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | 1.44 | 1.26 |
| residual Sharpe after momentum and reversal | 1.29 | 1.16 |
| Sharpe, gross, returns clipped at ±30% | 1.50 | 1.31 |
| rank IC x 100 | 0.38 | 0.35 |
| IC t-stat | 3.75 | 3.18 |
| P&L t-stat, gross, unsmoothed | 3.63 | 3.35 |
| Sharpe, gross, best-net half-life | 0.18 | 0.18 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.34 | -0.21 |
| best-net half-life | 60 | 60 |
| style R² | 0.63 | 0.73 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 1.44 | **1.29** | 0.01 | 0.48 | 0.58 |
| unsmoothed (h0) | 1.44 | 1.29 | 0.01 | 0.48 | 0.58 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.21 | 0.26 | -0.06 | -0.12 | 0.09 | 0.16 | -0.65 | -0.29 | -0.27 | -0.32 | 0.27 | 0.31 | 0.25 | 0.23 | -0.18 | 0.63 | -0.83 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -2.02 | 1.44 | -4.71% | 7.82% | 62.1% |
| 2 | -0.92 | 1.25 | -2.00% | 4.47% | 35.5% |
| 5 | -0.54 | 1.25 | -1.08% | 3.33% | 26.4% |
| 10 | -0.48 | 1.03 | -0.92% | 2.63% | 20.9% |
| 20 | -0.41 | 0.61 | -0.82% | 1.78% | 14.1% |
| 40 | -0.39 | 0.27 | -0.84% | 1.18% | 9.3% |
| 60 | -0.34 | 0.18 | -0.79% | 0.95% | 7.5% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.38 | -0.00 | -0.02 | -0.01 | -0.00 | -0.07 | -0.07 | -0.03 | -0.03 | -0.01 | 0.02 | 0.06 | 0.03 | 0.05 | 0.02 | 0.01 | 0.01 | -0.06 | -0.15 | -0.12 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.68 | 4.02 | -2.89 | 4.02 | -2.89 | 1.00 | 0.32 |
| 2013 | 0.38 | 1.80 | -5.38 | 1.80 | -5.38 | -0.24 | -1.01 |
| 2014 | 0.37 | 0.62 | -5.04 | 0.62 | -5.04 | 0.25 | -0.53 |
| 2015 | 0.40 | 0.91 | -4.80 | 0.91 | -4.80 | -1.77 | -2.34 |
| 2016 | 0.10 | 0.76 | -4.45 | 0.76 | -4.45 | 1.58 | 0.99 |
| 2017 | 0.52 | 3.11 | -3.82 | 3.11 | -3.82 | -0.35 | -1.04 |
| 2018 | 0.27 | 1.66 | -3.88 | 1.66 | -3.88 | -0.76 | -1.34 |
| 2019 | 0.15 | 0.80 | -4.88 | 0.80 | -4.88 | 0.45 | -0.06 |
| 2020 | 0.82 | 2.37 | 0.95 | 2.37 | 0.95 | 0.85 | 0.55 |
| 2021 | 0.14 | 1.08 | -2.12 | 1.08 | -2.12 | 0.01 | -0.47 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 1.44

- Top 1% of name-days: 43% of the gross P&L (11% of the absolute contributions); top 10 names: 5%.
- Returns clipped at ±30%: gross Sharpe 1.50 (return a year 3.29% against 3.36%).
- Against the market: long side 1.72% a year (Sharpe 1.18), short side 1.64% (Sharpe 1.33; positive = its names lagged the market); long share 51%. Raw: long 9.61%, short -6.25%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 37% | 1.25% | 1.17 | 0.30 |
| mid | 41% | 1.36% | 1.23 | 0.34 |
| high | 22% | 0.75% | 0.83 | 0.37 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GIII@2004-01-02 | GIII | 0.057% | 1.7% | 1696 |
| MGNX@2013-10-10 | MGNX | 0.049% | 1.5% | 858 |
| GCO@2004-01-02 | GCO | 0.039% | 1.2% | 1593 |
| SAH@2004-01-02 | SAH | 0.036% | 1.1% | 2118 |
| LACO@2004-01-02 | GDEN | 0.036% | 1.1% | 498 |
| EBIX@2004-01-02 | EBIX | -0.035% | -1.0% | 1387 |
| SAVE@2011-05-26 | SAVE | -0.034% | -1.0% | 1614 |
| BCEI@2011-12-15 | BCEI | -0.032% | -1.0% | 1090 |
| CAKE@2004-01-02 | CAKE | 0.031% | 0.9% | 2396 |
| CLB@2004-01-02 | CLB | 0.029% | 0.9% | 1724 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00157 | 230.9% | 0.3620% | 1.1% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | 0.00142 | 170.8% | 0.2428% | 0.7% |  |
| 2020-03-19 | GES@2004-01-02 | GES | 0.00159 | 124.5% | 0.1983% | 0.6% |  |
| 2020-04-06 | IMMU@2004-01-02 | IMMU | 0.00181 | 99.8% | 0.1806% | 0.5% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | 0.00149 | 119.6% | 0.1777% | 0.5% |  |
| 2013-11-12 | VNDA@2006-04-12 | VNDA | 0.00175 | 95.9% | 0.1676% | 0.5% |  |
| 2020-03-19 | PVAC@2016-12-28 | PVAC | 0.00106 | 146.0% | 0.1553% | 0.5% |  |
| 2016-01-29 | TMSTw@2014-06-19 | TMST | -0.00203 | 75.0% | -0.1522% | -0.5% |  |
| 2013-07-15 | LEAP@2005-06-29 | LEAP | -0.00135 | 112.4% | -0.1517% | -0.5% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00105 | 145.0% | 0.1516% | 0.5% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.43 | 0.37 | 0.36 |

## Trials

Trials in this window, every evaluation counted: **61,084**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
