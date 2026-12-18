# r2_pr58_liq_shock__log

LIQU on ln of the block means (robust to a single wild block).

Family PX-R, catalogue idea PR58; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.48** |
| Sharpe, gross, unsmoothed | 0.24 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.40 / 0.08 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.43 / 0.22 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -26% / 14% / 23% |
| rank IC (1 session ahead), mean | 0.0043 |
| IC information ratio, annualised | 0.92 |
| IC t-stat (Newey-West, 10 lags) | 2.92 |
| years with positive IC | 80% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0043 / 2.92 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.78 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.48 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.32 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.32 |
| Sharpe, net, traded one session later | 0.33 |
| Sharpe, net of the cost model ($100M) | 0.14 |
| annual return, net of 5 bps | 1.26% |
| daily turnover | 3.1% |
| cost-model cost a year | 1.08% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.13% / 0.81% |
| beta to the equal-weighted market | -0.02 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.93.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.48 | 0.36 |
| best-gross half-life | 60 | 20 |
| Sharpe, gross, unsmoothed | 0.24 | 0.19 |
| residual Sharpe after momentum and reversal | 0.40 | 0.78 |
| Sharpe, gross, returns clipped at ±30% | 0.43 | 0.34 |
| rank IC x 100 | 0.43 | 0.52 |
| IC t-stat | 2.92 | 2.93 |
| P&L t-stat, gross, unsmoothed | 0.78 | 0.63 |
| Sharpe, gross, best-net half-life | 0.48 | 0.35 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.32 | 0.22 |
| best-net half-life | 60 | 40 |
| style R² | 0.87 | 0.85 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.48 | **0.40** | 0.82 | -0.02 | 0.87 |
| unsmoothed (h0) | 0.24 | 0.08 | 0.58 | -0.12 | 0.72 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.12 | -0.19 | 0.24 | 0.01 | -0.05 | 0.12 | 0.87 | 0.01 | 0.38 | 0.22 | -0.37 | -0.40 | -0.33 | -0.33 | 0.31 | 0.87 | 0.24 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.49 | 0.24 | -1.56% | 2.07% | 16.4% |
| 2 | -0.08 | 0.32 | -0.27% | 1.04% | 8.3% |
| 5 | 0.07 | 0.38 | 0.22% | 0.78% | 6.2% |
| 10 | 0.18 | 0.44 | 0.62% | 0.63% | 5.0% |
| 20 | 0.27 | 0.47 | 0.96% | 0.50% | 4.0% |
| 40 | 0.30 | 0.48 | 1.16% | 0.42% | 3.3% |
| 60 | 0.32 | 0.48 | 1.26% | 0.39% | 3.1% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.43 | 0.45 | 0.46 | 0.49 | 0.49 | 0.49 | 0.48 | 0.50 | 0.51 | 0.51 | 0.53 | 0.53 | 0.55 | 0.55 | 0.56 | 0.56 | 0.57 | 0.57 | 0.58 | 0.58 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.29 | 0.07 | -0.14 | -0.20 | -1.13 | 0.07 | -0.14 |
| 2013 | 0.18 | 0.74 | 0.46 | -0.10 | -1.69 | 0.74 | 0.46 |
| 2014 | 0.69 | 0.67 | 0.39 | 1.17 | -0.21 | 0.67 | 0.39 |
| 2015 | 1.15 | 1.38 | 1.23 | 1.12 | 0.42 | 1.38 | 1.23 |
| 2016 | -0.37 | -1.41 | -1.58 | -1.44 | -2.33 | -1.41 | -1.58 |
| 2017 | 0.26 | 1.17 | 0.94 | 0.82 | -0.37 | 1.17 | 0.94 |
| 2018 | 0.37 | 0.49 | 0.29 | 0.33 | -0.78 | 0.49 | 0.29 |
| 2019 | -0.11 | -0.11 | -0.26 | -0.62 | -1.28 | -0.11 | -0.26 |
| 2020 | 1.00 | 0.91 | 0.82 | 0.39 | 0.05 | 0.91 | 0.82 |
| 2021 | 0.82 | 0.98 | 0.80 | 1.32 | 0.37 | 0.98 | 0.80 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.48

- Top 1% of name-days: -26% of the gross P&L (14% of the absolute contributions); top 10 names: 23%.
- Returns clipped at ±30%: gross Sharpe 0.43 (return a year 1.71% against 1.90%).
- Against the market: long side 1.13% a year (Sharpe 0.47), short side 0.81% (Sharpe 0.43; positive = its names lagged the market); long share 58%. Raw: long 8.97%, short -7.07%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -24% | -0.45% | -0.25 | 0.35 |
| mid | 72% | 1.36% | 0.70 | 0.35 |
| high | 52% | 0.99% | 0.65 | 0.30 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| CVNA@2017-04-28 | CVNA | 0.048% | 2.5% | 903 |
| AXSM@2015-11-19 | AXSM | 0.048% | 2.5% | 695 |
| TSLA@2010-06-29 | TSLA | 0.047% | 2.5% | 2517 |
| ICPT@2012-10-11 | ICPT | 0.046% | 2.4% | 2014 |
| STRP@2013-08-01 |  | 0.044% | 2.3% | 565 |
| FLGT@2016-09-29 | FLGT | 0.043% | 2.3% | 442 |
| AVII@2004-01-02 | SRPT | 0.042% | 2.2% | 2328 |
| ENPH@2012-03-30 | ENPH | 0.041% | 2.1% | 989 |
| AMD@2004-01-02 | AMD | 0.040% | 2.1% | 1532 |
| TDOC@2015-07-01 | TDOC | 0.039% | 2.1% | 1342 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2014-01-09 | ICPT@2012-10-11 | ICPT | 0.00136 | 281.1% | 0.3812% | 2.0% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00188 | 199.7% | 0.3757% | 2.0% |  |
| 2012-01-09 | INHX@2004-06-04 | INHX | 0.00225 | 140.1% | 0.3155% | 1.7% |  |
| 2021-06-02 | KOSS@2004-01-02 | KOSS | 0.00373 | 68.6% | 0.2559% | 1.4% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | 0.00140 | 145.0% | 0.2030% | 1.1% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | -0.00147 | 130.0% | -0.1908% | -1.0% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | 0.00118 | 151.2% | 0.1789% | 0.9% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | 0.00186 | 95.2% | 0.1769% | 0.9% |  |
| 2013-01-31 | CLN@2004-01-02 | CLSN | 0.00207 | -81.2% | -0.1678% | -0.9% | yes |
| 2019-06-05 | IFRX@2017-11-08 | IFRX | 0.00181 | -91.8% | -0.1664% | -0.9% | yes |

### Book at the unsmoothed (h=0), gross Sharpe 0.24

- Top 1% of name-days: -139% of the gross P&L (12% of the absolute contributions); top 10 names: 26%.
- Returns clipped at ±30%: gross Sharpe 0.22 (return a year 0.68% against 0.76%).
- Against the market: long side 0.29% a year (Sharpe 0.17), short side 0.51% (Sharpe 0.33; positive = its names lagged the market); long share 36%. Raw: long 8.14%, short -7.37%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -49% | -0.37% | -0.24 | 0.34 |
| mid | 71% | 0.55% | 0.40 | 0.34 |
| high | 78% | 0.59% | 0.52 | 0.32 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | 0.041% | 5.3% | 2285 |
| PENN@2004-01-02 | PENN | 0.036% | 4.7% | 2517 |
| STRP@2013-08-01 |  | 0.031% | 4.1% | 565 |
| TSLA@2010-06-29 | TSLA | 0.030% | 4.0% | 2517 |
| IMMU@2004-01-02 |  | 0.029% | 3.8% | 926 |
| AMC@2013-12-18 | AMC | 0.028% | 3.7% | 1491 |
| CVNA@2017-04-28 | CVNA | 0.027% | 3.6% | 903 |
| MYGN@2004-01-02 | MYGN | -0.027% | -3.6% | 2517 |
| TGTX@2013-05-30 | TGTX | 0.027% | 3.5% | 1579 |
| ASPS@2009-08-10 | ASPS | -0.027% | -3.5% | 2223 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00117 | 199.7% | 0.2346% | 3.1% |  |
| 2014-01-09 | ICPT@2012-10-11 | ICPT | 0.00074 | 281.1% | 0.2087% | 2.7% |  |
| 2012-01-09 | INHX@2004-06-04 | INHX | 0.00133 | 140.1% | 0.1857% | 2.4% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | 0.00116 | 151.2% | 0.1750% | 2.3% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00094 | 171.6% | -0.1611% | -2.1% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | 0.00168 | 95.2% | 0.1601% | 2.1% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | -0.00122 | 130.0% | -0.1591% | -2.1% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | 0.00079 | 193.5% | 0.1528% | 2.0% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | -0.00080 | 168.1% | -0.1339% | -1.8% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | 0.00076 | 172.2% | 0.1306% | 1.7% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.44 | 0.34 | 0.52 |

## Trials

Trials in this window, every evaluation counted: **36,094**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
