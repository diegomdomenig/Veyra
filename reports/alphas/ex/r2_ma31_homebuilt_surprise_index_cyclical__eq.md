# r2_ma31_homebuilt_surprise_index_cyclical__eq

Home-built surprise index x cyclical exposure: first prints of payrolls, unemployment, claims, retail sales, industrial production, capital-goods orders, housing starts, permits, new home sales, the Philadelphia and Empire surveys (strict ALFRED vintages) and GDPNow revisions, each against its real-time trend, standardised, summed and decayed; the index's time-series z-score times the stock's within-industry exposure to cyclical minus defensive sectors: each series weighted to count about once a month (claims and GDPNow down).

Family MA, catalogue idea MA31; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **-0.15** |
| Sharpe, gross, unsmoothed | -0.15 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | -0.17 / -0.17 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | -0.22 / -0.22 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -5% / 11% / -35% |
| rank IC (1 session ahead), mean | -0.0011 |
| IC information ratio, annualised | -0.29 |
| IC t-stat (Newey-West, 10 lags) | -0.86 |
| years with positive IC | 40% |
| share of names scored exactly 0 (sparse above 50%) | 2% |
| event IC (scored names only), mean / t-stat | -0.0012 / -0.88 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.44 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | -0.32 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.79 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.88 |
| Sharpe, net, traded one session later | -0.82 |
| Sharpe, net of the cost model ($100M) | -1.33 |
| annual return, net of 5 bps | -1.56% |
| daily turnover | 5.4% |
| cost-model cost a year | 1.76% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.39% / -1.01% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 84% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.61.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | -0.15 | -0.24 |
| best-gross half-life | 0 | 60 |
| Sharpe, gross, unsmoothed | -0.15 | -0.54 |
| residual Sharpe after momentum and reversal | -0.17 | -0.37 |
| Sharpe, gross, returns clipped at ±30% | -0.22 | -0.27 |
| rank IC x 100 | -0.11 | -0.30 |
| IC t-stat | -0.86 | -1.30 |
| P&L t-stat, gross, unsmoothed | -0.44 | -1.55 |
| Sharpe, gross, best-net half-life | -0.32 | -0.24 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.79 | -0.49 |
| best-net half-life | 60 | 60 |
| style R² | 0.04 | 0.06 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | -0.15 | **-0.17** | 0.02 | -0.00 | 0.00 |
| unsmoothed (h0) | -0.15 | -0.17 | 0.02 | -0.00 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.09 | 0.07 | -0.07 | -0.02 | -0.02 | 0.01 | -0.00 | -0.09 | -0.07 | 0.01 | 0.01 | 0.04 | 0.06 | 0.05 | -0.07 | 0.04 | -0.97 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.88 | -0.15 | -1.73% | 1.20% | 9.5% |
| 2 | -0.93 | -0.19 | -1.82% | 1.21% | 9.6% |
| 5 | -1.03 | -0.36 | -2.02% | 1.06% | 8.4% |
| 10 | -1.12 | -0.49 | -2.18% | 0.98% | 7.8% |
| 20 | -1.07 | -0.49 | -2.12% | 0.90% | 7.2% |
| 40 | -1.00 | -0.49 | -1.96% | 0.75% | 6.0% |
| 60 | -0.79 | -0.32 | -1.56% | 0.68% | 5.4% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.11 | -0.13 | -0.19 | -0.14 | -0.13 | -0.14 | -0.14 | -0.23 | -0.24 | -0.23 | -0.22 | -0.17 | -0.12 | -0.10 | -0.12 | -0.08 | -0.08 | -0.13 | -0.14 | -0.08 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.87 | 3.00 | 2.11 | 3.00 | 2.11 | 0.92 | 0.43 |
| 2013 | -0.08 | 0.28 | -1.00 | 0.28 | -1.00 | -0.02 | -0.59 |
| 2014 | 0.12 | 0.51 | -0.99 | 0.51 | -0.99 | -1.58 | -2.64 |
| 2015 | -0.93 | -1.86 | -2.51 | -1.86 | -2.51 | 0.60 | 0.15 |
| 2016 | -0.22 | -0.38 | -0.89 | -0.38 | -0.89 | -0.32 | -0.78 |
| 2017 | -0.27 | -0.37 | -1.31 | -0.37 | -1.31 | -1.47 | -1.99 |
| 2018 | 0.24 | 0.52 | -0.19 | 0.52 | -0.19 | 0.53 | 0.07 |
| 2019 | -0.13 | -0.05 | -0.62 | -0.05 | -0.62 | 1.14 | 0.74 |
| 2020 | -0.98 | -1.71 | -2.15 | -1.71 | -2.15 | -1.50 | -1.80 |
| 2021 | 0.26 | 0.80 | -0.06 | 0.80 | -0.06 | -1.33 | -1.79 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe -0.15

- Top 1% of name-days: -5% of the gross P&L (11% of the absolute contributions); top 10 names: -35%.
- Returns clipped at ±30%: gross Sharpe -0.22 (return a year -0.43% against -0.28%).
- Against the market: long side 0.35% a year (Sharpe 0.29), short side -0.64% (Sharpe -0.53; positive = its names lagged the market); long share -120%. Raw: long 8.22%, short -8.50%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -177% | 0.50% | 0.49 | 0.31 |
| mid | 117% | -0.33% | -0.35 | 0.33 |
| high | 160% | -0.45% | -0.39 | 0.36 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| MTDR@2012-02-02 | MTDR | 0.061% | -21.5% | 1677 |
| CHEF@2011-07-28 | CHEF | 0.052% | -18.3% | 480 |
| EXAS@2004-01-02 | EXAS | -0.045% | 15.8% | 2475 |
| XEC@2004-01-02 |  | 0.044% | -15.6% | 2475 |
| CLB@2004-01-02 | CLB | -0.042% | 15.0% | 2517 |
| ANGI@2011-11-17 | ANGI | -0.040% | 14.1% | 1718 |
| NVAX@2004-01-02 | NVAX | -0.039% | 13.7% | 985 |
| ERI@2014-09-22 | CZR | 0.037% | -13.3% | 858 |
| DVN@2004-01-02 | DVN | 0.036% | -12.6% | 2517 |
| SAVE@2011-05-26 | SAVE | 0.035% | -12.5% | 2097 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00128 | 171.6% | 0.2189% | -7.8% |  |
| 2016-09-16 | NVAX@2004-01-02 | NVAX | 0.00192 | -84.5% | -0.1623% | 5.8% | yes |
| 2021-11-29 | KRYS@2017-09-20 | KRYS | -0.00126 | 121.7% | -0.1528% | 5.4% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00061 | 230.9% | 0.1412% | -5.0% |  |
| 2016-12-12 | OPHT@2013-09-25 | OPHT | -0.00144 | -86.4% | 0.1247% | -4.4% | yes |
| 2020-03-19 | GES@2004-01-02 | GES | 0.00099 | 124.5% | 0.1233% | -4.4% |  |
| 2016-11-11 | PTCT@2013-06-20 | PTCT | 0.00131 | 88.3% | 0.1155% | -4.1% |  |
| 2021-12-22 | ALLK@2018-07-19 | ALLK | 0.00127 | -89.9% | -0.1144% | 4.1% | yes |
| 2014-03-21 | ECYT@2011-02-04 | ECYT | 0.00120 | 92.4% | 0.1113% | -3.9% |  |
| 2018-10-30 | ESIO@2004-01-02 | ESIO | 0.00120 | 91.1% | 0.1096% | -3.9% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.06 | -0.06 | -0.25 |

## Trials

Trials in this window, every evaluation counted: **70,968**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
