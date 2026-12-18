# r2_pr58_liq_shock__reg

LIQU on the 09:30-15:30 minute-bar Amihud ratio (no extended hours, no auction).

Family PX-R, catalogue idea PR58; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.43** |
| Sharpe, gross, unsmoothed | 0.16 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.28 / 0.05 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.45 / 0.19 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -74% / 13% / 26% |
| rank IC (1 session ahead), mean | 0.0040 |
| IC information ratio, annualised | 0.96 |
| IC t-stat (Newey-West, 10 lags) | 2.94 |
| years with positive IC | 80% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0040 / 2.94 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 0.52 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.43 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.24 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.24 |
| Sharpe, net, traded one session later | 0.24 |
| Sharpe, net of the cost model ($100M) | 0.07 |
| annual return, net of 5 bps | 0.81% |
| daily turnover | 3.1% |
| cost-model cost a year | 0.95% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.76% / 0.73% |
| beta to the equal-weighted market | -0.02 |
| universe coverage | 92% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.92.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.43 | 0.30 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | 0.16 | 0.14 |
| residual Sharpe after momentum and reversal | 0.28 | 0.67 |
| Sharpe, gross, returns clipped at ±30% | 0.45 | 0.33 |
| rank IC x 100 | 0.40 | 0.52 |
| IC t-stat | 2.94 | 3.04 |
| P&L t-stat, gross, unsmoothed | 0.52 | 0.46 |
| Sharpe, gross, best-net half-life | 0.43 | 0.30 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.24 | 0.16 |
| best-net half-life | 60 | 60 |
| style R² | 0.82 | 0.84 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.43 | **0.28** | 0.68 | -0.03 | 0.84 |
| unsmoothed (h0) | 0.16 | 0.05 | 0.46 | -0.14 | 0.65 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.15 | -0.23 | 0.14 | 0.05 | -0.06 | 0.07 | 0.83 | 0.02 | 0.39 | 0.27 | -0.37 | -0.38 | -0.29 | -0.28 | 0.31 | 0.82 | -0.09 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -0.72 | 0.16 | -1.92% | 2.11% | 16.8% |
| 2 | -0.25 | 0.24 | -0.67% | 1.07% | 8.5% |
| 5 | -0.07 | 0.31 | -0.20% | 0.80% | 6.4% |
| 10 | 0.04 | 0.35 | 0.13% | 0.64% | 5.1% |
| 20 | 0.14 | 0.39 | 0.42% | 0.51% | 4.0% |
| 40 | 0.20 | 0.41 | 0.66% | 0.42% | 3.3% |
| 60 | 0.24 | 0.43 | 0.81% | 0.39% | 3.1% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.40 | 0.41 | 0.42 | 0.44 | 0.45 | 0.44 | 0.44 | 0.47 | 0.46 | 0.45 | 0.47 | 0.50 | 0.53 | 0.54 | 0.56 | 0.57 | 0.56 | 0.58 | 0.58 | 0.57 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.28 | 0.05 | -0.20 | -0.53 | -1.63 | 0.05 | -0.20 |
| 2013 | 0.11 | 0.66 | 0.32 | -0.20 | -1.97 | 0.66 | 0.32 |
| 2014 | 0.73 | 0.80 | 0.43 | 1.60 | -0.09 | 0.80 | 0.43 |
| 2015 | 1.26 | 1.63 | 1.45 | 1.38 | 0.51 | 1.63 | 1.45 |
| 2016 | -0.47 | -1.79 | -2.00 | -1.55 | -2.64 | -1.79 | -2.00 |
| 2017 | 0.23 | 0.98 | 0.70 | 0.61 | -0.66 | 0.98 | 0.70 |
| 2018 | 0.23 | 0.76 | 0.52 | 0.10 | -1.18 | 0.76 | 0.52 |
| 2019 | -0.16 | -0.21 | -0.38 | -0.70 | -1.48 | -0.21 | -0.38 |
| 2020 | 0.72 | 0.60 | 0.49 | 0.07 | -0.37 | 0.60 | 0.49 |
| 2021 | 1.06 | 1.43 | 1.22 | 1.51 | 0.46 | 1.43 | 1.22 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.43

- Top 1% of name-days: -74% of the gross P&L (13% of the absolute contributions); top 10 names: 26%.
- Returns clipped at ±30%: gross Sharpe 0.45 (return a year 1.48% against 1.45%).
- Against the market: long side 0.76% a year (Sharpe 0.43), short side 0.73% (Sharpe 0.43; positive = its names lagged the market); long share 51%. Raw: long 8.60%, short -7.15%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -42% | -0.60% | -0.37 | 0.32 |
| mid | 76% | 1.11% | 0.66 | 0.35 |
| high | 65% | 0.95% | 0.65 | 0.33 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| TSLA@2010-06-29 | TSLA | 0.050% | 3.4% | 2444 |
| PENN@2004-01-02 | PENN | 0.040% | 2.8% | 2517 |
| ETSY@2015-04-16 | ETSY | 0.039% | 2.7% | 1250 |
| STRP@2013-08-01 |  | 0.038% | 2.6% | 366 |
| MAXR@2017-10-10 | MAXR | 0.037% | 2.5% | 559 |
| CVNA@2017-04-28 | CVNA | 0.037% | 2.5% | 704 |
| RDFN@2017-07-28 | RDFN | 0.035% | 2.4% | 662 |
| TGTX@2013-05-30 | TGTX | 0.034% | 2.3% | 1240 |
| SHOP@2015-05-21 | SHOP | 0.034% | 2.3% | 1208 |
| TDOC@2015-07-01 | TDOC | 0.033% | 2.3% | 1143 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-12-23 | ITCI@2014-01-31 | ITCI | 0.00135 | 193.5% | 0.2618% | 1.8% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | 0.00157 | 151.2% | 0.2379% | 1.6% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | -0.00119 | 168.1% | -0.1998% | -1.4% |  |
| 2016-04-07 | RLYP@2013-11-15 | RLYP | 0.00262 | 67.6% | 0.1774% | 1.2% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | -0.00122 | 130.0% | -0.1585% | -1.1% |  |
| 2021-07-20 | ARDX@2014-06-19 | ARDX | 0.00203 | -73.9% | -0.1498% | -1.0% |  |
| 2020-09-14 | IMMU@2004-01-02 | IMMU | 0.00146 | 98.0% | 0.1426% | 1.0% |  |
| 2018-02-14 | FOSL@2004-01-02 | FOSL | -0.00154 | 87.7% | -0.1354% | -0.9% |  |
| 2015-05-06 | GEVA@2011-11-04 | GEVA | 0.00115 | 112.2% | 0.1290% | 0.9% |  |
| 2016-07-21 | RLYP@2013-11-15 | RLYP | 0.00214 | 59.0% | 0.1261% | 0.9% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.16

- Top 1% of name-days: -279% of the gross P&L (12% of the absolute contributions); top 10 names: -2%.
- Returns clipped at ±30%: gross Sharpe 0.19 (return a year 0.49% against 0.44%).
- Against the market: long side 0.19% a year (Sharpe 0.13), short side 0.28% (Sharpe 0.20; positive = its names lagged the market); long share 40%. Raw: long 8.04%, short -7.60%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -105% | -0.46% | -0.35 | 0.32 |
| mid | 116% | 0.51% | 0.44 | 0.34 |
| high | 89% | 0.39% | 0.36 | 0.34 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| AVII@2004-01-02 | SRPT | -0.038% | -8.6% | 2129 |
| ASPS@2009-08-10 | ASPS | -0.035% | -7.9% | 1993 |
| PENN@2004-01-02 | PENN | 0.034% | 7.8% | 2517 |
| IMMU@2004-01-02 |  | 0.032% | 7.3% | 727 |
| RDUS@2014-06-06 | RDUS | -0.029% | -6.6% | 1461 |
| WTW@2004-01-02 | WW | 0.029% | 6.5% | 2212 |
| CWH@2016-10-07 | CWH | 0.029% | 6.5% | 871 |
| MYGN@2004-01-02 | MYGN | -0.028% | -6.5% | 2517 |
| MDRX@2004-01-02 | MDRX | -0.028% | -6.4% | 2517 |
| TSLA@2010-06-29 | TSLA | 0.027% | 6.1% | 2444 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2019-12-23 | ITCI@2014-01-31 | ITCI | 0.00112 | 193.5% | 0.2174% | 5.0% |  |
| 2021-11-29 | KRYS@2017-09-20 | KRYS | 0.00132 | 121.7% | 0.1609% | 3.7% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | -0.00095 | 168.1% | -0.1591% | -3.6% |  |
| 2020-08-31 | AIMT@2015-08-06 | AIMT | -0.00086 | 171.6% | -0.1468% | -3.3% |  |
| 2017-04-10 | STRP@2013-08-01 | STRP | 0.00097 | 151.2% | 0.1460% | 3.3% |  |
| 2020-05-05 | PTLA@2013-05-22 | PTLA | -0.00111 | 130.0% | -0.1439% | -3.3% |  |
| 2013-07-15 | LEAP@2005-06-29 | LEAP | 0.00114 | 112.4% | 0.1276% | 2.9% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.00089 | 130.4% | 0.1158% | 2.6% |  |
| 2019-08-05 | GLYC@2014-01-10 | GLYC | 0.00148 | -69.3% | -0.1024% | -2.3% |  |
| 2017-03-20 | ESPR@2013-06-26 | ESPR | 0.00132 | 74.1% | 0.0980% | 2.2% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.37 | 0.35 | 0.42 |

## Trials

Trials in this window, every evaluation counted: **36,052**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
