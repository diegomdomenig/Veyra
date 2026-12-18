# r2_ma31_homebuilt_surprise_index_cyclical__strong

Home-built surprise index x cyclical exposure: first prints of payrolls, unemployment, claims, retail sales, industrial production, capital-goods orders, housing starts, permits, new home sales, the Philadelphia and Empire surveys (strict ALFRED vintages) and GDPNow revisions, each against its real-time trend, standardised, summed and decayed; the index's time-series z-score times the stock's within-industry exposure to cyclical minus defensive sectors: only on sessions with |zESI| >= 1 (no position otherwise).

Family MA, catalogue idea MA31; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short); conditioned on a subset (`gated`: names outside hold no position).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=0)** | **0.03** |
| Sharpe, gross, unsmoothed | 0.03 |
| Sharpe, gross, after momentum and reversal (h=0 / h0) | 0.02 / 0.02 |
| Sharpe, gross, returns clipped at ±30% (h=0 / h0) | -0.02 / -0.02 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 4% / 12% / -164% |
| rank IC (1 session ahead), mean | -0.0012 |
| IC information ratio, annualised | -0.34 |
| IC t-stat (Newey-West, 10 lags) | -0.56 |
| years with positive IC | 50% |
| share of names scored exactly 0 (sparse above 50%) | 2% |
| event IC (scored names only), mean / t-stat | -0.0011 / -0.46 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.09 |
| best-net smoothing half-life (sessions) | 20 |
| Sharpe, gross, best-net half-life | -0.01 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.43 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.91 |
| Sharpe, net, traded one session later | -0.47 |
| Sharpe, net of the cost model ($100M) | -0.89 |
| annual return, net of 5 bps | -0.74% |
| daily turnover | 4.1% |
| cost-model cost a year | 1.33% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.31% / -0.33% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 33% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.63.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.03 | -0.29 |
| best-gross half-life | 0 | 20 |
| Sharpe, gross, unsmoothed | 0.03 | -0.56 |
| residual Sharpe after momentum and reversal | 0.02 | -0.37 |
| Sharpe, gross, returns clipped at ±30% | -0.02 | -0.31 |
| rank IC x 100 | -0.12 | -0.60 |
| IC t-stat | -0.56 | -1.82 |
| P&L t-stat, gross, unsmoothed | 0.09 | -1.62 |
| Sharpe, gross, best-net half-life | -0.01 | -0.29 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.43 | -0.50 |
| best-net half-life | 20 | 20 |
| style R² | 0.03 | 0.04 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=0) | 0.03 | **0.02** | 0.02 | -0.00 | 0.01 |
| unsmoothed (h0) | 0.03 | 0.02 | 0.02 | -0.00 | 0.01 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.02 | -0.05 | -0.00 | -0.05 | 0.05 | 0.00 | 0.07 | -0.00 | 0.10 | -0.00 | -0.03 | -0.10 | -0.03 | -0.08 | 0.06 | 0.03 | -0.50 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.91 | 0.03 | -1.05% | 1.00% | 7.9% |
| 2 | -0.61 | 0.01 | -0.78% | 0.69% | 5.5% |
| 5 | -0.62 | -0.08 | -0.89% | 0.64% | 5.1% |
| 10 | -0.64 | -0.16 | -1.00% | 0.58% | 4.6% |
| 20 | -0.43 | -0.01 | -0.74% | 0.51% | 4.1% |
| 40 | -1.16 | -0.81 | -2.02% | 0.38% | 3.0% |
| 60 | -1.13 | -0.80 | -2.03% | 0.36% | 2.9% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | -0.12 | -0.34 | -0.30 | -0.27 | -0.30 | -0.42 | -0.43 | -0.27 | -0.28 | -0.17 | -0.25 | -0.22 | -0.23 | -0.19 | -0.24 | -0.22 | -0.24 | -0.35 | -0.45 | -0.38 |

## By year

Sharpe gross / net at the best-gross half-life (h=0), unsmoothed (h0) and at the best-net half-life (h=20).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 1.16 | 3.15 | 1.66 | 3.15 | 1.66 | 1.28 | 0.77 |
| 2013 | 0.39 | 0.80 | -1.50 | 0.80 | -1.50 | 0.28 | -0.27 |
| 2014 | 0.08 | 0.58 | -1.13 | 0.58 | -1.13 | -0.62 | -1.45 |
| 2015 | -1.07 | -1.56 | -2.44 | -1.56 | -2.44 | 0.54 | 0.14 |
| 2016 | -0.39 | -0.47 | -1.13 | -0.47 | -1.13 | -1.01 | -1.28 |
| 2017 | -0.19 | -0.24 | -1.76 | -0.24 | -1.76 | -0.55 | -1.07 |
| 2018 | 0.10 | 0.60 | -0.26 | 0.60 | -0.26 | -0.77 | -1.23 |
| 2019 | 0.01 | 0.08 | -0.72 | 0.08 | -0.72 | 0.44 | 0.02 |
| 2020 | -0.76 | -0.48 | -0.94 | -0.48 | -0.94 | 0.37 | -0.08 |
| 2021 | nan | n/a | n/a | n/a | n/a | n/a | n/a |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=0), gross Sharpe 0.03

- Top 1% of name-days: 4% of the gross P&L (12% of the absolute contributions); top 10 names: -164%.
- Returns clipped at ±30%: gross Sharpe -0.02 (return a year -0.02% against 0.04%).
- Against the market: long side 0.39% a year (Sharpe 0.56), short side -0.36% (Sharpe -0.50; positive = its names lagged the market); long share 1274%. Raw: long 0.65%, short -0.61%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 1329% | 0.47% | 0.68 | 0.10 |
| mid | -606% | -0.22% | -0.36 | 0.11 |
| high | -623% | -0.22% | -0.31 | 0.12 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ANGI@2011-11-17 | ANGI | -0.035% | -97.5% | 520 |
| XEC@2004-01-02 | XEC | 0.031% | 86.5% | 835 |
| CLB@2004-01-02 | CLB | -0.029% | -82.2% | 835 |
| NVAX@2004-01-02 | NVAX | -0.027% | -77.1% | 312 |
| MTDR@2012-02-02 | MTDR | 0.027% | 76.6% | 498 |
| HAL@2004-01-02 | HAL | -0.027% | -76.4% | 835 |
| MCFT@2015-07-17 | MCFT | 0.025% | 70.0% | 91 |
| AMTD@2004-01-02 | AMTD | -0.023% | -64.3% | 835 |
| PTCT@2013-06-20 | PTCT | 0.022% | 62.3% | 446 |
| SLB@2004-01-02 | SLB | -0.022% | -62.3% | 835 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-08-31 | AIMT@2015-08-06 | AIMT | 0.00128 | 171.6% | 0.2189% | 61.7% |  |
| 2016-09-16 | NVAX@2004-01-02 | NVAX | 0.00192 | -84.5% | -0.1623% | -45.8% | yes |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | 0.00061 | 230.9% | 0.1412% | 39.8% |  |
| 2016-11-11 | PTCT@2013-06-20 | PTCT | 0.00131 | 88.3% | 0.1155% | 32.6% |  |
| 2020-03-09 | MTDR@2012-02-02 | MTDR | -0.00168 | -64.1% | 0.1078% | 30.4% |  |
| 2020-03-09 | SM@2004-01-02 | SM | -0.00155 | -61.3% | 0.0947% | 26.7% |  |
| 2015-05-06 | GEVA@2011-11-04 | GEVA | 0.00081 | 112.2% | 0.0908% | 25.6% |  |
| 2020-07-21 | OMI@2004-01-02 | OMI | -0.00102 | 81.4% | -0.0834% | -23.5% |  |
| 2020-03-13 | EQT@2004-01-02 | EQT | 0.00223 | 37.3% | 0.0832% | 23.4% |  |
| 2017-12-18 | BETR@2015-08-05 | BETR | -0.00112 | 71.6% | -0.0802% | -22.6% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.13 | -0.01 | -0.45 |

## Trials

Trials in this window, every evaluation counted: **71,409**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
