# r2_ma31_homebuilt_surprise_index_cyclical__nogdpn

Home-built surprise index x cyclical exposure: first prints of payrolls, unemployment, claims, retail sales, industrial production, capital-goods orders, housing starts, permits, new home sales, the Philadelphia and Empire surveys (strict ALFRED vintages) and GDPNow revisions, each against its real-time trend, standardised, summed and decayed; the index's time-series z-score times the stock's within-industry exposure to cyclical minus defensive sectors: without the GDPNow revisions (the same releases over the whole window).

Family MA, catalogue idea MA31; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.14** |
| Sharpe, gross, unsmoothed | 0.14 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.15 / 0.15 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | 0.10 / 0.10 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 62% / 11% / 62% |
| rank IC (1 session ahead), mean | -0.0002 |
| IC information ratio, annualised | -0.05 |
| IC t-stat (Newey-West, 10 lags) | -0.14 |
| years with positive IC | 60% |
| share of names scored exactly 0 (sparse above 50%) | 2% |
| event IC (scored names only), mean / t-stat | -0.0002 / -0.18 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.45 |
| best-net smoothing half-life (sessions) | 5 |
| Sharpe, gross, best-net half-life | 0.06 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.68 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.77 |
| Sharpe, net, traded one session later | -0.85 |
| Sharpe, net of the cost model ($100M) | -1.86 |
| annual return, net of 5 bps | -1.33% |
| daily turnover | 9.5% |
| cost-model cost a year | 3.67% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.52% / -0.42% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 84% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.41.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.14 | -0.25 |
| best-gross half-life | 0 | 20 |
| Sharpe, gross, unsmoothed | 0.14 | -0.32 |
| residual Sharpe after momentum and reversal | 0.15 | -0.39 |
| Sharpe, gross, returns clipped at ±30% | 0.10 | -0.27 |
| rank IC x 100 | -0.02 | -0.23 |
| IC t-stat | -0.14 | -1.04 |
| P&L t-stat, gross, unsmoothed | 0.45 | -0.99 |
| Sharpe, gross, best-net half-life | 0.06 | -0.25 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.68 | -0.54 |
| best-net half-life | 5 | 20 |
| style R² | 0.02 | 0.04 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.14 | **0.15** | 0.01 | -0.01 | 0.00 |
| unsmoothed (h0) | 0.14 | 0.15 | 0.01 | -0.01 | 0.00 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.06 | 0.05 | -0.02 | -0.01 | 0.01 | 0.02 | 0.03 | -0.04 | -0.08 | 0.02 | 0.00 | 0.01 | -0.02 | 0.03 | -0.01 | 0.02 | -0.75 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.77 | 0.14 | -1.52% | 1.55% | 12.3% |
| 2 | -0.84 | 0.02 | -1.67% | 1.45% | 11.5% |
| 5 | -0.68 | 0.06 | -1.33% | 1.19% | 9.5% |
| 10 | -0.89 | -0.22 | -1.70% | 1.03% | 8.2% |
| 20 | -0.75 | -0.16 | -1.44% | 0.88% | 7.0% |
| 40 | -0.83 | -0.32 | -1.60% | 0.73% | 5.8% |
| 60 | -0.70 | -0.24 | -1.35% | 0.64% | 5.1% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.02 | -0.05 | -0.16 | -0.07 | -0.07 | -0.08 | -0.11 | -0.05 | -0.09 | -0.16 | -0.15 | -0.13 | -0.08 | -0.15 | -0.07 | -0.00 | 0.01 | -0.07 | -0.15 | -0.17 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=5).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.91 | 3.23 | 1.98 | 3.23 | 1.98 | 2.61 | 1.64 |
| 2013 | 0.14 | 0.73 | -0.82 | 0.73 | -0.82 | 1.19 | -0.35 |
| 2014 | 0.40 | 1.25 | -0.74 | 1.25 | -0.74 | 1.41 | -0.00 |
| 2015 | -0.44 | -1.16 | -1.92 | -1.16 | -1.92 | -1.29 | -1.75 |
| 2016 | -0.17 | 0.16 | -0.59 | 0.16 | -0.59 | -1.10 | -1.74 |
| 2017 | -0.52 | -0.90 | -2.26 | -0.90 | -2.26 | -0.22 | -1.09 |
| 2018 | 0.15 | 0.39 | -0.38 | 0.39 | -0.38 | -0.63 | -1.28 |
| 2019 | 0.07 | 0.38 | -0.40 | 0.38 | -0.40 | 1.04 | 0.36 |
| 2020 | -0.76 | -1.19 | -1.76 | -1.19 | -1.76 | -0.20 | -0.78 |
| 2021 | 0.04 | 0.57 | -0.07 | 0.57 | -0.07 | 0.05 | -0.62 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.14

- Top 1% of name-days: 62% of the gross P&L (11% of the absolute contributions); top 10 names: 62%.
- Returns clipped at ±30%: gross Sharpe 0.10 (return a year 0.20% against 0.28%).
- Against the market: long side 0.63% a year (Sharpe 0.52), short side -0.35% (Sharpe -0.30; positive = its names lagged the market); long share 229%. Raw: long 8.50%, short -8.22%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 186% | 0.52% | 0.51 | 0.31 |
| mid | -20% | -0.06% | -0.06 | 0.33 |
| high | -66% | -0.18% | -0.16 | 0.36 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| MTDR@2012-02-02 | MTDR | 0.058% | 20.7% | 1677 |
| CHEF@2011-07-28 | CHEF | 0.046% | 16.5% | 480 |
| ANGI@2011-11-17 | ANGI | -0.042% | -15.0% | 1718 |
| PTCT@2013-06-20 | PTCT | 0.042% | 14.9% | 1509 |
| EXAS@2004-01-02 | EXAS | -0.036% | -12.8% | 2475 |
| SM@2004-01-02 | SM | 0.035% | 12.6% | 2307 |
| ERI@2014-09-22 | CZR | 0.034% | 12.3% | 858 |
| GES@2004-01-02 | GES | 0.034% | 12.3% | 2517 |
| XEC@2004-01-02 |  | 0.034% | 12.2% | 2475 |
| CLB@2004-01-02 | CLB | -0.034% | -12.1% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00128 | 171.6% | 0.2189% | 7.9% |  |
| 2016-09-16 | NVAX@2004-01-02 | NVAX | 0.00192 | -84.5% | -0.1623% | -5.8% | yes |
| 2021-11-29 | KRYS@2017-09-20 | KRYS | -0.00126 | 121.7% | -0.1528% | -5.5% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00061 | 230.9% | 0.1412% | 5.1% |  |
| 2016-12-12 | OPHT@2013-09-25 | OPHT | -0.00144 | -86.4% | 0.1247% | 4.5% | yes |
| 2020-03-19 | GES@2004-01-02 | GES | 0.00099 | 124.5% | 0.1233% | 4.4% |  |
| 2016-11-11 | PTCT@2013-06-20 | PTCT | 0.00131 | 88.3% | 0.1155% | 4.2% |  |
| 2021-12-22 | ALLK@2018-07-19 | ALLK | 0.00127 | -89.9% | -0.1144% | -4.1% | yes |
| 2014-03-21 | ECYT@2011-02-04 | ECYT | -0.00120 | 92.4% | -0.1113% | -4.0% |  |
| 2018-10-30 | ESIO@2004-01-02 | ESIO | 0.00120 | 91.1% | 0.1096% | 3.9% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.01 | 0.08 | -0.15 |

## Trials

Trials in this window, every evaluation counted: **70,884**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
