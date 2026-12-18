# r2_ma31_homebuilt_surprise_index_cyclical

Home-built surprise index x cyclical exposure: first prints of payrolls, unemployment, claims, retail sales, industrial production, capital-goods orders, housing starts, permits, new home sales, the Philadelphia and Empire surveys (strict ALFRED vintages) and GDPNow revisions, each against its real-time trend, standardised, summed and decayed; the index's time-series z-score times the stock's within-industry exposure to cyclical minus defensive sectors: decay 30 sessions, z-score over 360 sessions (the catalogue's main; its 1,260 capped by the look-back rule).

Family MA, catalogue idea MA31; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.44** |
| Sharpe, gross, unsmoothed | 0.44 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.41 / 0.41 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.40 / 0.40 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -9% / 11% / 27% |
| rank IC (1 session ahead), mean | 0.0015 |
| IC information ratio, annualised | 0.38 |
| IC t-stat (Newey-West, 10 lags) | 1.14 |
| years with positive IC | 70% |
| share of names scored exactly 0 (sparse above 50%) | 2% |
| event IC (scored names only), mean / t-stat | 0.0015 / 1.14 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.33 |
| best-net smoothing half-life (sessions) | 2 |
| Sharpe, gross, best-net half-life | 0.39 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.53 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.58 |
| Sharpe, net, traded one session later | -0.59 |
| Sharpe, net of the cost model ($100M) | -2.13 |
| annual return, net of 5 bps | -1.08% |
| daily turnover | 12.8% |
| cost-model cost a year | 5.39% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.95% / -0.16% |
| beta to the equal-weighted market | 0.00 |
| universe coverage | 84% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.62.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.44 | 0.35 |
| best-gross half-life | 0 | 2 |
| Sharpe, gross, unsmoothed | 0.44 | 0.24 |
| residual Sharpe after momentum and reversal | 0.41 | 0.29 |
| Sharpe, gross, returns clipped at ±30% | 0.40 | 0.33 |
| rank IC x 100 | 0.15 | 0.18 |
| IC t-stat | 1.14 | 0.75 |
| P&L t-stat, gross, unsmoothed | 1.33 | 0.72 |
| Sharpe, gross, best-net half-life | 0.39 | 0.35 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.53 | -0.09 |
| best-net half-life | 2 | 2 |
| style R² | 0.01 | 0.02 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.44 | **0.41** | 0.02 | 0.01 | 0.00 |
| unsmoothed (h0) | 0.44 | 0.41 | 0.02 | 0.01 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.01 | 0.01 | 0.01 | 0.01 | 0.03 | 0.01 | 0.04 | -0.01 | 0.04 | -0.01 | -0.03 | -0.04 | -0.04 | -0.07 | 0.02 | 0.01 | -0.55 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.58 | 0.44 | -1.16% | 1.77% | 14.1% |
| 2 | -0.53 | 0.39 | -1.08% | 1.61% | 12.8% |
| 5 | -0.66 | 0.16 | -1.28% | 1.35% | 10.7% |
| 10 | -0.80 | -0.09 | -1.54% | 1.13% | 9.0% |
| 20 | -0.66 | -0.09 | -1.25% | 0.84% | 6.6% |
| 40 | -0.75 | -0.27 | -1.45% | 0.68% | 5.4% |
| 60 | -0.67 | -0.24 | -1.34% | 0.61% | 4.8% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.15 | 0.13 | 0.04 | 0.05 | -0.04 | -0.02 | -0.10 | -0.09 | -0.14 | -0.15 | -0.12 | -0.04 | -0.02 | -0.10 | -0.10 | -0.07 | 0.02 | -0.08 | -0.11 | -0.09 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=2).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.91 | 3.23 | 1.98 | 3.23 | 1.98 | 3.48 | 2.17 |
| 2013 | 0.14 | 0.73 | -0.82 | 0.73 | -0.82 | 0.43 | -1.32 |
| 2014 | 0.31 | 0.75 | -1.22 | 0.75 | -1.22 | 0.06 | -1.61 |
| 2015 | -0.34 | -0.32 | -1.12 | -0.32 | -1.12 | -0.52 | -1.26 |
| 2016 | 0.40 | 0.76 | 0.05 | 0.76 | 0.05 | 0.87 | 0.38 |
| 2017 | 0.21 | 0.83 | -0.18 | 0.83 | -0.18 | 0.52 | -0.32 |
| 2018 | 0.20 | 0.83 | -1.35 | 0.83 | -1.35 | 0.74 | -0.99 |
| 2019 | -0.09 | -0.36 | -1.18 | -0.36 | -1.18 | -0.39 | -1.11 |
| 2020 | -0.56 | -0.41 | -0.83 | -0.41 | -0.83 | -0.07 | -0.49 |
| 2021 | 0.31 | 0.02 | -1.01 | 0.02 | -1.01 | -0.01 | -1.03 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.44

- Top 1% of name-days: -9% of the gross P&L (11% of the absolute contributions); top 10 names: 27%.
- Returns clipped at ±30%: gross Sharpe 0.40 (return a year 0.77% against 0.86%).
- Against the market: long side 0.93% a year (Sharpe 0.79), short side -0.05% (Sharpe -0.04; positive = its names lagged the market); long share 106%. Raw: long 8.79%, short -7.93%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 57% | 0.49% | 0.48 | 0.31 |
| mid | 10% | 0.09% | 0.09 | 0.33 |
| high | 33% | 0.28% | 0.25 | 0.36 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| PTCT@2013-06-20 | PTCT | 0.058% | 6.7% | 1509 |
| MTDR@2012-02-02 | MTDR | 0.046% | 5.3% | 1677 |
| ERI@2014-09-22 | CZR | 0.043% | 4.9% | 858 |
| ANGI@2011-11-17 | ANGI | -0.038% | -4.4% | 1718 |
| CWH@2016-10-07 | CWH | 0.037% | 4.3% | 753 |
| CHEF@2011-07-28 | CHEF | 0.032% | 3.7% | 480 |
| SPLK@2012-04-19 | SPLK | -0.031% | -3.5% | 1866 |
| ICPT@2012-10-11 | ICPT | 0.029% | 3.4% | 1698 |
| SAVE@2011-05-26 | SAVE | 0.029% | 3.4% | 2097 |
| PKw@2016-12-13 | PK | 0.028% | 3.3% | 711 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00128 | 171.6% | 0.2189% | 2.5% |  |
| 2016-09-16 | NVAX@2004-01-02 | NVAX | 0.00192 | -84.5% | -0.1623% | -1.9% | yes |
| 2021-11-29 | KRYS@2017-09-20 | KRYS | -0.00126 | 121.7% | -0.1528% | -1.8% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00061 | 230.9% | 0.1412% | 1.6% |  |
| 2016-12-12 | OPHT@2013-09-25 | OPHT | 0.00144 | -86.4% | -0.1247% | -1.4% | yes |
| 2020-03-19 | GES@2004-01-02 | GES | -0.00099 | 124.5% | -0.1233% | -1.4% |  |
| 2016-11-11 | PTCT@2013-06-20 | PTCT | 0.00131 | 88.3% | 0.1155% | 1.3% |  |
| 2021-12-22 | ALLK@2018-07-19 | ALLK | -0.00127 | -89.9% | 0.1144% | 1.3% | yes |
| 2014-03-21 | ECYT@2011-02-04 | ECYT | -0.00120 | 92.4% | -0.1113% | -1.3% |  |
| 2018-10-30 | ESIO@2004-01-02 | ESIO | 0.00120 | 91.1% | 0.1096% | 1.3% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.15 | 0.15 | 0.13 |

## Trials

Trials in this window, every evaluation counted: **70,506**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
