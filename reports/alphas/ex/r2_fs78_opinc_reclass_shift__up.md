# r2_fs78_opinc_reclass_shift__up

Upward leg only: -ro for upward recasts, other names 0.

Family FU-S, catalogue idea FS78; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **-0.04** |
| Sharpe, gross, unsmoothed | -0.09 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | -0.12 / -0.17 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | -0.07 / -0.12 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 4037% / 41% / 2280% |
| rank IC (1 session ahead), mean | 0.0013 |
| IC information ratio, annualised | 0.24 |
| IC t-stat (Newey-West, 10 lags) | 0.80 |
| years with positive IC | 60% |
| share of names scored exactly 0 (sparse above 50%) | 98% |
| event IC (scored names only), mean / t-stat | -0.0157 / -3.05 |
| P&L t-stat, gross, unsmoothed (Newey-West) | -0.27 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | -0.04 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.21 |
| Sharpe, net of 5 bps/side, best-gross half-life | -0.21 |
| Sharpe, net, traded one session later | -0.19 |
| Sharpe, net of the cost model ($100M) | -0.43 |
| annual return, net of 5 bps | -0.69% |
| daily turnover | 2.5% |
| cost-model cost a year | 1.01% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | -0.05% / -0.08% |
| beta to the equal-weighted market | 0.01 |
| universe coverage | 71% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.98.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | -0.04 | -0.02 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | -0.09 | -0.05 |
| residual Sharpe after momentum and reversal | -0.12 | -0.08 |
| Sharpe, gross, returns clipped at ±30% | -0.07 | -0.06 |
| rank IC x 100 | 0.13 | 0.14 |
| IC t-stat | 0.80 | 0.87 |
| P&L t-stat, gross, unsmoothed | -0.27 | -0.17 |
| Sharpe, gross, best-net half-life | -0.04 | -0.02 |
| Sharpe, net of 5 bps/side, best-net half-life | -0.21 | -0.17 |
| best-net half-life | 60 | 60 |
| style R² | 0.08 | 0.12 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | -0.04 | **-0.12** | 0.12 | 0.02 | 0.03 |
| unsmoothed (h0) | -0.09 | -0.17 | 0.12 | 0.03 | 0.03 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 0.03 | -0.06 | 0.15 | -0.10 | 0.02 | 0.00 | 0.16 | -0.03 | 0.15 | -0.04 | -0.08 | -0.13 | -0.12 | -0.09 | 0.18 | 0.08 | -0.30 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.29 | -0.09 | -1.02% | 0.48% | 3.8% |
| 2 | -0.35 | -0.18 | -1.28% | 0.41% | 3.2% |
| 5 | -0.35 | -0.18 | -1.27% | 0.37% | 3.0% |
| 10 | -0.31 | -0.14 | -1.13% | 0.36% | 2.9% |
| 20 | -0.25 | -0.09 | -0.92% | 0.36% | 2.8% |
| 40 | -0.22 | -0.05 | -0.74% | 0.32% | 2.5% |
| 60 | -0.21 | -0.04 | -0.69% | 0.31% | 2.5% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.13 | 0.12 | 0.12 | 0.10 | 0.07 | 0.09 | 0.08 | 0.06 | 0.05 | 0.09 | 0.06 | 0.05 | 0.05 | 0.04 | 0.05 | 0.05 | 0.06 | 0.03 | 0.06 | 0.03 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.20 | 0.35 | 0.16 | 0.45 | 0.18 | 0.35 | 0.16 |
| 2013 | 0.01 | -0.26 | -0.47 | -0.79 | -1.03 | -0.26 | -0.47 |
| 2014 | 0.38 | 1.24 | 1.04 | 1.20 | 0.97 | 1.24 | 1.04 |
| 2015 | 0.71 | 0.71 | 0.50 | 0.78 | 0.56 | 0.71 | 0.50 |
| 2016 | 0.05 | -0.53 | -0.71 | -1.42 | -1.61 | -0.53 | -0.71 |
| 2017 | -0.20 | 0.96 | 0.79 | 1.84 | 1.63 | 0.96 | 0.79 |
| 2018 | -0.27 | -0.26 | -0.48 | -1.47 | -1.74 | -0.26 | -0.48 |
| 2019 | -0.01 | -1.25 | -1.45 | -0.97 | -1.18 | -1.25 | -1.45 |
| 2020 | 0.51 | -0.56 | -0.70 | -0.30 | -0.43 | -0.56 | -0.70 |
| 2021 | -0.42 | -0.34 | -0.49 | 0.19 | -0.05 | -0.34 | -0.49 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe -0.04

- Top 1% of name-days: 4037% of the gross P&L (41% of the absolute contributions); top 10 names: 2280%.
- Returns clipped at ±30%: gross Sharpe -0.07 (return a year -0.21% against -0.13%).
- Against the market: long side -0.05% a year (Sharpe -0.03), short side -0.08% (Sharpe -0.03; positive = its names lagged the market); long share 35%. Raw: long 7.82%, short -7.95%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 213% | -0.27% | -0.12 | 0.32 |
| mid | -31% | 0.04% | 0.02 | 0.34 |
| high | -82% | 0.11% | 0.06 | 0.34 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| REGI@2012-01-19 | REGI | -0.478% | 374.4% | 2098 |
| BCEI@2011-12-15 | BCEI | -0.408% | 319.1% | 1373 |
| COHU@2004-01-02 | COHU | -0.341% | 266.9% | 1006 |
| DAR@2004-01-02 | DAR | -0.335% | 262.0% | 2517 |
| AVLR@2018-06-15 | AVLR | -0.266% | 207.9% | 652 |
| FUL@2004-01-02 | FUL | -0.238% | 186.1% | 2517 |
| GOOGL@2014-04-03 | GOOGL | -0.223% | 174.3% | 1534 |
| MU@2004-01-02 | MU | -0.211% | 165.5% | 2517 |
| COH@2004-01-02 | TPR | -0.209% | 163.7% | 2517 |
| AXK@2004-01-02 | AXDX | -0.205% | 160.1% | 1302 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2017-09-07 | NLNK@2011-11-11 | NLNK | -0.01777 | 74.6% | -1.3256% | 103.9% |  |
| 2020-03-13 | REGI@2012-01-19 | REGI | -0.02631 | 46.8% | -1.2322% | 96.6% |  |
| 2012-09-04 | MRX@2004-01-02 | MRX | -0.02939 | 38.3% | -1.1260% | 88.2% |  |
| 2020-03-09 | PE@2014-05-23 | PE | -0.02517 | -39.0% | 0.9811% | -76.9% |  |
| 2020-03-09 | FANG@2012-10-12 | FANG | -0.01848 | -44.6% | 0.8249% | -64.6% |  |
| 2013-05-29 | STEI@2004-01-02 | STEI | -0.02406 | 33.2% | -0.7978% | 62.5% |  |
| 2012-12-11 | TNS@2004-03-16 | TNS | -0.01843 | 42.6% | -0.7849% | 61.5% |  |
| 2020-12-10 | EGHT@2004-01-02 | EGHT | -0.02160 | 34.7% | -0.7495% | 58.7% |  |
| 2020-03-18 | COHU@2004-01-02 | COHU | -0.02925 | -25.5% | 0.7466% | -58.5% |  |
| 2016-02-25 | RATE@2011-06-17 | RATE | -0.01670 | -42.6% | 0.7112% | -55.7% |  |

### Book at the unsmoothed (h=0), gross Sharpe -0.09

- Top 1% of name-days: 1876% of the gross P&L (46% of the absolute contributions); top 10 names: 805%.
- Returns clipped at ±30%: gross Sharpe -0.12 (return a year -0.43% against -0.30%).
- Against the market: long side -0.30% a year (Sharpe -0.16), short side 0.01% (Sharpe 0.00; positive = its names lagged the market); long share 102%. Raw: long 7.31%, short -7.61%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 109% | -0.33% | -0.13 | 0.30 |
| mid | 54% | -0.16% | -0.08 | 0.32 |
| high | -63% | 0.19% | 0.10 | 0.32 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| REGI@2012-01-19 | REGI | -0.552% | 181.8% | 1958 |
| DAR@2004-01-02 | DAR | -0.323% | 106.2% | 2369 |
| MU@2004-01-02 | MU | -0.312% | 102.8% | 2369 |
| PLUG@2004-01-02 | PLUG | -0.287% | 94.4% | 302 |
| BCEI@2011-12-15 | BCEI | -0.276% | 90.8% | 1208 |
| EGHT@2004-01-02 | EGHT | -0.262% | 86.1% | 2167 |
| JOYG@2004-01-02 |  | -0.234% | 77.1% | 1332 |
| NBR@2004-01-02 | NBR | 0.218% | -71.7% | 1897 |
| AVLR@2018-06-15 | AVLR | -0.210% | 68.9% | 512 |
| COH@2004-01-02 | TPR | -0.207% | 68.2% | 2369 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-08-08 | ICUI@2004-01-02 | ICUI | -0.04255 | -33.3% | 1.4151% | -46.6% |  |
| 2017-09-07 | NLNK@2011-11-11 | NLNK | -0.01806 | 74.6% | -1.3471% | 44.4% |  |
| 2020-03-13 | REGI@2012-01-19 | REGI | -0.02613 | 46.8% | -1.2236% | 40.3% |  |
| 2020-03-09 | FANG@2012-10-12 | FANG | -0.02412 | -44.6% | 1.0767% | -35.5% |  |
| 2020-12-10 | EGHT@2004-01-02 | EGHT | -0.03009 | 34.7% | -1.0440% | 34.4% |  |
| 2012-12-11 | TNS@2004-03-16 | TNS | -0.02389 | 42.6% | -1.0172% | 33.5% |  |
| 2020-03-09 | PE@2014-05-23 | PE | -0.02436 | -39.0% | 0.9493% | -31.3% |  |
| 2012-09-04 | MRX@2004-01-02 | MRX | -0.02451 | 38.3% | -0.9390% | 30.9% |  |
| 2016-02-25 | RATE@2011-06-17 | RATE | -0.02091 | -42.6% | 0.8903% | -29.3% |  |
| 2021-08-06 | SWCH@2017-10-06 | SWCH | -0.04419 | 19.7% | -0.8724% | 28.7% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.16 | 0.24 | 0.07 |

## Trials

Trials in this window, every evaluation counted: **38,754**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
