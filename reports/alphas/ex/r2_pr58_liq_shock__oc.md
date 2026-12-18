# r2_pr58_liq_shock__oc

LIQU on the open-to-close Amihud ratio (catalogue: expected best).

Family PX-R, catalogue idea PR58; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.51** |
| Sharpe, gross, unsmoothed | 0.25 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.51 / 0.11 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.48 / 0.23 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -32% / 13% / 22% |
| rank IC (1 session ahead), mean | 0.0042 |
| IC information ratio, annualised | 0.95 |
| IC t-stat (Newey-West, 10 lags) | 2.96 |
| years with positive IC | 80% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0042 / 2.96 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.79 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.51 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.34 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.34 |
| Sharpe, net, traded one session later | 0.35 |
| Sharpe, net of the cost model ($100M) | 0.16 |
| annual return, net of 5 bps | 1.29% |
| daily turnover | 3.1% |
| cost-model cost a year | 1.05% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 1.17% / 0.80% |
| beta to the equal-weighted market | -0.03 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.93.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.51 | 0.41 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | 0.25 | 0.26 |
| residual Sharpe after momentum and reversal | 0.51 | 0.91 |
| Sharpe, gross, returns clipped at ±30% | 0.48 | 0.40 |
| rank IC x 100 | 0.42 | 0.55 |
| IC t-stat | 2.96 | 3.15 |
| P&L t-stat, gross, unsmoothed | 0.79 | 0.86 |
| Sharpe, gross, best-net half-life | 0.51 | 0.41 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.34 | 0.28 |
| best-net half-life | 60 | 60 |
| style R² | 0.85 | 0.84 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.51 | **0.51** | 0.78 | -0.03 | 0.87 |
| unsmoothed (h0) | 0.25 | 0.11 | 0.54 | -0.12 | 0.69 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.14 | -0.21 | 0.20 | 0.03 | -0.06 | 0.09 | 0.86 | 0.02 | 0.39 | 0.23 | -0.38 | -0.39 | -0.32 | -0.31 | 0.31 | 0.85 | 0.31 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.55 | 0.25 | -1.64% | 2.12% | 16.8% |
| 2 | -0.11 | 0.33 | -0.32% | 1.06% | 8.4% |
| 5 | 0.05 | 0.39 | 0.17% | 0.80% | 6.3% |
| 10 | 0.17 | 0.44 | 0.57% | 0.63% | 5.0% |
| 20 | 0.26 | 0.48 | 0.92% | 0.51% | 4.0% |
| 40 | 0.31 | 0.50 | 1.15% | 0.42% | 3.3% |
| 60 | 0.34 | 0.51 | 1.29% | 0.39% | 3.1% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.42 | 0.43 | 0.45 | 0.47 | 0.48 | 0.46 | 0.46 | 0.48 | 0.47 | 0.47 | 0.50 | 0.53 | 0.56 | 0.57 | 0.59 | 0.59 | 0.58 | 0.59 | 0.59 | 0.59 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.23 | 0.15 | -0.07 | -0.26 | -1.26 | 0.15 | -0.07 |
| 2013 | 0.20 | 0.87 | 0.57 | 0.01 | -1.71 | 0.87 | 0.57 |
| 2014 | 0.66 | 0.72 | 0.40 | 1.14 | -0.34 | 0.72 | 0.40 |
| 2015 | 1.29 | 1.44 | 1.29 | 1.32 | 0.59 | 1.44 | 1.29 |
| 2016 | -0.35 | -1.50 | -1.68 | -1.41 | -2.36 | -1.50 | -1.68 |
| 2017 | 0.34 | 1.25 | 1.01 | 0.93 | -0.25 | 1.25 | 1.01 |
| 2018 | 0.22 | 0.61 | 0.40 | 0.14 | -1.03 | 0.61 | 0.40 |
| 2019 | -0.15 | -0.03 | -0.18 | -0.67 | -1.38 | -0.03 | -0.18 |
| 2020 | 0.84 | 0.87 | 0.77 | 0.30 | -0.09 | 0.87 | 0.77 |
| 2021 | 0.92 | 1.12 | 0.92 | 1.43 | 0.41 | 1.12 | 0.92 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.51

- Top 1% of name-days: -32% of the gross P&L (13% of the absolute contributions); top 10 names: 22%.
- Returns clipped at ±30%: gross Sharpe 0.48 (return a year 1.80% against 1.92%).
- Against the market: long side 1.17% a year (Sharpe 0.52), short side 0.80% (Sharpe 0.43; positive = its names lagged the market); long share 59%. Raw: long 9.00%, short -7.08%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -19% | -0.36% | -0.21 | 0.35 |
| mid | 71% | 1.36% | 0.74 | 0.35 |
| high | 48% | 0.92% | 0.66 | 0.30 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | 0.049% | 2.5% | 2285 |
| CVNA@2017-04-28 | CVNA | 0.048% | 2.5% | 903 |
| AXSM@2015-11-19 | AXSM | 0.046% | 2.4% | 695 |
| STRP@2013-08-01 |  | 0.045% | 2.3% | 565 |
| TSLA@2010-06-29 | TSLA | 0.044% | 2.3% | 2517 |
| GPAC@2015-10-29 | PRPL | 0.038% | 2.0% | 442 |
| ENPH@2012-03-30 | ENPH | 0.037% | 1.9% | 989 |
| TDOC@2015-07-01 | TDOC | 0.036% | 1.9% | 1342 |
| AMD@2004-01-02 | AMD | 0.036% | 1.9% | 1532 |
| FLGT@2016-09-29 | FLGT | 0.035% | 1.8% | 442 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00163 | 199.7% | 0.3261% | 1.7% |  |
| 2012-01-09 | INHX@2004-06-04 | INHX | 0.00202 | 140.1% | 0.2831% | 1.5% |  |
| 2021-06-02 | KOSS@2004-01-02 | KOSS | 0.00302 | 68.6% | 0.2070% | 1.1% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | 0.00195 | 95.2% | 0.1853% | 1.0% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | -0.00141 | 130.0% | -0.1830% | -1.0% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | -0.00106 | 168.1% | -0.1789% | -0.9% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | 0.00087 | 193.5% | 0.1681% | 0.9% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | 0.00110 | 151.2% | 0.1662% | 0.9% |  |
| 2019-12-09 | ARQL@2004-01-02 | ARQL | 0.00156 | 103.9% | 0.1620% | 0.8% |  |
| 2019-06-05 | IFRX@2017-11-08 | IFRX | 0.00176 | -91.8% | -0.1617% | -0.8% | yes |

### Book at the unsmoothed (h=0), gross Sharpe 0.25

- Top 1% of name-days: -136% of the gross P&L (12% of the absolute contributions); top 10 names: 18%.
- Returns clipped at ±30%: gross Sharpe 0.23 (return a year 0.70% against 0.73%).
- Against the market: long side 0.27% a year (Sharpe 0.16), short side 0.49% (Sharpe 0.34; positive = its names lagged the market); long share 35%. Raw: long 8.12%, short -7.39%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -40% | -0.30% | -0.20 | 0.34 |
| mid | 72% | 0.53% | 0.41 | 0.34 |
| high | 68% | 0.50% | 0.46 | 0.32 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| GME@2004-01-02 | GME | 0.045% | 6.1% | 2285 |
| IMMU@2004-01-02 |  | 0.033% | 4.5% | 926 |
| STRP@2013-08-01 |  | 0.030% | 4.1% | 565 |
| CVNA@2017-04-28 | CVNA | 0.030% | 4.0% | 903 |
| MYGN@2004-01-02 | MYGN | -0.028% | -3.8% | 2517 |
| MDRX@2004-01-02 | MDRX | -0.028% | -3.8% | 2517 |
| RDUS@2014-06-06 | RDUS | -0.027% | -3.7% | 1660 |
| PENN@2004-01-02 | PENN | 0.027% | 3.7% | 2517 |
| AMC@2013-12-18 | AMC | 0.025% | 3.5% | 1491 |
| TGTX@2013-05-30 | TGTX | 0.025% | 3.4% | 1579 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-12-23 | ITCI@2014-01-31 | ITCI | 0.00102 | 193.5% | 0.1982% | 2.7% |  |
| 2012-10-03 | AVII@2004-01-02 | SRPT | 0.00098 | 199.7% | 0.1963% | 2.7% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | -0.00143 | 130.0% | -0.1858% | -2.5% |  |
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00074 | 230.9% | -0.1702% | -2.3% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | 0.00106 | 151.2% | 0.1606% | 2.2% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00092 | 171.6% | -0.1584% | -2.2% |  |
| 2012-01-09 | INHX@2004-06-04 | INHX | 0.00112 | 140.1% | 0.1572% | 2.1% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | -0.00090 | 168.1% | -0.1505% | -2.1% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | 0.00153 | 95.2% | 0.1458% | 2.0% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | 0.00064 | 172.2% | 0.1105% | 1.5% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.44 | 0.35 | 0.48 |

## Trials

Trials in this window, every evaluation counted: **36,010**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
