# r2_ea1_surp_firmz__misses

EA1 main score among misses only (scaled surprise < 0): does the size of a miss rank returns?.

Family EA, catalogue idea EA1; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.22** |
| Sharpe, gross, unsmoothed | -0.40 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.07 / -0.55 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.26 / -0.51 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -74% / 21% / 110% |
| rank IC (1 session ahead), mean | 0.0012 |
| IC information ratio, annualised | 0.78 |
| IC t-stat (Newey-West, 10 lags) | 2.38 |
| years with positive IC | 80% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0021 / 1.53 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -1.23 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.22 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.04 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.04 |
| Sharpe, net, traded one session later | -0.05 |
| Sharpe, net of the cost model ($100M) | -0.43 |
| annual return, net of 5 bps | -0.09% |
| daily turnover | 3.3% |
| cost-model cost a year | 1.42% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -0.21% / 0.77% |
| beta to the equal-weighted market | -0.01 |
| universe coverage | 95% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.82.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.22 | 0.00 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | -0.40 | -0.60 |
| residual Sharpe after momentum and reversal | 0.07 | -0.02 |
| Sharpe, gross, returns clipped at ±30% | 0.26 | 0.08 |
| rank IC x 100 | 0.12 | 0.13 |
| IC t-stat | 2.38 | 2.42 |
| P&L t-stat, gross, unsmoothed | -1.23 | -1.87 |
| Sharpe, gross, best-net half-life | 0.22 | 0.00 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.04 | -0.20 |
| best-net half-life | 60 | 60 |
| style R² | 0.20 | 0.37 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.22 | **0.07** | 0.25 | -0.01 | 0.20 |
| unsmoothed (h0) | -0.40 | -0.55 | 0.21 | 0.02 | 0.08 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.04 | -0.11 | 0.09 | -0.00 | -0.01 | -0.02 | 0.42 | 0.01 | 0.20 | 0.06 | -0.20 | -0.19 | -0.14 | -0.11 | 0.13 | 0.20 | -0.15 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.28 | -0.40 | -4.29% | 2.72% | 21.6% |
| 2 | -0.92 | -0.36 | -2.89% | 1.54% | 12.2% |
| 5 | -0.62 | -0.18 | -1.75% | 1.00% | 7.9% |
| 10 | -0.44 | -0.09 | -1.19% | 0.72% | 5.7% |
| 20 | -0.29 | 0.01 | -0.76% | 0.56% | 4.4% |
| 40 | -0.13 | 0.14 | -0.33% | 0.46% | 3.6% |
| 60 | -0.04 | 0.22 | -0.09% | 0.41% | 3.3% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.12 | 0.05 | 0.06 | 0.04 | 0.03 | 0.10 | 0.10 | 0.12 | 0.09 | 0.12 | 0.15 | 0.13 | 0.15 | 0.16 | 0.17 | 0.14 | 0.16 | 0.18 | 0.18 | 0.17 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.40 | 0.26 | 0.13 | -2.13 | -2.63 | 0.26 | 0.13 |
| 2013 | 0.07 | 0.55 | 0.06 | 0.58 | -0.70 | 0.55 | 0.06 |
| 2014 | -0.05 | -0.76 | -1.17 | -0.69 | -2.06 | -0.76 | -1.17 |
| 2015 | 0.15 | 1.12 | 0.82 | 0.07 | -0.84 | 1.12 | 0.82 |
| 2016 | 0.21 | -2.11 | -2.44 | -0.49 | -1.43 | -2.11 | -2.44 |
| 2017 | 0.46 | 0.82 | 0.50 | 1.01 | -0.03 | 0.82 | 0.50 |
| 2018 | 0.05 | -0.21 | -0.52 | -0.10 | -1.09 | -0.21 | -0.52 |
| 2019 | 0.04 | 0.81 | 0.48 | -2.57 | -3.64 | 0.81 | 0.48 |
| 2020 | 0.26 | 1.75 | 1.54 | 0.70 | -0.04 | 1.75 | 1.54 |
| 2021 | 0.11 | -0.89 | -1.14 | -0.76 | -1.42 | -0.89 | -1.14 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.22

- Top 1% of name-days: -74% of the gross P&L (21% of the absolute contributions); top 10 names: 110%.
- Returns clipped at ±30%: gross Sharpe 0.26 (return a year 0.63% against 0.56%).
- Against the market: long side -0.21% a year (Sharpe -0.11), short side 0.77% (Sharpe 0.33; positive = its names lagged the market); long share -38%. Raw: long 7.26%, short -6.70%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 50% | 0.28% | 0.21 | 0.36 |
| mid | 22% | 0.12% | 0.09 | 0.33 |
| high | 28% | 0.16% | 0.09 | 0.26 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| NAV@2004-01-02 |  | 0.276% | 49.4% | 2286 |
| PACB@2010-10-27 | PACB | 0.131% | 23.5% | 566 |
| THO@2004-01-02 | THO | 0.130% | 23.2% | 2392 |
| ARVN@2018-09-27 | ARVN | 0.094% | 16.9% | 454 |
| IMGN@2004-01-02 | IMGN | -0.086% | -15.4% | 1233 |
| SOLR@2008-07-24 |  | -0.073% | -13.1% | 250 |
| SAM@2004-01-02 | SAM | 0.072% | 12.9% | 2369 |
| SGRY@2015-10-01 | SGRY | 0.072% | 12.9% | 461 |
| TSRO@2012-06-28 |  | -0.071% | -12.7% | 1389 |
| BKS@2004-01-02 | BKS | 0.068% | 12.2% | 1406 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-07-06 | NAV@2004-01-02 | NAV | -0.18440 | -15.2% | 2.7989% | 50.1% |  |
| 2012-07-10 | NAV@2004-01-02 | NAV | -0.18921 | -7.3% | 1.3749% | 24.6% |  |
| 2012-07-03 | NAV@2004-01-02 | NAV | -0.16659 | 7.2% | -1.1991% | -21.5% |  |
| 2012-07-11 | NAV@2004-01-02 | NAV | -0.18347 | 4.8% | -0.8776% | -15.7% |  |
| 2012-07-17 | NAV@2004-01-02 | NAV | -0.15945 | 4.7% | -0.7527% | -13.5% |  |
| 2012-07-02 | NAV@2004-01-02 | NAV | -0.15432 | -4.5% | 0.6963% | 12.5% |  |
| 2018-09-18 | VKTX@2015-04-29 | VKTX | 0.00764 | 87.3% | 0.6668% | 11.9% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | 0.00394 | 168.1% | 0.6616% | 11.9% |  |
| 2012-07-09 | NAV@2004-01-02 | NAV | -0.18883 | -3.1% | 0.5799% | 10.4% |  |
| 2012-07-13 | THO@2004-01-02 | THO | 0.17118 | 3.3% | 0.5670% | 10.2% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.40

- Top 1% of name-days: 171% of the gross P&L (17% of the absolute contributions); top 10 names: -15%.
- Returns clipped at ±30%: gross Sharpe -0.51 (return a year -1.63% against -1.33%).
- Against the market: long side -0.28% a year (Sharpe -0.09), short side -1.06% (Sharpe -0.32; positive = its names lagged the market); long share 21%. Raw: long 7.36%, short -8.70%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 14% | -0.19% | -0.09 | 0.36 |
| mid | 67% | -0.90% | -0.41 | 0.32 |
| high | 18% | -0.24% | -0.13 | 0.27 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| PAGS@2018-01-24 | PAGS | -0.202% | 15.1% | 252 |
| NAV@2004-01-02 | NAV | -0.171% | 12.8% | 762 |
| THO@2004-01-02 | THO | 0.169% | -12.7% | 569 |
| MJES@2005-01-26 | PTE | 0.155% | -11.6% | 154 |
| TLRY@2018-07-19 | TLRY | -0.151% | 11.3% | 330 |
| MW@2004-01-02 | TLRD | -0.144% | 10.8% | 263 |
| OSTK@2004-01-02 | OSTK | 0.142% | -10.6% | 591 |
| HEXO@2019-01-23 | HEXO | 0.136% | -10.2% | 34 |
| ARVN@2018-09-27 | ARVN | 0.134% | -10.0% | 281 |
| FL@2004-01-02 | FL | 0.132% | -9.9% | 281 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-07-03 | NAV@2004-01-02 | NAV | -0.18484 | 7.2% | -1.3305% | 10.0% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | 0.00702 | 172.2% | 1.2084% | -9.1% |  |
| 2016-01-22 | GLNG@2004-01-02 | GLNG | 0.02368 | 50.7% | 1.1999% | -9.0% |  |
| 2021-01-26 | FCEL@2004-01-02 | FCEL | 0.05371 | 19.9% | 1.0683% | -8.0% |  |
| 2018-10-18 | MJES@2005-01-26 | PTE | -0.06075 | -17.1% | 1.0360% | -7.8% |  |
| 2021-10-08 | CCXI@2012-02-08 | CCXI | 0.01053 | 96.0% | 1.0103% | -7.6% |  |
| 2012-07-02 | NAV@2004-01-02 | NAV | -0.19564 | -4.5% | 0.8827% | -6.6% |  |
| 2021-07-21 | SBLK@2007-12-03 | SBLK | 0.13033 | 6.4% | 0.8394% | -6.3% |  |
| 2021-10-19 | FRO@2004-01-02 | FRO | 0.15673 | 5.0% | 0.7854% | -5.9% |  |
| 2015-10-14 | EROS@2013-11-13 | EROS | 0.03541 | -20.4% | -0.7237% | 5.4% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.04 | 0.12 | 0.17 |

## Trials

Trials in this window, every evaluation counted: **13,442**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
