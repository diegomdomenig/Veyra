# r2_pr46_lottery_x_cgo__vw252

Lot x xr(gain against the dollar-volume-weighted 252-session price).

Family PX-R, catalogue idea PR46; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.80** |
| Sharpe, gross, unsmoothed | 0.49 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.70 / 0.37 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.89 / 0.52 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | -95% / 14% / 15% |
| rank IC (1 session ahead), mean | 0.0026 |
| IC information ratio, annualised | 1.39 |
| IC t-stat (Newey-West, 10 lags) | 4.25 |
| years with positive IC | 90% |
| share of names scored exactly 0 (sparse above 50%) | 0% |
| event IC (scored names only), mean / t-stat | 0.0026 / 4.25 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.48 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.80 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.46 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.46 |
| Sharpe, net, traded one session later | 0.45 |
| Sharpe, net of the cost model ($100M) | 0.09 |
| annual return, net of 5 bps | 0.86% |
| daily turnover | 3.1% |
| cost-model cost a year | 1.07% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.98% / 0.52% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 87% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.96.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.80 | 0.82 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | 0.49 | 0.43 |
| residual Sharpe after momentum and reversal | 0.70 | 0.93 |
| Sharpe, gross, returns clipped at ±30% | 0.89 | 0.88 |
| rank IC x 100 | 0.26 | 0.27 |
| IC t-stat | 4.25 | 4.02 |
| P&L t-stat, gross, unsmoothed | 1.48 | 1.35 |
| Sharpe, gross, best-net half-life | 0.80 | 0.82 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.46 | 0.52 |
| best-net half-life | 60 | 60 |
| style R² | 0.54 | 0.54 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.80 | **0.70** | 0.28 | 0.02 | 0.44 |
| unsmoothed (h0) | 0.49 | 0.37 | 0.17 | -0.01 | 0.25 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.03 | -0.12 | -0.07 | 0.04 | 0.01 | -0.07 | 0.63 | -0.04 | 0.23 | 0.31 | -0.15 | -0.20 | 0.04 | -0.09 | 0.11 | 0.54 | 0.01 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | -1.19 | 0.49 | -1.86% | 2.37% | 18.8% |
| 2 | -0.46 | 0.46 | -0.73% | 1.23% | 9.7% |
| 5 | -0.19 | 0.50 | -0.32% | 0.89% | 7.0% |
| 10 | 0.05 | 0.61 | 0.08% | 0.69% | 5.4% |
| 20 | 0.26 | 0.71 | 0.45% | 0.53% | 4.2% |
| 40 | 0.40 | 0.77 | 0.73% | 0.43% | 3.4% |
| 60 | 0.46 | 0.80 | 0.86% | 0.39% | 3.1% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.26 | 0.25 | 0.22 | 0.25 | 0.22 | 0.21 | 0.19 | 0.19 | 0.19 | 0.20 | 0.22 | 0.22 | 0.22 | 0.21 | 0.22 | 0.26 | 0.24 | 0.25 | 0.27 | 0.30 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | 0.35 | 0.96 | 0.52 | 0.69 | -1.46 | 0.96 | 0.52 |
| 2013 | 0.30 | 0.35 | -0.12 | 1.02 | -1.63 | 0.35 | -0.12 |
| 2014 | 0.41 | -0.01 | -0.44 | 1.52 | -0.73 | -0.01 | -0.44 |
| 2015 | 0.39 | 1.33 | 0.95 | 0.63 | -1.31 | 1.33 | 0.95 |
| 2016 | 0.36 | 0.55 | 0.19 | 0.94 | -0.88 | 0.55 | 0.19 |
| 2017 | 0.01 | 0.63 | 0.26 | 0.52 | -1.45 | 0.63 | 0.26 |
| 2018 | 0.13 | 1.36 | 0.97 | 0.56 | -1.77 | 1.36 | 0.97 |
| 2019 | 0.38 | 0.64 | 0.29 | 1.34 | -0.61 | 0.64 | 0.29 |
| 2020 | -0.03 | 0.53 | 0.27 | -0.83 | -1.81 | 0.53 | 0.27 |
| 2021 | 0.30 | 1.60 | 1.34 | 0.64 | -0.77 | 1.60 | 1.34 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.80

- Top 1% of name-days: -95% of the gross P&L (14% of the absolute contributions); top 10 names: 15%.
- Returns clipped at ±30%: gross Sharpe 0.89 (return a year 1.62% against 1.50%).
- Against the market: long side 0.98% a year (Sharpe 0.87), short side 0.52% (Sharpe 0.41; positive = its names lagged the market); long share 66%. Raw: long 8.85%, short -7.35%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 21% | 0.31% | 0.23 | 0.33 |
| mid | 55% | 0.83% | 0.80 | 0.33 |
| high | 24% | 0.36% | 0.39 | 0.34 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| AMC@2013-12-18 | AMC | -0.055% | -3.6% | 1310 |
| MGNX@2013-10-10 | MGNX | -0.049% | -3.3% | 1560 |
| IMMU@2004-01-02 |  | 0.046% | 3.0% | 747 |
| CD@2004-01-02 | CAR | 0.045% | 3.0% | 923 |
| RRC@2004-01-02 | RRC | 0.043% | 2.9% | 2330 |
| AEGR@2010-10-22 | AEGR | 0.043% | 2.9% | 636 |
| RNG@2013-09-27 | RNG | 0.043% | 2.8% | 1435 |
| SQ@2015-11-19 | SQ | 0.039% | 2.6% | 1100 |
| PACB@2010-10-27 | PACB | 0.037% | 2.5% | 699 |
| TWLO@2016-06-23 | TWLO | 0.037% | 2.5% | 955 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00138 | 230.9% | -0.3184% | -2.1% |  |
| 2017-12-27 | WATT@2014-03-28 | WATT | -0.00170 | 168.1% | -0.2859% | -1.9% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | -0.00110 | 193.5% | -0.2125% | -1.4% |  |
| 2020-09-14 | IMMU@2004-01-02 | IMMU | 0.00213 | 98.0% | 0.2084% | 1.4% |  |
| 2020-12-14 | ARVN@2018-09-27 | ARVN | -0.00211 | 95.1% | -0.2008% | -1.3% |  |
| 2021-06-02 | AMC@2013-12-18 | AMC | -0.00193 | 95.2% | -0.1836% | -1.2% |  |
| 2019-06-06 | LJPC@2004-01-02 | LJPC | -0.00190 | 92.5% | -0.1756% | -1.2% |  |
| 2021-11-02 | CD@2004-01-02 | CAR | 0.00161 | 108.3% | 0.1739% | 1.2% |  |
| 2013-03-28 | ZONA@2004-01-02 | RPRX | -0.00224 | 76.3% | -0.1708% | -1.1% |  |
| 2012-04-19 | HGSI@2004-01-02 | HGSI | -0.00163 | 97.6% | -0.1595% | -1.1% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.49

- Top 1% of name-days: -177% of the gross P&L (12% of the absolute contributions); top 10 names: 18%.
- Returns clipped at ±30%: gross Sharpe 0.52 (return a year 0.79% against 0.76%).
- Against the market: long side 0.70% a year (Sharpe 0.81), short side 0.06% (Sharpe 0.06; positive = its names lagged the market); long share 92%. Raw: long 8.58%, short -7.82%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | -2% | -0.01% | -0.01 | 0.33 |
| mid | 61% | 0.46% | 0.55 | 0.33 |
| high | 41% | 0.31% | 0.40 | 0.34 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| SOLR@2008-07-24 |  | 0.039% | 5.2% | 495 |
| CLVS@2011-11-16 | CLVS | 0.036% | 4.8% | 1731 |
| PCR@2004-01-02 | TPC | -0.036% | -4.7% | 2517 |
| WLL@2004-01-02 | WLL | 0.036% | 4.7% | 2077 |
| NVAX@2004-01-02 | NVAX | -0.035% | -4.7% | 985 |
| LEAF@2013-10-16 | OMF | -0.033% | -4.3% | 1605 |
| IMMU@2004-01-02 |  | 0.033% | 4.3% | 742 |
| CONN@2004-01-02 | CONN | 0.032% | 4.2% | 1970 |
| RRC@2004-01-02 | RRC | 0.031% | 4.1% | 2330 |
| CRC@2014-12-01 | CRC | 0.031% | 4.1% | 763 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2020-05-06 | MGNX@2013-10-10 | MGNX | -0.00121 | 230.9% | -0.2790% | -3.7% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | 0.00101 | 193.5% | 0.1958% | 2.6% |  |
| 2020-09-14 | IMMU@2004-01-02 | IMMU | 0.00146 | 98.0% | 0.1430% | 1.9% |  |
| 2017-09-29 | ZGNX@2010-11-23 | ZGNX | 0.00082 | 172.2% | 0.1409% | 1.9% |  |
| 2018-05-31 | SNTA@2007-02-06 | MDGL | -0.00095 | 145.0% | -0.1381% | -1.8% |  |
| 2020-03-19 | PCR@2004-01-02 | TPC | -0.00204 | 65.2% | -0.1328% | -1.7% |  |
| 2013-11-12 | VNDA@2006-04-12 | VNDA | -0.00138 | 95.9% | -0.1323% | -1.7% |  |
| 2017-09-05 | INSM@2004-01-02 | INSM | -0.00103 | 119.6% | -0.1236% | -1.6% |  |
| 2019-02-06 | MGNX@2013-10-10 | MGNX | 0.00091 | 130.4% | 0.1193% | 1.6% |  |
| 2020-12-14 | ARVN@2018-09-27 | ARVN | -0.00125 | 95.1% | -0.1193% | -1.6% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| 0.33 | 0.38 | 0.11 |

## Trials

Trials in this window, every evaluation counted: **27,442**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
