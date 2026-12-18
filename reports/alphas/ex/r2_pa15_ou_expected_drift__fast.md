# r2_pa15_ou_expected_drift__fast

The distance only in the faster half of own in-window b (gated).

Family PX-A, catalogue idea PA15; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=5)** | **1.20** |
| Sharpe, gross, unsmoothed | 0.98 |
| Sharpe, gross, after momentum and reversal (h=5 / h0) | 1.07 / 0.63 |
| Sharpe, gross, returns clipped at ±30% (h=5 / h0) | 1.28 / 1.08 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 62% / 15% / 12% |
| rank IC (1 session ahead), mean | 0.0007 |
| IC information ratio, annualised | 0.39 |
| IC t-stat (Newey-West, 10 lags) | 1.10 |
| years with positive IC | 80% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0015 / 1.43 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 2.37 |
| best-net smoothing half-life (sessions) | 20 |
| Sharpe, gross, best-net half-life | 1.03 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.36 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.08 |
| Sharpe, net, traded one session later | 0.31 |
| Sharpe, net of the cost model ($100M) | -0.33 |
| annual return, net of 5 bps | 0.62% |
| daily turnover | 7.2% |
| cost-model cost a year | 2.09% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.80% / 0.99% |
| beta to the equal-weighted market | 0.02 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.95.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 1.20 | 0.96 |
| best-gross half-life | 5 | 10 |
| Sharpe, gross, unsmoothed | 0.98 | 0.77 |
| residual Sharpe after momentum and reversal | 1.07 | 0.86 |
| Sharpe, gross, returns clipped at ±30% | 1.28 | 1.00 |
| rank IC x 100 | 0.07 | 0.07 |
| IC t-stat | 1.10 | 0.94 |
| P&L t-stat, gross, unsmoothed | 2.37 | 2.02 |
| Sharpe, gross, best-net half-life | 1.03 | 0.91 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.36 | 0.34 |
| best-net half-life | 20 | 20 |
| style R² | 0.39 | 0.46 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=5) | 1.20 | **1.07** | -0.09 | 0.24 | 0.30 |
| unsmoothed (h0) | 0.98 | 0.63 | -0.03 | 0.42 | 0.49 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.20 | 0.26 | -0.03 | -0.06 | 0.04 | 0.26 | -0.43 | -0.24 | -0.09 | -0.30 | 0.18 | 0.24 | 0.18 | 0.16 | -0.07 | 0.39 | 0.09 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.81 | 0.98 | -4.06% | 6.02% | 47.8% |
| 2 | -0.37 | 1.15 | -0.74% | 2.76% | 21.9% |
| 5 | 0.08 | 1.20 | 0.14% | 1.81% | 14.4% |
| 10 | 0.30 | 1.18 | 0.52% | 1.28% | 10.2% |
| 20 | 0.36 | 1.03 | 0.62% | 0.91% | 7.2% |
| 40 | 0.29 | 0.79 | 0.52% | 0.67% | 5.3% |
| 60 | 0.21 | 0.65 | 0.40% | 0.57% | 4.5% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.07 | 0.10 | 0.09 | 0.10 | 0.18 | 0.18 | 0.16 | 0.14 | 0.14 | 0.09 | 0.09 | 0.02 | 0.02 | -0.01 | 0.01 | -0.02 | -0.01 | -0.03 | -0.03 | -0.03 |

## By year

Sharpe gross / net at the best-gross half-life (h=5), unsmoothed (h0) and at the best-net half-life (h=20).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.25 | 2.43 | 0.97 | 2.91 | -1.87 | 2.37 | 1.61 |
| 2013 | 0.15 | 0.61 | -1.24 | 0.90 | -4.07 | 0.42 | -0.63 |
| 2014 | 0.13 | 1.97 | 0.30 | 0.61 | -3.70 | 1.64 | 0.68 |
| 2015 | -0.19 | -0.53 | -1.96 | -0.48 | -4.38 | -0.99 | -1.76 |
| 2016 | 0.18 | 2.20 | 0.84 | 0.07 | -3.42 | 2.77 | 1.94 |
| 2017 | 0.01 | -0.22 | -1.80 | -0.41 | -4.63 | -0.17 | -1.07 |
| 2018 | -0.02 | -0.22 | -1.73 | 1.26 | -3.00 | -0.38 | -1.18 |
| 2019 | 0.05 | 0.81 | -0.64 | 0.83 | -3.00 | 1.08 | 0.33 |
| 2020 | 0.02 | 2.10 | 1.55 | 2.11 | 0.82 | 1.65 | 1.29 |
| 2021 | 0.16 | 2.16 | 1.10 | 1.40 | -1.15 | 1.65 | 0.98 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=5), gross Sharpe 1.20

- Top 1% of name-days: 62% of the gross P&L (15% of the absolute contributions); top 10 names: 12%.
- Returns clipped at ±30%: gross Sharpe 1.28 (return a year 2.31% against 2.20%).
- Against the market: long side 0.89% a year (Sharpe 0.81), short side 1.31% (Sharpe 1.26; positive = its names lagged the market); long share 41%. Raw: long 8.77%, short -6.57%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 16% | 0.34% | 0.36 | 0.34 |
| mid | 61% | 1.34% | 1.45 | 0.33 |
| high | 23% | 0.51% | 0.54 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GBX@2004-01-02 | GBX | 0.040% | 1.8% | 2517 |
| MOH@2004-01-02 | MOH | 0.039% | 1.8% | 2517 |
| HRTX@2014-01-23 | HRTX | 0.032% | 1.5% | 1566 |
| GIII@2004-01-02 | GIII | 0.031% | 1.4% | 2517 |
| MUR@2004-01-02 | MUR | 0.031% | 1.4% | 2517 |
| QEPw@2010-06-16 | QEP | 0.030% | 1.4% | 1907 |
| PLT@2004-01-02 | POLY | 0.030% | 1.4% | 2517 |
| BBBY@2004-01-02 | BBBY | -0.030% | -1.4% | 2417 |
| HOME@2016-08-04 |  | 0.029% | 1.3% | 542 |
| MTW@2004-01-02 | MTW | 0.029% | 1.3% | 2296 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-03-19 | UCO@2004-01-02 | AROC | -0.00292 | 66.2% | -0.1930% | -0.9% |  |
| 2019-12-03 | BOLD@2016-07-20 | BOLD | 0.00154 | 106.0% | 0.1637% | 0.7% |  |
| 2021-07-20 | ARDX@2014-06-19 | ARDX | -0.00198 | -73.9% | 0.1463% | 0.7% |  |
| 2020-04-06 | IMMU@2004-01-02 | IMMU | 0.00145 | 99.8% | 0.1448% | 0.7% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | -0.00080 | 172.2% | -0.1374% | -0.6% |  |
| 2012-04-19 | MLNX@2007-02-08 | MLNX | -0.00254 | 52.1% | -0.1326% | -0.6% |  |
| 2021-11-29 | KRYS@2017-09-20 | KRYS | 0.00108 | 121.7% | 0.1310% | 0.6% |  |
| 2020-03-17 | WVE@2015-11-11 | WVE | -0.00242 | 52.8% | -0.1275% | -0.6% |  |
| 2015-12-10 | BLT@2004-01-02 | BLT | 0.00148 | 84.2% | 0.1244% | 0.6% |  |
| 2020-12-14 | ARVN@2018-09-27 | ARVN | -0.00130 | 95.1% | -0.1238% | -0.6% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.98

- Top 1% of name-days: 66% of the gross P&L (11% of the absolute contributions); top 10 names: 5%.
- Returns clipped at ±30%: gross Sharpe 1.08 (return a year 2.39% against 2.21%).
- Against the market: long side 0.65% a year (Sharpe 0.48), short side 1.57% (Sharpe 1.20; positive = its names lagged the market); long share 29%. Raw: long 8.52%, short -6.31%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 23% | 0.52% | 0.46 | 0.34 |
| mid | 52% | 1.15% | 0.96 | 0.33 |
| high | 25% | 0.55% | 0.52 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| CAKE@2004-01-02 | CAKE | 0.051% | 2.3% | 1572 |
| HRTX@2014-01-23 | HRTX | 0.050% | 2.3% | 988 |
| MOH@2004-01-02 | MOH | 0.042% | 1.9% | 1193 |
| ZAGG@2009-11-10 | ZAGG | 0.040% | 1.8% | 521 |
| MPET@2004-01-02 | TELL | -0.035% | -1.6% | 241 |
| HBAN@2004-01-02 | HBAN | 0.034% | 1.5% | 1491 |
| OFG@2004-01-02 | OFG | -0.034% | -1.5% | 1109 |
| ASPS@2009-08-10 | ASPS | -0.033% | -1.5% | 863 |
| NAV@2004-01-02 | NAV | -0.033% | -1.5% | 1118 |
| MUR@2004-01-02 | MUR | 0.033% | 1.5% | 983 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00177 | 145.0% | 0.2560% | 1.2% |  |
| 2020-12-14 | ARVN@2018-09-27 | ARVN | -0.00243 | 95.1% | -0.2314% | -1.0% |  |
| 2020-04-06 | IMMU@2004-01-02 | IMMU | 0.00230 | 99.8% | 0.2296% | 1.0% |  |
| 2014-09-15 | AVN@2004-01-02 | AVNR | -0.00239 | 85.3% | -0.2041% | -0.9% |  |
| 2021-11-29 | KRYS@2017-09-20 | KRYS | 0.00164 | 121.7% | 0.1997% | 0.9% |  |
| 2016-12-20 | FRED@2004-01-02 | FRED | -0.00240 | 81.1% | -0.1948% | -0.9% |  |
| 2015-05-06 | GEVA@2011-11-04 | GEVA | -0.00172 | 112.2% | -0.1929% | -0.9% |  |
| 2020-03-18 | UCO@2004-01-02 | AROC | -0.00370 | -44.4% | 0.1645% | 0.7% |  |
| 2021-07-20 | ARDX@2014-06-19 | ARDX | -0.00218 | -73.9% | 0.1610% | 0.7% |  |
| 2015-10-15 | FPRX@2013-09-18 | FPRX | -0.00243 | 65.2% | -0.1586% | -0.7% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.01 | 0.13 | 0.07 |

## Trials

Trials in this window, every evaluation counted: **28,744**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
