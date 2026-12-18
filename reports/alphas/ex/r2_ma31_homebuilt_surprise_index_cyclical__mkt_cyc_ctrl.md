# r2_ma31_homebuilt_surprise_index_cyclical__mkt_cyc_ctrl

Home-built surprise index x cyclical exposure: first prints of payrolls, unemployment, claims, retail sales, industrial production, capital-goods orders, housing starts, permits, new home sales, the Philadelphia and Empire surveys (strict ALFRED vintages) and GDPNow revisions, each against its real-time trend, standardised, summed and decayed; the index's time-series z-score times the stock's within-industry exposure to cyclical minus defensive sectors: control: the un-demeaned cyclical exposure alone, always long, market (and style) neutral.

Family MA, catalogue idea MA31; neutralisation: market+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **-0.48** |
| Sharpe, gross, unsmoothed | -0.48 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | -0.36 / -0.36 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | -0.47 / -0.47 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 79% / 12% / 4% |
| rank IC (1 session ahead), mean | -0.0031 |
| IC information ratio, annualised | -0.59 |
| IC t-stat (Newey-West, 10 lags) | -1.75 |
| years with positive IC | 20% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | -0.0031 / -1.75 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -1.42 |
| best-net smoothing half-life (sessions) | 2 |
| Sharpe, gross, best-net half-life | -0.50 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.72 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.73 |
| Sharpe, net, traded one session later | -0.73 |
| Sharpe, net of the cost model ($100M) | -0.91 |
| annual return, net of 5 bps | -1.88% |
| daily turnover | 2.6% |
| cost-model cost a year | 0.81% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -0.22% / -1.06% |
| beta to the equal-weighted market | 0.02 |
| universe coverage | 84% |

## Two neutralisations

Headline: **market+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: market. Correlation of their daily gross P&L: 0.57.

| metric | **market+style** (headline) | market |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | -0.48 | 0.06 |
| best-gross half-life | 0 | 0 |
| Sharpe, gross, unsmoothed | -0.48 | 0.06 |
| residual Sharpe after momentum and reversal | -0.36 | 0.04 |
| Sharpe, gross, returns clipped at ±30% | -0.47 | 0.05 |
| rank IC x 100 | -0.31 | -0.56 |
| IC t-stat | -1.75 | -1.79 |
| P&L t-stat, gross, unsmoothed | -1.42 | 0.19 |
| Sharpe, gross, best-net half-life | -0.50 | 0.06 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.72 | -0.04 |
| best-net half-life | 2 | 0 |
| style R² | 0.26 | 0.77 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (market+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | -0.48 | **-0.36** | -0.14 | 0.01 | 0.09 |
| unsmoothed (h0) | -0.48 | -0.36 | -0.14 | 0.01 | 0.09 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.12 | 0.13 | -0.13 | 0.05 | -0.13 | -0.00 | -0.26 | -0.03 | -0.27 | 0.05 | 0.22 | 0.32 | 0.35 | 0.32 | -0.19 | 0.26 | -0.97 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.73 | -0.48 | -1.90% | 0.41% | 3.3% |
| 2 | -0.72 | -0.50 | -1.88% | 0.33% | 2.6% |
| 5 | -0.75 | -0.54 | -1.95% | 0.30% | 2.4% |
| 10 | -0.77 | -0.57 | -2.02% | 0.28% | 2.2% |
| 20 | -0.79 | -0.60 | -2.09% | 0.26% | 2.1% |
| 40 | -0.81 | -0.62 | -2.15% | 0.25% | 2.0% |
| 60 | -0.80 | -0.62 | -2.17% | 0.25% | 2.0% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.31 | -0.31 | -0.31 | -0.32 | -0.33 | -0.33 | -0.33 | -0.33 | -0.34 | -0.35 | -0.35 | -0.35 | -0.35 | -0.35 | -0.34 | -0.35 | -0.35 | -0.36 | -0.38 | -0.36 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=2).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.12 | -0.71 | -1.00 | -0.71 | -1.00 | -0.75 | -1.02 |
| 2013 | -0.10 | -1.39 | -1.76 | -1.39 | -1.76 | -1.39 | -1.71 |
| 2014 | -0.49 | -1.53 | -1.82 | -1.53 | -1.82 | -1.57 | -1.82 |
| 2015 | -1.46 | -1.87 | -2.14 | -1.87 | -2.14 | -1.72 | -1.96 |
| 2016 | 0.48 | 0.93 | 0.74 | 0.93 | 0.74 | 0.97 | 0.80 |
| 2017 | -0.19 | -0.39 | -0.67 | -0.39 | -0.67 | -0.33 | -0.56 |
| 2018 | -1.03 | -1.75 | -2.01 | -1.75 | -2.01 | -1.78 | -2.01 |
| 2019 | -0.19 | 0.36 | 0.19 | 0.36 | 0.19 | 0.35 | 0.20 |
| 2020 | -0.07 | 0.52 | 0.21 | 0.52 | 0.21 | 0.20 | -0.08 |
| 2021 | -0.23 | -0.37 | -0.69 | -0.37 | -0.69 | -0.39 | -0.67 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe -0.48

- Top 1% of name-days: 79% of the gross P&L (12% of the absolute contributions); top 10 names: 4%.
- Returns clipped at ±30%: gross Sharpe -0.47 (return a year -1.21% against -1.24%).
- Against the market: long side -0.19% a year (Sharpe -0.13), short side -1.03% (Sharpe -0.71; positive = its names lagged the market); long share 16%. Raw: long 7.67%, short -8.90%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 62% | -0.76% | -0.69 | 0.31 |
| mid | 4% | -0.05% | -0.04 | 0.33 |
| high | 35% | -0.43% | -0.34 | 0.36 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | 0.051% | -4.1% | 2285 |
| TSLA@2010-06-29 | TSLA | 0.042% | -3.4% | 2328 |
| EXAS@2004-01-02 | EXAS | -0.040% | 3.2% | 2475 |
| WTW@2004-01-02 | WW | -0.039% | 3.2% | 2411 |
| ODFL@2004-01-02 | ODFL | 0.038% | -3.1% | 2517 |
| INCY@2004-01-02 | INCY | -0.036% | 2.9% | 2517 |
| ALNY@2004-05-28 | ALNY | -0.035% | 2.8% | 2517 |
| CTRN@2005-05-18 | CTRN | -0.034% | 2.8% | 2517 |
| AMED@2004-01-02 | AMED | -0.034% | 2.7% | 2517 |
| NVAX@2004-01-02 | NVAX | 0.033% | -2.6% | 985 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00127 | 171.6% | 0.2182% | -1.8% |  |
| 2016-09-16 | NVAX@2004-01-02 | NVAX | -0.00197 | -84.5% | 0.1663% | -1.3% | yes |
| 2021-11-29 | KRYS@2017-09-20 | KRYS | -0.00124 | 121.7% | -0.1510% | 1.2% |  |
| 2020-03-09 | MTDR@2012-02-02 | MTDR | -0.00214 | -64.1% | 0.1375% | -1.1% |  |
| 2016-12-12 | OPHT@2013-09-25 | OPHT | -0.00157 | -86.4% | 0.1356% | -1.1% | yes |
| 2013-07-15 | LEAP@2005-06-29 | LEAP | -0.00117 | 112.4% | -0.1313% | 1.1% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00056 | 230.9% | -0.1303% | 1.1% |  |
| 2015-01-15 | EHTH@2006-10-13 | EHTH | -0.00224 | -54.7% | 0.1228% | -1.0% |  |
| 2020-03-19 | PCR@2004-01-02 | TPC | 0.00187 | 65.2% | 0.1217% | -1.0% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | -0.00101 | 119.6% | -0.1204% | 1.0% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.14 | -0.20 | -0.60 |

## Trials

Trials in this window, every evaluation counted: **71,843**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
