# r2_in61_gift_family_transfer__ctrl_all_h250

IN61 doubt-test control (IN62's gift set): code G disposals by officers and directors (people) of any recipient (the old all-gifts reading); per owner and known session, worth >= $500,000 at the trade's close or >= 5% of the owner's stake; x = +1 per owner (the same sign as the family transfers), score DEC(x, H), H = 250.

Family IN, catalogue idea IN61; neutralisation: industry+style; window ex (2012-01-03 to 2021-12-31); traded at the same close; gross exposure 1 (half long, half short).

## Summary

| metric | value |
|---|---|
| **Sharpe, gross, best-gross half-life (h=60)** | **0.60** |
| Sharpe, gross, unsmoothed | 0.54 |
| Sharpe, gross, after momentum and reversal (h=60 / h0) | 0.55 / 0.38 |
| Sharpe, gross, returns clipped at ±30% (h=60 / h0) | 0.68 / 0.60 |
| share of gross P&L from the top 1% of name-days (signed / absolute) / top 10 names | 55% / 11% / 44% |
| rank IC (1 session ahead), mean | 0.0009 |
| IC information ratio, annualised | 0.56 |
| IC t-stat (Newey-West, 10 lags) | 1.84 |
| years with positive IC | 70% |
| share of names scored exactly 0 (sparse above 50%) | 62% |
| event IC (scored names only), mean / t-stat | -0.0016 / -1.14 |
| P&L t-stat, gross, unsmoothed (Newey-West) | 1.70 |
| best-net smoothing half-life (sessions) | 60 |
| Sharpe, gross, best-net half-life | 0.60 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.16 |
| Sharpe, net of 5 bps/side, best-gross half-life | 0.16 |
| Sharpe, net, traded one session later | 0.18 |
| Sharpe, net of the cost model ($100M) | -0.12 |
| annual return, net of 5 bps | 0.18% |
| daily turnover | 1.9% |
| cost-model cost a year | 0.55% |
| long leg / short leg excess return a year (best-net half-life; a leg is positive when it made money against the market) | 0.60% / 0.06% |
| beta to the equal-weighted market | -0.00 |
| universe coverage | 100% |

## Two neutralisations

Headline: **industry+style** (judged style-neutral; a much higher result without it means the edge is style exposure); beside it: industry. Correlation of their daily gross P&L: 0.65.

| metric | **industry+style** (headline) | industry |
|---|---|---|
| **Sharpe, gross, best-gross half-life** | 0.60 | 0.29 |
| best-gross half-life | 60 | 60 |
| Sharpe, gross, unsmoothed | 0.54 | 0.19 |
| residual Sharpe after momentum and reversal | 0.55 | 0.42 |
| Sharpe, gross, returns clipped at ±30% | 0.68 | 0.39 |
| rank IC x 100 | 0.09 | 0.33 |
| IC t-stat | 1.84 | 3.91 |
| P&L t-stat, gross, unsmoothed | 1.70 | 0.60 |
| Sharpe, gross, best-net half-life | 0.60 | 0.29 |
| Sharpe, net of 5 bps/side, best-net half-life | 0.16 | 0.06 |
| best-net half-life | 60 | 60 |
| style R² | 0.32 | 0.76 |

## After momentum and short-term reversal

The daily gross P&L regressed on the gross returns of two rank long-short factor books built like this alpha's unsmoothed book, under the same neutralisation (industry+style): 12-1 momentum (log return t-252 to t-22) and 5-day reversal (minus the log return t-5 to t-1); `veyra.research.mrfactors`. Residual Sharpe: gross, with the factor part removed (the intercept kept). A beta of 1 means the alpha moves one for one with the factor book.

| book | Sharpe gross | residual Sharpe | beta momentum | beta reversal | R² |
|---|---|---|---|---|---|
| best-gross half-life (h=60) | 0.60 | **0.55** | 0.09 | -0.02 | 0.14 |
| unsmoothed (h0) | 0.54 | 0.38 | 0.10 | 0.01 | 0.20 |

## Style attribution (daily gross P&L of the best-net half-life)

Correlation of the P&L with each factor's daily return (market = equal-weighted members; styles = within-industry cross-sectional regression returns), the share of P&L variance the factors explain, and the net Sharpe of what they do not explain.

| mkt | beta | resvol | size | nlsize | liquidity | mom | rev | ltrev | liqtrend | divyld | btop | eyield | leverage | growth | R² | Sharpe net, residual |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| -0.07 | -0.12 | 0.00 | 0.04 | 0.01 | -0.11 | 0.34 | 0.05 | 0.43 | 0.01 | -0.28 | -0.31 | -0.19 | -0.26 | 0.24 | 0.32 | 0.09 |

## Smoothing (EWMA half-life of the score)

| half-life | Sharpe net | Sharpe gross | return net | cost a year | turnover |
|---|---|---|---|---|---|
| 0 | 0.01 | 0.54 | 0.01% | 0.32% | 2.6% |
| 2 | 0.02 | 0.52 | 0.03% | 0.28% | 2.2% |
| 5 | 0.03 | 0.51 | 0.03% | 0.27% | 2.1% |
| 10 | 0.05 | 0.52 | 0.05% | 0.26% | 2.0% |
| 20 | 0.09 | 0.55 | 0.10% | 0.25% | 2.0% |
| 40 | 0.14 | 0.59 | 0.16% | 0.24% | 1.9% |
| 60 | 0.16 | 0.60 | 0.18% | 0.24% | 1.9% |

## IC decay (rank IC against the return k sessions ahead)

| k | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 | 17 | 18 | 19 | 20 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| IC x 100 | 0.09 | 0.09 | 0.09 | 0.09 | 0.09 | 0.09 | 0.09 | 0.09 | 0.09 | 0.09 | 0.09 | 0.09 | 0.08 | 0.08 | 0.08 | 0.08 | 0.08 | 0.07 | 0.07 | 0.07 |

## By year

Sharpe gross / net at the best-gross half-life (h=60), unsmoothed (h0) and at the best-net half-life (h=60).

| year | IC x 100 | gross, best gross | net, best gross | gross h0 | net h0 | gross, best net | net, best net |
|---|---|---|---|---|---|---|---|
| 2012 | -0.05 | 0.10 | -0.45 | 0.23 | -0.44 | 0.10 | -0.45 |
| 2013 | -0.01 | -0.05 | -0.61 | -0.01 | -0.68 | -0.05 | -0.61 |
| 2014 | 0.09 | -0.21 | -0.75 | 0.41 | -0.25 | -0.21 | -0.75 |
| 2015 | 0.05 | 2.01 | 1.52 | 0.95 | 0.35 | 2.01 | 1.52 |
| 2016 | -0.10 | -0.68 | -1.17 | -1.12 | -1.71 | -0.68 | -1.17 |
| 2017 | 0.16 | 1.95 | 1.44 | 2.04 | 1.39 | 1.95 | 1.44 |
| 2018 | 0.08 | -0.78 | -1.26 | -1.09 | -1.66 | -0.78 | -1.26 |
| 2019 | 0.09 | 0.56 | 0.13 | 0.08 | -0.44 | 0.56 | 0.13 |
| 2020 | 0.41 | 1.51 | 1.15 | 2.15 | 1.74 | 1.51 | 1.15 |
| 2021 | 0.20 | 0.88 | 0.56 | 0.85 | 0.42 | 0.88 | 0.56 |

## Attribution of the gross P&L

Contributions are `w[t-1] * ret[t]` per name and session, so they add up to the gross P&L. Shares are of the total gross P&L of the window (signed: unstable when that total is near zero; the absolute share is not). Look at the largest name-days for bad bars (`suspect` marks flagged bars).

### Book at the best-gross half-life (h=60), gross Sharpe 0.60

- Top 1% of name-days: 55% of the gross P&L (11% of the absolute contributions); top 10 names: 44%.
- Returns clipped at ±30%: gross Sharpe 0.68 (return a year 0.74% against 0.67%).
- Against the market: long side 0.60% a year (Sharpe 0.64), short side 0.06% (Sharpe 0.11; positive = its names lagged the market); long share 91%. Raw: long 8.47%, short -7.81%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 58% | 0.39% | 0.65 | 0.28 |
| mid | -32% | -0.22% | -0.32 | 0.34 |
| high | 74% | 0.50% | 0.66 | 0.38 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| ITCI@2014-01-31 | ITCI | 0.042% | 6.3% | 1595 |
| STMP@2004-01-02 |  | 0.040% | 6.0% | 2475 |
| ENTG@2004-01-02 | ENTG | 0.039% | 5.9% | 2517 |
| NVDA@2004-01-02 | NVDA | 0.037% | 5.5% | 2517 |
| DDS@2004-01-02 | DDS | 0.035% | 5.2% | 2517 |
| W@2014-10-02 | W | 0.034% | 5.1% | 1574 |
| NFLX@2004-01-02 | NFLX | 0.032% | 4.8% | 2517 |
| MXL@2010-03-24 | MXL | 0.031% | 4.7% | 1552 |
| AMAT@2004-01-02 | AMAT | -0.031% | -4.6% | 2517 |
| ENSG@2007-11-09 | ENSG | 0.030% | 4.6% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2017-12-27 | WATT@2014-03-28 | WATT | 0.00162 | 168.1% | 0.2731% | 4.1% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | 0.00114 | 193.5% | 0.2199% | 3.3% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00059 | 295.4% | -0.1742% | -2.6% |  |
| 2019-06-06 | LJPC@2004-01-02 | LJPC | 0.00148 | 92.5% | 0.1371% | 2.1% |  |
| 2019-08-13 | DCPH@2017-09-28 | DCPH | 0.00155 | 79.9% | 0.1236% | 1.9% |  |
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00040 | 281.1% | -0.1132% | -1.7% |  |
| 2020-03-02 | FTSV@2018-06-28 | FTSV | 0.00156 | 61.9% | 0.0965% | 1.4% |  |
| 2013-04-11 | ACAD@2004-05-27 | ACAD | 0.00144 | 64.4% | 0.0929% | 1.4% |  |
| 2021-06-02 | KOSS@2004-01-02 | KOSS | -0.00134 | 68.6% | -0.0918% | -1.4% |  |
| 2014-02-25 | ITMN@2004-01-02 | ITMN | -0.00051 | 170.8% | -0.0870% | -1.3% |  |

### Book at the unsmoothed (h=0), gross Sharpe 0.54

- Top 1% of name-days: 74% of the gross P&L (11% of the absolute contributions); top 10 names: 44%.
- Returns clipped at ±30%: gross Sharpe 0.60 (return a year 0.63% against 0.58%).
- Against the market: long side 0.53% a year (Sharpe 0.53), short side 0.06% (Sharpe 0.11; positive = its names lagged the market); long share 90%. Raw: long 8.38%, short -7.80%.

| liquidity tercile | share of P&L | return a year | Sharpe | gross exposure |
|---|---|---|---|---|
| low | 43% | 0.25% | 0.45 | 0.28 |
| mid | -31% | -0.18% | -0.29 | 0.34 |
| high | 87% | 0.51% | 0.69 | 0.38 |

| top names | ticker | P&L a year | share | sessions held |
|---|---|---|---|---|
| DDS@2004-01-02 | DDS | 0.041% | 7.0% | 2517 |
| ITCI@2014-01-31 | ITCI | 0.034% | 5.9% | 1595 |
| ENTG@2004-01-02 | ENTG | 0.033% | 5.7% | 2517 |
| CMN@2004-01-02 |  | 0.032% | 5.5% | 2390 |
| NVDA@2004-01-02 | NVDA | 0.031% | 5.3% | 2517 |
| STMP@2004-01-02 |  | 0.031% | 5.2% | 2475 |
| MELI@2007-08-10 | MELI | -0.030% | -5.1% | 2517 |
| TWLO@2016-06-23 | TWLO | 0.029% | 5.0% | 1133 |
| SQ@2015-11-19 | SQ | 0.028% | 4.8% | 1279 |
| REGN@2004-01-02 | REGN | 0.027% | 4.7% | 2517 |

| largest name-days | id | ticker | weight | return | P&L | share | suspect |
|---|---|---|---|---|---|---|---|
| 2017-12-27 | WATT@2014-03-28 | WATT | 0.00166 | 168.1% | 0.2789% | 4.8% |  |
| 2019-12-23 | ITCI@2014-01-31 | ITCI | 0.00115 | 193.5% | 0.2228% | 3.8% |  |
| 2014-07-23 | PBYI@2012-10-19 | PBYI | -0.00049 | 295.4% | -0.1451% | -2.5% |  |
| 2019-06-06 | LJPC@2004-01-02 | LJPC | 0.00148 | 92.5% | 0.1365% | 2.3% |  |
| 2019-08-13 | DCPH@2017-09-28 | DCPH | 0.00140 | 79.9% | 0.1122% | 1.9% |  |
| 2014-01-09 | ICPT@2012-10-11 | ICPT | -0.00038 | 281.1% | -0.1057% | -1.8% |  |
| 2019-11-12 | SLDB@2018-01-26 | SLDB | 0.00132 | -74.4% | -0.0980% | -1.7% |  |
| 2021-02-24 | GME@2004-01-02 | GME | -0.00085 | 103.9% | -0.0884% | -1.5% |  |
| 2020-11-06 | VTUS@2010-12-17 | ASMB | 0.00125 | -69.4% | -0.0865% | -1.5% |  |
| 2016-11-11 | PTCT@2013-06-20 | PTCT | 0.00097 | 88.3% | 0.0855% | 1.5% |  |

## IC by liquidity tercile (63-session dollar volume)

| low | mid | high |
|---|---|---|
| -0.33 | -0.05 | 0.44 |

## Trials

Trials in this window, every evaluation counted: **85,675**. For information, not added to it: the top-1000 research before the reset ran 11,336 in-sample trials.
